"""
gui/components/outfit_preview.py — Widget visual untuk menampilkan kombinasi setelan OOTD lengkap (Flet).
Dilengkapi Color Swatches, Badge Kriteria, Susunan Layer Pakaian, dan Styling Notes.
Desain: "Outfit Journey" — Warm Ivory Canvas & Soft Pastel Aesthetic.
"""

from typing import Optional, Callable
import flet as ft

from models import Outfit, ClothingItem
from services.data_manager import DataManager
from gui.components.image_helper import build_item_visual
from gui.theme import Theme, get_page


class OutfitPreview(ft.Container):
    """Widget panel untuk preview visual satu setelan pakaian lengkap bergaya Lookbook."""

    def __init__(
        self,
        outfit: Outfit,
        data_manager: DataManager,
        on_wear_today: Optional[Callable[[], None]] = None,
        on_save_favorite: Optional[Callable[[], None]] = None,
        show_save_button: bool = True,
        **kwargs
    ) -> None:
        self.outfit: Outfit = outfit
        self.data_manager: DataManager = data_manager
        self.on_wear_today = on_wear_today
        self.on_save_favorite = on_save_favorite
        self.show_save_button: bool = show_save_button

        super().__init__(
            border_radius=Theme.RADIUS_CARD,
            bgcolor=Theme.BG_CARD,
            border=Theme.subtle_border(1),
            shadow=Theme.SHADOW_CARD,
            padding=16,
            **kwargs
        )
        self._build_ui()

    def _build_ui(self) -> None:
        # 1. Header: Judul Setelan & Skor
        score_val = round(self.outfit.score)
        score_bg = Theme.ACCENT_SAGE if score_val >= 80 else Theme.ACCENT_GOLD

        header = ft.Row(
            alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
            vertical_alignment=ft.CrossAxisAlignment.CENTER,
            controls=[
                ft.Text(
                    self.outfit.name,
                    size=16,
                    weight=ft.FontWeight.BOLD,
                    color=Theme.TEXT_PRIMARY,
                    expand=True,
                ),
                ft.Container(
                    content=ft.Text(
                        f"⭐ {score_val}% Match",
                        size=11,
                        weight=ft.FontWeight.BOLD,
                        color="#FFFFFF",
                    ),
                    bgcolor=score_bg,
                    border_radius=Theme.RADIUS_PILL,
                    padding=ft.Padding.symmetric(horizontal=12, vertical=5),
                ),
            ]
        )

        # 2. Baris Palet Warna Asli (Color Swatches) & Chips Kriteria
        swatches = []
        all_items = [self.outfit.top, self.outfit.bottom, self.outfit.footwear]
        if self.outfit.outer:
            all_items.insert(0, self.outfit.outer)

        for item in all_items:
            swatches.append(
                ft.Container(
                    width=16,
                    height=16,
                    border_radius=8,
                    bgcolor=item.color_hex,
                    border=Theme.subtle_border(1),
                    tooltip=f"{item.name} ({item.color})",
                )
            )

        # Badge kriteria
        criteria_chips = []
        badges = getattr(self.outfit, "criteria_badges", []) or []
        for b_text in badges[:3]:
            criteria_chips.append(
                ft.Container(
                    content=ft.Text(
                        b_text,
                        size=10,
                        weight=ft.FontWeight.BOLD,
                        color=Theme.ACCENT_PRIMARY,
                    ),
                    bgcolor=Theme.BG_ROW,
                    border_radius=6,
                    padding=ft.Padding.symmetric(horizontal=8, vertical=2),
                )
            )

        meta_row = ft.Row(
            spacing=8,
            vertical_alignment=ft.CrossAxisAlignment.CENTER,
            wrap=True,
            controls=[
                ft.Row(spacing=4, controls=swatches),
                ft.Row(spacing=4, controls=criteria_chips),
            ]
        )

        # 3. Kotak Susunan Pakaian Vertikal (Visual Mannequin Layer)
        stack_rows = []
        if self.outfit.outer:
            stack_rows.append(self._create_item_row(self.outfit.outer, "Outer / Jaket"))
        stack_rows.append(self._create_item_row(self.outfit.top, "Atasan"))
        stack_rows.append(self._create_item_row(self.outfit.bottom, "Bawahan"))
        stack_rows.append(self._create_item_row(self.outfit.footwear, "Alas Kaki"))

        stack_box = ft.Container(
            bgcolor=Theme.BG_ROW,
            border_radius=10,
            padding=8,
            content=ft.Column(spacing=6, controls=stack_rows)
        )

        # 4. Stylist Note Box
        note_controls = []
        breakdown = self.outfit.score_breakdown or {}
        fb_text = breakdown.get("color_feedback", "")
        if fb_text:
            note_controls.append(
                ft.Container(
                    bgcolor=Theme.BG_CARD_ALT,
                    border_radius=8,
                    padding=8,
                    content=ft.Row(
                        spacing=8,
                        controls=[
                            ft.Icon(ft.Icons.LIGHTBULB_OUTLINE, size=16, color=Theme.ACCENT_PRIMARY),
                            ft.Text(
                                f"Stylist Note: {fb_text}",
                                size=11,
                                color=Theme.TEXT_MUTED,
                                expand=True,
                            ),
                        ]
                    )
                )
            )

        # 5. Tombol Aksi Bawah
        action_buttons = []
        if self.show_save_button:
            action_buttons.append(
                ft.Container(
                    content=ft.Row(
                        alignment=ft.MainAxisAlignment.CENTER,
                        spacing=6,
                        controls=[
                            ft.Icon(ft.Icons.FAVORITE_BORDER_ROUNDED, size=15, color=Theme.TEXT_PRIMARY),
                            ft.Text("Simpan Setelan", size=12, weight=ft.FontWeight.BOLD, color=Theme.TEXT_PRIMARY),
                        ]
                    ),
                    height=40,
                    border_radius=Theme.RADIUS_PILL,
                    bgcolor=Theme.BG_CARD_ALT,
                    border=ft.Border.all(1, Theme.BORDER_SUBTLE),
                    alignment=ft.Alignment.CENTER,
                    expand=True,
                    on_click=self._handle_save_favorite,
                    ink=True,
                )
            )

        action_buttons.append(
            ft.Container(
                content=ft.Row(
                    alignment=ft.MainAxisAlignment.CENTER,
                    spacing=6,
                    controls=[
                        ft.Icon(ft.Icons.CHECK_CIRCLE_OUTLINE_ROUNDED, size=15, color=Theme.ACCENT_TEXT),
                        ft.Text("Pakai Hari Ini", size=12, weight=ft.FontWeight.BOLD, color=Theme.ACCENT_TEXT),
                    ]
                ),
                height=40,
                border_radius=Theme.RADIUS_PILL,
                bgcolor=Theme.ACCENT_PRIMARY,
                alignment=ft.Alignment.CENTER,
                expand=True,
                on_click=self._handle_wear_today,
                ink=True,
            )
        )

        actions_row = ft.Row(
            spacing=10,
            controls=action_buttons
        )

        # Gabungkan seluruh komponen ke Column utama
        main_column_controls = [
            header,
            meta_row,
            stack_box,
        ]
        if note_controls:
            main_column_controls.extend(note_controls)
        main_column_controls.append(actions_row)

        self.content = ft.Column(
            spacing=10,
            controls=main_column_controls
        )

    def _create_item_row(self, item: ClothingItem, role_label: str) -> ft.Container:
        """Membuat satu baris visual pakaian dalam layer preview."""
        visual = build_item_visual(item, width=46, height=46, border_radius=6, icon_size=20)
        vibe_str = getattr(item, "vibe", "Smart Casual")

        return ft.Container(
            bgcolor=Theme.BG_CARD_ALT,
            border_radius=8,
            padding=6,
            content=ft.Row(
                spacing=10,
                vertical_alignment=ft.CrossAxisAlignment.CENTER,
                controls=[
                    visual,
                    ft.Column(
                        spacing=2,
                        expand=True,
                        controls=[
                            ft.Text(
                                f"{role_label}: {item.name}",
                                size=11,
                                weight=ft.FontWeight.BOLD,
                                color=Theme.TEXT_PRIMARY,
                                max_lines=1,
                                overflow=ft.TextOverflow.ELLIPSIS,
                            ),
                            ft.Text(
                                f"{item.color} • {item.subcategory} • {vibe_str}",
                                size=10,
                                color=Theme.TEXT_MUTED,
                                max_lines=1,
                                overflow=ft.TextOverflow.ELLIPSIS,
                            ),
                        ]
                    ),
                ]
            )
        )

    def _handle_save_favorite(self, e) -> None:
        success = self.data_manager.save_custom_outfit(self.outfit)
        if success:
            self._show_notification(f"Setelan '{self.outfit.name}' berhasil disimpan ke Favorit!")
            if self.on_save_favorite:
                self.on_save_favorite()

    def _handle_wear_today(self, e) -> None:
        success = self.data_manager.log_wear(self.outfit, notes="Dipakai dari rekomendasi kriteria")
        if success:
            self._show_notification(f"Selamat beraktivitas! Setelan '{self.outfit.name}' dicatat untuk hari ini.")
            if self.on_wear_today:
                self.on_wear_today()

    def _show_notification(self, message: str) -> None:
        p = get_page(self)
        if not p:
            return
        snack = ft.SnackBar(
            content=ft.Text(message, color=Theme.TEXT_PRIMARY, size=12),
            bgcolor=Theme.BG_CARD,
            duration=3000,
        )
        p.show_dialog(snack)
