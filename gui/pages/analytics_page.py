"""
gui/pages/analytics_page.py — Halaman Analisis Statistik Lemari & Riwayat Pemakaian di Flet.
Desain: "Outfit Journey" — Warm Ivory Canvas & Soft Pastel Aesthetic.
"""

from typing import List
import flet as ft

from services.data_manager import DataManager
from services.analytics_engine import AnalyticsEngine
from models import ClothingItem
from gui.theme import Theme, safe_update


class AnalyticsPage(ft.Container):
    """Halaman visualisasi data dan statistik pemakaian pakaian."""

    def __init__(
        self,
        data_manager: DataManager,
        analytics_engine: AnalyticsEngine,
        app=None,
        **kwargs
    ) -> None:
        self.data_manager = data_manager
        self.analytics_engine = analytics_engine
        self.app = app

        super().__init__(
            expand=True,
            padding=ft.Padding.only(left=20, right=20, top=16, bottom=16),
            **kwargs
        )
        self._build_ui()
        self.refresh()

    def _build_ui(self) -> None:
        header = ft.Row(
            alignment=ft.MainAxisAlignment.START,
            controls=[
                ft.Text(
                    "📊 Analisis Koleksi & Riwayat Gaya",
                    size=22,
                    weight=ft.FontWeight.BOLD,
                    color=Theme.TEXT_PRIMARY,
                ),
            ]
        )

        # ── 1. UTILISASI KOLEKSI ──
        self.lbl_util_rate = ft.Text("0%", size=36, weight=ft.FontWeight.BOLD, color=Theme.ACCENT_PRIMARY)
        self.progress_util = ft.ProgressBar(value=0.0, height=10, border_radius=5, color=Theme.ACCENT_PRIMARY, bgcolor=Theme.BG_ROW)
        card_util = ft.Container(
            expand=True,
            bgcolor=Theme.BG_CARD,
            border_radius=12,
            border=Theme.subtle_border(1),
            padding=16,
            content=ft.Column(
                spacing=8,
                controls=[
                    ft.Text("📈 Efisiensi & Utilisasi Pakaian", size=15, weight=ft.FontWeight.BOLD, color=Theme.TEXT_PRIMARY),
                    self.lbl_util_rate,
                    self.progress_util,
                    ft.Text("Persentase pakaian di lemari yang sudah pernah dipakai.", size=11, color=Theme.TEXT_MUTED),
                ]
            )
        )

        # ── 2. DISTRIBUSI WARNA TERBANYAK ──
        self.color_bars_container = ft.Column(spacing=6)
        card_colors = ft.Container(
            expand=True,
            bgcolor=Theme.BG_CARD,
            border_radius=12,
            border=Theme.subtle_border(1),
            padding=16,
            content=ft.Column(
                spacing=8,
                controls=[
                    ft.Text("🎨 Palet Warna Koleksi Lemari", size=15, weight=ft.FontWeight.BOLD, color=Theme.TEXT_PRIMARY),
                    self.color_bars_container,
                ]
            )
        )

        top_row = ft.Row(
            spacing=16,
            vertical_alignment=ft.CrossAxisAlignment.START,
            controls=[
                card_util,
                card_colors,
            ]
        )

        # ── 3. PAKAIAN PALING SERING DIPAKAI (MVP) ──
        self.top_items_container = ft.Column(spacing=6)
        card_top = ft.Container(
            expand=True,
            bgcolor=Theme.BG_CARD,
            border_radius=12,
            border=Theme.subtle_border(1),
            padding=16,
            content=ft.Column(
                spacing=8,
                controls=[
                    ft.Text("⭐ Paling Sering Dipakai (MVP)", size=15, weight=ft.FontWeight.BOLD, color=Theme.TEXT_PRIMARY),
                    self.top_items_container,
                ]
            )
        )

        # ── 4. PAKAIAN TERLUPAKAN ──
        self.forgotten_items_container = ft.Column(spacing=6)
        card_forgotten = ft.Container(
            expand=True,
            bgcolor=Theme.BG_CARD,
            border_radius=12,
            border=Theme.subtle_border(1),
            padding=16,
            content=ft.Column(
                spacing=8,
                controls=[
                    ft.Text("💤 Pakaian Terlupakan (>30 Hari)", size=15, weight=ft.FontWeight.BOLD, color=Theme.TEXT_PRIMARY),
                    self.forgotten_items_container,
                ]
            )
        )

        mid_row = ft.Row(
            spacing=16,
            vertical_alignment=ft.CrossAxisAlignment.START,
            controls=[
                card_top,
                card_forgotten,
            ]
        )

        # ── 5. RIWAYAT OOTD TERAKHIR ──
        self.history_container = ft.Column(spacing=6)
        card_history = ft.Container(
            bgcolor=Theme.BG_CARD,
            border_radius=12,
            border=Theme.subtle_border(1),
            padding=16,
            content=ft.Column(
                spacing=8,
                controls=[
                    ft.Text("📅 Riwayat OOTD Terakhir", size=15, weight=ft.FontWeight.BOLD, color=Theme.TEXT_PRIMARY),
                    self.history_container,
                ]
            )
        )

        # Seluruh konten analytics scrollable
        self.content = ft.Column(
            scroll=ft.ScrollMode.AUTO,
            spacing=16,
            controls=[
                header,
                top_row,
                mid_row,
                card_history,
            ]
        )

    def refresh(self) -> None:
        summary = self.analytics_engine.get_wardrobe_summary()

        rate = summary["utilization_rate"]
        self.lbl_util_rate.value = f"{rate}%"
        self.progress_util.value = rate / 100.0

        # Update Distribusi Warna
        self.color_bars_container.controls.clear()
        color_counts = summary["color_counts"]
        total_items = max(1, summary["total_items"])

        if not color_counts:
            self.color_bars_container.controls.append(
                ft.Text("Belum ada data warna pakaian.", size=11, color=Theme.TEXT_MUTED)
            )
        else:
            for color, count in color_counts.items():
                pct = count / total_items
                row = ft.Row(
                    vertical_alignment=ft.CrossAxisAlignment.CENTER,
                    spacing=8,
                    controls=[
                        ft.Text(color, width=90, size=11, color=Theme.TEXT_PRIMARY),
                        ft.ProgressBar(value=pct, height=8, border_radius=4, color=Theme.ACCENT_PRIMARY, bgcolor=Theme.BG_ROW, expand=True),
                        ft.Text(f"{count} baju ({round(pct * 100)}%)", width=80, size=10, color=Theme.TEXT_MUTED, text_align=ft.TextAlign.RIGHT),
                    ]
                )
                self.color_bars_container.controls.append(row)

        # Update Paling Sering Dipakai (MVP)
        self.top_items_container.controls.clear()
        top_worn: List[ClothingItem] = summary["top_worn"]
        if not top_worn:
            self.top_items_container.controls.append(
                ft.Text("Belum ada riwayat pemakaian.", size=11, color=Theme.TEXT_MUTED)
            )
        else:
            for item in top_worn:
                row = ft.Container(
                    bgcolor=Theme.BG_ROW,
                    border_radius=6,
                    padding=ft.Padding.symmetric(horizontal=10, vertical=6),
                    content=ft.Row(
                        alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                        controls=[
                            ft.Text(
                                f"{item.icon} {item.name}",
                                size=11,
                                weight=ft.FontWeight.BOLD,
                                color=Theme.TEXT_PRIMARY,
                                expand=True,
                                max_lines=1,
                                overflow=ft.TextOverflow.ELLIPSIS,
                            ),
                            ft.Text(f"{item.times_worn}x dipakai", size=11, color=Theme.ACCENT_PRIMARY),
                        ]
                    )
                )
                self.top_items_container.controls.append(row)

        # Update Pakaian Terlupakan
        self.forgotten_items_container.controls.clear()
        forgotten: List[ClothingItem] = summary["forgotten_items"]
        if not forgotten:
            self.forgotten_items_container.controls.append(
                ft.Text("Bagus! Tidak ada pakaian yang terabaikan.", size=11, color=Theme.ACCENT_SAGE)
            )
        else:
            for item in forgotten:
                days_txt = "Belum dipakai" if item.times_worn == 0 else f"{item.days_since_worn()} hari lalu"
                row = ft.Container(
                    bgcolor=Theme.BG_ROW,
                    border_radius=6,
                    padding=ft.Padding.symmetric(horizontal=10, vertical=6),
                    content=ft.Row(
                        alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                        controls=[
                            ft.Text(
                                f"{item.icon} {item.name}",
                                size=11,
                                color=Theme.TEXT_PRIMARY,
                                expand=True,
                                max_lines=1,
                                overflow=ft.TextOverflow.ELLIPSIS,
                            ),
                            ft.Text(days_txt, size=11, color=Theme.ACCENT_TERRACOTTA),
                        ]
                    )
                )
                self.forgotten_items_container.controls.append(row)

        # Update Riwayat Pemakaian
        self.history_container.controls.clear()
        history = self.data_manager.load_history()
        if not history:
            self.history_container.controls.append(
                ft.Text("Belum ada log riwayat pemakaian. Gunakan tombol 'Pakai Hari Ini' di Rekomendasi Kriteria!", size=11, color=Theme.TEXT_MUTED)
            )
        else:
            for log in reversed(history[-5:]):
                desc_text = f"• Setelan: {log.get('outfit_name')} | Atasan: {log.get('top', {}).get('name')} | Celana: {log.get('bottom', {}).get('name')}"
                if log.get("outer"):
                    desc_text += f" | Outer: {log.get('outer', {}).get('name')}"

                h_row = ft.Container(
                    bgcolor=Theme.BG_ROW,
                    border_radius=8,
                    padding=10,
                    content=ft.Column(
                        spacing=2,
                        controls=[
                            ft.Text(f"📅 {log.get('date')}", size=11, weight=ft.FontWeight.BOLD, color=Theme.ACCENT_PRIMARY),
                            ft.Text(desc_text, size=11, color=Theme.TEXT_MUTED),
                        ]
                    )
                )
                self.history_container.controls.append(h_row)

        safe_update(self)
