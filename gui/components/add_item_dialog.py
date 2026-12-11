"""
gui/components/add_item_dialog.py — Dialog modal untuk memasukkan pakaian ke lemari katalog (Flet).
Desain: "Outfit Journey" — Warm Ivory Canvas & Soft Pastel Aesthetic.
"""

import os
from typing import Callable, Optional
import flet as ft

from models import (
    ClothingItem, TopItem, BottomItem, OuterItem, FootwearItem,
    CATEGORIES, SUBCATEGORIES, COLORS, STYLE_VIBES
)
from services.data_manager import DataManager
from gui.theme import Theme


def pick_image_file_dialog() -> Optional[str]:
    """
    Membuka file dialog native Windows untuk memilih file foto pakaian.
    Menggunakan Tkinter filedialog yang terbukti stabil dan langsung fokus di depan (topmost).
    """
    try:
        import tkinter as tk
        from tkinter import filedialog

        root = tk.Tk()
        root.withdraw()
        root.attributes("-topmost", True)

        file_path = filedialog.askopenfilename(
            title="Pilih File Foto Pakaian",
            filetypes=[
                ("File Gambar (*.png;*.jpg;*.jpeg;*.webp)", "*.png;*.jpg;*.jpeg;*.webp"),
                ("PNG Image (*.png)", "*.png"),
                ("JPEG Image (*.jpg;*.jpeg)", "*.jpg;*.jpeg"),
                ("WEBP Image (*.webp)", "*.webp"),
                ("Semua File (*.*)", "*.*")
            ]
        )
        root.destroy()
        if file_path and os.path.exists(file_path):
            return os.path.abspath(file_path)
    except Exception as e:
        print(f"[Warning] Gagal membuka native file dialog: {e}")

    return None


class AddItemDialog:
    """Dialog popup formulir tambah pakaian ke katalog dengan pratinjau foto interaktif."""

    def __init__(
        self,
        page: ft.Page,
        data_manager: DataManager,
        on_saved: Optional[Callable[[], None]] = None
    ) -> None:
        self.page = page
        self.data_manager: DataManager = data_manager
        self.on_saved = on_saved

        self.selected_image_path: Optional[str] = None
        self.dialog: Optional[ft.AlertDialog] = None

        self._init_controls()
        self._build_dialog()

    def _init_controls(self) -> None:
        # 1. Foto Preview Placeholder & Container (Sesuai Screen 5 Add Item di Outfit Journey)
        self.preview_placeholder = ft.Column(
            alignment=ft.MainAxisAlignment.CENTER,
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            spacing=4,
            controls=[
                ft.Icon(ft.Icons.CLOUD_UPLOAD_OUTLINED, size=38, color=Theme.TEXT_MUTED),
                ft.Text("Pilih / Upload Foto", size=11, weight=ft.FontWeight.W_500, color=Theme.TEXT_MUTED),
            ]
        )

        self.preview_box = ft.Container(
            width=120,
            height=120,
            border_radius=14,
            bgcolor=Theme.BG_CARD_ALT,
            border=Theme.subtle_border(1),
            alignment=ft.Alignment.CENTER,
            content=self.preview_placeholder,
            on_click=self._choose_image,
            tooltip="Klik untuk memilih foto pakaian dari komputer",
            ink=True,
        )

        self.photo_info_text = ft.Text("Mendukung PNG, JPG, WEBP", size=10, color=Theme.TEXT_MUTED)
        self.btn_browse_text = ft.Text("Pilih File Foto", size=11, weight=ft.FontWeight.BOLD, color=Theme.ACCENT_TEXT)

        self.btn_remove_photo = ft.Container(
            content=ft.Row(
                spacing=4,
                controls=[
                    ft.Icon(ft.Icons.CLOSE, size=13, color=Theme.ACCENT_RUST),
                    ft.Text("Hapus Foto", size=10, color=Theme.ACCENT_RUST),
                ]
            ),
            visible=False,
            on_click=self._remove_photo,
            padding=ft.Padding.symmetric(horizontal=6, vertical=2),
            ink=True,
        )

        # 2. Nama Pakaian
        self.name_field = ft.TextField(
            hint_text="Contoh: Kemeja Flanel Uniqlo Kotak",
            bgcolor=Theme.BG_INPUT,
            color=Theme.TEXT_PRIMARY,
            border_color=Theme.BORDER_SUBTLE,
            focused_border_color=Theme.ACCENT_PRIMARY,
            text_size=12,
            height=40,
            content_padding=ft.Padding.symmetric(horizontal=12, vertical=8),
        )

        # 3. Kategori & Subkategori Dropdowns
        self.cat_dropdown = ft.Dropdown(
            options=[ft.dropdown.Option(c) for c in CATEGORIES],
            value=CATEGORIES[0],
            bgcolor=Theme.BG_INPUT,
            color=Theme.TEXT_PRIMARY,
            border_color=Theme.BORDER_SUBTLE,
            text_size=12,
            height=40,
            content_padding=ft.Padding.symmetric(horizontal=10, vertical=6),
            on_select=self._on_category_changed,
            expand=True,
        )

        initial_subs = SUBCATEGORIES.get(CATEGORIES[0], ["Umum"])
        self.subcat_dropdown = ft.Dropdown(
            options=[ft.dropdown.Option(s) for s in initial_subs],
            value=initial_subs[0],
            bgcolor=Theme.BG_INPUT,
            color=Theme.TEXT_PRIMARY,
            border_color=Theme.BORDER_SUBTLE,
            text_size=12,
            height=40,
            content_padding=ft.Padding.symmetric(horizontal=10, vertical=6),
            expand=True,
        )

        # 4. Gaya / Vibe
        vibe_options = [v for v in STYLE_VIBES if v != "Semua Gaya (Bebas)"]
        self.vibe_dropdown = ft.Dropdown(
            options=[ft.dropdown.Option(v) for v in vibe_options],
            value=vibe_options[0],
            bgcolor=Theme.BG_INPUT,
            color=Theme.TEXT_PRIMARY,
            border_color=Theme.BORDER_SUBTLE,
            text_size=12,
            height=40,
            content_padding=ft.Padding.symmetric(horizontal=10, vertical=6),
        )

        # 5. Warna Dominan
        self.color_dropdown = ft.Dropdown(
            options=[ft.dropdown.Option(c) for c in COLORS],
            value=COLORS[0],
            bgcolor=Theme.BG_INPUT,
            color=Theme.TEXT_PRIMARY,
            border_color=Theme.BORDER_SUBTLE,
            text_size=12,
            height=40,
            content_padding=ft.Padding.symmetric(horizontal=10, vertical=6),
        )

        # 6. Formalitas Slider
        self.formality_slider = ft.Slider(
            min=1,
            max=5,
            divisions=4,
            value=2,
            active_color=Theme.ACCENT_PRIMARY,
            inactive_color=Theme.BG_ROW,
        )

        # 7. Ketebalan Bahan / Suhu Buttons
        self.selected_warmth = "Sedang"
        self.warmth_buttons = {}
        warmth_opts = ["Adem / Tipis", "Sedang", "Tebal / Hangat"]
        btn_controls = []
        for w_opt in warmth_opts:
            btn = ft.Container(
                content=ft.Text(
                    w_opt,
                    size=11,
                    weight=ft.FontWeight.BOLD if w_opt == self.selected_warmth else ft.FontWeight.NORMAL,
                    color=Theme.ACCENT_TEXT if w_opt == self.selected_warmth else Theme.TEXT_MUTED,
                ),
                padding=ft.Padding.symmetric(horizontal=12, vertical=6),
                border_radius=8,
                bgcolor=Theme.ACCENT_PRIMARY if w_opt == self.selected_warmth else Theme.BG_ROW,
                border=Theme.gold_border(1) if w_opt == self.selected_warmth else Theme.subtle_border(1),
                on_click=lambda e, val=w_opt: self._set_warmth(val),
                ink=True,
            )
            self.warmth_buttons[w_opt] = btn
            btn_controls.append(btn)

        self.warmth_row = ft.Row(spacing=8, controls=btn_controls)

        # Pesan Validasi
        self.error_text = ft.Text("", color=Theme.ACCENT_RUST, size=11, visible=False)

    def _set_warmth(self, val: str) -> None:
        self.selected_warmth = val
        for w_opt, btn in self.warmth_buttons.items():
            is_active = (w_opt == val)
            btn.bgcolor = Theme.ACCENT_PRIMARY if is_active else Theme.BG_ROW
            btn.border = Theme.gold_border(1) if is_active else Theme.subtle_border(1)
            btn.content.weight = ft.FontWeight.BOLD if is_active else ft.FontWeight.NORMAL
            btn.content.color = Theme.ACCENT_TEXT if is_active else Theme.TEXT_MUTED
        if self.page:
            self.page.update()

    def _on_category_changed(self, e) -> None:
        selected_cat = self.cat_dropdown.value
        subs = SUBCATEGORIES.get(selected_cat, ["Umum"])
        self.subcat_dropdown.options = [ft.dropdown.Option(s) for s in subs]
        self.subcat_dropdown.value = subs[0]
        if self.page:
            self.page.update()

    def _choose_image(self, e=None) -> None:
        file_path = pick_image_file_dialog()
        if file_path:
            self._update_selected_image(file_path)

    def _update_selected_image(self, path: str) -> None:
        if not path or not os.path.exists(path):
            return

        self.selected_image_path = path

        # Update preview box dengan foto terpilih
        self.preview_box.content = ft.Image(
            src=path,
            width=110,
            height=110,
            fit=ft.BoxFit.COVER,
            border_radius=8,
        )

        filename = os.path.basename(path)
        if len(filename) > 22:
            filename = filename[:10] + "..." + filename[-9:]

        self.photo_info_text.value = f"✓ {filename}"
        self.photo_info_text.color = Theme.ACCENT_PRIMARY
        self.btn_browse_text.value = "Ganti Foto"
        self.btn_remove_photo.visible = True

        if self.page:
            self.page.update()

    def _remove_photo(self, e=None) -> None:
        self.selected_image_path = None
        self.preview_box.content = self.preview_placeholder
        self.photo_info_text.value = "Mendukung PNG, JPG, WEBP"
        self.photo_info_text.color = Theme.TEXT_MUTED
        self.btn_browse_text.value = "Pilih File Foto"
        self.btn_remove_photo.visible = False

        if self.page:
            self.page.update()

    def _build_dialog(self) -> None:
        content_container = ft.Container(
            width=480,
            height=530,
            content=ft.Column(
                scroll=ft.ScrollMode.AUTO,
                spacing=12,
                controls=[
                    # Area Foto
                    ft.Container(
                        bgcolor=Theme.BG_CARD_ALT,
                        border_radius=10,
                        border=Theme.subtle_border(1),
                        padding=12,
                        content=ft.Row(
                            alignment=ft.MainAxisAlignment.CENTER,
                            vertical_alignment=ft.CrossAxisAlignment.CENTER,
                            spacing=16,
                            controls=[
                                self.preview_box,
                                ft.Column(
                                    spacing=6,
                                    controls=[
                                        ft.Text("Foto Pakaian", size=13, weight=ft.FontWeight.BOLD, color=Theme.TEXT_PRIMARY),
                                        self.photo_info_text,
                                        ft.Row(
                                            spacing=8,
                                            controls=[
                                                ft.Container(
                                                    content=ft.Row(
                                                        spacing=4,
                                                        controls=[
                                                            ft.Icon(ft.Icons.FOLDER_OPEN, size=14, color=Theme.ACCENT_TEXT),
                                                            self.btn_browse_text,
                                                        ]
                                                    ),
                                                    bgcolor=Theme.ACCENT_PRIMARY,
                                                    border_radius=6,
                                                    padding=ft.Padding.symmetric(horizontal=12, vertical=6),
                                                    on_click=self._choose_image,
                                                    ink=True,
                                                ),
                                                self.btn_remove_photo,
                                            ]
                                        ),
                                    ]
                                )
                            ]
                        )
                    ),
                    # Nama Pakaian
                    ft.Text("Nama Pakaian *", size=11, weight=ft.FontWeight.BOLD, color=Theme.ACCENT_PRIMARY),
                    self.name_field,

                    # Kategori & Subkategori
                    ft.Row(
                        spacing=10,
                        controls=[
                            ft.Column(
                                spacing=4,
                                expand=True,
                                controls=[
                                    ft.Text("Kategori *", size=11, weight=ft.FontWeight.BOLD, color=Theme.ACCENT_PRIMARY),
                                    self.cat_dropdown,
                                ]
                            ),
                            ft.Column(
                                spacing=4,
                                expand=True,
                                controls=[
                                    ft.Text("Jenis / Tipe *", size=11, weight=ft.FontWeight.BOLD, color=Theme.ACCENT_PRIMARY),
                                    self.subcat_dropdown,
                                ]
                            ),
                        ]
                    ),

                    # Gaya / Vibe
                    ft.Text("Gaya / Vibe Penampilan *", size=11, weight=ft.FontWeight.BOLD, color=Theme.ACCENT_PRIMARY),
                    self.vibe_dropdown,

                    # Warna Dominan
                    ft.Text("Warna Dominan *", size=11, weight=ft.FontWeight.BOLD, color=Theme.ACCENT_PRIMARY),
                    self.color_dropdown,

                    # Formalitas
                    ft.Text("Tingkat Formalitas (1 = Santai, 5 = Sangat Formal)", size=11, weight=ft.FontWeight.BOLD, color=Theme.ACCENT_PRIMARY),
                    self.formality_slider,

                    # Ketebalan Bahan
                    ft.Text("Ketebalan Bahan / Suhu", size=11, weight=ft.FontWeight.BOLD, color=Theme.ACCENT_PRIMARY),
                    self.warmth_row,

                    self.error_text,
                ]
            )
        )

        self.dialog = ft.AlertDialog(
            modal=True,
            bgcolor=Theme.BG_CARD,
            title=ft.Row(
                spacing=8,
                controls=[
                    ft.Icon(ft.Icons.CHECKROOM, color=Theme.ACCENT_PRIMARY),
                    ft.Text("Tambah Pakaian ke Katalog", size=16, weight=ft.FontWeight.BOLD, color=Theme.TEXT_PRIMARY),
                ]
            ),
            content=content_container,
            actions=[
                ft.TextButton(
                    content="Batal",
                    on_click=self._close_dialog,
                ),
                ft.FilledButton(
                    content="Simpan ke Katalog",
                    bgcolor=Theme.ACCENT_PRIMARY,
                    color=Theme.ACCENT_TEXT,
                    on_click=self._save_item,
                ),
            ],
            actions_alignment=ft.MainAxisAlignment.END,
        )

    def show(self) -> None:
        if self.page and self.dialog:
            self.page.show_dialog(self.dialog)

    def _close_dialog(self, e=None) -> None:
        if self.page:
            self.page.pop_dialog()

    def _save_item(self, e) -> None:
        name = (self.name_field.value or "").strip()
        if not name:
            self.error_text.value = "⚠️ Nama pakaian tidak boleh kosong!"
            self.error_text.visible = True
            if self.page:
                self.page.update()
            return

        category = self.cat_dropdown.value
        subcategory = self.subcat_dropdown.value
        vibe = self.vibe_dropdown.value
        color = self.color_dropdown.value
        formality = int(self.formality_slider.value or 2)

        warmth_map = {"Adem / Tipis": 1, "Sedang": 2, "Tebal / Hangat": 3}
        warmth = warmth_map.get(self.selected_warmth, 2)

        final_image_path = None
        if self.selected_image_path:
            final_image_path = self.data_manager.save_image_file(self.selected_image_path)

        if category == "Atasan":
            item = TopItem(
                item_id="", name=name, color=color, subcategory=subcategory,
                formality=formality, warmth=warmth, image_path=final_image_path, vibe=vibe, status="Clean"
            )
        elif category == "Bawahan":
            item = BottomItem(
                item_id="", name=name, color=color, subcategory=subcategory,
                formality=formality, warmth=warmth, image_path=final_image_path, vibe=vibe, status="Clean"
            )
        elif category == "Outer":
            item = OuterItem(
                item_id="", name=name, color=color, subcategory=subcategory,
                formality=formality, warmth=warmth, image_path=final_image_path, vibe=vibe, status="Clean"
            )
        elif category == "Alas Kaki":
            item = FootwearItem(
                item_id="", name=name, color=color, subcategory=subcategory,
                formality=formality, warmth=warmth, image_path=final_image_path, vibe=vibe, status="Clean"
            )
        else:
            item = ClothingItem(
                item_id="", name=name, category=category, color=color, subcategory=subcategory,
                formality=formality, warmth=warmth, image_path=final_image_path, vibe=vibe, status="Clean"
            )

        success = self.data_manager.add_item(item)
        if success:
            self._close_dialog()
            if self.page:
                snack = ft.SnackBar(
                    content=ft.Text(f"'{name}' berhasil ditambahkan ke katalog!", color=Theme.TEXT_PRIMARY),
                    bgcolor=Theme.BG_CARD
                )
                self.page.show_dialog(snack)

            if self.on_saved:
                self.on_saved()
        else:
            self.error_text.value = "⚠️ Gagal menyimpan item ke database lokal."
            self.error_text.visible = True
            if self.page:
                self.page.update()
