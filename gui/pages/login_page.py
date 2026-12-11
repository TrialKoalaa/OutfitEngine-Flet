"""
gui/pages/login_page.py — Halaman Autentikasi Desktop berkonsep Editorial Split-Screen (Konsep B).
Panel kiri: Deep Navy (#1B263B) fashion-travel showcase (tersembunyi jika lebar < 900px).
Panel kanan: Warm Alabaster (#F7F5F0) ruang kerja Login, Register 2-kolom, & Mode Tamu.
"""

from typing import Callable, List
import flet as ft

from models.user import User
from services.auth_service import AuthService
from gui.theme import LoginTheme, safe_update


class LoginPage(ft.Container):
    """Halaman autentikasi Editorial Split-Screen sebelum memasuki ruang kerja utama."""

    def __init__(
        self,
        auth_service: AuthService,
        on_login_success: Callable[[User], None],
        **kwargs
    ) -> None:
        self.auth_service: AuthService = auth_service
        self.on_login_success: Callable[[User], None] = on_login_success
        self.mode: str = "login"  # "login" | "register"

        super().__init__(
            expand=True,
            bgcolor=LoginTheme.WARM_CANVAS,
            padding=0,
            **kwargs
        )
        self._build_ui()

    def _labeled_input(
        self,
        label: str,
        field: ft.TextField,
    ) -> ft.Column:
        """Membungkus label eksplisit di atas TextField dengan lebar 100%."""
        return ft.Column(
            spacing=5,
            expand=True,
            horizontal_alignment=ft.CrossAxisAlignment.STRETCH,
            controls=[
                ft.Text(label, size=12, weight=ft.FontWeight.W_600, color=LoginTheme.INK_PRIMARY),
                field,
            ],
        )

    def _build_editorial_panel(self) -> ft.Container:
        """Panel kiri (52%) bernuansa Deep Navy & Cognac fashion-travel."""
        brand_row = ft.Row(
            spacing=10,
            vertical_alignment=ft.CrossAxisAlignment.CENTER,
            controls=[
                ft.Container(
                    width=36,
                    height=36,
                    border_radius=18,
                    bgcolor=LoginTheme.WARM_CANVAS,
                    alignment=ft.Alignment.CENTER,
                    content=ft.Icon(ft.Icons.CHECKROOM_ROUNDED, size=18, color=LoginTheme.NAVY_PRIMARY),
                ),
                ft.Text(
                    "Outfit Journey",
                    size=18,
                    weight=ft.FontWeight.BOLD,
                    color="#FFFFFF",
                ),
            ],
        )

        tagline = ft.Text(
            "Plan light. Wear right. Travel smart.",
            size=16,
            italic=True,
            weight=ft.FontWeight.W_500,
            color=LoginTheme.COGNAC_LIGHT,
        )

        # Showcase ilustrasi abstrak Capsule Wardrobe & Smart Travel
        left_illustration = ft.Container(
            width=142,
            height=142,
            border_radius=14,
            bgcolor="#EFECE6",
            alignment=ft.Alignment.CENTER,
            content=ft.Column(
                alignment=ft.MainAxisAlignment.CENTER,
                horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                spacing=8,
                controls=[
                    ft.Icon(ft.Icons.CHECKROOM_ROUNDED, size=46, color=LoginTheme.NAVY_PRIMARY),
                    ft.Container(width=56, height=3, border_radius=2, bgcolor=LoginTheme.COGNAC),
                    ft.Text("72 BUSANA", size=10.5, weight=ft.FontWeight.BOLD, color=LoginTheme.INK_SECONDARY),
                ],
            ),
        )

        highlight_cards = ft.Column(
            expand=True,
            spacing=10,
            horizontal_alignment=ft.CrossAxisAlignment.STRETCH,
            controls=[
                ft.Container(
                    border_radius=10,
                    bgcolor=LoginTheme.NAVY_PRIMARY,
                    border=ft.Border.all(1, "#3B4D70"),
                    padding=ft.Padding.symmetric(horizontal=14, vertical=12),
                    content=ft.Column(
                        spacing=2,
                        controls=[
                            ft.Text("CAPSULE READY", size=9.5, weight=ft.FontWeight.BOLD, color=LoginTheme.COGNAC_LIGHT),
                            ft.Text("Ringkas di Koper", size=13.5, weight=ft.FontWeight.W_600, color="#FFFFFF"),
                            ft.Text("Kombinasi efisien untuk tiap agenda", size=10.5, color="#9FB0C8"),
                        ],
                    ),
                ),
                ft.Container(
                    border_radius=10,
                    bgcolor=LoginTheme.COGNAC,
                    padding=ft.Padding.symmetric(horizontal=14, vertical=12),
                    content=ft.Column(
                        spacing=2,
                        controls=[
                            ft.Text("SMART TRAVEL", size=9.5, weight=ft.FontWeight.BOLD, color=LoginTheme.NAVY_PRIMARY),
                            ft.Text("Tepat di Setiap Cuaca", size=13.5, weight=ft.FontWeight.W_600, color="#FFFFFF"),
                            ft.Text("Adaptif suhu ruangan AC & luar ruang", size=10.5, color="#F7EFE7"),
                        ],
                    ),
                ),
            ],
        )

        showcase_box = ft.Container(
            border_radius=16,
            bgcolor=LoginTheme.NAVY_SECONDARY,
            border=ft.Border.all(1, LoginTheme.NAVY_BORDER),
            padding=18,
            content=ft.Row(
                spacing=16,
                vertical_alignment=ft.CrossAxisAlignment.CENTER,
                controls=[left_illustration, highlight_cards],
            ),
        )

        # Highlight 3 Fitur Utama (mengisi area tengah-bawah agar proporsional)
        def feature_row(icon_data, title: str, desc: str) -> ft.Container:
            return ft.Container(
                border_radius=12,
                bgcolor="#202D44",
                border=ft.Border.all(1, "#2F405F"),
                padding=ft.Padding.symmetric(horizontal=14, vertical=10),
                content=ft.Row(
                    spacing=12,
                    vertical_alignment=ft.CrossAxisAlignment.CENTER,
                    controls=[
                        ft.Container(
                            width=34,
                            height=34,
                            border_radius=10,
                            bgcolor=LoginTheme.NAVY_PRIMARY,
                            alignment=ft.Alignment.CENTER,
                            content=ft.Icon(icon_data, size=17, color=LoginTheme.COGNAC_LIGHT),
                        ),
                        ft.Column(
                            spacing=2,
                            expand=True,
                            controls=[
                                ft.Text(title, size=12, weight=ft.FontWeight.W_600, color="#FFFFFF"),
                                ft.Text(desc, size=10.5, color="#9FB0C8"),
                            ],
                        ),
                    ],
                ),
            )

        feature_list = ft.Column(
            spacing=8,
            horizontal_alignment=ft.CrossAxisAlignment.STRETCH,
            controls=[
                feature_row(
                    ft.Icons.AUTO_AWESOME_ROUNDED,
                    "Rekomendasi Cerdas 4 Pilar",
                    "Menilai kesesuaian acara, palet warna, suhu, & harmoni estetika.",
                ),
                feature_row(
                    ft.Icons.PALETTE_OUTLINED,
                    "Studio Manekin Mix & Match",
                    "Eksperimen padu-padan visual dan lihat skor gaya secara real-time.",
                ),
                feature_row(
                    ft.Icons.INSIGHTS_ROUNDED,
                    "Rotasi & Analitik Lemari",
                    "Pantau frekuensi pemakaian agar seluruh koleksi baju termanfaatkan.",
                ),
            ],
        )

        bottom_copy = ft.Column(
            spacing=6,
            controls=[
                ft.Text(
                    "Kemas lebih ringan,\ntampil siap di setiap destinasi.",
                    size=21,
                    weight=ft.FontWeight.BOLD,
                    color="#FFFFFF",
                ),
                ft.Text(
                    "Pendamping perjalanan desktop untuk mengatur lemari dan rekomendasi OOTD Anda secara terstruktur.",
                    size=11.5,
                    color="#9FB0C8",
                ),
            ],
        )

        return ft.Container(
            expand=52,
            margin=ft.Margin.only(left=18, top=18, bottom=18, right=6),
            border_radius=20,
            bgcolor=LoginTheme.NAVY_PRIMARY,
            padding=30,
            content=ft.Column(
                expand=True,
                alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                horizontal_alignment=ft.CrossAxisAlignment.STRETCH,
                controls=[
                    ft.Column(spacing=8, controls=[brand_row, tagline]),
                    ft.Column(
                        spacing=14,
                        horizontal_alignment=ft.CrossAxisAlignment.STRETCH,
                        controls=[showcase_box, feature_list],
                    ),
                    bottom_copy,
                ],
            ),
        )

    def _build_ui(self) -> None:
        self.editorial_panel = self._build_editorial_panel()

        # Compact brand header (muncul otomatis saat lebar < 900px)
        self.compact_brand = ft.Row(
            visible=False,
            spacing=8,
            alignment=ft.MainAxisAlignment.CENTER,
            controls=[
                ft.Container(
                    width=32,
                    height=32,
                    border_radius=16,
                    bgcolor=LoginTheme.NAVY_PRIMARY,
                    alignment=ft.Alignment.CENTER,
                    content=ft.Icon(ft.Icons.CHECKROOM_ROUNDED, size=16, color="#FFFFFF"),
                ),
                ft.Text("Outfit Journey", size=17, weight=ft.FontWeight.BOLD, color=LoginTheme.NAVY_PRIMARY),
            ],
        )

        # Zona 1: Orientasi & Segmented Tab
        self.greeting_title = ft.Text(
            "Selamat Datang Kembali",
            size=24,
            weight=ft.FontWeight.BOLD,
            color=LoginTheme.INK_PRIMARY,
        )
        self.greeting_sub = ft.Text(
            "Masuk untuk membuka lemari dan rekomendasi gaya Anda.",
            size=12,
            color=LoginTheme.INK_SECONDARY,
        )

        self.tab_login_btn = ft.Container(
            expand=True,
            height=36,
            border_radius=8,
            alignment=ft.Alignment.CENTER,
            on_click=lambda e: self._switch_mode("login"),
            ink=True,
        )
        self.tab_reg_btn = ft.Container(
            expand=True,
            height=36,
            border_radius=8,
            alignment=ft.Alignment.CENTER,
            on_click=lambda e: self._switch_mode("register"),
            ink=True,
        )
        tab_bar = ft.Container(
            bgcolor=LoginTheme.TAB_TRACK,
            border_radius=11,
            padding=4,
            content=ft.Row(spacing=4, controls=[self.tab_login_btn, self.tab_reg_btn]),
        )

        # Error Banner
        self.error_text = ft.Text("", size=11.5, color=LoginTheme.ERROR_RED, weight=ft.FontWeight.W_500)
        self.error_box = ft.Container(
            visible=False,
            bgcolor=LoginTheme.ERROR_BG,
            border=ft.Border.all(1, LoginTheme.ERROR_RED),
            border_radius=10,
            padding=ft.Padding.symmetric(horizontal=12, vertical=8),
            content=ft.Row(
                spacing=8,
                controls=[
                    ft.Icon(ft.Icons.ERROR_OUTLINE, size=16, color=LoginTheme.ERROR_RED),
                    ft.Container(expand=True, content=self.error_text),
                ],
            ),
        )

        # ── FORM LOGIN ──
        self.login_user_field = ft.TextField(
            hint_text="Contoh: admin",
            bgcolor=LoginTheme.SURFACE_WHITE,
            color=LoginTheme.INK_PRIMARY,
            border_color=LoginTheme.BORDER_IDLE,
            focused_border_color=LoginTheme.NAVY_PRIMARY,
            border_radius=10,
            height=46,
            text_size=13,
            prefix_icon=ft.Icons.PERSON_OUTLINE,
            content_padding=ft.Padding.symmetric(horizontal=12, vertical=10),
            on_change=lambda e: self._clear_error_live(),
            on_submit=lambda e: self._handle_login(),
        )
        self.login_pass_field = ft.TextField(
            hint_text="Masukkan kata sandi",
            password=True,
            can_reveal_password=True,
            bgcolor=LoginTheme.SURFACE_WHITE,
            color=LoginTheme.INK_PRIMARY,
            border_color=LoginTheme.BORDER_IDLE,
            focused_border_color=LoginTheme.NAVY_PRIMARY,
            border_radius=10,
            height=46,
            text_size=13,
            prefix_icon=ft.Icons.LOCK_OUTLINE,
            content_padding=ft.Padding.symmetric(horizontal=12, vertical=10),
            on_change=lambda e: self._clear_error_live(),
            on_submit=lambda e: self._handle_login(),
        )
        self.remember_checkbox = ft.Checkbox(
            label="Ingat Sesi Saya",
            value=False,
            active_color=LoginTheme.NAVY_PRIMARY,
        )

        fill_demo_link = ft.TextButton(
            content=ft.Text("Isi Akun Default", size=11.5, weight=ft.FontWeight.W_600, color=LoginTheme.COGNAC_TEXT),
            on_click=lambda e: self._fill_default_demo(),
            style=ft.ButtonStyle(padding=ft.Padding.symmetric(horizontal=6, vertical=2)),
        )

        btn_login = ft.Container(
            height=46,
            border_radius=10,
            bgcolor=LoginTheme.NAVY_PRIMARY,
            alignment=ft.Alignment.CENTER,
            on_click=lambda e: self._handle_login(),
            ink=True,
            content=ft.Text(
                "Masuk ke Lemari",
                size=13,
                weight=ft.FontWeight.BOLD,
                color="#FFFFFF",
            ),
        )

        self.login_form = ft.Column(
            spacing=14,
            horizontal_alignment=ft.CrossAxisAlignment.STRETCH,
            controls=[
                self._labeled_input("Username", self.login_user_field),
                self._labeled_input("Kata Sandi", self.login_pass_field),
                ft.Row(
                    alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                    vertical_alignment=ft.CrossAxisAlignment.CENTER,
                    controls=[self.remember_checkbox, fill_demo_link],
                ),
                btn_login,
            ],
        )

        # ── FORM REGISTRASI (Grid 2 Kolom Ringkas) ──
        self.reg_name_field = ft.TextField(
            hint_text="Raka Pratama",
            bgcolor=LoginTheme.SURFACE_WHITE,
            color=LoginTheme.INK_PRIMARY,
            border_color=LoginTheme.BORDER_IDLE,
            focused_border_color=LoginTheme.NAVY_PRIMARY,
            border_radius=10,
            height=44,
            text_size=12.5,
            content_padding=ft.Padding.symmetric(horizontal=12, vertical=8),
            on_change=lambda e: self._clear_error_live(),
        )
        self.reg_user_field = ft.TextField(
            hint_text="raka.travel",
            bgcolor=LoginTheme.SURFACE_WHITE,
            color=LoginTheme.INK_PRIMARY,
            border_color=LoginTheme.BORDER_IDLE,
            focused_border_color=LoginTheme.NAVY_PRIMARY,
            border_radius=10,
            height=44,
            text_size=12.5,
            content_padding=ft.Padding.symmetric(horizontal=12, vertical=8),
            on_change=lambda e: self._clear_error_live(),
        )
        self.reg_pass_field = ft.TextField(
            hint_text="Min. 6 karakter",
            password=True,
            can_reveal_password=True,
            bgcolor=LoginTheme.SURFACE_WHITE,
            color=LoginTheme.INK_PRIMARY,
            border_color=LoginTheme.BORDER_IDLE,
            focused_border_color=LoginTheme.NAVY_PRIMARY,
            border_radius=10,
            height=44,
            text_size=12.5,
            content_padding=ft.Padding.symmetric(horizontal=12, vertical=8),
            on_change=lambda e: self._on_reg_pass_change(),
        )
        self.reg_confirm_field = ft.TextField(
            hint_text="Ulangi sandi",
            password=True,
            can_reveal_password=True,
            bgcolor=LoginTheme.SURFACE_WHITE,
            color=LoginTheme.INK_PRIMARY,
            border_color=LoginTheme.BORDER_IDLE,
            focused_border_color=LoginTheme.NAVY_PRIMARY,
            border_radius=10,
            height=44,
            text_size=12.5,
            content_padding=ft.Padding.symmetric(horizontal=12, vertical=8),
            on_change=lambda e: self._clear_error_live(),
            on_submit=lambda e: self._handle_register(),
        )

        # 4-segment Password Strength Bar
        self.strength_bars: List[ft.Container] = [
            ft.Container(expand=True, height=4, border_radius=2, bgcolor="#DDD6C8")
            for _ in range(4)
        ]
        self.strength_label = ft.Text("Kekuatan sandi: -", size=10.5, color=LoginTheme.INK_SECONDARY)

        self.starter_choice = ft.RadioGroup(
            value="starter",
            content=ft.Row(
                spacing=12,
                controls=[
                    ft.Radio(value="starter", label="Katalog Demo (72 Item)", active_color=LoginTheme.NAVY_PRIMARY),
                    ft.Radio(value="empty", label="Lemari Kosong", active_color=LoginTheme.NAVY_PRIMARY),
                ],
            ),
        )

        starter_box = ft.Container(
            bgcolor=LoginTheme.SURFACE_WHITE,
            border_radius=10,
            border=ft.Border.all(1, LoginTheme.BORDER_IDLE),
            padding=ft.Padding.symmetric(horizontal=12, vertical=8),
            content=ft.Column(
                spacing=2,
                controls=[
                    ft.Text("Pilihan Data Awal Lemari:", size=11, weight=ft.FontWeight.W_600, color=LoginTheme.INK_PRIMARY),
                    self.starter_choice,
                ],
            ),
        )

        btn_register = ft.Container(
            height=46,
            border_radius=10,
            bgcolor=LoginTheme.NAVY_PRIMARY,
            alignment=ft.Alignment.CENTER,
            on_click=lambda e: self._handle_register(),
            ink=True,
            content=ft.Text(
                "Buat Akun & Masuk",
                size=13,
                weight=ft.FontWeight.BOLD,
                color="#FFFFFF",
            ),
        )

        self.register_form = ft.Column(
            visible=False,
            spacing=11,
            horizontal_alignment=ft.CrossAxisAlignment.STRETCH,
            controls=[
                ft.Row(
                    spacing=12,
                    controls=[
                        self._labeled_input("Nama Lengkap", self.reg_name_field),
                        self._labeled_input("Username", self.reg_user_field),
                    ],
                ),
                ft.Row(
                    spacing=12,
                    controls=[
                        self._labeled_input("Kata Sandi", self.reg_pass_field),
                        self._labeled_input("Konfirmasi Sandi", self.reg_confirm_field),
                    ],
                ),
                ft.Column(
                    spacing=4,
                    controls=[
                        ft.Row(spacing=6, controls=self.strength_bars),
                        self.strength_label,
                    ],
                ),
                starter_box,
                btn_register,
            ],
        )

        # Zona 3: Divider + Mode Tamu + Helper Demo
        divider_row = ft.Row(
            vertical_alignment=ft.CrossAxisAlignment.CENTER,
            spacing=10,
            controls=[
                ft.Container(expand=True, height=1, bgcolor="#DDD6C8"),
                ft.Text("atau", size=11, color=LoginTheme.INK_SECONDARY),
                ft.Container(expand=True, height=1, bgcolor="#DDD6C8"),
            ],
        )

        btn_guest = ft.Container(
            height=42,
            border_radius=10,
            bgcolor=LoginTheme.SURFACE_WHITE,
            border=ft.Border.all(1, "#CFC8BA"),
            alignment=ft.Alignment.CENTER,
            on_click=lambda e: self._handle_guest(),
            ink=True,
            content=ft.Row(
                alignment=ft.MainAxisAlignment.CENTER,
                spacing=8,
                controls=[
                    ft.Icon(ft.Icons.EXPLORE_OUTLINED, size=16, color=LoginTheme.NAVY_PRIMARY),
                    ft.Text(
                        "Masuk sebagai Tamu (Mode Demo)",
                        size=12,
                        weight=ft.FontWeight.W_600,
                        color=LoginTheme.NAVY_PRIMARY,
                    ),
                ],
            ),
        )

        demo_caption = ft.Text(
            "Akun default: admin / admin123  •  Mode Tamu memuat 72 busana siap uji",
            size=10.5,
            color=LoginTheme.INK_SECONDARY,
            text_align=ft.TextAlign.CENTER,
        )

        # Kontainer Form Terpusat (max_width 420)
        form_column = ft.Container(
            width=420,
            content=ft.Column(
                tight=True,
                spacing=14,
                horizontal_alignment=ft.CrossAxisAlignment.STRETCH,
                controls=[
                    self.compact_brand,
                    ft.Column(spacing=3, controls=[self.greeting_title, self.greeting_sub]),
                    tab_bar,
                    self.error_box,
                    self.login_form,
                    self.register_form,
                    divider_row,
                    btn_guest,
                    demo_caption,
                ],
            ),
        )

        right_panel = ft.Container(
            expand=48,
            bgcolor=LoginTheme.WARM_CANVAS,
            alignment=ft.Alignment.CENTER,
            padding=ft.Padding.symmetric(horizontal=28, vertical=20),
            content=ft.Column(
                scroll=ft.ScrollMode.AUTO,
                alignment=ft.MainAxisAlignment.CENTER,
                horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                controls=[form_column],
            ),
        )

        self.content = ft.Row(
            expand=True,
            spacing=0,
            controls=[self.editorial_panel, right_panel],
        )
        self._refresh_tabs()

    def update_responsive(self, window_width: float) -> None:
        """Menyembunyikan panel editorial kiri saat lebar jendela < 900 px."""
        show_split = window_width >= 900
        if self.editorial_panel.visible != show_split:
            self.editorial_panel.visible = show_split
            self.compact_brand.visible = not show_split
            safe_update(self)

    def _switch_mode(self, mode: str) -> None:
        self.mode = mode
        self._clear_error()
        is_login = (mode == "login")
        self.login_form.visible = is_login
        self.register_form.visible = not is_login
        self.greeting_title.value = "Selamat Datang Kembali" if is_login else "Buat Akun Baru"
        self.greeting_sub.value = (
            "Masuk untuk membuka lemari dan rekomendasi gaya Anda."
            if is_login
            else "Mulai susun lemari digital Anda dalam hitungan detik."
        )
        self._refresh_tabs()
        safe_update(self)

    def _refresh_tabs(self) -> None:
        is_login = (self.mode == "login")
        self.tab_login_btn.bgcolor = LoginTheme.NAVY_PRIMARY if is_login else "transparent"
        self.tab_login_btn.content = ft.Text(
            "Masuk",
            size=12,
            weight=ft.FontWeight.W_600 if is_login else ft.FontWeight.W_500,
            color="#FFFFFF" if is_login else LoginTheme.INK_SECONDARY,
        )
        self.tab_reg_btn.bgcolor = LoginTheme.NAVY_PRIMARY if not is_login else "transparent"
        self.tab_reg_btn.content = ft.Text(
            "Daftar Akun",
            size=12,
            weight=ft.FontWeight.W_600 if not is_login else ft.FontWeight.W_500,
            color="#FFFFFF" if not is_login else LoginTheme.INK_SECONDARY,
        )

    def _on_reg_pass_change(self) -> None:
        self._clear_error_live()
        pw = self.reg_pass_field.value or ""
        score = 0
        if len(pw) >= 6:
            score += 1
        if len(pw) >= 8:
            score += 1
        if any(c.isdigit() for c in pw):
            score += 1
        if any(c.isupper() for c in pw) or any(not c.isalnum() for c in pw):
            score += 1

        if not pw:
            color, label = "#DDD6C8", "Kekuatan sandi: -"
        elif score <= 1:
            color, label = LoginTheme.ERROR_RED, "Kekuatan sandi: Lemah"
        elif score <= 2:
            color, label = LoginTheme.COGNAC, "Kekuatan sandi: Sedang"
        else:
            color, label = LoginTheme.SUCCESS_GREEN, "Kekuatan sandi: Kuat"

        for idx, bar in enumerate(self.strength_bars):
            bar.bgcolor = color if (pw and idx < max(1, score)) else "#DDD6C8"
        self.strength_label.value = label
        self.strength_label.color = color if pw else LoginTheme.INK_SECONDARY
        safe_update(self)

    def _fill_default_demo(self) -> None:
        self.login_user_field.value = "admin"
        self.login_pass_field.value = "admin123"
        self._clear_error()
        safe_update(self)

    def _show_error(self, msg: str) -> None:
        self.error_text.value = msg
        self.error_box.visible = True
        safe_update(self)

    def _clear_error(self) -> None:
        self.error_text.value = ""
        self.error_box.visible = False

    def _clear_error_live(self) -> None:
        if self.error_box.visible:
            self._clear_error()
            safe_update(self)

    def _handle_login(self) -> None:
        ok, msg, user = self.auth_service.login(
            username=self.login_user_field.value or "",
            password=self.login_pass_field.value or "",
            remember_me=bool(self.remember_checkbox.value),
        )
        if not ok or user is None:
            self._show_error(msg)
            return
        self._clear_error()
        self.on_login_success(user)

    def _handle_register(self) -> None:
        use_starter = (self.starter_choice.value == "starter")
        ok, msg, user = self.auth_service.register(
            username=self.reg_user_field.value or "",
            full_name=self.reg_name_field.value or "",
            password=self.reg_pass_field.value or "",
            confirm_password=self.reg_confirm_field.value or "",
            use_starter_catalog=use_starter,
        )
        if not ok or user is None:
            self._show_error(msg)
            return
        self._clear_error()
        self.on_login_success(user)

    def _handle_guest(self) -> None:
        self._clear_error()
        guest_user = self.auth_service.login_as_guest()
        self.on_login_success(guest_user)
