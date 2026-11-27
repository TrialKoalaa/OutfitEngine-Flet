"""
gui/components/chip_selector.py — Komponen Selektor Tombol Kapsul (Chips / Tag Pills) di Flet.
Desain: "Outfit Journey" — Minimalist Rounded Pill with High Contrast Active State.
"""

from typing import List, Callable, Optional, Dict
import flet as ft
from gui.theme import Theme, safe_update


class ChipSelector(ft.Container):
    """Kelompok tombol pil (chips) interaktif untuk seleksi tunggal ala Outfit Journey."""

    def __init__(
        self,
        options: List[str],
        default_value: Optional[str] = None,
        on_select: Optional[Callable[[str], None]] = None,
        **kwargs
    ) -> None:
        self.options: List[str] = options
        self.on_select: Optional[Callable[[str], None]] = on_select
        self.selected_value: str = default_value or (options[0] if options else "")

        self.chip_containers: Dict[str, ft.Container] = {}
        self.chip_texts: Dict[str, ft.Text] = {}

        self.chips_row = ft.Row(
            wrap=True,
            spacing=8,
            run_spacing=8,
            controls=[]
        )

        super().__init__(
            content=self.chips_row,
            **kwargs
        )
        self._build_chips()

    def _build_chips(self) -> None:
        self.chips_row.controls.clear()
        self.chip_containers.clear()
        self.chip_texts.clear()

        for opt in self.options:
            is_active = (opt == self.selected_value)

            txt = ft.Text(
                opt,
                size=11,
                weight=ft.FontWeight.BOLD if is_active else ft.FontWeight.W_500,
                color=Theme.ACCENT_TEXT if is_active else Theme.TEXT_MUTED,
            )

            chip = ft.Container(
                content=txt,
                padding=ft.Padding.symmetric(horizontal=14, vertical=7),
                border_radius=Theme.RADIUS_PILL,
                bgcolor=Theme.ACCENT_PRIMARY if is_active else Theme.BG_CARD,
                border=ft.Border.all(1, Theme.ACCENT_PRIMARY if is_active else Theme.BORDER_SUBTLE),
                shadow=Theme.SHADOW_CARD if is_active else None,
                animate=ft.Animation(160, ft.AnimationCurve.EASE_OUT),
                on_click=lambda e, val=opt: self._handle_click(val),
                ink=True,
            )

            self.chip_containers[opt] = chip
            self.chip_texts[opt] = txt
            self.chips_row.controls.append(chip)

    def _handle_click(self, value: str) -> None:
        if self.selected_value == value:
            return

        self.selected_value = value
        self._update_styles()
        safe_update(self)

        if self.on_select:
            self.on_select(value)

    def _update_styles(self) -> None:
        """Memperbarui visual tombol: yang aktif berwarna Navy gelap dengan teks putih."""
        for val, chip in self.chip_containers.items():
            txt = self.chip_texts.get(val)
            is_active = (val == self.selected_value)

            chip.bgcolor = Theme.ACCENT_PRIMARY if is_active else Theme.BG_CARD
            chip.border = ft.Border.all(1, Theme.ACCENT_PRIMARY if is_active else Theme.BORDER_SUBTLE)
            chip.shadow = Theme.SHADOW_CARD if is_active else None

            if txt:
                txt.weight = ft.FontWeight.BOLD if is_active else ft.FontWeight.W_500
                txt.color = Theme.ACCENT_TEXT if is_active else Theme.TEXT_MUTED

    def get_value(self) -> str:
        return self.selected_value

    def set_value(self, value: str) -> None:
        if value in self.options:
            self.selected_value = value
            self._update_styles()
            safe_update(self)
