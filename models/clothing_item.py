"""
models/clothing_item.py — Hierarki kelas item pakaian untuk OutfitEngine.
Menerapkan konsep OOP (Class, Object, Inheritance, Encapsulation, Method Overriding).
"""

from datetime import datetime
from typing import Optional, Dict, Any, List
from models.constants import CATEGORY_ICONS, COLOR_HEX_MAP


class ClothingItem:
    """Kelas dasar (Base Class) untuk seluruh pakaian di katalog lemari."""

    def __init__(
        self,
        item_id: str,
        name: str,
        category: str,
        color: str,
        subcategory: str = "Umum",
        formality: int = 2,
        warmth: int = 2,
        times_worn: int = 0,
        last_worn_date: Optional[str] = None,
        image_path: Optional[str] = None,
        vibe: str = "Smart Casual",
        tags: Optional[List[str]] = None,
        status: str = "Clean"
    ) -> None:
        self.id: str = item_id
        self.name: str = name
        self.category: str = category
        self.color: str = color
        self.subcategory: str = subcategory
        self.formality: int = max(1, min(5, formality))  # Skala 1 (sangat santai) s/d 5 (sangat formal)
        self.warmth: int = max(1, min(3, warmth))        # 1: Tipis/Adem, 2: Sedang, 3: Tebal/Hangat
        self.times_worn: int = times_worn
        self.last_worn_date: Optional[str] = last_worn_date  # Format YYYY-MM-DD
        self.image_path: Optional[str] = image_path
        self.vibe: str = vibe
        self.tags: List[str] = tags if tags is not None else []
        self.status: str = status if status in ("Clean", "Worn", "Laundry") else "Clean"

    @property
    def icon(self) -> str:
        """Mengembalikan emoji representasi kategori."""
        return CATEGORY_ICONS.get(self.category, "👔")

    @property
    def color_hex(self) -> str:
        """Mengembalikan kode hex warna pakaian untuk visual UI."""
        return COLOR_HEX_MAP.get(self.color, "#808080")

    def set_status(self, new_status: str) -> None:
        """Mengubah status pakaian ('Clean', 'Worn', 'Laundry')."""
        if new_status in ("Clean", "Worn", "Laundry"):
            self.status = new_status

    def mark_clean(self) -> None:
        """Menandai pakaian bersih dan siap dipakai."""
        self.status = "Clean"

    def mark_laundry(self) -> None:
        """Menandai pakaian sedang dalam antrean atau proses cuci."""
        self.status = "Laundry"

    def mark_worn(self, date_str: Optional[str] = None) -> None:
        """Menandai pakaian telah dipakai pada tanggal tertentu."""
        self.times_worn += 1
        self.status = "Worn"
        self.last_worn_date = date_str or datetime.now().strftime("%Y-%m-%d")

    def days_since_worn(self) -> int:
        """Menghitung berapa hari sejak pakaian ini terakhir kali dipakai."""
        if not self.last_worn_date:
            return 999  # Belum pernah dicatat / sudah sangat lama
        try:
            last_date = datetime.strptime(self.last_worn_date, "%Y-%m-%d").date()
            today = datetime.now().date()
            diff = (today - last_date).days
            return max(0, diff)
        except ValueError:
            return 999

    def to_dict(self) -> Dict[str, Any]:
        """Konversi objek ke dictionary untuk disimpan ke file JSON."""
        return {
            "id": self.id,
            "name": self.name,
            "category": self.category,
            "subcategory": self.subcategory,
            "color": self.color,
            "formality": self.formality,
            "warmth": self.warmth,
            "times_worn": self.times_worn,
            "last_worn_date": self.last_worn_date,
            "image_path": self.image_path,
            "vibe": self.vibe,
            "tags": self.tags,
            "status": self.status
        }

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> "ClothingItem":
        """Instansiasi objek dari dictionary JSON (Polimorfisme sesuai kategori)."""
        cat = data.get("category", "")
        if cat == "Atasan":
            return TopItem.from_dict(data)
        elif cat == "Bawahan":
            return BottomItem.from_dict(data)
        elif cat == "Outer":
            return OuterItem.from_dict(data)
        elif cat == "Alas Kaki":
            return FootwearItem.from_dict(data)
        return cls(
            item_id=data["id"],
            name=data["name"],
            category=data["category"],
            color=data["color"],
            subcategory=data.get("subcategory", "Umum"),
            formality=data.get("formality", 2),
            warmth=data.get("warmth", 2),
            times_worn=data.get("times_worn", 0),
            last_worn_date=data.get("last_worn_date"),
            image_path=data.get("image_path"),
            vibe=data.get("vibe", "Smart Casual"),
            tags=data.get("tags", []),
            status=data.get("status", "Clean")
        )

    def __str__(self) -> str:
        return f"{self.icon} {self.name} ({self.color} - {self.subcategory})"


# === SUBCLASSES DENGAN ATRIBUT KHUSUS (INHERITANCE) ===

class TopItem(ClothingItem):
    """Kelas turunan khusus untuk Atasan (Kaos, Kemeja, Polo, Batik)."""

    def __init__(
        self,
        item_id: str,
        name: str,
        color: str,
        sleeve_length: str = "Pendek",
        **kwargs
    ) -> None:
        super().__init__(item_id=item_id, name=name, category="Atasan", color=color, **kwargs)
        self.sleeve_length: str = sleeve_length

    def to_dict(self) -> Dict[str, Any]:
        d = super().to_dict()
        d["sleeve_length"] = self.sleeve_length
        return d

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> "TopItem":
        return cls(
            item_id=data["id"],
            name=data["name"],
            color=data["color"],
            sleeve_length=data.get("sleeve_length", "Pendek"),
            subcategory=data.get("subcategory", "Kaos Polos"),
            formality=data.get("formality", 2),
            warmth=data.get("warmth", 2),
            times_worn=data.get("times_worn", 0),
            last_worn_date=data.get("last_worn_date"),
            image_path=data.get("image_path"),
            vibe=data.get("vibe", "Smart Casual"),
            tags=data.get("tags", []),
            status=data.get("status", "Clean")
        )


class BottomItem(ClothingItem):
    """Kelas turunan khusus untuk Bawahan (Celana Chino, Jeans, Bahan)."""

    def __init__(
        self,
        item_id: str,
        name: str,
        color: str,
        cut_type: str = "Panjang",
        **kwargs
    ) -> None:
        super().__init__(item_id=item_id, name=name, category="Bawahan", color=color, **kwargs)
        self.cut_type: str = cut_type

    def to_dict(self) -> Dict[str, Any]:
        d = super().to_dict()
        d["cut_type"] = self.cut_type
        return d

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> "BottomItem":
        return cls(
            item_id=data["id"],
            name=data["name"],
            color=data["color"],
            cut_type=data.get("cut_type", "Panjang"),
            subcategory=data.get("subcategory", "Celana Chino"),
            formality=data.get("formality", 2),
            warmth=data.get("warmth", 2),
            times_worn=data.get("times_worn", 0),
            last_worn_date=data.get("last_worn_date"),
            image_path=data.get("image_path"),
            vibe=data.get("vibe", "Smart Casual"),
            tags=data.get("tags", []),
            status=data.get("status", "Clean")
        )


class OuterItem(ClothingItem):
    """Kelas turunan khusus untuk Outer (Jaket, Cardigan, Hoodie, Blazer)."""

    def __init__(
        self,
        item_id: str,
        name: str,
        color: str,
        has_hood: bool = False,
        **kwargs
    ) -> None:
        super().__init__(item_id=item_id, name=name, category="Outer", color=color, **kwargs)
        self.has_hood: bool = has_hood

    def to_dict(self) -> Dict[str, Any]:
        d = super().to_dict()
        d["has_hood"] = self.has_hood
        return d

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> "OuterItem":
        return cls(
            item_id=data["id"],
            name=data["name"],
            color=data["color"],
            has_hood=data.get("has_hood", False),
            subcategory=data.get("subcategory", "Jaket Denim"),
            formality=data.get("formality", 2),
            warmth=data.get("warmth", 3),
            times_worn=data.get("times_worn", 0),
            last_worn_date=data.get("last_worn_date"),
            image_path=data.get("image_path"),
            vibe=data.get("vibe", "Streetwear / Kasual"),
            tags=data.get("tags", []),
            status=data.get("status", "Clean")
        )


class FootwearItem(ClothingItem):
    """Kelas turunan khusus untuk Alas Kaki (Sneakers, Sepatu Formal, Loafers)."""

    def __init__(
        self,
        item_id: str,
        name: str,
        color: str,
        **kwargs
    ) -> None:
        super().__init__(item_id=item_id, name=name, category="Alas Kaki", color=color, **kwargs)

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> "FootwearItem":
        return cls(
            item_id=data["id"],
            name=data["name"],
            color=data["color"],
            subcategory=data.get("subcategory", "Sneakers Kasual"),
            formality=data.get("formality", 2),
            warmth=data.get("warmth", 2),
            times_worn=data.get("times_worn", 0),
            last_worn_date=data.get("last_worn_date"),
            image_path=data.get("image_path"),
            vibe=data.get("vibe", "Smart Casual"),
            tags=data.get("tags", []),
            status=data.get("status", "Clean")
        )
