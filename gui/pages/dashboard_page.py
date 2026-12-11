"""
gui/pages/dashboard_page.py — Halaman Beranda (Dashboard & Smart Outfit Generator) di Flet.
Desain: "Outfit Journey" — Pastel Status Cards (Clean, Worn, Laundry), Rewear Score, dan Today's Outfit.
"""

from datetime import datetime
from typing import List
import flet as ft

from models import Outfit, EVENT_PRESETS, WEATHER_PRESETS
from services.data_manager import DataManager
from services.recommendation_engine import RecommendationEngine
from services.analytics_engine import AnalyticsEngine
from gui.components.outfit_preview import OutfitPreview
from gui.theme import Theme, safe_update


class DashboardPage(ft.Container):
    """Halaman Dashboard bergaya Outfit Journey dengan status pakaian, score, dan rekomendasi hari ini."""

    def __init__(
        self,
        data_manager: DataManager,
        recommendation_engine: RecommendationEngine,
        analytics_engine: AnalyticsEngine,
        app=None,
        **kwargs
    ) -> None:
        self.data_manager = data_manager
        self.recommendation_engine = recommendation_engine
        self.analytics_engine = analytics_engine
        self.app = app

        self.current_recommendations: List[Outfit] = []
        self.active_recommendation_index: int = 0

        super().__init__(
            expand=True,
            padding=ft.Padding.only(left=24, right=24, top=20, bottom=20),
            **kwargs
        )
        self._build_ui()
        self.refresh()

    def _build_status_card(self, title: str, count_ctrl: ft.Text, icon: str, bg_color: str, text_color: str, border_color: str, on_click_route: str = "wardrobe"):
        """Membangun kartu status pastel ala Screen 3 Dashboard Outfit Journey."""
        return ft.Container(
            expand=True,
            bgcolor=bg_color,
            border=ft.Border.all(1, border_color),
            border_radius=Theme.RADIUS_CARD,
            padding=16,
            shadow=Theme.SHADOW_CARD,
            on_click=lambda e: self.app.show_page(on_click_route) if self.app else None,
            ink=True,
            tooltip=f"Lihat koleksi {title}",
            content=ft.Column(
                spacing=8,
                controls=[
                    ft.Row(
                        alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                        controls=[
                            ft.Icon(icon, size=22, color=text_color),
                            count_ctrl,
                        ]
                    ),
                    ft.Text(title, size=13, weight=ft.FontWeight.BOLD, color=text_color),
                ]
            )
        )

    def _build_ui(self) -> None:
        today_str = datetime.now().strftime("%A, %d %B %Y")

        # ── 1. HEADER OUTFIT JOURNEY ──
        header = ft.Row(
            alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
            vertical_alignment=ft.CrossAxisAlignment.CENTER,
            controls=[
                ft.Column(
                    spacing=2,
                    controls=[
                        ft.Row(
                            spacing=8,
                            vertical_alignment=ft.CrossAxisAlignment.CENTER,
                            controls=[
                                ft.Icon(ft.Icons.CHECKROOM_ROUNDED, size=24, color=Theme.ACCENT_PRIMARY),
                                ft.Text(
                                    "Outfit Journey",
                                    size=24,
                                    weight=ft.FontWeight.BOLD,
                                    color=Theme.TEXT_PRIMARY,
                                ),
                            ]
                        ),
                        ft.Text(
                            f"Plan light. Wear right. Travel smart. • {today_str}",
                            size=12,
                            color=Theme.TEXT_MUTED,
                        ),
                    ]
                ),
                # Tombol Aksi Cepat ke Rekomendasi
                ft.Container(
                    content=ft.Row(
                        spacing=6,
                        controls=[
                            ft.Icon(ft.Icons.AUTO_AWESOME_ROUNDED, size=16, color=Theme.ACCENT_TEXT),
                            ft.Text("Smart Recommender", size=12, weight=ft.FontWeight.BOLD, color=Theme.ACCENT_TEXT),
                        ]
                    ),
                    bgcolor=Theme.ACCENT_PRIMARY,
                    border_radius=Theme.RADIUS_PILL,
                    padding=ft.Padding.symmetric(horizontal=16, vertical=10),
                    shadow=Theme.SHADOW_CARD,
                    on_click=lambda e: self.app.show_page("criteria") if self.app else None,
                    ink=True,
                ),
            ]
        )

        # ── 2. SUMMARY METRIC CARDS ALA OUTFIT JOURNEY ──
        self.val_total = ft.Text("0", size=22, weight=ft.FontWeight.BOLD, color=Theme.STATUS_CLEAN_TEXT)
        self.val_top = ft.Text("0", size=22, weight=ft.FontWeight.BOLD, color=Theme.STATUS_WORN_TEXT)
        self.val_bottom = ft.Text("0", size=22, weight=ft.FontWeight.BOLD, color=Theme.STATUS_LAUNDRY_TEXT)
        self.val_rewear_score = ft.Text("82%", size=22, weight=ft.FontWeight.BOLD, color=Theme.ACCENT_SAGE)

        card_total = self._build_status_card("Total Busana", self.val_total, ft.Icons.CHECKROOM_ROUNDED, Theme.STATUS_CLEAN_BG, Theme.STATUS_CLEAN_TEXT, Theme.STATUS_CLEAN_BORDER, "wardrobe")
        card_top = self._build_status_card("Koleksi Atasan", self.val_top, ft.Icons.DRY_CLEANING_ROUNDED, Theme.STATUS_WORN_BG, Theme.STATUS_WORN_TEXT, Theme.STATUS_WORN_BORDER, "wardrobe")
        card_bottom = self._build_status_card("Koleksi Bawahan", self.val_bottom, ft.Icons.LOCAL_MALL_ROUNDED, Theme.STATUS_LAUNDRY_BG, Theme.STATUS_LAUNDRY_TEXT, Theme.STATUS_LAUNDRY_BORDER, "wardrobe")
        card_score = self._build_status_card("Rewear Score", self.val_rewear_score, ft.Icons.ENERGY_SAVINGS_LEAF_ROUNDED, Theme.STATUS_READY_BG, Theme.STATUS_READY_TEXT, Theme.STATUS_READY_BORDER, "analytics")

        status_row = ft.Row(
            spacing=14,
            controls=[card_total, card_top, card_bottom, card_score]
        )

        # ── 3. CONFLICT DETECTOR BANNER ──
        self.conflict_banner = ft.Container(
            bgcolor=Theme.STATUS_WORN_BG,
            border=ft.Border.all(1, Theme.STATUS_WORN_BORDER),
            border_radius=14,
            padding=ft.Padding.symmetric(horizontal=16, vertical=10),
            visible=False,
            content=ft.Row(
                spacing=10,
                controls=[
                    ft.Icon(ft.Icons.WARNING_AMBER_ROUNDED, size=20, color=Theme.STATUS_WORN_TEXT),
                    ft.Text(
                        "Outfit Conflict Detector: Perhatian pada pemilihan suhu pakaian.",
                        size=12,
                        weight=ft.FontWeight.W_600,
                        color=Theme.STATUS_WORN_TEXT,
                    ),
                ]
            )
        )

        # ── 4. GENERATOR CONTROLS & OOTD PREVIEW ──
        self.event_dropdown = ft.Dropdown(
            options=[ft.dropdown.Option(k) for k in list(EVENT_PRESETS.keys())],
            value="Kuliah Santai",
            bgcolor=Theme.BG_CARD,
            color=Theme.TEXT_PRIMARY,
            border_color=Theme.BORDER_SUBTLE,
            text_size=12,
            height=44,
            content_padding=ft.Padding.symmetric(horizontal=12, vertical=8),
        )

        self.weather_dropdown = ft.Dropdown(
            options=[ft.dropdown.Option(k) for k in list(WEATHER_PRESETS.keys())],
            value="Normal / Sejuk",
            bgcolor=Theme.BG_CARD,
            color=Theme.TEXT_PRIMARY,
            border_color=Theme.BORDER_SUBTLE,
            text_size=12,
            height=44,
            content_padding=ft.Padding.symmetric(horizontal=12, vertical=8),
        )

        self.info_lbl = ft.Text(
            "Pilih agenda untuk melihat kombinasi OOTD.",
            size=11,
            color=Theme.TEXT_MUTED,
            text_align=ft.TextAlign.CENTER,
        )

        generator_box = ft.Container(
            expand=4,
            bgcolor=Theme.BG_CARD,
            border_radius=Theme.RADIUS_CARD,
            border=Theme.subtle_border(1),
            shadow=Theme.SHADOW_CARD,
            padding=20,
            content=ft.Column(
                spacing=14,
                controls=[
                    ft.Row(
                        spacing=8,
                        controls=[
                            ft.Icon(ft.Icons.WB_SUNNY_ROUNDED, size=20, color=Theme.ACCENT_GOLD),
                            ft.Text("Today's Outfit Planner", size=16, weight=ft.FontWeight.BOLD, color=Theme.TEXT_PRIMARY),
                        ]
                    ),
                    ft.Text("Agenda / Rencana:", size=11, weight=ft.FontWeight.BOLD, color=Theme.TEXT_MUTED),
                    self.event_dropdown,
                    ft.Text("Prakiraan Suhu:", size=11, weight=ft.FontWeight.BOLD, color=Theme.TEXT_MUTED),
                    self.weather_dropdown,
                    ft.Container(
                        content=ft.Row(
                            alignment=ft.MainAxisAlignment.CENTER,
                            spacing=8,
                            controls=[
                                ft.Icon(ft.Icons.BOLT_ROUNDED, size=16, color=Theme.ACCENT_TEXT),
                                ft.Text("RACIK OOTD HARI INI", size=12, weight=ft.FontWeight.BOLD, color=Theme.ACCENT_TEXT),
                            ]
                        ),
                        height=44,
                        border_radius=Theme.RADIUS_PILL,
                        bgcolor=Theme.ACCENT_PRIMARY,
                        alignment=ft.Alignment.CENTER,
                        on_click=lambda e: self._generate_recommendation(),
                        ink=True,
                    ),
                    ft.Container(
                        content=ft.Row(
                            alignment=ft.MainAxisAlignment.CENTER,
                            spacing=6,
                            controls=[
                                ft.Icon(ft.Icons.CASINO_OUTLINED, size=16, color=Theme.TEXT_PRIMARY),
                                ft.Text("Kombinasi Alternatif Lain", size=12, color=Theme.TEXT_PRIMARY),
                            ]
                        ),
                        height=40,
                        border_radius=Theme.RADIUS_PILL,
                        bgcolor=Theme.BG_CARD_ALT,
                        alignment=ft.Alignment.CENTER,
                        on_click=lambda e: self._next_recommendation(),
                        ink=True,
                    ),
                    ft.Container(content=self.info_lbl, alignment=ft.Alignment.CENTER),
                ]
            )
        )

        # Kanan: Preview Container
        self.preview_container = ft.Container(
            expand=6,
            content=ft.Container()
        )

        main_row = ft.Row(
            expand=True,
            spacing=16,
            vertical_alignment=ft.CrossAxisAlignment.START,
            controls=[
                generator_box,
                self.preview_container,
            ]
        )

        # Seluruh Layout Dashboard Scrollable
        self.content = ft.Column(
            scroll=ft.ScrollMode.AUTO,
            spacing=16,
            controls=[
                header,
                status_row,
                self.conflict_banner,
                main_row,
            ]
        )

    def _generate_recommendation(self) -> None:
        event = self.event_dropdown.value or "Kuliah Santai"
        weather = self.weather_dropdown.value or "Normal / Sejuk"

        self.current_recommendations = self.recommendation_engine.generate_recommendations(
            event_name=event,
            weather_name=weather,
            top_n=5
        )
        self.active_recommendation_index = 0
        self._show_active_recommendation()

    def _next_recommendation(self) -> None:
        if not self.current_recommendations:
            self._generate_recommendation()
            return
        self.active_recommendation_index = (self.active_recommendation_index + 1) % len(self.current_recommendations)
        self._show_active_recommendation()

    def _show_active_recommendation(self) -> None:
        if not self.current_recommendations:
            self.preview_container.content = ft.Container(
                bgcolor=Theme.BG_CARD,
                border_radius=Theme.RADIUS_CARD,
                border=Theme.subtle_border(1),
                padding=30,
                alignment=ft.Alignment.CENTER,
                content=ft.Column(
                    alignment=ft.MainAxisAlignment.CENTER,
                    horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                    spacing=8,
                    controls=[
                        ft.Icon(ft.Icons.WARNING_AMBER_ROUNDED, size=40, color=Theme.ACCENT_PRIMARY),
                        ft.Text(
                            "Katalog Pakaian Belum Lengkap\n\nPastikan tersedia minimal 1 Atasan, 1 Bawahan, dan 1 Alas Kaki di katalog lemari.",
                            size=12,
                            color=Theme.TEXT_MUTED,
                            text_align=ft.TextAlign.CENTER,
                        ),
                    ]
                )
            )
            self.info_lbl.value = "Pakaian belum lengkap."
            self.conflict_banner.visible = False
        else:
            outfit = self.current_recommendations[self.active_recommendation_index]
            rank = self.active_recommendation_index + 1
            total_found = len(self.current_recommendations)

            self.info_lbl.value = f"Opsi #{rank} dari {total_found} setelan terbaik."

            # Conflict Detection Check
            weather = self.weather_dropdown.value or "Normal / Sejuk"
            if ("Terik" in weather or "Adem" in weather or "Panas" in weather) and outfit.outer and getattr(outfit.outer, "warmth", 2) >= 3:
                self.conflict_banner.visible = True
                self.conflict_banner.content.controls[1].value = (
                    f"⚠️ Outfit Conflict Detected: Cuaca {weather} namun '{outfit.outer.name}' berkarakter hangat tebal."
                )
            else:
                self.conflict_banner.visible = False

            preview = OutfitPreview(
                outfit=outfit,
                data_manager=self.data_manager,
                on_wear_today=self._on_outfit_worn,
                on_save_favorite=self._on_outfit_saved,
            )
            self.preview_container.content = preview

        safe_update(self)

    def _on_outfit_worn(self) -> None:
        self.refresh()
        if self.app:
            self.app.refresh_status_bar()

    def _on_outfit_saved(self) -> None:
        if self.app:
            self.app.refresh_status_bar()

    def refresh(self) -> None:
        summary = self.analytics_engine.get_wardrobe_summary()
        self.val_total.value = str(summary.get("total_items", 0))
        self.val_top.value = str(summary.get("category_counts", {}).get("Atasan", 0))
        self.val_bottom.value = str(summary.get("category_counts", {}).get("Bawahan", 0))
        self.val_rewear_score.value = f"{summary.get('utilization_rate', 0)}%"

        self._generate_recommendation()
