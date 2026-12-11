"""
gui/components/image_helper.py — Utilitas penanganan dan pemuatan gambar untuk Flet (Flutter).
"""

import os
from typing import Optional
import flet as ft
from gui.theme import Theme


PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def resolve_image_path(image_path: Optional[str]) -> Optional[str]:
    """
    Memeriksa keberadaan file gambar di disk dan mengembalikan path absolut yang valid.
    Mendukung path relatif terhadap root proyek, path absolut valid, maupun fallback path lama.
    """
    if not image_path:
        return None

    normalized = image_path.replace("\\", os.sep).replace("/", os.sep)

    # 1. Jika path langsung ditemukan (absolut atau relatif terhadap CWD)
    if os.path.exists(normalized):
        return os.path.abspath(normalized)

    # 2. Periksa relatif terhadap root proyek (portabel antar komputer)
    project_path = os.path.join(PROJECT_ROOT, normalized)
    if os.path.exists(project_path):
        return os.path.abspath(project_path)

    # 3. Fallback untuk path absolut lama dari perangkat lain yang mengandung segmen 'data/'
    lower_norm = normalized.lower()
    marker = f"{os.sep}data{os.sep}"
    if marker in lower_norm:
        idx = lower_norm.rfind(marker)
        rel_from_data = normalized[idx + 1:]
        fallback_path = os.path.join(PROJECT_ROOT, rel_from_data)
        if os.path.exists(fallback_path):
            return os.path.abspath(fallback_path)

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
