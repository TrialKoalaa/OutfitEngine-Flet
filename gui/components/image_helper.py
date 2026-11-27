"""
gui/components/image_helper.py — Utilitas penanganan dan pemuatan gambar untuk Flet (Flutter).
"""

import os
from typing import Optional, Tuple
import flet as ft
from gui.theme import Theme


def resolve_image_path(image_path: Optional[str]) -> Optional[str]:
    """
    Memeriksa keberadaan file gambar di disk dan mengembalikan path absolut yang valid.
    """
    if not image_path:
        return None

    # Jika path relatif, periksa terhadap direktori kerja saat ini
    if os.path.exists(image_path):
        return os.path.abspath(image_path)

    # Periksa relatif terhadap parent direktori jika ada
    alt_path = os.path.join(os.getcwd(), image_path)
    if os.path.exists(alt_path):
        return alt_path

    return None


def build_item_visual(
    item,
    width: int = 120,
    height: int = 120,
    border_radius: int = 8,
    icon_size: int = 34
) -> ft.Control:
    """
    Membangun widget visual untuk item pakaian:
    - Jika item memiliki file foto yang valid di disk, tampilkan ft.Image dengan fit COVER.
    - Jika tidak ada foto, tampilkan badge estetik warna asli pakaian dengan ikon pakaian.
    """
    resolved_path = resolve_image_path(getattr(item, "image_path", None))

    if resolved_path:
        return ft.Container(
            width=width,
            height=height,
            border_radius=border_radius,
            clip_behavior=ft.ClipBehavior.HARD_EDGE,
            content=ft.Image(
                src=resolved_path,
                width=width,
                height=height,
                fit=ft.BoxFit.COVER,
            ),
        )
    else:
        # Fallback badge warna
        color_hex = getattr(item, "color_hex", "#342D27")
        item_color = getattr(item, "color", "")
        item_icon = getattr(item, "icon", "👔")

        text_color = "#111111" if item_color in ["Putih", "Krem", "Kuning Mustard"] else "#FFFFFF"

        return ft.Container(
            width=width,
            height=height,
            border_radius=border_radius,
            bgcolor=color_hex,
            border=Theme.subtle_border(1),
            alignment=ft.Alignment.CENTER,
            content=ft.Text(
                item_icon,
                size=icon_size,
                color=text_color,
                text_align=ft.TextAlign.CENTER,
            ),
        )


def load_ctk_image(image_path: Optional[str], size: Tuple[int, int] = (120, 120), corner_radius: int = 0):
    """
    Compatibility wrapper jika ada pemanggilan lama. Mengembalikan ft.Image jika path valid.
    """
    resolved = resolve_image_path(image_path)
    if resolved:
        return ft.Image(src=resolved, width=size[0], height=size[1], fit=ft.BoxFit.COVER)
    return None
