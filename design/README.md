# 🎨 Outfit Journey (OutfitEngine) — UI/UX Design System & Visual Screens

Dokumen ini mendokumentasikan sistem desain terbaru **Outfit Journey** (*Warm Ivory Canvas & Soft Pastel Aesthetic* untuk ruang kerja utama + *Editorial Split-Screen* untuk halaman autentikasi), yang seluruh tokennya tersinkronisasi 1:1 dengan [gui/theme.py](../gui/theme.py) dan [design_tokens.json](design_tokens.json).

---

## 🎨 Token Desain Utama

### 1. Ruang Kerja Utama (`Theme` di `gui/theme.py`)
* **Canvas & Surfaces:**
  - `BG_ROOT`: `#FAF8F5` (*Warm Ivory Canvas*)
  - `BG_SIDEBAR`: `#F3EFE8` (*Soft Cream*)
  - `BG_CARD`: `#FFFFFF` (*Crisp Pure White*)
  - `BG_CARD_ALT`: `#F7F5F0` (*Warm Subtle Surface*)
  - `BG_ROW`: `#FAF8F4` (*Inner Row Surface*)
  - `BG_INPUT`: `#F4F1EA` (*Input Surface*)
* **Brand & Semantic Accents:**
  - `ACCENT_PRIMARY`: `#1E293B` (*Deep Slate Navy*)
  - `ACCENT_GOLD`: `#C5A070` (*Sand Gold / Camel*)
  - `ACCENT_TERRACOTTA`: `#D97757` (*Warm Terracotta*)
  - `ACCENT_SAGE`: `#2D7A32` (*Fresh Sage Green*)
  - `ACCENT_RUST`: `#C85A5A` (*Coral Rust / Danger*)
* **Pastel Status Cards:**
  - Total / Clean: BG `#EAF2F8`, Text `#3E7B99`, Border `#D0E4F0`
  - Atasan / Worn: BG `#FEF5E7`, Text `#C97A24`, Border `#FCE4C3`
  - Bawahan / Alert: BG `#FDEBEB`, Text `#C85A5A`, Border `#F8D1D1`
  - Rewear / Ready: BG `#EAF7EE`, Text `#2D7A32`, Border `#CCEBD3`
* **Typography & Radii:**
  - Font: `Segoe UI, Roboto, Helvetica, sans-serif`
  - Text Colors: `TEXT_PRIMARY` `#1E242B`, `TEXT_MUTED` `#6B7280`, `TEXT_FAINT` `#9CA3AF`
  - Radii: `RADIUS_CARD = 18px`, `RADIUS_PILL = 24px`, `RADIUS_SM = 10px`

### 2. Halaman Autentikasi (`LoginTheme` di `gui/theme.py`)
* **Konsep Editorial Split-Screen:** Panel kiri (`52%`) bernuansa *Deep Navy* (`#1B263B`, `#24324C`, aksen *Cognac* `#B87D4B`) dan panel kanan (`48%`) bernuansa *Warm Alabaster* (`#F7F5F0`, permukaan `#FFFFFF`).
* **Responsif:** Panel editorial kiri otomatis disembunyikan dan digantikan header brand ringkas apabila lebar jendela `< 900 px`.

---

## 📐 Daftar Layar & Aset Visual

| Nama File | Keterangan |
| :--- | :--- |
| `screen0_login.png` | Layar Autentikasi **Editorial Split-Screen** (Masuk, Daftar Akun 2-kolom, & Mode Tamu) |
| `screen4_dashboard.png` | **Dashboard & OOTD Planner** (4 kartu metrik pastel + Today's Outfit Planner + Preview) |
| `screen1_criteria.png` | **Smart Recommender** (4 pilar pill chips: Acara, Palet Warna, Outer, Suhu + Top-5 Lookbook) |
| `screen2_studio.png` | **Mix & Match Studio** (4 slot manekin vertikal + *Live Style Evaluator* & pemilih acara) |
| `screen3_wardrobe.png` | **Wardrobe Lemari** (Pencarian cepat, filter kategori pil, & grid kartu katalog 72 item) |
| `design_system.png` | Ringkasan **Design System & Tokens** (`Theme`, `LoginTheme`, tipografi, & komponen inti) |
| `full_ui_overview.png` | Kanvas komposit yang menampilkan seluruh 6 layar dan Design System dalam 1 gambar |
| `design_tokens.json` | Ekspor token desain terstruktur (JSON) yang sinkron dengan `gui/theme.py` |

---

## 🖼️ Pratinjau Kanvas Lengkap

![Full UI Overview](full_ui_overview.png)
