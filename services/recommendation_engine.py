"""
services/recommendation_engine.py — Mesin Rekomendasi Cerdas untuk OutfitEngine.
Mendukung:
1. Rekomendasi Berbasis Kriteria Multi-Parameter (Acara, Gaya, Palet Warna, Outer, Suhu).
2. Rekomendasi Cepat Berdasarkan Konteks Cuaca & Acara.
"""

import itertools
from typing import List, Optional, Tuple, Dict, Any

from models import ClothingItem, TopItem, BottomItem, OuterItem, FootwearItem, Outfit
from models.constants import (
    EVENT_PRESETS, WEATHER_PRESETS, NEUTRAL_COLORS
)
from services.color_engine import ColorEngine
from services.data_manager import DataManager


class RecommendationEngine:
    """Mesin pengolah kombinasi dan rekomendasi gaya cerdas berbasis kriteria."""

    def __init__(self, data_manager: DataManager) -> None:
        self.data_manager: DataManager = data_manager

    # Palet warna mapping
    PALETTE_SETS = {
        "Monokrom (Hitam, Putih, Abu)": {"Hitam", "Putih", "Abu-abu"},
        "Earth Tone (Khaki, Coklat, Hijau Army, Krem)": {"Khaki", "Coklat", "Hijau Army", "Krem", "Putih", "Hitam"},
        "Cool Tone (Navy, Denim/Biru, Putih, Abu)": {"Navy", "Denim/Biru", "Putih", "Abu-abu", "Hitam"}
    }

    def evaluate_outfit_by_criteria(
        self,
        top: ClothingItem,
        bottom: ClothingItem,
        footwear: ClothingItem,
        outer: Optional[ClothingItem] = None,
        event_name: str = "Kuliah Santai",
        style_vibe: str = "Semua Gaya (Bebas)",
        color_palette: str = "Bebas / Semua Warna",
        outer_pref: str = "Fleksibel / Sesuai Kebutuhan",
        warmth_pref: str = "Normal / Sejuk"
    ) -> Tuple[float, Dict[str, Any], List[str]]:
        """
        Menilai kecocokan setelan terhadap kriteria spesifik yang dipilih pengguna.
        Mengembalikan: (skor_persentase, detail_breakdown, list_badges_kesesuaian).
        """
        items = [top, bottom, footwear]
        if outer:
            items.append(outer)

        badges: List[str] = []
        score = 0.0

        # ── 1. KESESUAIAN ACARA (Bobot: 25) ──
        event_info = EVENT_PRESETS.get(event_name, EVENT_PRESETS["Kuliah Santai"])
        target_formality = event_info["target_formality"]
        avg_formality = sum(i.formality for i in items) / len(items)
        formality_diff = abs(target_formality - avg_formality)

        if formality_diff <= 0.6:
            score += 25.0
            badges.append(f"✓ Cocok {event_name}")
        elif formality_diff <= 1.3:
            score += 18.0
        else:
            score += 8.0

        # ── 2. KESESUAIAN GAYA / VIBE (Bobot: 25) ──
        if style_vibe != "Semua Gaya (Bebas)":
            matching_vibe_count = sum(1 for i in items if i.vibe == style_vibe or style_vibe in i.tags)
            if matching_vibe_count >= 2:
                score += 25.0
                badges.append(f"✓ {style_vibe}")
            elif matching_vibe_count == 1:
                score += 16.0
            else:
                score += 8.0
        else:
            score += 25.0  # Bebas gaya mendapat skor penuh

        # ── 3. KESESUAIAN PALET WARNA (Bobot: 20) ──
        if color_palette in self.PALETTE_SETS:
            allowed_colors = self.PALETTE_SETS[color_palette]
            palette_match_count = sum(1 for i in items if i.color in allowed_colors)
            if palette_match_count == len(items):
                score += 20.0
                short_name = color_palette.split(" (")[0]
                badges.append(f"✓ {short_name}")
            elif palette_match_count >= len(items) - 1:
                score += 14.0
            else:
                score += 6.0
        else:
            # Jika palet bebas, gunakan harmoni warna dasar
            score += 20.0

        # ── 4. PREFERENSI OUTER & SUHU (Bobot: 20) ──
        if outer_pref == "Wajib Pakai Outer (Jaket/Blazer/Hoodie)":
            if outer is not None:
                score += 10.0
                badges.append("✓ Berjaket/Outer")
            else:
                score += 0.0
        elif outer_pref == "Tanpa Outer (Atasan Saja)":
            if outer is None:
                score += 10.0
                badges.append("✓ Simple Tanpa Outer")
            else:
                score += 0.0
        else:
            score += 10.0

        # Evaluasi Suhu
        target_warmth = 2
        if "Adem" in warmth_pref:
            target_warmth = 1
        elif "Hangat" in warmth_pref:
            target_warmth = 3

        avg_warmth = sum(i.warmth for i in items) / len(items)
        warmth_diff = abs(target_warmth - avg_warmth)
        if warmth_diff <= 0.6:
            score += 10.0
            if target_warmth == 1:
                badges.append("✓ Bahan Adem")
            elif target_warmth == 3:
                badges.append("✓ Hangat di AC")
        else:
            score += max(3.0, 10.0 - (warmth_diff * 4.0))

        # ── 5. HARMONI ESTETIKA WARNA DASAR (Bobot: 10) ──
        color_score, color_fb = ColorEngine.calculate_outfit_color_score(
            top.color, bottom.color, footwear.color, outer.color if outer else None
        )
        score += (color_score / 35.0) * 10.0

        breakdown = {
            "color_feedback": color_fb,
            "event_feedback": f"Sesuai agenda {event_name}",
            "badges": badges
        }

        final_score = round(min(100.0, max(20.0, score)), 1)
        return final_score, breakdown, badges

    def generate_criteria_recommendations(
        self,
        event_name: str = "Kuliah Santai",
        style_vibe: str = "Semua Gaya (Bebas)",
        color_palette: str = "Bebas / Semua Warna",
        outer_pref: str = "Fleksibel / Sesuai Kebutuhan",
        warmth_pref: str = "Normal / Sejuk",
        top_n: int = 5
    ) -> List[Outfit]:
        """
        Menghasilkan N kombinasi outfit terbaik yang paling cocok dengan seluruh kriteria yang dipilih.
        """
        all_items = self.data_manager.load_wardrobe()
        if not all_items:
            return []

        tops = [i for i in all_items if i.category == "Atasan"]
        bottoms = [i for i in all_items if i.category == "Bawahan"]
        footwears = [i for i in all_items if i.category == "Alas Kaki"]
        outers = [i for i in all_items if i.category == "Outer"]

        if not tops or not bottoms or not footwears:
            return []

        # Tentukan kandidat outer berdasarkan preferensi
        if outer_pref == "Tanpa Outer (Atasan Saja)":
            candidate_outers = [None]
        elif outer_pref == "Wajib Pakai Outer (Jaket/Blazer/Hoodie)" and outers:
            candidate_outers = outers
        else:
            candidate_outers = outers + [None] if outers else [None]

        all_combos: List[Outfit] = []

        for top, bottom, shoes, outer in itertools.product(
            tops, bottoms, footwears, candidate_outers
        ):
            score, breakdown, badges = self.evaluate_outfit_by_criteria(
                top=top,
                bottom=bottom,
                footwear=shoes,
                outer=outer,
                event_name=event_name,
                style_vibe=style_vibe,
                color_palette=color_palette,
                outer_pref=outer_pref,
                warmth_pref=warmth_pref
            )

            outfit_name = f"{top.subcategory} + {bottom.subcategory}"
            if outer:
                outfit_name += f" ({outer.subcategory})"

            outfit = Outfit(
                top=top,
                bottom=bottom,
                footwear=shoes,
                outer=outer,
                name=outfit_name,
                score=score,
                score_breakdown=breakdown,
                criteria_badges=badges
            )
            all_combos.append(outfit)

        # Urutkan berdasarkan skor kecocokan kriteria tertinggi
        all_combos.sort(key=lambda o: o.score, reverse=True)
        return all_combos[:top_n]

    def evaluate_outfit(
        self,
        top: ClothingItem,
        bottom: ClothingItem,
        footwear: ClothingItem,
        outer: Optional[ClothingItem] = None,
        event_name: str = "Kuliah Santai",
        weather_name: str = "Normal / Sejuk"
    ) -> Tuple[float, Dict[str, Any]]:
        """
        Evaluasi umum untuk Studio Mix & Match dan Dashboard Cepat.
        """
        score, breakdown, badges = self.evaluate_outfit_by_criteria(
            top=top,
            bottom=bottom,
            footwear=footwear,
            outer=outer,
            event_name=event_name,
            warmth_pref=weather_name
        )
        return score, breakdown

    def generate_recommendations(
        self,
        event_name: str = "Kuliah Santai",
        weather_name: str = "Normal / Sejuk",
        top_n: int = 5,
        **kwargs
    ) -> List[Outfit]:
        """Pintasan untuk generator cepat."""
        return self.generate_criteria_recommendations(
            event_name=event_name,
            warmth_pref=weather_name,
            top_n=top_n
        )
