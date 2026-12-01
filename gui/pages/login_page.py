"""
gui/pages/login_page.py — Halaman Masuk, Registrasi Akun, dan Mode Tamu di Flet.
Desain: "Outfit Journey" — Warm Ivory Canvas & Modern Soft Pastel Aesthetic.
"""

from typing import Callable
import flet as ft

from models.user import User
from services.auth_service import AuthService
from gui.theme import Theme, safe_update


class LoginPage(ft.Container):
    """Halaman autentikasi sebelum masuk ke ruang kerja lemari utama."""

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
            bgcolor=Theme.BG_ROOT,
            alignment=ft.Alignment.CENTER,
            padding=24,
            **kwargs
        )
        self._build_ui()

    def _build_ui(self) -> None:
        # Header Brand
        brand_header = ft.Column(
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            spacing=4,
            controls=[
                ft.Container(
                    width=52,
                    height=52,
                    border_radius=26,
                    bgcolor=Theme.ACCENT_PRIMARY,
                    alignment=ft.Alignment.CENTER,
                    content=ft.Icon(ft.Icons.CHECKROOM_ROUNDED, size=26, color=Theme.ACCENT_TEXT),
                ),
                ft.Text(
                    "Outfit Journey",
                    size=24,
                    weight=ft.FontWeight.BOLD,
                    color=Theme.TEXT_PRIMARY,
                ),
                ft.Text(
                    "Plan light. Wear right. Travel smart.",
                    size=12,
                    color=Theme.TEXT_MUTED,
                ),
            ]
        )

        # Tab Switcher (Masuk / Daftar Akun)
        self.tab_login_btn = ft.Container(
            expand=True,
            height=38,
            border_radius=Theme.RADIUS_PILL,
            alignment=ft.Alignment.CENTER,
            on_click=lambda e: self._switch_mode("login"),
            ink=True,
        )
        self.tab_reg_btn = ft.Container(
            expand=True,
            height=38,
            border_radius=Theme.RADIUS_PILL,
            alignment=ft.Alignment.CENTER,
            on_click=lambda e: self._switch_mode("register"),
            ink=True,
        )

        tab_bar = ft.Container(
            bgcolor=Theme.BG_ROW,
            border_radius=Theme.RADIUS_PILL,
            padding=4,
            content=ft.Row(
                spacing=4,
                controls=[self.tab_login_btn, self.tab_reg_btn]
            )
        )

        # Error Banner
        self.error_text = ft.Text("", size=11, color=Theme.ACCENT_RUST, weight=ft.FontWeight.W_500)
        self.error_box = ft.Container(
            visible=False,
            bgcolor="#FDECEC",
            border=ft.Border.all(1, Theme.ACCENT_RUST),
            border_radius=8,
            padding=ft.Padding.symmetric(horizontal=12, vertical=8),
            content=ft.Row(
                spacing=8,
                controls=[
                    ft.Icon(ft.Icons.ERROR_OUTLINE, size=16, color=Theme.ACCENT_RUST),
                    ft.Container(expand=True, content=self.error_text),
                ]
            )
        )

        # ── FORM LOGIN ──
        self.login_user_field = ft.TextField(
            label="Username",
            hint_text="Contoh: admin",
            bgcolor=Theme.BG_INPUT,
            color=Theme.TEXT_PRIMARY,
            border_color=Theme.BORDER_SUBTLE,
            text_size=13,
            prefix_icon=ft.Icons.PERSON_OUTLINE,
            on_submit=lambda e: self._handle_login(),
        )
        self.login_pass_field = ft.TextField(
            label="Password",
            hint_text="Masukkan password",
            password=True,
            can_reveal_password=True,
            bgcolor=Theme.BG_INPUT,
            color=Theme.TEXT_PRIMARY,
            border_color=Theme.BORDER_SUBTLE,
            text_size=13,
            prefix_icon=ft.Icons.LOCK_OUTLINE,
            on_submit=lambda e: self._handle_login(),
        )
        self.remember_checkbox = ft.Checkbox(
            label="Ingat Sesi Saya",
            value=False,
            active_color=Theme.ACCENT_PRIMARY,
        )

        btn_login = ft.Container(
            height=44,
            border_radius=Theme.RADIUS_PILL,
            bgcolor=Theme.ACCENT_PRIMARY,
            alignment=ft.Alignment.CENTER,
            on_click=lambda e: self._handle_login(),
            ink=True,
            content=ft.Text(
                "Masuk ke Lemari",
                size=13,
                weight=ft.FontWeight.BOLD,
                color=Theme.ACCENT_TEXT,
            ),
        )

        default_hint = ft.Container(
            bgcolor=Theme.BG_CARD_ALT,
            border_radius=8,
            padding=ft.Padding.symmetric(horizontal=10, vertical=8),
            content=ft.Row(
                spacing=6,
                controls=[
                    ft.Icon(ft.Icons.INFO_OUTLINE, size=14, color=Theme.ACCENT_PRIMARY),
                    ft.Text(
                        "Akun default (72 busana): username 'admin' / password 'admin123'",
                        size=11,
                        color=Theme.TEXT_MUTED,
                        expand=True,
                    ),
                ]
            )
        )

        self.login_form = ft.Column(
            spacing=12,
            controls=[
                self.login_user_field,
                self.login_pass_field,
                self.remember_checkbox,
                btn_login,
                default_hint,
            ]
        )

        # ── FORM REGISTRASI ──
        self.reg_name_field = ft.TextField(
            label="Nama Lengkap",
            hint_text="Contoh: Raka Pratama",
            bgcolor=Theme.BG_INPUT,
            color=Theme.TEXT_PRIMARY,
            border_color=Theme.BORDER_SUBTLE,
            text_size=13,
            prefix_icon=ft.Icons.BADGE_OUTLINED,
        )
        self.reg_user_field = ft.TextField(
            label="Username Baru",
            hint_text="Minimal 3 karakter (tanpa spasi)",
            bgcolor=Theme.BG_INPUT,
            color=Theme.TEXT_PRIMARY,
            border_color=Theme.BORDER_SUBTLE,
            text_size=13,
            prefix_icon=ft.Icons.PERSON_ADD_OUTLINED,
        )
        self.reg_pass_field = ft.TextField(
            label="Password",
            hint_text="Minimal 6 karakter",
            password=True,
            can_reveal_password=True,
            bgcolor=Theme.BG_INPUT,
            color=Theme.TEXT_PRIMARY,
            border_color=Theme.BORDER_SUBTLE,
            text_size=13,
            prefix_icon=ft.Icons.LOCK_OUTLINE,
        )
        self.reg_confirm_field = ft.TextField(
            label="Konfirmasi Password",
            hint_text="Ulangi password",
            password=True,
            can_reveal_password=True,
            bgcolor=Theme.BG_INPUT,
            color=Theme.TEXT_PRIMARY,
            border_color=Theme.BORDER_SUBTLE,
            text_size=13,
            prefix_icon=ft.Icons.LOCK_RESET_OUTLINED,
            on_submit=lambda e: self._handle_register(),
        )

        self.starter_choice = ft.RadioGroup(
            value="starter",
            content=ft.Column(
                spacing=4,
                controls=[
                    ft.Radio(
                        value="starter",
                        label="Salin Katalog Demo (72 Item Busana)",
                        active_color=Theme.ACCENT_PRIMARY,
                    ),
                    ft.Radio(
                        value="empty",
                        label="Mulai dari Lemari Kosong",
                        active_color=Theme.ACCENT_PRIMARY,
                    ),
                ]
            )
        )

        starter_box = ft.Container(
            bgcolor=Theme.BG_CARD_ALT,
            border_radius=10,
            border=Theme.subtle_border(1),
            padding=10,
            content=ft.Column(
                spacing=4,
                controls=[
                    ft.Text(
                        "Pilihan Data Awal Lemari:",
                        size=11,
                        weight=ft.FontWeight.BOLD,
                        color=Theme.TEXT_PRIMARY,
                    ),
                    self.starter_choice,
                ]
            )
        )

        btn_register = ft.Container(
            height=44,
            border_radius=Theme.RADIUS_PILL,
            bgcolor=Theme.ACCENT_PRIMARY,
            alignment=ft.Alignment.CENTER,
            on_click=lambda e: self._handle_register(),
            ink=True,
            content=ft.Text(
                "Buat Akun & Masuk",
                size=13,
                weight=ft.FontWeight.BOLD,
                color=Theme.ACCENT_TEXT,
            ),
        )

        self.register_form = ft.Column(
            visible=False,
            spacing=10,
            controls=[
                self.reg_name_field,
                self.reg_user_field,
                self.reg_pass_field,
                self.reg_confirm_field,
                starter_box,
                btn_register,
            ]
        )

        # ── GUEST / DEMO BUTTON ──
        btn_guest = ft.Container(
            height=40,
            border_radius=Theme.RADIUS_PILL,
            bgcolor=Theme.BG_CARD_ALT,
            border=ft.Border.all(1, Theme.BORDER_SUBTLE),
            alignment=ft.Alignment.CENTER,
            on_click=lambda e: self._handle_guest(),
            ink=True,
            content=ft.Row(
                alignment=ft.MainAxisAlignment.CENTER,
                spacing=6,
                controls=[
                    ft.Icon(ft.Icons.EXPLORE_OUTLINED, size=16, color=Theme.ACCENT_PRIMARY),
                    ft.Text(
                        "Masuk sebagai Tamu (Mode Demo)",
                        size=12,
                        weight=ft.FontWeight.BOLD,
                        color=Theme.TEXT_PRIMARY,
                    ),
                ]
            )
        )

        # Card Utama
        auth_card = ft.Container(
            width=430,
            bgcolor=Theme.BG_CARD,
            border_radius=18,
            border=Theme.subtle_border(1),
            shadow=Theme.SHADOW_CARD,
            padding=26,
            content=ft.Column(
                scroll=ft.ScrollMode.AUTO,
                tight=True,
                spacing=14,
                controls=[
                    brand_header,
                    tab_bar,
                    self.error_box,
                    self.login_form,
                    self.register_form,
                    ft.Divider(height=1, color=Theme.BORDER_SUBTLE),
                    btn_guest,
                ]
            )
        )

        self.content = auth_card
        self._refresh_tabs()

    def _switch_mode(self, mode: str) -> None:
        self.mode = mode
        self._clear_error()
        self.login_form.visible = (mode == "login")
        self.register_form.visible = (mode == "register")
        self._refresh_tabs()
        safe_update(self)

    def _refresh_tabs(self) -> None:
        is_login = (self.mode == "login")
        self.tab_login_btn.bgcolor = Theme.ACCENT_PRIMARY if is_login else "transparent"
        self.tab_login_btn.content = ft.Text(
            "Masuk",
            size=12,
            weight=ft.FontWeight.BOLD if is_login else ft.FontWeight.W_500,
            color=Theme.ACCENT_TEXT if is_login else Theme.TEXT_MUTED,
        )
        self.tab_reg_btn.bgcolor = Theme.ACCENT_PRIMARY if not is_login else "transparent"
        self.tab_reg_btn.content = ft.Text(
            "Daftar Akun",
            size=12,
            weight=ft.FontWeight.BOLD if not is_login else ft.FontWeight.W_500,
            color=Theme.ACCENT_TEXT if not is_login else Theme.TEXT_MUTED,
        )

    def _show_error(self, msg: str) -> None:
        self.error_text.value = msg
        self.error_box.visible = True
        safe_update(self)

    def _clear_error(self) -> None:
        self.error_text.value = ""
        self.error_box.visible = False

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
