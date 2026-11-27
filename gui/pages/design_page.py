"""
gui/pages/design_page.py — Halaman Showcase Desain UI/UX (Figcraft & Figma) di Flet.
Menampilkan pratinjau kanvas desain, token warna, hierarki komponen, dan akses berkas master .fig/.figcraft.
Menggunakan Tema Studio Earth Tone & Sand Gold.
"""

import os
import sys
import subprocess
import webbrowser
from typing import Dict, Any, Optional
import flet as ft

from gui.theme import Theme, safe_update, get_page
from gui.components.image_helper import resolve_image_path


class DesignPage(ft.Container):
    """Halaman interaktif untuk memamerkan dan menginspeksi desain UI/UX hasil integrasi Figcraft."""

    VIEWS = {
        "overview": {
            "title": "🖼️ Kanvas Lengkap (Full UI Overview)",
            "file": "design/full_ui_overview.png",
            "tag": "Master Overview",
            "desc": "Tampilan komprehensif seluruh kanvas kerja: Layar Rekomendasi Kriteria, Mix & Match Studio, Katalog Lemari, dan Design System Tokens.",
            "components": [
                "3 Layar Utama Aplikasi Desktop (1200x750)",
                "1 Frame Design System & Color Swatches (1200x620)",
                "Sidebar navigasi konsisten dengan status menu aktif",
                "Palet warna terintegrasi: Earth Tone & Sand Gold"
            ]
        },
        "criteria": {
            "title": "🎯 Layar 1 — Rekomendasi Berbasis Kriteria",
            "file": "design/screen1_criteria.png",
            "tag": "Fitur Unggulan",
            "desc": "Mesin peracik OOTD cerdas berbasis 5 kombinasi parameter gaya dengan hasil rekomendasi instan dan skor kesesuaian.",
            "components": [
                "Interactive Tag Chips (Agenda, Vibe, Warna, Outer, Suhu)",
                "Tombol CTA Utama: ⚡ RACIK REKOMENDASI TERBAIK",
                "Kartu Hasil Rekomendasi dengan skor ⭐ 98% Match",
                "4 Slot Rincian Pakaian: Outer, Atasan, Bawahan, Sepatu",
                "Aksi Cepat: Simpan Favorit, Edit di Studio, Pakai Hari Ini"
            ]
        },
        "studio": {
            "title": "🪄 Layar 2 — Mix & Match Studio",
            "file": "design/screen2_studio.png",
            "tag": "Studio Interaktif",
            "desc": "Studio kreasi busana manual dengan 4 slot pakaian geser, pengukur harmoni gaya live, dan analisis palet warna aktif.",
            "components": [
                "4 Carousel Slot Pakaian dengan tombol geser ◀ dan ▶",
                "Gauge Skor Harmoni Gaya Real-Time (96% Serasi)",
                "Analisis Estetika: Kesesuaian Warna, Gaya, dan Lapisan Suhu",
                "Color Dots: 4 titik komposisi warna OOTD aktif",
                "Tombol Aksi: Jadikan OOTD Hari Ini, Simpan, Acak (Shuffle)"
            ]
        },
        "wardrobe": {
            "title": "👗 Layar 3 — Katalog Lemari Pakaian",
            "file": "design/screen3_wardrobe.png",
            "tag": "Katalog Kurasi",
            "desc": "Pusat inventaris koleksi pakaian dengan pencarian cerdas, filter kategori, dan kartu pakaian estetik berindikator frekuensi pakai.",
            "components": [
                "Bar Kontrol: Input Cari Cepat & Tombol + Tambah Busana",
                "Kapsul Filter Kategori: Semua, Atasan, Bawahan, Outer, Sepatu",
                "Grid 6 Kartu Pakaian Responsif (3x2)",
                "Badge Kategori, Gaya Vibe, dan Badge MVP Paling Sering Dipakai",
                "Spesifikasi bahan, warna, dan riwayat pemakaian"
            ]
        },
        "tokens": {
            "title": "🎨 Frame 4 — Design System & Tokens",
            "file": "design/design_system.png",
            "tag": "Design Tokens",
            "desc": "Standar panduan desain terpusat yang mengatur palet warna, skala tipografi, dan pustaka komponen primitif antarmuka.",
            "components": [
                "Color Tokens: Deep Espresso, Warm Mocha, Charcoal, Sand Gold, Terracotta, Sage",
                "Typography Hierarchy: Display 22px, Title 18px, Body 14px, Caption 11px",
                "Primitive Chips: Tag Pill Seleksi Tunggal (Active / Inactive)",
                "Button Hierarchy: Primary, Secondary, Outline Accent, Success, Danger",
                "Indicator Banners: Score Badge, Category Tag, Style Pill"
            ]
        }
    }

    def __init__(self, app=None, **kwargs) -> None:
        self.app = app
        self.active_view = "overview"
        self.tab_buttons: Dict[str, ft.Container] = {}

        super().__init__(
            expand=True,
            padding=ft.Padding.only(left=20, right=20, top=16, bottom=16),
            **kwargs
        )
        self._build_ui()

    def _build_ui(self) -> None:
        # ── 1. HEADER HALAMAN ──
        header = ft.Row(
            alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
            vertical_alignment=ft.CrossAxisAlignment.CENTER,
            controls=[
                ft.Column(
                    spacing=2,
                    controls=[
                        ft.Text(
                            "🎨 Showcase Desain UI/UX (Figcraft & Figma)",
                            size=20,
                            weight=ft.FontWeight.BOLD,
                            color=Theme.TEXT_PRIMARY,
                        ),
                        ft.Text(
                            "Kanvas desain terstruktur, design tokens, dan pratinjau antarmuka OutfitEngine.",
                            size=12,
                            color=Theme.TEXT_MUTED,
                        ),
                    ]
                ),
                ft.Row(
                    spacing=8,
                    controls=[
                        ft.Container(
                            content=ft.Row(
                                spacing=4,
                                controls=[
                                    ft.Icon(ft.Icons.FOLDER_OPEN, size=15, color=Theme.ACCENT_PRIMARY),
                                    ft.Text("Buka Folder Desain", size=11, weight=ft.FontWeight.BOLD, color=Theme.ACCENT_PRIMARY),
                                ]
                            ),
                            border=Theme.gold_border(1),
                            bgcolor=Theme.BG_CARD,
                            border_radius=8,
                            padding=ft.Padding.symmetric(horizontal=12, vertical=8),
                            on_click=lambda e: self._open_design_folder(),
                            ink=True,
                        ),
                        ft.Container(
                            content=ft.Row(
                                spacing=4,
                                controls=[
                                    ft.Icon(ft.Icons.OPEN_IN_NEW, size=15, color=Theme.ACCENT_TEXT),
                                    ft.Text("Import ke Figma", size=11, weight=ft.FontWeight.BOLD, color=Theme.ACCENT_TEXT),
                                ]
                            ),
                            bgcolor=Theme.ACCENT_PRIMARY,
                            border_radius=8,
                            padding=ft.Padding.symmetric(horizontal=12, vertical=8),
                            on_click=lambda e: self._open_figma_web(),
                            ink=True,
                        ),
                    ]
                )
            ]
        )

        # ── 2. TAB BUTTONS ──
        tab_defs = [
            ("overview", "🖼️ Semua Layar"),
            ("criteria", "🎯 Cari Kriteria"),
            ("studio", "🪄 Mix & Match"),
            ("wardrobe", "👗 Katalog Lemari"),
            ("tokens", "🎨 Design System"),
        ]

        tab_controls = []
        for key, label in tab_defs:
            is_active = (key == self.active_view)
            btn = ft.Container(
                content=ft.Text(
                    label,
                    size=12,
                    weight=ft.FontWeight.BOLD if is_active else ft.FontWeight.NORMAL,
                    color=Theme.ACCENT_TEXT if is_active else Theme.TEXT_MUTED,
                ),
                padding=ft.Padding.symmetric(horizontal=14, vertical=8),
                border_radius=16,
                bgcolor=Theme.ACCENT_PRIMARY if is_active else Theme.BG_ROW,
                border=Theme.gold_border(1) if is_active else Theme.subtle_border(1),
                on_click=lambda e, k=key: self._switch_view(k),
                ink=True,
            )
            self.tab_buttons[key] = btn
            tab_controls.append(btn)

        tab_bar = ft.Row(spacing=8, controls=tab_controls)

        # ── 3. AREA KONTEN VIEW AKTIF ──
        self.view_container = ft.Column(spacing=12)

        content_box = ft.Container(
            expand=True,
            bgcolor=Theme.BG_CARD,
            border_radius=12,
            border=Theme.subtle_border(1),
            padding=16,
            content=ft.Column(
                scroll=ft.ScrollMode.AUTO,
                spacing=14,
                controls=[
                    tab_bar,
                    self.view_container,
                ]
            )
        )

        self.content = ft.Column(
            expand=True,
            spacing=14,
            controls=[
                header,
                content_box,
            ]
        )
        self._render_active_view()

    def _switch_view(self, key: str) -> None:
        self.active_view = key
        for k, btn in self.tab_buttons.items():
            is_active = (k == self.active_view)
            btn.bgcolor = Theme.ACCENT_PRIMARY if is_active else Theme.BG_ROW
            btn.border = Theme.gold_border(1) if is_active else Theme.subtle_border(1)
            btn.content.weight = ft.FontWeight.BOLD if is_active else ft.FontWeight.NORMAL
            btn.content.color = Theme.ACCENT_TEXT if is_active else Theme.TEXT_MUTED

        self._render_active_view()
        safe_update(self)

    def _render_active_view(self) -> None:
        self.view_container.controls.clear()
        view_data = self.VIEWS[self.active_view]

        # Header Info
        info_row = ft.Row(
            alignment=ft.MainAxisAlignment.START,
            vertical_alignment=ft.CrossAxisAlignment.CENTER,
            spacing=10,
            controls=[
                ft.Text(view_data["title"], size=16, weight=ft.FontWeight.BOLD, color=Theme.TEXT_PRIMARY),
                ft.Container(
                    content=ft.Text(view_data["tag"], size=10, weight=ft.FontWeight.BOLD, color=Theme.ACCENT_PRIMARY),
                    bgcolor=Theme.BG_ROW,
                    border_radius=6,
                    padding=ft.Padding.symmetric(horizontal=8, vertical=4),
                ),
            ]
        )

        # Deskripsi
        desc_txt = ft.Text(view_data["desc"], size=12, color=Theme.TEXT_MUTED)

        # Gambar Preview
        file_path = view_data["file"]
        resolved = resolve_image_path(file_path)

        if resolved and os.path.exists(resolved):
            img_control = ft.Container(
                bgcolor=Theme.BG_ROOT,
                border_radius=10,
                border=Theme.accent_border(1),
                padding=10,
                alignment=ft.Alignment.CENTER,
                content=ft.Image(
                    src=resolved,
                    fit=ft.BoxFit.CONTAIN,
                    border_radius=8,
                )
            )
        else:
            img_control = ft.Container(
                bgcolor=Theme.BG_ROOT,
                border_radius=10,
                border=Theme.subtle_border(1),
                padding=40,
                alignment=ft.Alignment.CENTER,
                content=ft.Text(
                    f"Gambar desain belum ditemukan di: {file_path}",
                    size=12,
                    color=Theme.TEXT_MUTED,
                )
            )

        # Checklist Komponen
        comp_items = []
        for c in view_data["components"]:
            comp_items.append(
                ft.Row(
                    spacing=6,
                    controls=[
                        ft.Icon(ft.Icons.CHECK_CIRCLE, size=14, color=Theme.ACCENT_PRIMARY),
                        ft.Text(c, size=11, color=Theme.TEXT_PRIMARY),
                    ]
                )
            )

        checklist_box = ft.Container(
            bgcolor=Theme.BG_ROW,
            border_radius=10,
            padding=12,
            content=ft.Column(
                spacing=6,
                controls=[
                    ft.Text("Komponen & Spesifikasi Utama:", size=12, weight=ft.FontWeight.BOLD, color=Theme.ACCENT_PRIMARY),
                    *comp_items
                ]
            )
        )

        self.view_container.controls.extend([
            info_row,
            desc_txt,
            img_control,
            checklist_box,
        ])

    def _open_design_folder(self) -> None:
        folder = os.path.abspath("design")
        try:
            if sys.platform == "win32":
                os.startfile(folder)
            elif sys.platform == "darwin":
                subprocess.run(["open", folder])
            else:
                subprocess.run(["xdg-open", folder])
        except Exception as e:
            print(f"[Warning] Gagal membuka folder desain: {e}")

    def _open_figma_web(self) -> None:
        webbrowser.open("https://www.figma.com/files")

    def refresh(self) -> None:
        self._render_active_view()
