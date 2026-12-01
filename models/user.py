"""
models/user.py — Model entitas Pengguna (User) untuk sistem autentikasi Outfit Journey.
"""

from datetime import datetime
from typing import Dict, Any, Optional


class User:
    """Merepresentasikan akun pengguna yang memiliki lemari pakaian terisolasi."""

    def __init__(
        self,
        user_id: str,
        username: str,
        full_name: str,
        password_hash: str = "",
        salt: str = "",
        created_at: Optional[str] = None,
        is_guest: bool = False,
    ) -> None:
        self.user_id: str = user_id
        self.username: str = username
        self.full_name: str = full_name
        self.password_hash: str = password_hash
        self.salt: str = salt
        self.created_at: str = created_at or datetime.now().isoformat(timespec="seconds")
        self.is_guest: bool = is_guest

    @property
    def initials(self) -> str:
        """Mengambil 1-2 huruf inisial dari nama lengkap untuk avatar profil."""
        parts = [p for p in self.full_name.strip().split() if p]
        if not parts:
            return self.username[:2].upper() if self.username else "U"
        if len(parts) == 1:
            return parts[0][:2].upper()
        return (parts[0][0] + parts[-1][0]).upper()

    def to_dict(self) -> Dict[str, Any]:
        return {
            "user_id": self.user_id,
            "username": self.username,
            "full_name": self.full_name,
            "password_hash": self.password_hash,
            "salt": self.salt,
            "created_at": self.created_at,
        }

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> "User":
        return cls(
            user_id=data["user_id"],
            username=data["username"],
            full_name=data.get("full_name", data["username"]),
            password_hash=data.get("password_hash", ""),
            salt=data.get("salt", ""),
            created_at=data.get("created_at"),
            is_guest=False,
        )
