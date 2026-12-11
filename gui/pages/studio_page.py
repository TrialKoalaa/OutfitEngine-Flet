"""
gui/pages/studio_page.py — Studio Manekin Digital & Mix & Match Interaktif di Flet.
Menyusun pakaian secara vertikal mengikuti anatomi tubuh manusia (Outer -> Atasan -> Bawahan -> Sepatu),
dengan tombol geser interaktif, fitur Shuffle/Acak, dan kalkulator skor gaya real-time.
Desain: "Outfit Journey" — Warm Ivory Canvas & Soft Pastel Aesthetic.
"""

import random
from typing import List, Optional
import flet as ft

from models import ClothingItem, Outfit
from models.constants import EVENT_PRESETS
from services.data_manager import DataManager
from services.recommendation_engine import RecommendationEngine
from gui.components.image_helper import build_item_visual
from gui.theme import Theme, safe_update, get_page


class StudioPage(ft.Container):
    """Studio Manekin Digital interaktif untuk memadupadankan OOTD secara visual."""

    def __init__(
        self,
        data_manager: DataManager,
        recommendation_engine: RecommendationEngine,
        app=None,
        **kwargs
    ) -> None:
        self.data_manager: DataManager = data_manager
        self.recommendation_engine: RecommendationEngine = recommendation_engine
        self.app = app

        # Koleksi pakaian per kategori
        self.tops: List[ClothingItem] = []
        self.bottoms: List[ClothingItem] = []
        self.footwears: List[ClothingItem] = []
        self.outers: List[Optional[ClothingItem]] = [None]  # Opsi awal: Tanpa Outer

        # Indeks pilihan saat ini
        self.top_idx: int = 0
        self.bottom_idx: int = 0
        self.footwear_idx: int = 0
        self.outer_idx: int = 0

        super().__init__(
            expand=True,
            padding=ft.Padding.only(left=20, right=20, top=16, bottom=16),
            **kwargs
        )
        self._build_ui()
        self.refresh()

    def _build_ui(self) -> None:
        # ── 1. HEADER HALAMAN ──
        header = ft.Row(
            alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
            vertical_alignment=ft.CrossAxisAlignment.CENTER,
            controls=[
                ft.Text(
                    "🧍 Manekin Digital — Studio Mix & Match",
                    size=22,
                    weight=ft.FontWeight.BOLD,
                    color=Theme.TEXT_PRIMARY,
                ),
                ft.Container(
                    content=ft.Row(
                        spacing=6,
                        controls=[
                            ft.Icon(ft.Icons.SHUFFLE, size=15, color=Theme.ACCENT_PRIMARY),
                            ft.Text("Acak Kombinasi (Shuffle)", size=12, weight=ft.FontWeight.BOLD, color=Theme.ACCENT_PRIMARY),
                        ]
                    ),
                    border=Theme.gold_border(1),
                    bgcolor=Theme.BG_CARD,
                    border_radius=8,
                    padding=ft.Padding.symmetric(horizontal=12, vertical=8),
                    on_click=lambda e: self._shuffle_outfit(),
                    ink=True,
                ),
            ]
        )

        # ── 2. KOLOM KIRI: 4 SLOT MANEKIN VERTIKAL ──
        self.outer_slot = self._create_slot_ui("1. 🧥 Lapisan Luar (Jaket / Blazer)", "outer")
        self.top_slot = self._create_slot_ui("2. 👕 Atasan (Baju / Kemeja / Kaos)", "top")
        self.bottom_slot = self._create_slot_ui("3. 👖 Bawahan (Celana / Rok)", "bottom")
        self.footwear_slot = self._create_slot_ui("4. 👟 Alas Kaki (Sepatu / Sandal)", "footwear")

        mannequin_column = ft.Column(
            scroll=ft.ScrollMode.AUTO,
            spacing=10,
            controls=[
                ft.Container(
                    alignment=ft.Alignment.CENTER,
                    content=ft.Text(
                        "✨ DANDANI MANEKIN DARI ATAS KE BAWAH",
                        size=11,
                        weight=ft.FontWeight.BOLD,
                        color=Theme.ACCENT_PRIMARY,
                    )
                ),
                self.outer_slot["container"],
                self.top_slot["container"],
                self.bottom_slot["container"],
                self.footwear_slot["container"],
            ]
        )

        left_panel = ft.Container(
            expand=5,
            bgcolor=Theme.BG_CARD,
            border_radius=14,
            border=Theme.subtle_border(1),
            padding=14,
            content=mannequin_column,
        )

        # ── 3. KOLOM KANAN: LIVE STYLE EVALUATOR & ACTION ──
        event_keys = list(EVENT_PRESETS.keys())
        self.event_dropdown = ft.Dropdown(
            options=[ft.dropdown.Option(k) for k in event_keys],
            value=event_keys[0] if event_keys else "Kuliah Santai",
            bgcolor=Theme.BG_INPUT,
            color=Theme.TEXT_PRIMARY,
            border_color=Theme.BORDER_SUBTLE,
            text_size=12,
            height=42,
            content_padding=ft.Padding.symmetric(horizontal=12, vertical=8),
            on_select=lambda e: self._on_event_changed(),
        )

        self.score_display = ft.Text(
            "0%",
            size=44,
            weight=ft.FontWeight.BOLD,
            color=Theme.ACCENT_PRIMARY,
        )
        self.score_badge_lbl = ft.Text(
            "Menghitung...",
            size=12,
            weight=ft.FontWeight.BOLD,
            color=Theme.TEXT_MUTED,
        )

        self.score_bar = ft.ProgressBar(
            value=0.0,
            height=10,
            border_radius=5,
            color=Theme.ACCENT_PRIMARY,
            bgcolor=Theme.BG_ROW,
        )

        self.swatch_row = ft.Row(spacing=6)

        self.lbl_color_fb = ft.Text(
            "• Warna: -",
            size=12,
            color=Theme.TEXT_PRIMARY,
        )
        self.lbl_formality_fb = ft.Text(
            "• Evaluasi: -",
            size=12,
            color=Theme.TEXT_MUTED,
        )

        self.outfit_name_entry = ft.TextField(
            hint_text="Contoh: Outfit Nongkrong Jumat Santai",
            bgcolor=Theme.BG_INPUT,
            color=Theme.TEXT_PRIMARY,
            border_color=Theme.BORDER_SUBTLE,
            text_size=12,
            height=40,
            content_padding=ft.Padding.symmetric(horizontal=12, vertical=8),
        )

        btn_save = ft.Container(
            content=ft.Row(
                alignment=ft.MainAxisAlignment.CENTER,
                spacing=6,
                controls=[
                    ft.Icon(ft.Icons.FAVORITE_BORDER, size=16, color=Theme.TEXT_PRIMARY),
                    ft.Text("Simpan ke Setelan Favorit", size=12, weight=ft.FontWeight.BOLD, color=Theme.TEXT_PRIMARY),
                ]
            ),
            height=40,
            border_radius=8,
            bgcolor=Theme.BG_ROW,
            alignment=ft.Alignment.CENTER,
            on_click=lambda e: self._save_custom_outfit(),
            ink=True,
        )

        btn_wear = ft.Container(
            content=ft.Row(
                alignment=ft.MainAxisAlignment.CENTER,
                spacing=6,
                controls=[
                    ft.Icon(ft.Icons.CHECK_CIRCLE_OUTLINE, size=16, color=Theme.ACCENT_TEXT),
                    ft.Text("Pakai Setelan Ini Hari Ini", size=12, weight=ft.FontWeight.BOLD, color=Theme.ACCENT_TEXT),
                ]
            ),
            height=40,
            border_radius=8,
            bgcolor=Theme.ACCENT_PRIMARY,
            alignment=ft.Alignment.CENTER,
            on_click=lambda e: self._wear_today(),
            ink=True,
        )

        eval_column = ft.Column(
            scroll=ft.ScrollMode.AUTO,
            spacing=12,
            controls=[
                ft.Text("📊 Live Style Evaluator", size=16, weight=ft.FontWeight.BOLD, color=Theme.TEXT_PRIMARY),
                ft.Text("Pilih acuan acara & lihat skor kecocokan otomatis:", size=11, color=Theme.TEXT_MUTED),
                ft.Text("Untuk Acara / Agenda:", size=11, weight=ft.FontWeight.BOLD, color=Theme.TEXT_PRIMARY),
                self.event_dropdown,
                ft.Row(
                    vertical_alignment=ft.CrossAxisAlignment.CENTER,
                    spacing=12,
                    controls=[
                        self.score_display,
                        self.score_badge_lbl,
                    ]
                ),
                self.score_bar,
                ft.Text("Palet Warna Kombinasi Manekin:", size=11, weight=ft.FontWeight.BOLD, color=Theme.TEXT_PRIMARY),
                self.swatch_row,
                ft.Container(
                    bgcolor=Theme.BG_ROW,
                    border_radius=10,
                    padding=12,
                    content=ft.Column(
                        spacing=6,
                        controls=[
                            self.lbl_color_fb,
                            self.lbl_formality_fb,
                        ]
                    )
                ),
                ft.Text("Beri Nama Setelan Manekin Ini:", size=11, weight=ft.FontWeight.BOLD, color=Theme.ACCENT_PRIMARY),
                self.outfit_name_entry,
                btn_save,
                btn_wear,
            ]
        )

        right_panel = ft.Container(
            expand=5,
            bgcolor=Theme.BG_CARD,
            border_radius=14,
            border=Theme.subtle_border(1),
            padding=16,
            content=eval_column,
        )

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

    def _create_slot_ui(self, title: str, category_key: str) -> dict:
        visual_box = ft.Container(
            width=70,
            height=70,
            border_radius=8,
            bgcolor=Theme.BG_ROW,
            alignment=ft.Alignment.CENTER,
        )

        name_lbl = ft.Text(
            "Memuat...",
            size=12,
            weight=ft.FontWeight.BOLD,
            color=Theme.TEXT_PRIMARY,
            max_lines=1,
            overflow=ft.TextOverflow.ELLIPSIS,
        )
        desc_lbl = ft.Text(
            "",
            size=10,
            color=Theme.TEXT_MUTED,
            max_lines=1,
            overflow=ft.TextOverflow.ELLIPSIS,
        )
        count_lbl = ft.Text(
            "0 / 0",
            size=10,
            weight=ft.FontWeight.BOLD,
            color=Theme.ACCENT_PRIMARY,
        )

        btn_prev = ft.Container(
            content=ft.Text("◀", size=13, weight=ft.FontWeight.BOLD, color=Theme.ACCENT_PRIMARY),
            width=28,
            height=28,
            border_radius=14,
            bgcolor=Theme.BG_CARD,
            alignment=ft.Alignment.CENTER,
            on_click=lambda e: self._cycle(category_key, -1),
            ink=True,
        )
        btn_next = ft.Container(
            content=ft.Text("▶", size=13, weight=ft.FontWeight.BOLD, color=Theme.ACCENT_PRIMARY),
            width=28,
            height=28,
            border_radius=14,
            bgcolor=Theme.BG_CARD,
            alignment=ft.Alignment.CENTER,
            on_click=lambda e: self._cycle(category_key, 1),
            ink=True,
        )

        card = ft.Container(
            bgcolor=Theme.BG_ROW,
            border_radius=10,
            padding=8,
            content=ft.Column(
                spacing=4,
                controls=[
                    ft.Row(
                        alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                        controls=[
                            ft.Text(title, size=11, weight=ft.FontWeight.BOLD, color=Theme.ACCENT_PRIMARY),
                            count_lbl,
                        ]
                    ),
                    ft.Row(
                        vertical_alignment=ft.CrossAxisAlignment.CENTER,
                        spacing=8,
                        controls=[
                            btn_prev,
                            visual_box,
                            ft.Column(
                                spacing=2,
                                expand=True,
                                controls=[
                                    name_lbl,
                                    desc_lbl,
                                ]
                            ),
                            btn_next,
                        ]
                    )
                ]
            )
        )

        return {
            "container": card,
            "visual_box": visual_box,
            "name_lbl": name_lbl,
            "desc_lbl": desc_lbl,
            "count_lbl": count_lbl,
        }

    def _cycle(self, category_key: str, step: int) -> None:
        if category_key == "top" and self.tops:
            self.top_idx = (self.top_idx + step) % len(self.tops)
        elif category_key == "bottom" and self.bottoms:
            self.bottom_idx = (self.bottom_idx + step) % len(self.bottoms)
        elif category_key == "footwear" and self.footwears:
            self.footwear_idx = (self.footwear_idx + step) % len(self.footwears)
        elif category_key == "outer" and self.outers:
            self.outer_idx = (self.outer_idx + step) % len(self.outers)

        self._update_display()

    def _shuffle_outfit(self) -> None:
        if self.tops:
            self.top_idx = random.randint(0, len(self.tops) - 1)
        if self.bottoms:
            self.bottom_idx = random.randint(0, len(self.bottoms) - 1)
        if self.footwears:
            self.footwear_idx = random.randint(0, len(self.footwears) - 1)
        if self.outers:
            self.outer_idx = random.randint(0, len(self.outers) - 1)

        self._update_display()

    def _on_event_changed(self) -> None:
        self._update_display()

    def _update_slot_view(self, slot_dict: dict, item: Optional[ClothingItem], current_idx: int, total_count: int, none_label: str) -> None:
        if item is None:
            slot_dict["visual_box"].content = ft.Icon(ft.Icons.BLOCK, size=24, color=Theme.TEXT_MUTED)
            slot_dict["name_lbl"].value = none_label
            slot_dict["desc_lbl"].value = "Tidak memakai lapisan outer"
            slot_dict["count_lbl"].value = f"{current_idx + 1} / {total_count}"
        else:
            slot_dict["visual_box"].content = build_item_visual(item, width=70, height=70, border_radius=8, icon_size=28)
            slot_dict["name_lbl"].value = item.name
            vibe_str = getattr(item, "vibe", "Smart Casual")
            slot_dict["desc_lbl"].value = f"{item.color} • {item.subcategory} • {vibe_str}"
            slot_dict["count_lbl"].value = f"{current_idx + 1} / {total_count}"

    def _update_display(self) -> None:
        current_top = self.tops[self.top_idx] if self.tops else None
        current_bottom = self.bottoms[self.bottom_idx] if self.bottoms else None
        current_footwear = self.footwears[self.footwear_idx] if self.footwears else None
        current_outer = self.outers[self.outer_idx] if self.outers else None

        self._update_slot_view(self.outer_slot, current_outer, self.outer_idx, len(self.outers), "🚫 Tanpa Outer (Hanya Atasan)")
        self._update_slot_view(self.top_slot, current_top, self.top_idx, max(1, len(self.tops)), "Belum ada atasan")
        self._update_slot_view(self.bottom_slot, current_bottom, self.bottom_idx, max(1, len(self.bottoms)), "Belum ada bawahan")
        self._update_slot_view(self.footwear_slot, current_footwear, self.footwear_idx, max(1, len(self.footwears)), "Belum ada alas kaki")

        # Hitung skor evaluasi kecocokan
        if current_top and current_bottom and current_footwear:
            selected_event = self.event_dropdown.value or "Kuliah Santai"
            score, breakdown = self.recommendation_engine.evaluate_outfit(
                top=current_top,
                bottom=current_bottom,
                footwear=current_footwear,
                outer=current_outer,
                event_name=selected_event,
            )

            score_val = round(score)
            self.score_display.value = f"{score_val}%"
            self.score_bar.value = score / 100.0

            if score_val >= 90:
                self.score_badge_lbl.value = "🌟 Sangat Serasi & Estetik!"
                self.score_badge_lbl.color = Theme.ACCENT_PRIMARY
            elif score_val >= 75:
                self.score_badge_lbl.value = "✨ Kombinasi Cukup Harmonis"
                self.score_badge_lbl.color = Theme.ACCENT_SAGE
            else:
                self.score_badge_lbl.value = "⚠️ Kurang Serasi / Kurang Pas"
                self.score_badge_lbl.color = Theme.ACCENT_TERRACOTTA

            items_eval = [current_top, current_bottom, current_footwear] + ([current_outer] if current_outer else [])
            avg_formality = sum(i.formality for i in items_eval) / len(items_eval)

            self.lbl_color_fb.value = f"• Warna: {breakdown.get('color_feedback', '-')}"
            self.lbl_formality_fb.value = (
                f"• Kesesuaian Acara ({selected_event}): "
                f"{breakdown.get('formality_score', 0):.0f}% (Level Formalitas {avg_formality:.1f}/5)"
            )

            # Color swatches
            self.swatch_row.controls.clear()
            items_for_swatch = [current_top, current_bottom, current_footwear]
            if current_outer:
                items_for_swatch.insert(0, current_outer)

            for it in items_for_swatch:
                self.swatch_row.controls.append(
                    ft.Container(
                        width=20,
                        height=20,
                        border_radius=10,
                        bgcolor=it.color_hex,
                        border=Theme.subtle_border(1),
                        tooltip=f"{it.name} ({it.color})",
                    )
                )

        safe_update(self)

    def _save_custom_outfit(self) -> None:
        current_top = self.tops[self.top_idx] if self.tops else None
        current_bottom = self.bottoms[self.bottom_idx] if self.bottoms else None
        current_footwear = self.footwears[self.footwear_idx] if self.footwears else None
        current_outer = self.outers[self.outer_idx] if self.outers else None

        if not current_top or not current_bottom or not current_footwear:
            return

        name = (self.outfit_name_entry.value or "").strip() or "Setelan Studio Manekin"
        selected_event = self.event_dropdown.value or "Kuliah Santai"
        score, breakdown = self.recommendation_engine.evaluate_outfit(
            top=current_top,
            bottom=current_bottom,
            footwear=current_footwear,
            outer=current_outer,
            event_name=selected_event,
        )

        outfit = Outfit(
            top=current_top,
            bottom=current_bottom,
            footwear=current_footwear,
            outer=current_outer,
            name=name,
            score=score,
            score_breakdown=breakdown,
            criteria_badges=breakdown.get("badges", []),
        )
        success = self.data_manager.save_custom_outfit(outfit)
        if success and self.app:
            self.app.refresh_status_bar()
        p = get_page(self)
        if success and p:
            snack = ft.SnackBar(
                content=ft.Text(f"Setelan '{name}' berhasil disimpan ke Favorit!", color=Theme.TEXT_PRIMARY),
                bgcolor=Theme.BG_CARD
            )
            p.show_dialog(snack)

    def _wear_today(self) -> None:
        current_top = self.tops[self.top_idx] if self.tops else None
        current_bottom = self.bottoms[self.bottom_idx] if self.bottoms else None
        current_footwear = self.footwears[self.footwear_idx] if self.footwears else None
        current_outer = self.outers[self.outer_idx] if self.outers else None

        if not current_top or not current_bottom or not current_footwear:
            return

        name = (self.outfit_name_entry.value or "").strip() or "Setelan Studio Manekin"
        selected_event = self.event_dropdown.value or "Kuliah Santai"
        score, breakdown = self.recommendation_engine.evaluate_outfit(
            top=current_top,
            bottom=current_bottom,
            footwear=current_footwear,
            outer=current_outer,
            event_name=selected_event,
        )

        outfit = Outfit(
            top=current_top,
            bottom=current_bottom,
            footwear=current_footwear,
            outer=current_outer,
            name=name,
            score=score,
            score_breakdown=breakdown,
            criteria_badges=breakdown.get("badges", []),
        )
        success = self.data_manager.log_wear(outfit, notes=f"Dipakai dari Studio Manekin ({selected_event})")
        if success and self.app:
            self.app.refresh_status_bar()
        p = get_page(self)
        if success and p:
            snack = ft.SnackBar(
                content=ft.Text(f"Selamat beraktivitas! Setelan '{name}' dicatat untuk hari ini.", color=Theme.TEXT_PRIMARY),
                bgcolor=Theme.BG_CARD
            )
            p.show_dialog(snack)

    def refresh(self) -> None:
        wardrobe = self.data_manager.load_wardrobe()
        self.tops = [i for i in wardrobe if i.category == "Atasan"]
        self.bottoms = [i for i in wardrobe if i.category == "Bawahan"]
        self.footwears = [i for i in wardrobe if i.category == "Alas Kaki"]
        self.outers = [None] + [i for i in wardrobe if i.category == "Outer"]

        # Validasi batas indeks
        self.top_idx = min(self.top_idx, max(0, len(self.tops) - 1))
        self.bottom_idx = min(self.bottom_idx, max(0, len(self.bottoms) - 1))
        self.footwear_idx = min(self.footwear_idx, max(0, len(self.footwears) - 1))
        self.outer_idx = min(self.outer_idx, max(0, len(self.outers) - 1))

        self._update_display()
