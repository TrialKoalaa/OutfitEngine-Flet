"""
gui/pages/saved_outfits_page.py — Halaman Koleksi Setelan Favorit & Kustom di Flet.
Desain: "Outfit Journey" — Warm Ivory Canvas & Soft Pastel Aesthetic.
"""

import flet as ft

from models import Outfit
from services.data_manager import DataManager
from gui.components.outfit_preview import OutfitPreview
from gui.theme import Theme, safe_update, get_page


class SavedOutfitsPage(ft.Container):
    """Halaman koleksi setelan pakaian yang disimpan pengguna."""

    def __init__(
        self,
        data_manager: DataManager,
        app=None,
        **kwargs
    ) -> None:
        self.data_manager: DataManager = data_manager
        self.app = app

        super().__init__(
            expand=True,
            padding=ft.Padding.only(left=20, right=20, top=16, bottom=16),
            **kwargs
        )
        self._build_ui()
        self.refresh()

    def _build_ui(self) -> None:
        self.count_badge = ft.Container(
            content=ft.Text("0 Setelan", size=12, weight=ft.FontWeight.BOLD, color=Theme.ACCENT_TEXT),
            bgcolor=Theme.ACCENT_PRIMARY,
            border_radius=8,
            padding=ft.Padding.symmetric(horizontal=12, vertical=6),
        )

        header = ft.Row(
            alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
            vertical_alignment=ft.CrossAxisAlignment.CENTER,
            controls=[
                ft.Text(
                    "❤️ Koleksi Setelan Favorit Saya",
                    size=22,
                    weight=ft.FontWeight.BOLD,
                    color=Theme.TEXT_PRIMARY,
                ),
                self.count_badge,
            ]
        )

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
                self.cards_row,
            ]
        )

        self.content = ft.Column(
            expand=True,
            spacing=16,
            controls=[
                header,
                self.scrollable_content,
            ]
        )

    def refresh(self) -> None:
        self.cards_row.controls.clear()

        saved_data = self.data_manager.load_saved_outfits()
        wardrobe = self.data_manager.load_wardrobe()
        item_map = {item.id: item for item in wardrobe}

        valid_outfits = []
        for s in reversed(saved_data):
            top = item_map.get(s.get("top_id"))
            bottom = item_map.get(s.get("bottom_id"))
            footwear = item_map.get(s.get("footwear_id"))
            outer = item_map.get(s.get("outer_id"))

            if not top or not bottom or not footwear:
                continue

            valid_outfits.append(
                Outfit(
                    top=top,
                    bottom=bottom,
                    footwear=footwear,
                    outer=outer,
                    name=s.get("name", "Setelan Tersimpan"),
                    score=s.get("score", 85.0),
                    score_breakdown=s.get("score_breakdown", {}),
                    criteria_badges=s.get("criteria_badges", []),
                    outfit_id=s.get("id")
                )
            )

        self.count_badge.content.value = f"{len(valid_outfits)} Setelan Tersimpan"

        if not valid_outfits:
            empty_box = ft.Container(
                alignment=ft.Alignment.CENTER,
                padding=60,
                content=ft.Column(
                    alignment=ft.MainAxisAlignment.CENTER,
                    horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                    spacing=8,
                    controls=[
                        ft.Icon(ft.Icons.FAVORITE_BORDER, size=48, color=Theme.TEXT_MUTED),
                        ft.Text(
                            "Belum ada setelan yang disimpan.\n\nSimpan setelan favorit Anda dari Rekomendasi Kriteria atau Studio Mix & Match!",
                            size=13,
                            color=Theme.TEXT_MUTED,
                            text_align=ft.TextAlign.CENTER,
                        ),
                    ]
                )
            )
            self.cards_row.controls.append(empty_box)
        else:
            for outfit in valid_outfits:
                preview = OutfitPreview(
                    outfit=outfit,
                    data_manager=self.data_manager,
                    on_wear_today=self._on_outfit_worn,
                    show_save_button=False,
                )

                del_btn = ft.Container(
                    content=ft.Row(
                        alignment=ft.MainAxisAlignment.CENTER,
                        spacing=6,
                        controls=[
                            ft.Icon(ft.Icons.DELETE_OUTLINE, size=15, color=Theme.TEXT_MUTED),
                            ft.Text("Hapus dari Koleksi Favorit", size=11, color=Theme.TEXT_MUTED),
                        ]
                    ),
                    height=30,
                    border_radius=6,
                    bgcolor=Theme.BG_CARD,
                    alignment=ft.Alignment.CENTER,
                    on_click=lambda e, o_id=outfit.id: self._delete_saved(o_id),
                    ink=True,
                )

                card_wrapper = ft.Container(
                    width=460,
                    content=ft.Column(
                        spacing=6,
                        controls=[
                            preview,
                            del_btn,
                        ]
                    )
                )
                self.cards_row.controls.append(card_wrapper)

        safe_update(self)

    def _on_outfit_worn(self) -> None:
        self.refresh()
        if self.app:
            self.app.refresh_status_bar()

    def _delete_saved(self, outfit_id: str) -> None:
        if outfit_id:
            self.data_manager.delete_saved_outfit(outfit_id)
            if self.app:
                self.app.refresh_status_bar()
            p = get_page(self)
            if p:
                snack = ft.SnackBar(
                    content=ft.Text("Setelan dihapus dari koleksi favorit.", color=Theme.TEXT_PRIMARY),
                    bgcolor=Theme.BG_CARD
                )
                p.show_dialog(snack)
            self.refresh()
