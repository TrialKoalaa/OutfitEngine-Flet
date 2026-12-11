"""
services/analytics_engine.py — Modul Analisis Statistik Lemari dan Kebiasaan Gaya.
Menghasilkan insight utilisasi lemari, pakaian paling sering/jarang dipakai, dan distribusi gaya.
"""

from typing import Dict, Any, List
from collections import Counter
from services.data_manager import DataManager
from models import ClothingItem


class AnalyticsEngine:
    """Menganalisis data lemari pakaian dan riwayat pemakaian."""

    def __init__(self, data_manager: DataManager) -> None:
        self.data_manager = data_manager

    def get_wardrobe_summary(self) -> Dict[str, Any]:
        """Menghasilkan ringkasan komprehensif tentang lemari pakaian."""
        items: List[ClothingItem] = self.data_manager.load_wardrobe()
        total_items = len(items)

        if total_items == 0:
            return {
                "total_items": 0,
                "utilization_rate": 0.0,
                "category_counts": {},
                "color_counts": {},
                "vibe_counts": {},
                "top_worn": [],
                "forgotten_items": []
            }

        worn_items = [item for item in items if item.times_worn > 0]
        utilization_rate = (len(worn_items) / total_items) * 100.0

        category_counts = dict(Counter(item.category for item in items))
        color_counts = dict(Counter(item.color for item in items).most_common(6))
        vibe_counts = dict(Counter(getattr(item, "vibe", "Smart Casual") for item in items))

        top_worn = sorted(items, key=lambda x: x.times_worn, reverse=True)[:4]
        forgotten_items = sorted(
            [item for item in items if item.days_since_worn() >= 30],
            key=lambda x: (-x.days_since_worn(), x.times_worn),
        )[:4]

        return {
            "total_items": total_items,
            "utilization_rate": round(utilization_rate, 1),
            "category_counts": category_counts,
            "color_counts": color_counts,
            "vibe_counts": vibe_counts,
            "top_worn": top_worn,
            "forgotten_items": forgotten_items
        }
