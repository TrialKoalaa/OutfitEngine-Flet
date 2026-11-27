"""
gui/components/item_card.py — Komponen kartu visual untuk menampilkan pakaian di lemari (Flet).
Desain: "Outfit Journey" — Minimalist Rounded Card, Rewear Badge, & Category Tag.
"""

from typing import Callable, Optional
import flet as ft
from models import ClothingItem
from gui.components.image_helper import build_item_visual
from gui.theme import Theme, get_page, safe_update


class ItemCard(ft.Container):
    """Kartu item pakaian estetik ala Outfit Journey dengan badge rewear dan detail busana."""

    def __init__(
        self,
        item: ClothingItem,
        on_delete: Optional[Callable[[ClothingItem], None]] = None,
        on_click: Optional[Callable[[ClothingItem], None]] = None,
        width: int = 205,
        height: int = 275,
        **kwargs
    ) -> None:
        self.item: ClothingItem = item
        self.on_delete = on_delete
        self.on_card_click = on_click

        super().__init__(
            width=width,
            height=height,
            border_radius=Theme.RADIUS_CARD,
            bgcolor=Theme.BG_CARD,
            border=Theme.subtle_border(1),
            shadow=Theme.SHADOW_CARD,
            padding=12,
            animate=ft.Animation(160, ft.AnimationCurve.EASE_OUT),
            on_click=on_click,
            **kwargs
        )
        self._build_ui()

    def _build_ui(self) -> None:
        # 1. Category Tag di kiri atas
        cat_tag = ft.Container(
            content=ft.Row(
                spacing=4,
                alignment=ft.MainAxisAlignment.CENTER,
                controls=[
                    ft.Text(self.item.icon, size=11),
                    ft.Text(self.item.category, size=10, weight=ft.FontWeight.BOLD, color=Theme.TEXT_MUTED),
                ]
            ),
            bgcolor=Theme.BG_CARD_ALT,
            border_radius=10,
            padding=ft.Padding.symmetric(horizontal=8, vertical=3),
        )

        # 2. Tombol Hapus Ringkas di kanan atas
        del_icon_btn = ft.Container(
            content=ft.Icon(ft.Icons.DELETE_OUTLINE_ROUNDED, size=15, color=Theme.TEXT_FAINT),
            padding=4,
            border_radius=10,
            tooltip="Hapus dari lemari",
            on_click=self._confirm_delete,
            ink=True,
        )

        top_header = ft.Row(
            alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
            controls=[cat_tag, del_icon_btn]
        )

        # 3. Visual Preview Foto Pakaian (Bersih tanpa badge angka)
        visual = build_item_visual(self.item, width=180, height=125, border_radius=12, icon_size=38)

        # 4. Info Teks
        name_lbl = ft.Text(
            self.item.name,
            size=13,
            weight=ft.FontWeight.BOLD,
            color=Theme.TEXT_PRIMARY,
            max_lines=1,
            overflow=ft.TextOverflow.ELLIPSIS,
        )

        desc_lbl = ft.Text(
            f"{self.item.color} • {self.item.subcategory}",
            size=11,
            color=Theme.TEXT_MUTED,
            max_lines=1,
            overflow=ft.TextOverflow.ELLIPSIS,
        )

        vibe_text = getattr(self.item, "vibe", "Smart Casual")
        vibe_chip = ft.Container(
            content=ft.Text(f"#{vibe_text}", size=10, color=Theme.TEXT_MUTED),
            bgcolor=Theme.BG_CARD_ALT,
            padding=ft.Padding.symmetric(horizontal=6, vertical=2),
            border_radius=6,
        )

        self.content = ft.Column(
            spacing=6,
            controls=[
                top_header,
                visual,
                name_lbl,
                desc_lbl,
                vibe_chip,
            ]
        )

    def _confirm_delete(self, e) -> None:
        p = get_page(self)
        if not p:
            return

        def cancel_action(evt):
            p.pop_dialog()

        def confirm_action(evt):
            p.pop_dialog()
            if self.on_delete:
                self.on_delete(self.item)

        dlg = ft.AlertDialog(
            modal=True,
            bgcolor=Theme.BG_CARD,
            title=ft.Text("Hapus Pakaian", weight=ft.FontWeight.BOLD, color=Theme.TEXT_PRIMARY),
            content=ft.Text(
                f"Yakin ingin menghapus '{self.item.name}' dari katalog lemari?",
                color=Theme.TEXT_MUTED,
                size=13
            ),
            actions=[
                ft.TextButton(
                    content="Batal",
                    on_click=cancel_action,
                ),
                ft.FilledButton(
                    content="Hapus",
                    bgcolor=Theme.ACCENT_RUST,
                    color=Theme.ACCENT_TEXT,
                    on_click=confirm_action,
                ),
            ],
            actions_alignment=ft.MainAxisAlignment.END,
        )
        p.show_dialog(dlg)
