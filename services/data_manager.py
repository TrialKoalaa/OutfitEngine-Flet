"""
services/data_manager.py — Penyimpanan dan pengelolaan data lokal (JSON & Gambar).
Menerapkan File Handling, Exception Handling, dan manipulasi data dictionary/list.
"""

import json
import os
import shutil
import uuid
from datetime import datetime
from typing import List, Dict, Optional, Any

from models import ClothingItem, Outfit


class DataManager:
    """Mengelola persistensi data pakaian, riwayat pemakaian, dan foto lokal."""

    def __init__(self, base_dir: Optional[str] = None, user_id: Optional[str] = None) -> None:
        if base_dir is None:
            base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

        self.base_dir = base_dir
        self.data_dir = os.path.join(base_dir, "data")
        self.shared_images_dir = os.path.join(self.data_dir, "images")
        self.template_wardrobe_file = os.path.join(self.data_dir, "wardrobe.json")
        os.makedirs(self.data_dir, exist_ok=True)
        os.makedirs(self.shared_images_dir, exist_ok=True)

        self.user_id: Optional[str] = None
        self.set_user(user_id)

    def set_user(self, user_id: Optional[str]) -> None:
        """Mengatur direktori penyimpanan aktif sesuai user_id yang login."""
        self.user_id = user_id
        if user_id:
            active_dir = os.path.join(self.data_dir, "users", user_id)
            self.images_dir = os.path.join(active_dir, "images")
        else:
            active_dir = self.data_dir
            self.images_dir = self.shared_images_dir

        os.makedirs(active_dir, exist_ok=True)
        os.makedirs(self.images_dir, exist_ok=True)

        self.wardrobe_file = os.path.join(active_dir, "wardrobe.json")
        self.history_file = os.path.join(active_dir, "wear_history.json")
        self.saved_outfits_file = os.path.join(active_dir, "saved_outfits.json")

    def provision_user_storage(self, user_id: str, use_starter_catalog: bool = False) -> None:
        """Menyiapkan direktori lemari user baru (kosong atau salinan katalog demo)."""
        user_dir = os.path.join(self.data_dir, "users", user_id)
        os.makedirs(os.path.join(user_dir, "images"), exist_ok=True)

        target_wardrobe = os.path.join(user_dir, "wardrobe.json")
        if not os.path.exists(target_wardrobe):
            if use_starter_catalog and os.path.exists(self.template_wardrobe_file):
                shutil.copy2(self.template_wardrobe_file, target_wardrobe)
            else:
                with open(target_wardrobe, "w", encoding="utf-8") as f:
                    json.dump([], f, indent=2, ensure_ascii=False)

        for empty_name in ("wear_history.json", "saved_outfits.json"):
            target_file = os.path.join(user_dir, empty_name)
            if not os.path.exists(target_file):
                with open(target_file, "w", encoding="utf-8") as f:
                    json.dump([], f, indent=2, ensure_ascii=False)

    # ==========================================
    # 1. PENGELOLAAN ITEM PAKAIAN (WARDROBE)
    # ==========================================

    def load_wardrobe(self) -> List[ClothingItem]:
        """Memuat seluruh koleksi pakaian dari file JSON."""
        if not os.path.exists(self.wardrobe_file):
            return []
        try:
            with open(self.wardrobe_file, "r", encoding="utf-8") as f:
                data = json.load(f)
            return [ClothingItem.from_dict(item_data) for item_data in data]
        except (json.JSONDecodeError, OSError) as e:
            print(f"[Warning] Gagal membaca {self.wardrobe_file}: {e}")
            return []

    def save_wardrobe(self, items: List[ClothingItem]) -> bool:
        """Menyimpan seluruh koleksi pakaian ke file JSON."""
        try:
            data = [item.to_dict() for item in items]
            with open(self.wardrobe_file, "w", encoding="utf-8") as f:
                json.dump(data, f, indent=2, ensure_ascii=False)
            return True
        except OSError as e:
            print(f"[Error] Gagal menyimpan ke {self.wardrobe_file}: {e}")
            return False

    def add_item(self, item: ClothingItem) -> bool:
        """Menambahkan pakaian baru ke lemari dan menyimpannya."""
        items = self.load_wardrobe()
        if not item.id:
            item.id = f"ITEM-{datetime.now().strftime('%y%m%d')}-{uuid.uuid4().hex[:5].upper()}"
        items.append(item)
        return self.save_wardrobe(items)

    def update_item(self, updated_item: ClothingItem) -> bool:
        """Memperbarui informasi pakaian yang sudah ada."""
        items = self.load_wardrobe()
        found = False
        for i, item in enumerate(items):
            if item.id == updated_item.id:
                items[i] = updated_item
                found = True
                break
        if found:
            return self.save_wardrobe(items)
        return False

    def delete_item(self, item_id: str) -> bool:
        """Menghapus pakaian dari lemari berdasarkan ID dan membersihkan foto lokal milik user."""
        items = self.load_wardrobe()
        target_item = next((item for item in items if item.id == item_id), None)
        if not target_item:
            return False

        remaining_items = [item for item in items if item.id != item_id]
        if not self.save_wardrobe(remaining_items):
            return False

        # Hapus file gambar hanya jika berada di folder gambar privat user & tidak dipakai item lain
        if target_item.image_path and self.images_dir != self.shared_images_dir:
            still_used = any(i.image_path == target_item.image_path for i in remaining_items)
            if not still_used:
                candidate = (
                    target_item.image_path
                    if os.path.isabs(target_item.image_path)
                    else os.path.join(self.base_dir, target_item.image_path)
                )
                abs_candidate = os.path.abspath(candidate)
                abs_user_images = os.path.abspath(self.images_dir)
                if abs_candidate.startswith(abs_user_images + os.sep) and os.path.exists(abs_candidate):
                    try:
                        os.remove(abs_candidate)
                    except OSError:
                        pass
        return True

    def get_item_by_id(self, item_id: str) -> Optional[ClothingItem]:
        """Mencari satu pakaian berdasarkan ID."""
        items = self.load_wardrobe()
        for item in items:
            if item.id == item_id:
                return item
        return None

    def get_items_by_category(self, category: str) -> List[ClothingItem]:
        """Mengambil daftar pakaian berdasarkan kategori."""
        items = self.load_wardrobe()
        return [item for item in items if item.category == category]

    def get_items_by_status(self, status: str) -> List[ClothingItem]:
        """Mengambil daftar pakaian berdasarkan status ('Clean', 'Worn', 'Laundry')."""
        items = self.load_wardrobe()
        return [item for item in items if getattr(item, 'status', 'Clean') == status]

    def update_item_status(self, item_id: str, new_status: str) -> bool:
        """Memperbarui status pakaian tertentu ('Clean', 'Worn', 'Laundry')."""
        items = self.load_wardrobe()
        for item in items:
            if item.id == item_id:
                item.set_status(new_status)
                return self.save_wardrobe(items)
        return False

    # ==========================================
    # 2. PENGELOLAAN GAMBAR / FOTO LOKAL
    # ==========================================

    def save_image_file(self, source_path: str) -> Optional[str]:
        """
        Menyalin file gambar ke folder images aktif (per-user atau data/images/)
        dan mengembalikan path relatif terhadap direktori root proyek agar portabel.
        """
        if not source_path or not os.path.exists(source_path):
            return None
        try:
            ext = os.path.splitext(source_path)[1].lower()
            if ext not in [".jpg", ".jpeg", ".png", ".webp"]:
                ext = ".jpg"
            filename = f"img_{datetime.now().strftime('%Y%m%d_%H%M%S')}_{uuid.uuid4().hex[:6]}{ext}"
            dest_path = os.path.join(self.images_dir, filename)
            shutil.copy2(source_path, dest_path)
            return os.path.relpath(dest_path, self.base_dir).replace("\\", "/")
        except Exception as e:
            print(f"[Error] Gagal menyalin gambar: {e}")
            return None

    # ==========================================
    # 3. RIWAYAT PEMAKAIAN (WEAR HISTORY)
    # ==========================================

    def log_wear(self, outfit: Outfit, notes: str = "") -> bool:
        """Mencatat setelan outfit yang dipakai hari ini ke riwayat pemakaian."""
        today = datetime.now().strftime("%Y-%m-%d")
        
        items = self.load_wardrobe()
        item_map = {item.id: item for item in items}
        
        worn_ids = [outfit.top.id, outfit.bottom.id, outfit.footwear.id]
        if outfit.outer:
            worn_ids.append(outfit.outer.id)
        for acc in outfit.accessories:
            worn_ids.append(acc.id)

        for i_id in worn_ids:
            if i_id in item_map:
                item_map[i_id].mark_worn(today)

        self.save_wardrobe(items)

        history = self.load_history()
        log_entry = {
            "id": f"LOG-{datetime.now().strftime('%y%m%d%H%M%S')}",
            "date": today,
            "outfit_name": outfit.name,
            "top": {"id": outfit.top.id, "name": outfit.top.name, "color": outfit.top.color},
            "bottom": {"id": outfit.bottom.id, "name": outfit.bottom.name, "color": outfit.bottom.color},
            "footwear": {"id": outfit.footwear.id, "name": outfit.footwear.name, "color": outfit.footwear.color},
            "outer": {"id": outfit.outer.id, "name": outfit.outer.name, "color": outfit.outer.color} if outfit.outer else None,
            "score": outfit.score,
            "notes": notes
        }
        history.append(log_entry)
        try:
            with open(self.history_file, "w", encoding="utf-8") as f:
                json.dump(history, f, indent=2, ensure_ascii=False)
            return True
        except OSError as e:
            print(f"[Error] Gagal menyimpan history: {e}")
            return False

    def load_history(self) -> List[Dict[str, Any]]:
        """Memuat seluruh log riwayat pemakaian OOTD."""
        if not os.path.exists(self.history_file):
            return []
        try:
            with open(self.history_file, "r", encoding="utf-8") as f:
                return json.load(f)
        except (json.JSONDecodeError, OSError):
            return []

    # ==========================================
    # 4. SETELAN OUTFIT TERSIMPAN / FAVORIT
    # ==========================================

    def save_custom_outfit(self, outfit: Outfit) -> bool:
        """Menyimpan kombinasi outfit ke daftar favorit."""
        saved = self.load_saved_outfits()
        if not outfit.id:
            outfit.id = f"OUTFIT-{datetime.now().strftime('%y%m%d%H%M%S')}"
        saved.append(outfit.to_dict())
        try:
            with open(self.saved_outfits_file, "w", encoding="utf-8") as f:
                json.dump(saved, f, indent=2, ensure_ascii=False)
            return True
        except OSError as e:
            print(f"[Error] Gagal menyimpan outfit kustom: {e}")
            return False

    def load_saved_outfits(self) -> List[Dict[str, Any]]:
        """Memuat daftar outfit kustom yang disimpan pengguna."""
        if not os.path.exists(self.saved_outfits_file):
            return []
        try:
            with open(self.saved_outfits_file, "r", encoding="utf-8") as f:
                return json.load(f)
        except (json.JSONDecodeError, OSError):
            return []

    def delete_saved_outfit(self, outfit_id: str) -> bool:
        """Menghapus outfit kustom yang disimpan."""
        saved = self.load_saved_outfits()
        initial_len = len(saved)
        saved = [o for o in saved if o.get("id") != outfit_id]
        if len(saved) < initial_len:
            try:
                with open(self.saved_outfits_file, "w", encoding="utf-8") as f:
                    json.dump(saved, f, indent=2, ensure_ascii=False)
                return True
            except OSError:
                return False
        return False
