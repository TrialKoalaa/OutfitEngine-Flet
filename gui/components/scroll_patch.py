"""
gui/components/scroll_patch.py — Scroll handling compatibility module.
Dalam Flet (Flutter engine), sistem scrolling ditangani secara native oleh Flutter
dengan fisika scroll halus (smooth physics scrolling) di Windows, macOS, dan Linux.
"""


def apply_scroll_patch(root=None) -> None:
    """No-op compatibility function untuk Flet."""
    pass
