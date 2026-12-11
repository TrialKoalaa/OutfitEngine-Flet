"""
gui/theme.py — Sistem Tema Terpusat OutfitEngine (Flet / Flutter).
Palet: "Outfit Journey" — Warm Ivory Canvas & Modern Soft Pastel Aesthetic.
Mendukung warna status (Clean, Worn, Laundry, Ready), kartu rounded elegan, dan bayangan lembut.
"""

from typing import Optional, List
import flet as ft


class Theme:
    # ── Backgrounds (Warm Ivory & Soft Cream Canvas) ──
    BG_ROOT = "#FAF8F5"         # Warm Ivory Canvas (Latar Belakang Utama)
    BG_SIDEBAR = "#F3EFE8"      # Soft Cream (Sidebar Navigasi)
    BG_CARD = "#FFFFFF"         # Crisp Pure White (Permukaan Kartu Elegan)
    BG_CARD_ALT = "#F7F5F0"     # Warm Subtle Surface
    BG_ROW = "#FAF8F4"          # Permukaan baris item / wadah dalam
    BG_INPUT = "#F4F1EA"        # Input box & search bar

    # ── Borders & Outlines ──
    BORDER_SUBTLE = "#ECE7DE"   # Garis batas halus & minimalis
    BORDER_ACCENT = "#D9D2C5"   # Garis batas fokus / aktif

    # ── Brand & Primary Accent (Deep Travel Slate / Navy) ──
    ACCENT_PRIMARY = "#1E293B"  # Deep Slate Navy (Judul & Aksi Utama)
    ACCENT_HOVER = "#334155"    # Hover Slate
    ACCENT_TEXT = "#FFFFFF"     # Teks putih di atas aksen utama

    # ── Secondary Accents (Warm Fashion Tones) ──
    ACCENT_GOLD = "#C5A070"     # Sand Gold / Camel
    ACCENT_TERRACOTTA = "#D97757"  # Terracotta Hangat
    ACCENT_TERRA_HOVER = "#BF6345"
    ACCENT_SAGE = "#2D7A32"        # Fresh Green
    ACCENT_SAGE_HOVER = "#246328"
    ACCENT_RUST = "#C85A5A"        # Coral Red / Danger
    ACCENT_RUST_HOVER = "#A84444"

    # ── Outfit Journey Pastel Status Colors ──
    # 1. Clean (Soft Pastel Sky Blue)
    STATUS_CLEAN_BG = "#EAF2F8"
    STATUS_CLEAN_TEXT = "#3E7B99"
    STATUS_CLEAN_BORDER = "#D0E4F0"

    # 2. Worn (Soft Pastel Warm Peach / Amber)
    STATUS_WORN_BG = "#FEF5E7"
    STATUS_WORN_TEXT = "#C97A24"
    STATUS_WORN_BORDER = "#FCE4C3"

    # 3. Laundry (Soft Pastel Salmon / Coral Pink)
    STATUS_LAUNDRY_BG = "#FDEBEB"
    STATUS_LAUNDRY_TEXT = "#C85A5A"
    STATUS_LAUNDRY_BORDER = "#F8D1D1"

    # 4. Ready / Success (Soft Pastel Mint / Sage)
    STATUS_READY_BG = "#EAF7EE"
    STATUS_READY_TEXT = "#2D7A32"
    STATUS_READY_BORDER = "#CCEBD3"

    # ── Typography Colors (High Contrast & Clear) ──
    TEXT_PRIMARY = "#1E242B"    # Charcoal Black (Teks Utama Sangat Jelas)
    TEXT_MUTED = "#6B7280"      # Medium Warm Gray (Teks Sekunder)
    TEXT_FAINT = "#9CA3AF"      # Light Gray (Placeholder / Teks Pudar)

    # ── Corner Radii ──
    RADIUS_CARD = 18            # Sudut lengkung kartu modern
    RADIUS_PILL = 24            # Sudut lengkung pil / chip
    RADIUS_SM = 10              # Sudut lengkung tombol / kontrol kecil

    # ── Shadows ──
    SHADOW_CARD: List[ft.BoxShadow] = [
        ft.BoxShadow(
            spread_radius=0,
            blur_radius=12,
            color="#0D000000",
            offset=ft.Offset(0, 3)
        )
    ]
    SHADOW_ELEVATED: List[ft.BoxShadow] = [
        ft.BoxShadow(
            spread_radius=1,
            blur_radius=18,
            color="#14000000",
            offset=ft.Offset(0, 6)
        )
    ]

    # ── Fonts Settings ──
    FONT_FAMILY = "Segoe UI, Roboto, Helvetica, sans-serif"

    @classmethod
    def subtle_border(cls, width: float = 1.0) -> ft.Border:
        return ft.Border.all(width=width, color=cls.BORDER_SUBTLE)

    @classmethod
    def accent_border(cls, width: float = 1.0) -> ft.Border:
        return ft.Border.all(width=width, color=cls.BORDER_ACCENT)

    @classmethod
    def gold_border(cls, width: float = 1.0) -> ft.Border:
        return ft.Border.all(width=width, color=cls.ACCENT_GOLD)


def safe_update(control: ft.Control) -> None:
    """Melakukan update pada control atau page jika sudah dimount ke page."""
    try:
        control.update()
    except RuntimeError:
        pass


def get_page(control: ft.Control) -> Optional[ft.Page]:
    """Mengambil page secara aman tanpa menimbulkan RuntimeError jika belum dimount."""
    try:
        return control.page
    except RuntimeError:
        return None


class LoginTheme:
    """Token warna Editorial Split-Screen (Konsep B) khusus halaman LoginPage."""

    NAVY_PRIMARY = "#1B263B"
    NAVY_SECONDARY = "#24324C"
    NAVY_BORDER = "#364869"
    WARM_CANVAS = "#F7F5F0"
    SURFACE_WHITE = "#FFFFFF"
    TAB_TRACK = "#ECE8DF"
    COGNAC = "#B87D4B"
    COGNAC_TEXT = "#7A4B22"
    COGNAC_LIGHT = "#E5CBAF"
    INK_PRIMARY = "#141A24"
    INK_SECONDARY = "#556070"
    BORDER_IDLE = "#D8D2C5"
    ERROR_RED = "#C43B3B"
    ERROR_BG = "#FDF2F2"
    SUCCESS_GREEN = "#2E7D5B"
