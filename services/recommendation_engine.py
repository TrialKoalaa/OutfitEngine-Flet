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

        # ── 1. KESESUAIAN ACARA (Bobot: 35) ──
        event_info = EVENT_PRESETS.get(event_name, EVENT_PRESETS.get("Kuliah Santai", {"target_formality": 2}))
        target_formality = event_info["target_formality"]
        avg_formality = sum(i.formality for i in items) / len(items)
        formality_diff = abs(target_formality - avg_formality)

        if formality_diff <= 0.6:
            formality_pts = 35.0
            badges.append(f"✓ Cocok {event_name}")
        elif formality_diff <= 1.3:
            formality_pts = 25.0
        else:
            formality_pts = 12.0
        score += formality_pts

        # ── 2. KESESUAIAN PALET WARNA (Bobot: 25) ──
        if color_palette in self.PALETTE_SETS:
            allowed_colors = self.PALETTE_SETS[color_palette]
            palette_match_count = sum(1 for i in items if i.color in allowed_colors)
            if palette_match_count == len(items):
                score += 25.0
                short_name = color_palette.split(" (")[0]
                badges.append(f"✓ {short_name}")
            elif palette_match_count >= len(items) - 1:
                score += 18.0
            else:
                score += 8.0
        else:
            # Jika palet bebas, dapatkan skor penuh
            score += 25.0

        # ── 3. PREFERENSI OUTER & SUHU (Bobot: 25) ──
        # Evaluasi Outer (Bobot: 12.5)
        if outer_pref == "Wajib Pakai Outer (Jaket/Blazer/Hoodie)":
            if outer is not None:
                score += 12.5
                badges.append("✓ Berjaket/Outer")
            else:
                score += 0.0
        elif outer_pref == "Tanpa Outer (Atasan Saja)":
            if outer is None:
                score += 12.5
                badges.append("✓ Simple Tanpa Outer")
            else:
                score += 0.0
        else:
            score += 12.5

        # Evaluasi Suhu (Bobot: 12.5)
        target_warmth = 2
        if "Adem" in warmth_pref:
            target_warmth = 1
        elif "Hangat" in warmth_pref:
            target_warmth = 3

        avg_warmth = sum(i.warmth for i in items) / len(items)
        warmth_diff = abs(target_warmth - avg_warmth)
        if warmth_diff <= 0.6:
            score += 12.5
            if target_warmth == 1:
                badges.append("✓ Bahan Adem")
            elif target_warmth == 3:
                badges.append("✓ Hangat di AC")
        else:
            score += max(4.0, 12.5 - (warmth_diff * 5.0))

        # ── 4. HARMONI ESTETIKA WARNA DASAR (Bobot: 15) ──
        color_score, color_fb = ColorEngine.calculate_outfit_color_score(
            top.color, bottom.color, footwear.color, outer.color if outer else None
        )
        score += (color_score / 35.0) * 15.0

        breakdown = {
            "color_feedback": color_fb,
            "event_feedback": f"Sesuai agenda {event_name}",
            "formality_score": round((formality_pts / 35.0) * 100.0, 1),
            "badges": badges
        }

        final_score = round(min(100.0, max(20.0, score)), 1)
        return final_score, breakdown, badges

    def _preselect_candidates(
        self,
        items: List[ClothingItem],
        target_formality: int,
        allowed_colors: Optional[set],
        target_warmth: int,
        limit: int,
    ) -> List[ClothingItem]:
        """Menyaring kandidat terbaik per kategori agar kombinasi tetap cepat pada lemari besar."""
        if len(items) <= limit:
            return items

        def item_fitness(item: ClothingItem) -> float:
            color_fit = 2.0 if (allowed_colors is None or item.color in allowed_colors) else 0.0
            form_fit = max(0.0, 2.0 - abs(target_formality - item.formality) * 0.5)
            warm_fit = max(0.0, 1.0 - abs(target_warmth - item.warmth) * 0.4)
            # Sedikit prioritas ke item yang lebih jarang dipakai agar rotasi lemari merata
            wear_bonus = max(0.0, 0.3 - (item.times_worn * 0.01))
            return color_fit + form_fit + warm_fit + wear_bonus

        return sorted(items, key=item_fitness, reverse=True)[:limit]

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
        Menghasilkan N kombinasi outfit terbaik yang beragam dan paling cocok dengan seluruh kriteria.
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

        # Pre-filter kandidat terbaik per kategori untuk menjaga kecepatan saat item banyak
        target_formality = EVENT_PRESETS.get(
            event_name, EVENT_PRESETS.get("Kuliah Santai", {"target_formality": 2})
        )["target_formality"]
        allowed_colors = self.PALETTE_SETS.get(color_palette)
        target_warmth = 1 if "Adem" in warmth_pref else (3 if "Hangat" in warmth_pref else 2)

        tops = self._preselect_candidates(tops, target_formality, allowed_colors, target_warmth, limit=12)
        bottoms = self._preselect_candidates(bottoms, target_formality, allowed_colors, target_warmth, limit=10)
        footwears = self._preselect_candidates(footwears, target_formality, allowed_colors, target_warmth, limit=8)
        outers = self._preselect_candidates(outers, target_formality, allowed_colors, target_warmth, limit=7)

        # Tentukan kandidat outer berdasarkan preferensi
        if outer_pref == "Tanpa Outer (Atasan Saja)":
            candidate_outers: List[Optional[ClothingItem]] = [None]
        elif outer_pref == "Wajib Pakai Outer (Jaket/Blazer/Hoodie)" and outers:
            candidate_outers = list(outers)
        else:
            candidate_outers = list(outers) + [None] if outers else [None]

        # Simpan tuple ringan dulu (tanpa alokasi objek Outfit di dalam loop)
        scored_combos = []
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
            scored_combos.append((score, top, bottom, shoes, outer, breakdown, badges))

        # Urutkan berdasarkan skor tertinggi
        scored_combos.sort(key=lambda c: c[0], reverse=True)

        # Seleksi dengan Diversity Filter agar Top-N tidak monoton
        selected = []
        used_tops = set()
        used_bottoms = set()
        used_keys = set()

        # Pass 1: Atasan dan Bawahan wajib unik di antara rekomendasi
        for combo in scored_combos:
            if len(selected) >= top_n:
                break
            _, top, bottom, shoes, outer, _, _ = combo
            if top.id not in used_tops and bottom.id not in used_bottoms:
                selected.append(combo)
                used_tops.add(top.id)
                used_bottoms.add(bottom.id)
                used_keys.add((top.id, bottom.id, shoes.id, outer.id if outer else None))

        # Pass 2: Jika masih kurang dari top_n (misal lemari kecil), cukup Atasan yang unik
        if len(selected) < top_n:
            for combo in scored_combos:
                if len(selected) >= top_n:
                    break
                _, top, bottom, shoes, outer, _, _ = combo
                key = (top.id, bottom.id, shoes.id, outer.id if outer else None)
                if key not in used_keys and top.id not in used_tops:
                    selected.append(combo)
                    used_tops.add(top.id)
                    used_keys.add(key)

        # Pass 3: Fallback terakhir jika masih kurang dari top_n
        if len(selected) < top_n:
            for combo in scored_combos:
                if len(selected) >= top_n:
                    break
                _, top, bottom, shoes, outer, _, _ = combo
                key = (top.id, bottom.id, shoes.id, outer.id if outer else None)
                if key not in used_keys:
                    selected.append(combo)
                    used_keys.add(key)

        # Bangun objek Outfit hanya untuk hasil akhir yang terpilih
        results: List[Outfit] = []
        for score, top, bottom, shoes, outer, breakdown, badges in selected:
            outfit_name = f"{top.subcategory} + {bottom.subcategory}"
            if outer:
                outfit_name += f" ({outer.subcategory})"
            results.append(
                Outfit(
                    top=top,
                    bottom=bottom,
                    footwear=shoes,
                    outer=outer,
                    name=outfit_name,
                    score=score,
                    score_breakdown=breakdown,
                    criteria_badges=badges
                )
            )

        return results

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
