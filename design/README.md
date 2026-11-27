# 🎨 OutfitEngine — UI/UX Design System & Prototipe (Figcraft x Antigravity)

Dokumen ini menjelaskan integrasi antara **Antigravity** dan **Figcraft MCP** dalam merancang UI/UX komprehensif untuk aplikasi desktop **OutfitEngine**.

---

## 🌟 Arsitektur Integrasi Antigravity & Figcraft

```
┌────────────────────────────────┐            ┌────────────────────────────────┐
│          Antigravity           │  JSON-RPC   │          Figcraft MCP          │
│   (AI Orchestrator & Engine)   │ ──────────> │   (Headless Design Engine)     │
│  - Analisis Kode & Theme.py    │ <────────── │  - Scene Graph / Canvas Engine │
│  - Generasi UI Batch & Tokens  │             │  - Auto-Layout & Node Render   │
└────────────────────────────────┘            └────────────────────────────────┘
                                                               │
                                         ┌─────────────────────┴────────────────────┐
                                         ▼                                          ▼
                         ┌───────────────────────────────┐          ┌───────────────────────────────┐
                         │   File Desain Master (.fig)   │          │  High-Res Render Visual (PNG) │
                         │ - outfit_engine_ui.figcraft   │          │ - screen1_criteria.png        │
                         │ - outfit_engine_ui.fig (Figma)│          │ - screen2_studio.png          │
                         │                               │          │ - screen3_wardrobe.png        │
                         │                               │          │ - design_system.png           │
                         │                               │          │ - full_ui_overview.png        │
                         └───────────────────────────────┘          └───────────────────────────────┘
```

1. **Sinkronisasi Design Tokens**: Nilai warna, radius sudut, dan tipografi diekstrak secara presisi dari file konfigurasi `gui/theme.py` ke dalam node-node Figcraft.
2. **Programmatic Canvas Construction**: Seluruh frame, layout auto-spacing, card container, tombol, dan chip selektor dibangun secara deterministik menggunakan tool `batch` Figcraft engine.
3. **Multi-Format Export**: Desain dapat diekspor ke `.figcraft` (format native Figcraft), `.fig` (format standar Figma untuk kolaborasi tim), dan `.png` (high-fidelity visual preview).

---

## 📐 Daftar Layar & Komponen yang Telah Dibuat

### 1. 🎯 Screen 1: Rekomendasi Berbasis Kriteria (`screen1_criteria.png`)
* **Sidebar Navigasi**: Logo brand, menu dengan status aktif pada *Cari Kriteria*, dan indikator status katalog bawaan.
* **Filter Criteria Card**: Selektor chip interaktif multi-kategori (Agenda, Gaya/Vibe, Palet Warna, Outer, dan Cuaca/Suhu).
* **CTA Button**: Tombol *⚡ RACIK REKOMENDASI TERBAIK* dengan aksen Sand Gold.
* **Match Result Card**: Skor kesesuaian (*⭐ 98% Match*), rincian outfit (Outer, Atasan, Bawahan, Sepatu), dan tombol aksi (*❤️ Simpan*, *🪄 Edit Studio*, *✨ Pakai Hari Ini*).

### 2. 🪄 Screen 2: Mix & Match Studio (`screen2_studio.png`)
* **Carousel Component Selectors**: Wadah 4 slot pakaian bertingkat dengan tombol navigasi geser (`◀` dan `▶`).
* **Live Score Gauge**: Lingkaran/kotak indikator keserasian *real-time* (96% Sangat Serasi).
* **Parameter Breakdown**: Metrik analisis palet warna, kesesuaian gaya, dan lapisan suhu.
* **Komposisi Warna**: Swatch palet warna OOTD aktif.

### 3. 👗 Screen 3: Katalog Lemari Pakaian (`screen3_wardrobe.png`)
* **Filter & Search Bar**: Input pencarian cepat, tab kategori (*Semua, Atasan, Bawahan, Outer, Sepatu*), dan tombol aksi *+ Tambah Busana*.
* **Grid 6-Card Responsive**: Kartu pakaian estetik lengkap dengan thumbnail ikon, badge kategori, badge gaya, judul, bahan/warna, dan riwayat pemakaian (*MVP Badge*).

### 4. 🎨 Frame 4: Design System & Tokens (`design_system.png`)
* **Color Palette Swatches**:
  - `BG_ROOT`: Deep Espresso (`#141210`)
  - `BG_SIDEBAR`: Warm Mocha (`#1D1916`)
  - `BG_CARD`: Warm Charcoal (`#25201C`)
  - `ACCENT_PRIMARY`: Sand Gold (`#C5A070`)
  - `ACCENT_TERRACOTTA`: Terracotta (`#D97757`)
  - `ACCENT_SAGE`: Sage Green (`#6B9080`)
  - `TEXT_PRIMARY`: Linen Cream (`#F7F4EF`)
  - `TEXT_MUTED`: Warm Gray (`#A89F91`)
* **Typography Scale**: Display Header (22px Bold), Section Title (18px Bold), Item Title (14px SemiBold), Body Description (12px Regular), Micro Badge (10px Bold).
* **Core Primitives**: Interactive Tag Chips, Button Hierarchy (Primary, Secondary, Outline Accent, Success, Danger), Score Banners, dan Status Pills.

---

## 📁 File Aset yang Tersimpan di Folder `design/`

| Nama File | Format | Keterangan |
|---|---|---|
| `outfit_engine_ui.figcraft` | `.figcraft` | Dokumen proyek desain native Figcraft |
| `outfit_engine_ui.fig` | `.fig` | File standar Figma (bisa langsung di-import ke [Figma.com](https://figma.com)) |
| `screen1_criteria.png` | `.png` | Screenshot visual Layar Rekomendasi Kriteria |
| `screen2_studio.png` | `.png` | Screenshot visual Layar Mix & Match Studio |
| `screen3_wardrobe.png` | `.png` | Screenshot visual Layar Katalog Lemari |
| `design_system.png` | `.png` | Screenshot visual Design System & Color Tokens |
| `full_ui_overview.png` | `.png` | Render seluruh kanvas kerja dalam 1 tampilan penuh |

---

## 🚀 Cara Mengimpor ke Figma

1. Buka browser dan login ke akun [Figma](https://figma.com).
2. Di dashboard Figma, klik tombol **Import file** di kanan atas.
3. Pilih file: `OutfitEngine/design/outfit_engine_ui.fig`.
4. Seluruh frame, teks, komponen, dan warna dari OutfitEngine akan langsung terbuka dan siap diedit di Figma!
