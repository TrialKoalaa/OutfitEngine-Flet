"""
services/auth_service.py — Layanan autentikasi lokal (Login, Registrasi, Sesi, & Mode Tamu).
Menggunakan PBKDF2-HMAC-SHA256 dengan salt acak per pengguna untuk keamanan password.
"""

import hashlib
import hmac
import json
import os
import secrets
import shutil
import uuid
from typing import List, Optional, Tuple

from models.user import User
from services.data_manager import DataManager


class AuthService:
    """Mengelola akun pengguna, verifikasi password, sesi lokal, dan migrasi akun default."""

    DEFAULT_USER_ID = "USR-DEFAULT"
    GUEST_USER_ID = "USR-GUEST"

    def __init__(self, base_dir: Optional[str] = None) -> None:
        if base_dir is None:
            base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

        self.base_dir = base_dir
        self.data_dir = os.path.join(base_dir, "data")
        os.makedirs(self.data_dir, exist_ok=True)

        self.users_file = os.path.join(self.data_dir, "users.json")
        self.session_file = os.path.join(self.data_dir, "session.json")
        self.data_manager = DataManager(base_dir=base_dir)

        self._ensure_default_account()

    @staticmethod
    def _hash_password(password: str, salt_hex: Optional[str] = None) -> Tuple[str, str]:
        """Menghasilkan (password_hash, salt_hex) menggunakan PBKDF2-HMAC-SHA256."""
        if salt_hex is None:
            salt_hex = secrets.token_hex(16)
        salt_bytes = bytes.fromhex(salt_hex)
        dk = hashlib.pbkdf2_hmac("sha256", password.encode("utf-8"), salt_bytes, 100_000)
        return dk.hex(), salt_hex

    @classmethod
    def _verify_password(cls, password: str, stored_hash: str, salt_hex: str) -> bool:
        """Memverifikasi password dengan perbandingan constant-time."""
        if not stored_hash or not salt_hex:
            return False
        candidate_hash, _ = cls._hash_password(password, salt_hex)
        return hmac.compare_digest(candidate_hash, stored_hash)

    def _load_users(self) -> List[User]:
        if not os.path.exists(self.users_file):
            return []
        try:
            with open(self.users_file, "r", encoding="utf-8") as f:
                data = json.load(f)
            return [User.from_dict(u) for u in data]
        except (json.JSONDecodeError, OSError):
            return []

    def _save_users(self, users: List[User]) -> bool:
        try:
            with open(self.users_file, "w", encoding="utf-8") as f:
                json.dump([u.to_dict() for u in users], f, indent=2, ensure_ascii=False)
            return True
        except OSError as e:
            print(f"[Error] Gagal menyimpan users.json: {e}")
            return False

    def _ensure_default_account(self) -> None:
        """
        Membuat akun default ('admin' / 'admin123') jika belum ada,
        serta memigrasikan data wardrobe.json lama ke akun default tersebut.
        """
        users = self._load_users()
        if not any(u.user_id == self.DEFAULT_USER_ID for u in users):
            pw_hash, salt = self._hash_password("admin123")
            default_user = User(
                user_id=self.DEFAULT_USER_ID,
                username="admin",
                full_name="Pengguna Default",
                password_hash=pw_hash,
                salt=salt,
            )
            users.insert(0, default_user)
            self._save_users(users)

        # Migrasi data lama di data/ ke data/users/USR-DEFAULT/ (sekali saja jika belum ada)
        default_dir = os.path.join(self.data_dir, "users", self.DEFAULT_USER_ID)
        os.makedirs(os.path.join(default_dir, "images"), exist_ok=True)
        for fname in ("wardrobe.json", "wear_history.json", "saved_outfits.json"):
            src = os.path.join(self.data_dir, fname)
            dst = os.path.join(default_dir, fname)
            if not os.path.exists(dst):
                if os.path.exists(src):
                    shutil.copy2(src, dst)
                else:
                    with open(dst, "w", encoding="utf-8") as f:
                        json.dump([], f, indent=2, ensure_ascii=False)

    def register(
        self,
        username: str,
        full_name: str,
        password: str,
        confirm_password: str,
        use_starter_catalog: bool = True,
    ) -> Tuple[bool, str, Optional[User]]:
        """Mendaftarkan akun pengguna baru dan menyiapkan penyimpanan lemarinya."""
        clean_user = username.strip()
        clean_name = full_name.strip()

        if not clean_name:
            return False, "Nama lengkap wajib diisi.", None
        if len(clean_user) < 3 or not all(c.isalnum() or c in ("_", ".") for c in clean_user):
            return False, "Username minimal 3 karakter (hanya huruf, angka, titik, atau garis bawah).", None
        if len(password) < 6:
            return False, "Password minimal 6 karakter.", None
        if password != confirm_password:
            return False, "Konfirmasi password tidak cocok.", None

        users = self._load_users()
        if any(u.username.lower() == clean_user.lower() for u in users):
            return False, f"Username '{clean_user}' sudah digunakan.", None

        pw_hash, salt = self._hash_password(password)
        new_user = User(
            user_id=f"USR-{uuid.uuid4().hex[:6].upper()}",
            username=clean_user,
            full_name=clean_name,
            password_hash=pw_hash,
            salt=salt,
        )
        users.append(new_user)
        if not self._save_users(users):
            return False, "Gagal menyimpan akun baru ke disk.", None

        self.data_manager.provision_user_storage(
            new_user.user_id, use_starter_catalog=use_starter_catalog
        )
        return True, "Registrasi berhasil!", new_user

    def login(
        self,
        username: str,
        password: str,
        remember_me: bool = False,
    ) -> Tuple[bool, str, Optional[User]]:
        """Memverifikasi kredensial pengguna."""
        clean_user = username.strip()
        if not clean_user or not password:
            return False, "Username dan password wajib diisi.", None

        users = self._load_users()
        matched_user = next(
            (u for u in users if u.username.lower() == clean_user.lower()), None
        )
        if not matched_user or not self._verify_password(
            password, matched_user.password_hash, matched_user.salt
        ):
            return False, "Username atau password salah.", None

        if remember_me:
            self._save_session(matched_user.user_id)
        else:
            self.logout()

        return True, "Login berhasil!", matched_user

    def login_as_guest(self) -> User:
        """Masuk menggunakan akun Tamu / Demo dengan katalog 72 item bawaan."""
        self.logout()
        self.data_manager.provision_user_storage(
            self.GUEST_USER_ID, use_starter_catalog=True
        )
        return User(
            user_id=self.GUEST_USER_ID,
            username="tamu",
            full_name="Mode Tamu (Demo)",
            is_guest=True,
        )

    def _save_session(self, user_id: str) -> None:
        try:
            with open(self.session_file, "w", encoding="utf-8") as f:
                json.dump({"user_id": user_id}, f, indent=2)
        except OSError:
            pass

    def get_saved_session_user(self) -> Optional[User]:
        """Mengembalikan user dari sesi tersimpan jika opsi 'Ingat Saya' aktif."""
        if not os.path.exists(self.session_file):
            return None
        try:
            with open(self.session_file, "r", encoding="utf-8") as f:
                data = json.load(f)
            uid = data.get("user_id")
            if not uid:
                return None
            return next((u for u in self._load_users() if u.user_id == uid), None)
        except (json.JSONDecodeError, OSError):
            return None

    def logout(self) -> None:
        """Menghapus sesi tersimpan saat pengguna keluar."""
        if os.path.exists(self.session_file):
            try:
                os.remove(self.session_file)
            except OSError:
                pass
