"""
models/outfit.py — Kelas yang merepresentasikan satu setelan pakaian lengkap (OOTD).
"""

from typing import Optional, Dict, Any, List
from models.clothing_item import ClothingItem


class Outfit:
    """Kelas yang merepresentasikan kombinasi pakaian lengkap."""

    def __init__(
        self,
        top: ClothingItem,
        bottom: ClothingItem,
        footwear: ClothingItem,
        outer: Optional[ClothingItem] = None,
        accessories: Optional[List[ClothingItem]] = None,
        name: str = "Setelan Tanpa Nama",
        score: float = 0.0,
        score_breakdown: Optional[Dict[str, Any]] = None,
        criteria_badges: Optional[List[str]] = None,
        outfit_id: Optional[str] = None
    ) -> None:
        self.id: Optional[str] = outfit_id
        self.name: str = name
        self.top: ClothingItem = top
        self.bottom: ClothingItem = bottom
        self.footwear: ClothingItem = footwear
        self.outer: Optional[ClothingItem] = outer
        self.accessories: List[ClothingItem] = accessories or []
        self.score: float = score
        self.score_breakdown: Dict[str, Any] = score_breakdown or {}
        self.criteria_badges: List[str] = criteria_badges or []

    def mark_all_worn(self, date_str: Optional[str] = None) -> None:
        """Tandai semua item dalam outfit ini telah dipakai hari ini."""
        self.top.mark_worn(date_str)
        self.bottom.mark_worn(date_str)
        self.footwear.mark_worn(date_str)
        if self.outer:
            self.outer.mark_worn(date_str)
        for acc in self.accessories:
            acc.mark_worn(date_str)

    def to_dict(self) -> Dict[str, Any]:
        """Konversi data outfit untuk disimpan ke file JSON."""
        return {
            "id": self.id,
            "name": self.name,
            "top_id": self.top.id,
            "bottom_id": self.bottom.id,
            "footwear_id": self.footwear.id,
            "outer_id": self.outer.id if self.outer else None,
            "accessory_ids": [acc.id for acc in self.accessories],
            "score": round(self.score, 1),
            "score_breakdown": self.score_breakdown,
            "criteria_badges": self.criteria_badges
        }

    def __str__(self) -> str:
        outer_str = f" + {self.outer.name}" if self.outer else ""
        return f"[{round(self.score)}%] {self.name}: {self.top.name} + {self.bottom.name}{outer_str} + {self.footwear.name}"
