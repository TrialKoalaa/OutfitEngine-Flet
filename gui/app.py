"""
gui/app.py — Jendela Utama Aplikasi OutfitEngine / Outfit Journey (Flet / Flutter).
Menghubungkan sidebar navigasi, pertukaran halaman, tema, dan status bar.
Desain: "Outfit Journey" — Warm Ivory Canvas & Modern Soft Pastel Aesthetic.
"""

from typing import Dict, Optional
import flet as ft

from models.user import User
from services.auth_service import AuthService
from services.data_manager import DataManager
from services.recommendation_engine import RecommendationEngine
from services.analytics_engine import AnalyticsEngine
from gui.theme import Theme, safe_update

from gui.pages.dashboard_page import DashboardPage
from gui.pages.criteria_page import CriteriaPage
from gui.pages.wardrobe_page import WardrobePage
from gui.pages.studio_page import StudioPage
from gui.pages.saved_outfits_page import SavedOutfitsPage
from gui.pages.analytics_page import AnalyticsPage
from gui.pages.login_page import LoginPage


class OutfitEngineApp:
    """Jendela Utama Aplikasi Desktop OutfitEngine berbasis Flet (Flutter)."""

    def __init__(self, page: Optional[ft.Page] = None) -> None:
        self.page = page

        # Inisialisasi Layanan Backend (Singleton per App)
        self.auth_service = AuthService()
        self.current_user: Optional[User] = None
        self.data_manager = DataManager()
        self.recommendation_engine = RecommendationEngine(self.data_manager)
        self.analytics_engine = AnalyticsEngine(self.data_manager)

        self.nav_buttons: Dict[str, ft.Container] = {}
        self.nav_texts: Dict[str, ft.Text] = {}
        self.nav_icons: Dict[str, ft.Icon] = {}
        self.pages: Dict[str, ft.Control] = {}
        self.current_page_name = "dashboard"

        if page is not None:
            self._setup_page(page)

    def _setup_page(self, page: ft.Page) -> None:
        self.page = page

        # Konfigurasi Window Flet
        page.title = "Outfit Journey — Plan light. Wear right. Travel smart."
        page.theme_mode = ft.ThemeMode.LIGHT
        page.bgcolor = Theme.BG_ROOT
        page.padding = 0

        # Ukuran Window
        page.window.width = 1260
        page.window.height = 800
        page.window.min_width = 1000
        page.window.min_height = 680

        saved_user = self.auth_service.get_saved_session_user()
        if saved_user is not None:
            self._enter_main_app(saved_user)
        else:
            self._show_login_screen()

    def _show_login_screen(self) -> None:
        """Menampilkan halaman login sebelum memasuki ruang kerja utama."""
        self.current_user = None
        if not self.page:
            return
        self.page.controls.clear()
        login_page = LoginPage(
            auth_service=self.auth_service,
            on_login_success=self._enter_main_app,
        )
        self.page.on_resized = lambda e: login_page.update_responsive(self.page.width or 1260)
        login_page.update_responsive(self.page.width or 1260)
        self.page.add(login_page)
        self.page.update()

    def _enter_main_app(self, user: User) -> None:
        """Memuat data lemari milik user dan merender ruang kerja utama."""
        self.current_user = user
        self.data_manager.set_user(user.user_id)

        self.nav_buttons.clear()
        self.nav_texts.clear()
        self.nav_icons.clear()
        self.pages.clear()

        sidebar = self._build_sidebar()
        self.content_container = ft.Container(
            expand=True,
            bgcolor=Theme.BG_ROOT,
        )
        status_bar = self._build_status_bar()
        self._build_pages()

        main_layout = ft.Column(
            expand=True,
            spacing=0,
            controls=[
                ft.Row(
                    expand=True,
                    spacing=0,
                    controls=[
                        sidebar,
                        ft.VerticalDivider(width=1, color=Theme.BORDER_SUBTLE),
                        self.content_container,
                    ]
                ),
                ft.Divider(height=1, color=Theme.BORDER_SUBTLE),
                status_bar,
            ]
        )

        if self.page:
            self.page.on_resized = None
            self.page.controls.clear()
            self.page.add(main_layout)

        # Buka Halaman Dashboard sebagai landing page
        self.show_page("dashboard")

    def _handle_logout(self) -> None:
        """Keluar dari akun aktif dan kembali ke layar login."""
        self.auth_service.logout()
        self._show_login_screen()

    def _build_sidebar(self) -> ft.Container:
        """Membangun navigasi samping (sidebar) bergaya Outfit Journey."""
        # Brand Header
        logo_lbl = ft.Row(
            spacing=8,
            vertical_alignment=ft.CrossAxisAlignment.CENTER,
            controls=[
                ft.Icon(ft.Icons.CHECKROOM_ROUNDED, size=22, color=Theme.ACCENT_PRIMARY),
                ft.Text(
                    "Outfit Journey",
                    size=18,
                    weight=ft.FontWeight.BOLD,
                    color=Theme.ACCENT_PRIMARY,
                ),
            ]
        )
        tagline_lbl = ft.Text(
            "Plan light. Wear right. Travel smart.",
            size=10,
            color=Theme.TEXT_MUTED,
        )

        brand_box = ft.Container(
            padding=ft.Padding.only(left=20, right=20, top=26, bottom=18),
            content=ft.Column(
                spacing=4,
                controls=[logo_lbl, tagline_lbl]
            )
        )

        # Tombol Navigasi Menu
        menus = [
            ("dashboard", "Dashboard & OOTD", ft.Icons.DASHBOARD_ROUNDED),
            ("wardrobe", "Wardrobe Lemari", ft.Icons.CHECKROOM_ROUNDED),
            ("studio", "Mix & Match Studio", ft.Icons.AUTO_AWESOME_ROUNDED),
            ("criteria", "Smart Recommender", ft.Icons.EXPLORE_ROUNDED),
            ("saved", "Koleksi Favorit", ft.Icons.FAVORITE_ROUNDED),
            ("analytics", "Analisis & Summary", ft.Icons.INSIGHTS_ROUNDED),
        ]

        menu_controls = []
        for page_key, label, icon_name in menus:
            icn = ft.Icon(icon_name, size=16, color=Theme.TEXT_MUTED)
            txt = ft.Text(
                label,
                size=12,
                weight=ft.FontWeight.W_500,
                color=Theme.TEXT_MUTED,
            )
            btn = ft.Container(
                content=ft.Row(
                    spacing=10,
                    controls=[icn, txt]
                ),
                height=42,
                border_radius=Theme.RADIUS_PILL,
                bgcolor="transparent",
                padding=ft.Padding.symmetric(horizontal=14),
                on_click=lambda e, k=page_key: self.show_page(k),
                animate=ft.Animation(160, ft.AnimationCurve.EASE_OUT),
                ink=True,
            )
            self.nav_buttons[page_key] = btn
            self.nav_texts[page_key] = txt
            self.nav_icons[page_key] = icn
            menu_controls.append(btn)

        # Profil User Aktif & Tombol Keluar di bawah sidebar
        user_name = self.current_user.full_name if self.current_user else "Pengguna"
        user_sub = (
            "Mode Demo / Tamu"
            if (self.current_user and self.current_user.is_guest)
            else f"@{self.current_user.username}" if self.current_user else ""
        )
        user_initials = self.current_user.initials if self.current_user else "U"

        profile_box = ft.Container(
            margin=ft.Margin.only(left=12, right=12, bottom=16),
            padding=10,
            border_radius=12,
            bgcolor=Theme.BG_CARD,
            border=Theme.subtle_border(1),
            content=ft.Column(
                spacing=8,
                controls=[
                    ft.Row(
                        spacing=10,
                        vertical_alignment=ft.CrossAxisAlignment.CENTER,
                        controls=[
                            ft.Container(
                                width=34,
                                height=34,
                                border_radius=17,
                                bgcolor=Theme.ACCENT_PRIMARY,
                                alignment=ft.Alignment.CENTER,
                                content=ft.Text(
                                    user_initials,
                                    size=12,
                                    weight=ft.FontWeight.BOLD,
                                    color=Theme.ACCENT_TEXT,
                                ),
                            ),
                            ft.Column(
                                spacing=1,
                                expand=True,
                                controls=[
                                    ft.Text(
                                        user_name,
                                        size=12,
                                        weight=ft.FontWeight.BOLD,
                                        color=Theme.TEXT_PRIMARY,
                                        max_lines=1,
                                        overflow=ft.TextOverflow.ELLIPSIS,
                                    ),
                                    ft.Text(
                                        user_sub,
                                        size=10,
                                        color=Theme.TEXT_MUTED,
                                        max_lines=1,
                                        overflow=ft.TextOverflow.ELLIPSIS,
                                    ),
                                ]
                            ),
                        ]
                    ),
                    ft.Container(
                        height=34,
                        border_radius=Theme.RADIUS_PILL,
                        bgcolor=Theme.BG_ROW,
                        alignment=ft.Alignment.CENTER,
                        on_click=lambda e: self._handle_logout(),
                        ink=True,
                        content=ft.Row(
                            alignment=ft.MainAxisAlignment.CENTER,
                            spacing=6,
                            controls=[
                                ft.Icon(ft.Icons.LOGOUT_ROUNDED, size=14, color=Theme.ACCENT_RUST),
                                ft.Text(
                                    "Keluar (Logout)",
                                    size=11,
                                    weight=ft.FontWeight.BOLD,
                                    color=Theme.ACCENT_RUST,
                                ),
                            ]
                        )
                    )
                ]
            )
        )

        sidebar_content = ft.Column(
            expand=True,
            alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
            controls=[
                ft.Column(
                    spacing=4,
                    controls=[
                        brand_box,
                        ft.Container(
                            padding=ft.Padding.symmetric(horizontal=12),
                            content=ft.Column(spacing=4, controls=menu_controls)
                        )
                    ]
                ),
                profile_box,
            ]
        )

        return ft.Container(
            width=240,
            bgcolor=Theme.BG_SIDEBAR,
            content=sidebar_content,
        )

    def _build_pages(self) -> None:
        """Inisialisasi semua halaman utama."""
        self.pages = {
            "dashboard": DashboardPage(
                data_manager=self.data_manager,
                recommendation_engine=self.recommendation_engine,
                analytics_engine=self.analytics_engine,
                app=self
            ),
            "wardrobe": WardrobePage(
                data_manager=self.data_manager,
                app=self
            ),
            "criteria": CriteriaPage(
                data_manager=self.data_manager,
                recommendation_engine=self.recommendation_engine,
                app=self
            ),
            "studio": StudioPage(
                data_manager=self.data_manager,
                recommendation_engine=self.recommendation_engine,
                app=self
            ),
            "saved": SavedOutfitsPage(
                data_manager=self.data_manager,
                app=self
            ),
            "analytics": AnalyticsPage(
                data_manager=self.data_manager,
                analytics_engine=self.analytics_engine,
                app=self
            ),
        }

    def _build_status_bar(self) -> ft.Container:
        """Status bar di bagian bawah jendela aplikasi."""
        self.status_lbl = ft.Text(
            "Memuat status katalog...",
            size=11,
            color=Theme.TEXT_MUTED,
        )
        version_lbl = ft.Text(
            "Outfit Journey • Soft Pastel Edition",
            size=11,
            weight=ft.FontWeight.BOLD,
            color=Theme.ACCENT_PRIMARY,
        )

        return ft.Container(
            height=32,
            bgcolor=Theme.BG_SIDEBAR,
            padding=ft.Padding.symmetric(horizontal=18),
            content=ft.Row(
                alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                vertical_alignment=ft.CrossAxisAlignment.CENTER,
                controls=[
                    self.status_lbl,
                    version_lbl,
                ]
            )
        )

    def show_page(self, page_name: str) -> None:
        """Beralih ke halaman tertentu dan memperbarui sorotan navigasi."""
        if page_name not in self.pages:
            return

        self.current_page_name = page_name
        page_widget = self.pages[page_name]
        self.content_container.content = page_widget

        # Update visual tombol sidebar aktif (Slate Navy Pill Highlight)
        for k, btn in self.nav_buttons.items():
            txt = self.nav_texts.get(k)
            icn = self.nav_icons.get(k)
            if k == page_name:
                btn.bgcolor = Theme.ACCENT_PRIMARY
                if txt:
                    txt.color = Theme.ACCENT_TEXT
                    txt.weight = ft.FontWeight.BOLD
                if icn:
                    icn.color = Theme.ACCENT_TEXT
            else:
                btn.bgcolor = "transparent"
                if txt:
                    txt.color = Theme.TEXT_MUTED
                    txt.weight = ft.FontWeight.W_500
                if icn:
                    icn.color = Theme.TEXT_MUTED

        if hasattr(page_widget, "refresh"):
            page_widget.refresh()

        self._update_status_bar()

        if self.page:
            self.page.update()

    def _update_status_bar(self) -> None:
        """Memperbarui teks informasi di status bar."""
        summary = self.analytics_engine.get_wardrobe_summary()
        total_items = summary.get("total_items", 0)
        saved = len(self.data_manager.load_saved_outfits())
        utilization = summary.get("utilization_rate", 0)

        text = (
            f"Katalog Lemari: {total_items} Busana  |  "
            f"Utilisasi Koleksi: {utilization}%  |  "
            f"❤️ Favorit: {saved}"
        )
        self.status_lbl.value = text

    def refresh_status_bar(self) -> None:
        """Memperbarui teks status bar dan langsung merender perubahan ke UI."""
        if hasattr(self, "status_lbl"):
            self._update_status_bar()
            safe_update(self.status_lbl)

    def mainloop(self) -> None:
        """Menjalankan loop aplikasi Flet."""
        ft.run(lambda page: self._setup_page(page))

    @classmethod
    def run(cls) -> None:
        """Entry point alternatif."""
        app = cls()
        app.mainloop()
