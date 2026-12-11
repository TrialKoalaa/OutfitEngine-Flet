"""
gui/pages/wardrobe_page.py — Halaman Katalog Pakaian Digital di Flet.
Desain: "Outfit Journey" — Minimalist Wardrobe, Category Pills, & High-Res Cards.
"""

from typing import List
import flet as ft

from models import ClothingItem
from services.data_manager import DataManager
from gui.components.item_card import ItemCard
from gui.components.chip_selector import ChipSelector
from gui.components.add_item_dialog import AddItemDialog
from gui.theme import Theme, safe_update, get_page


class WardrobePage(ft.Container):
    """Halaman katalog pakaian dengan filter kategori pil interaktif dan pencarian cepat."""

    def __init__(
        self,
        data_manager: DataManager,
        app=None,
        **kwargs
    ) -> None:
        self.data_manager: DataManager = data_manager
        self.app = app

        self.current_category_filter: str = "Semua"

        super().__init__(
            expand=True,
            padding=ft.Padding.only(left=24, right=24, top=20, bottom=20),
            **kwargs
        )
        self._build_ui()
        self.refresh()

    def _build_ui(self) -> None:
        # ── 1. HEADER & TOMBOL TAMBAH PAKAIAN ──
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
                                ft.Icon(ft.Icons.DRY_CLEANING_ROUNDED, size=24, color=Theme.ACCENT_PRIMARY),
                                ft.Text(
                                    "Wardrobe",
                                    size=24,
                                    weight=ft.FontWeight.BOLD,
                                    color=Theme.TEXT_PRIMARY,
                                ),
                            ]
                        ),
                        ft.Text(
                            "Kelola, kurasi, dan atur seluruh koleksi busana lemari Anda.",
                            size=12,
                            color=Theme.TEXT_MUTED,
                        ),
                    ]
                ),
                ft.Container(
                    content=ft.Row(
                        spacing=6,
                        controls=[
                            ft.Icon(ft.Icons.ADD_ROUNDED, size=18, color=Theme.ACCENT_TEXT),
                            ft.Text("Tambah Busana Baru", size=12, weight=ft.FontWeight.BOLD, color=Theme.ACCENT_TEXT),
                        ]
                    ),
                    bgcolor=Theme.ACCENT_PRIMARY,
                    border_radius=Theme.RADIUS_PILL,
                    padding=ft.Padding.symmetric(horizontal=18, vertical=10),
                    shadow=Theme.SHADOW_CARD,
                    on_click=lambda e: self._open_add_dialog(),
                    ink=True,
                ),
            ]
        )

        # ── 2. SEARCH & COUNT BAR ──
        self.search_field = ft.TextField(
            hint_text="Cari nama, warna, bahan...",
            prefix_icon=ft.Icons.SEARCH_ROUNDED,
            bgcolor=Theme.BG_CARD,
            color=Theme.TEXT_PRIMARY,
            border_color=Theme.BORDER_SUBTLE,
            focused_border_color=Theme.ACCENT_PRIMARY,
            border_radius=Theme.RADIUS_PILL,
            text_size=12,
            height=42,
            width=320,
            content_padding=ft.Padding.symmetric(horizontal=16, vertical=8),
            on_change=lambda e: self._apply_filters(),
        )

        self.count_lbl = ft.Text(
            "0 Busana",
            size=12,
            weight=ft.FontWeight.BOLD,
            color=Theme.TEXT_MUTED,
        )

        top_filter_row = ft.Row(
            alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
            vertical_alignment=ft.CrossAxisAlignment.CENTER,
            controls=[
                self.search_field,
                self.count_lbl,
            ]
        )

        # ── 3. CATEGORY PILLS BAR ──
        cat_pills = ["Semua Kategori", "Atasan", "Bawahan", "Outer", "Alas Kaki"]
        self.category_chip_selector = ChipSelector(
            options=cat_pills,
            default_value="Semua Kategori",
            on_select=self._on_category_chip_selected,
        )

        filter_container = ft.Container(
            bgcolor=Theme.BG_CARD,
            border_radius=Theme.RADIUS_CARD,
            border=Theme.subtle_border(1),
            shadow=Theme.SHADOW_CARD,
            padding=14,
            content=ft.Column(
                spacing=10,
                controls=[
                    top_filter_row,
                    ft.Divider(height=1, color=Theme.BORDER_SUBTLE),
                    ft.Row(
                        vertical_alignment=ft.CrossAxisAlignment.CENTER,
                        spacing=10,
                        controls=[
                            ft.Text("Kategori:", size=11, weight=ft.FontWeight.BOLD, color=Theme.TEXT_MUTED),
                            self.category_chip_selector,
                        ]
                    )
                ]
            )
        )

        # ── 4. GRID CONTAINER KARTU PAKAIAN ──
        self.cards_row = ft.Row(
            wrap=True,
            spacing=16,
            run_spacing=16,
            controls=[]
        )

        self.scrollable_content = ft.Column(
            scroll=ft.ScrollMode.AUTO,
            spacing=16,
            expand=True,
            controls=[
                self.cards_row
            ]
        )

        self.content = ft.Column(
            expand=True,
            spacing=16,
            controls=[
                header,
                filter_container,
                self.scrollable_content,
            ]
        )

    def _open_add_dialog(self) -> None:
        p = get_page(self)
        if p:
            dialog = AddItemDialog(
                page=p,
                data_manager=self.data_manager,
                on_saved=self._on_wardrobe_mutated
            )
            dialog.show()

    def _on_wardrobe_mutated(self) -> None:
        self.refresh()
        if self.app:
            self.app.refresh_status_bar()

    def _on_category_chip_selected(self, val: str) -> None:
        self.current_category_filter = val
        self._apply_filters()

    def _apply_filters(self) -> None:
        items: List[ClothingItem] = self.data_manager.load_wardrobe()
        query = (self.search_field.value or "").strip().lower()

        # Filter kategori
        if self.current_category_filter not in ["Semua", "Semua Kategori"]:
            items = [i for i in items if i.category == self.current_category_filter]

        # Filter kata kunci pencarian
        if query:
            items = [
                i for i in items
                if query in i.name.lower() or query in i.color.lower() or query in i.subcategory.lower()
            ]

        self.count_lbl.value = f"{len(items)} Busana Ditemukan"
        self._render_grid(items)

    def _render_grid(self, items: List[ClothingItem]) -> None:
        self.cards_row.controls.clear()

        if not items:
            empty_box = ft.Container(
                alignment=ft.Alignment.CENTER,
                padding=60,
                content=ft.Column(
                    alignment=ft.MainAxisAlignment.CENTER,
                    horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                    spacing=8,
                    controls=[
                        ft.Icon(ft.Icons.CHECKROOM_OUTLINED, size=52, color=Theme.TEXT_MUTED),
                        ft.Text(
                            "Tidak ada pakaian yang cocok dengan filter atau kata kunci.",
                            size=13,
                            color=Theme.TEXT_MUTED,
                            text_align=ft.TextAlign.CENTER,
                        ),
                    ]
                )
            )
            self.cards_row.controls.append(empty_box)
        else:
            for item in items:
                card = ItemCard(
                    item=item,
                    on_delete=self._handle_delete_item
                )
                self.cards_row.controls.append(card)

        safe_update(self)

    def _handle_delete_item(self, item: ClothingItem) -> None:
        self.data_manager.delete_item(item.id)
        if self.app:
            self.app.refresh_status_bar()
        p = get_page(self)
        if p:
            snack = ft.SnackBar(
                content=ft.Text(f"'{item.name}' telah dihapus dari katalog.", color=Theme.ACCENT_TEXT),
                bgcolor=Theme.ACCENT_PRIMARY
            )
            p.show_dialog(snack)
        self.refresh()

    def refresh(self) -> None:
        self._apply_filters()
