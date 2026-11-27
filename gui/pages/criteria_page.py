"""
gui/pages/criteria_page.py — Halaman Khusus Rekomendasi OOTD Berbasis Kriteria Pilihan (Flet).
Dilengkapi dengan Selektor Tombol Kapsul (Interactive Tag Chips) dan Tema Earth Tone.
"""

from typing import List, Optional
import flet as ft

from models import (
    Outfit, EVENT_PRESETS, STYLE_VIBES, COLOR_PALETTES,
    OUTER_PREFERENCES, WEATHER_PRESETS
)
from services.data_manager import DataManager
from services.recommendation_engine import RecommendationEngine
from gui.components.outfit_preview import OutfitPreview
from gui.components.chip_selector import ChipSelector
from gui.theme import Theme, safe_update, get_page


class CriteriaPage(ft.Container):
    """Halaman mesin pencari outfit cerdas dengan interactive tag pills."""

    def __init__(
        self,
        data_manager: DataManager,
        recommendation_engine: RecommendationEngine,
        app=None,
        **kwargs
    ) -> None:
        self.data_manager = data_manager
        self.recommendation_engine = recommendation_engine
        self.app = app
        self.current_results: List[Outfit] = []

        super().__init__(
            expand=True,
            padding=ft.Padding.only(left=20, right=20, top=16, bottom=16),
            **kwargs
        )
        self._build_ui()
        self._find_recommendations()

    def _build_ui(self) -> None:
        # Header
        header = ft.Row(
            alignment=ft.MainAxisAlignment.START,
            vertical_alignment=ft.CrossAxisAlignment.CENTER,
            spacing=14,
            controls=[
                ft.Text(
                    "🎯 Rekomendasi Berbasis Kriteria",
                    size=20,
                    weight=ft.FontWeight.BOLD,
                    color=Theme.TEXT_PRIMARY,
                ),
                ft.Text(
                    "Pilih kriteria gaya di bawah — sistem menyusun OOTD terbaik secara instan.",
                    size=12,
                    color=Theme.TEXT_MUTED,
                ),
            ]
        )

        # ── KIRI: PANEL SELEKSI KRITERIA BERBENTUK CHIPS ──
        event_options = list(EVENT_PRESETS.keys())
        self.chip_event = ChipSelector(
            options=event_options,
            default_value=event_options[0],
            on_select=lambda _: self._find_recommendations()
        )

        self.chip_vibe = ChipSelector(
            options=STYLE_VIBES,
            default_value=STYLE_VIBES[0],
            on_select=lambda _: self._find_recommendations()
        )

        self.chip_palette = ChipSelector(
            options=COLOR_PALETTES,
            default_value=COLOR_PALETTES[0],
            on_select=lambda _: self._find_recommendations()
        )

        self.chip_outer = ChipSelector(
            options=OUTER_PREFERENCES,
            default_value=OUTER_PREFERENCES[0],
            on_select=lambda _: self._find_recommendations()
        )

        weather_options = list(WEATHER_PRESETS.keys())
        self.chip_warmth = ChipSelector(
            options=weather_options,
            default_value=weather_options[0],
            on_select=lambda _: self._find_recommendations()
        )

        self.info_count_lbl = ft.Text(
            "Memuat rekomendasi...",
            size=11,
            color=Theme.TEXT_MUTED,
            text_align=ft.TextAlign.CENTER,
        )

        btn_search = ft.Container(
            content=ft.Row(
                alignment=ft.MainAxisAlignment.CENTER,
                spacing=8,
                controls=[
                    ft.Icon(ft.Icons.AUTO_AWESOME, size=16, color=Theme.ACCENT_TEXT),
                    ft.Text(
                        "PERBARUI REKOMENDASI TERBAIK",
                        size=12,
                        weight=ft.FontWeight.BOLD,
                        color=Theme.ACCENT_TEXT,
                    ),
                ]
            ),
            height=42,
            border_radius=8,
            bgcolor=Theme.ACCENT_PRIMARY,
            alignment=ft.Alignment.CENTER,
            on_click=lambda e: self._find_recommendations(),
            ink=True,
        )

        criteria_content = ft.Column(
            scroll=ft.ScrollMode.AUTO,
            spacing=10,
            controls=[
                ft.Text("Sesuaikan Kriteria Penampilan:", size=15, weight=ft.FontWeight.BOLD, color=Theme.TEXT_PRIMARY),
                ft.Text("1. 🎭 Kategori Acara / Agenda:", size=11, weight=ft.FontWeight.BOLD, color=Theme.ACCENT_PRIMARY),
                self.chip_event,
                ft.Text("2. 🕶️ Gaya / Vibe Penampilan:", size=11, weight=ft.FontWeight.BOLD, color=Theme.ACCENT_PRIMARY),
                self.chip_vibe,
                ft.Text("3. 🎨 Preferensi Palet Warna:", size=11, weight=ft.FontWeight.BOLD, color=Theme.ACCENT_PRIMARY),
                self.chip_palette,
                ft.Text("4. 🧥 Penggunaan Jaket / Outer:", size=11, weight=ft.FontWeight.BOLD, color=Theme.ACCENT_PRIMARY),
                self.chip_outer,
                ft.Text("5. 🌡️ Kenyamanan Suhu Lingkungan:", size=11, weight=ft.FontWeight.BOLD, color=Theme.ACCENT_PRIMARY),
                self.chip_warmth,
                btn_search,
                ft.Container(content=self.info_count_lbl, alignment=ft.Alignment.CENTER),
            ]
        )

        left_panel = ft.Container(
            expand=4,
            bgcolor=Theme.BG_CARD,
            border_radius=12,
            border=Theme.subtle_border(1),
            padding=14,
            content=criteria_content,
        )

        # ── KANAN: DAFTAR HASIL REKOMENDASI LOOKBOOK ──
        self.results_column = ft.Column(
            scroll=ft.ScrollMode.AUTO,
            spacing=14,
            controls=[]
        )

        right_panel = ft.Container(
            expand=6,
            content=self.results_column,
        )

        # Konten Utama Dua Kolom
        self.content = ft.Column(
            expand=True,
            spacing=14,
            controls=[
                header,
                ft.Row(
                    expand=True,
                    spacing=16,
                    vertical_alignment=ft.CrossAxisAlignment.START,
                    controls=[
                        left_panel,
                        right_panel,
                    ]
                )
            ]
        )

    def _find_recommendations(self) -> None:
        event = self.chip_event.get_value()
        vibe = self.chip_vibe.get_value()
        palette = self.chip_palette.get_value()
        outer = self.chip_outer.get_value()
        warmth = self.chip_warmth.get_value()

        self.current_results = self.recommendation_engine.generate_criteria_recommendations(
            event_name=event,
            style_vibe=vibe,
            color_palette=palette,
            outer_pref=outer,
            warmth_pref=warmth,
            top_n=4
        )

        self._render_results()

    def _render_results(self) -> None:
        self.results_column.controls.clear()

        if not self.current_results:
            empty_box = ft.Container(
                bgcolor=Theme.BG_CARD,
                border_radius=12,
                border=Theme.subtle_border(1),
                padding=30,
                alignment=ft.Alignment.CENTER,
                content=ft.Column(
                    alignment=ft.MainAxisAlignment.CENTER,
                    horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                    spacing=8,
                    controls=[
                        ft.Icon(ft.Icons.SEARCH_OFF, size=40, color=Theme.TEXT_MUTED),
                        ft.Text(
                            "Tidak ditemukan kombinasi yang cocok dengan kriteria ini.\nCoba ganti opsi palet warna atau outer.",
                            size=12,
                            color=Theme.TEXT_MUTED,
                            text_align=ft.TextAlign.CENTER,
                        ),
                    ]
                )
            )
            self.results_column.controls.append(empty_box)
            self.info_count_lbl.value = "0 kombinasi ditemukan."
        else:
            self.info_count_lbl.value = f"Ditemukan {len(self.current_results)} kombinasi OOTD terbaik!"

            for idx, outfit in enumerate(self.current_results):
                rank = idx + 1
                rank_badge = ft.Text(
                    f"🏆 REKOMENDASI #{rank} (Kesesuaian: {round(outfit.score)}%)",
                    size=12,
                    weight=ft.FontWeight.BOLD,
                    color=Theme.ACCENT_PRIMARY,
                )

                preview = OutfitPreview(
                    outfit=outfit,
                    data_manager=self.data_manager,
                    on_wear_today=self.refresh,
                    on_save_favorite=self.refresh,
                )

                card_wrapper = ft.Column(
                    spacing=6,
                    controls=[
                        rank_badge,
                        preview,
                    ]
                )
                self.results_column.controls.append(card_wrapper)

        safe_update(self)

    def refresh(self) -> None:
        self._find_recommendations()
