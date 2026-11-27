# 👔 OutfitEngine — Curated Smart Fashion Stylist

> **Aplikasi Desktop Rekomendasi OOTD Cerdas Berbasis Kriteria Multi-Parameter & Python Flet (Flutter)**  
> Proyek Ujian Akhir Semester (UAS) Mata Kuliah Pemrograman Dasar

---

## 🌟 Fitur Utama

1. **🎯 Rekomendasi Berbasis Kriteria Multi-Parameter (Fitur Unggulan):**
   - Pengguna dapat memilih kombinasi kriteria spesifik:
     - **🎭 Agenda / Acara:** Kuliah Santai, Presentasi Akademik, Nongkrong, Acara Formal, Olahraga.
     - **🕶️ Gaya / Vibe:** Smart Casual, Minimalist / Clean, Earth Tone Vibe, Streetwear / Kasual, Formal Elegan.
     - **🎨 Palet Warna:** Monokrom, Earth Tone, Cool Tone, atau Bebas.
     - **🧥 Penggunaan Outer:** Wajib Pakai Jaket/Blazer, Tanpa Jaket, atau Fleksibel.
     - **🌡️ Kenyamanan Suhu:** Adem & Ringan (Terik Siang), Hangat & Nyaman (Ruangan AC / Hujan), Normal.
   - Sistem mencocokkan kriteria tersebut dengan katalog bawaan dan menyajikan kombinasi OOTD lengkap dengan **skor kecocokan (⭐ 98%)** dan **badge kesesuaian kriteria**.
2. **👗 Katalog Koleksi Pakaian Kurasi:**
   - Katalog pakaian yang sudah disediakan dan dikurasi langsung oleh tim pengembang.
   - Tim dapat memasukkan file foto pakaian asli ke folder `data/images/`.
   - Filter berdasarkan Kategori (Atasan, Bawahan, Outer, Alas Kaki) dan Gaya Penampilan.
3. **🪄 Mix & Match Studio Interaktif:**
   - Meracik pakaian secara manual dengan tombol panah geser (`◀` dan `▶`).
   - Indikator skor gaya *live* (0–100%) yang langsung terhitung saat baju diganti.
   - Simpan setelan kustom ke koleksi favorit atau langsung pakai hari ini.
4. **❤️ Koleksi Setelan Favorit:**
   - Menyimpan OOTD andalan pengguna dan bisa langsung dipilih kembali dengan satu klik.
5. **📊 Analisis Lemari & Riwayat Gaya:**
   - Skor utilisasi koleksi pakaian.
   - Pakaian paling sering dipakai (MVP).
   - Distribusi palet warna katalog dan timeline riwayat pemakaian OOTD.
6. **🎨 Showcase Desain UI/UX & Design System (Figcraft & Figma):**
   - Halaman khusus di dalam aplikasi untuk menginspeksi kanvas desain master, sistem token warna *Earth Tone & Sand Gold*, hierarki tipografi, serta komponen primitif.
   - Terintegrasi langsung dengan berkas Figma (`design/outfit_engine_ui.fig`) dan Figcraft (`design/outfit_engine_ui.figcraft`).

---

## 🎨 Desain UI/UX & Prototipe Antarmuka

Seluruh antarmuka **OutfitEngine** dirancang dengan pendekatan *Design-First* menggunakan integrasi **Antigravity x Figcraft**. Kanvas desain mencakup:

![Overview Kanvas Desain](design/full_ui_overview.png)

### 📐 Galeri Layar & Komponen

| Layar / Frame | File Pratinjau | Deskripsi & Komponen Utama |
|---|---|---|
| **🎯 Layar 1: Cari Kriteria** | `design/screen1_criteria.png` | Selektor tag chips interaktif 5 kategori, tombol CTA *⚡ RACIK*, kartu hasil rekomendasi (*⭐ 98% Match*), dan aksi cepat. |
| **🪄 Layar 2: Mix & Match Studio** | `design/screen2_studio.png` | Carousel 4-slot vertikal (`◀`/`▶`), Live Harmony Score (*96% Serasi*), analisis palet, dan color swatch dots. |
| **👗 Layar 3: Katalog Lemari** | `design/screen3_wardrobe.png` | Search bar, filter pills kategori (*Semua, Atasan, Bawahan, Outer, Sepatu*), grid 6 kartu pakaian dengan badge MVP. |
| **🎨 Frame 4: Design System & Tokens** | `design/design_system.png` | Palet warna *Earth Tone & Sand Gold*, hierarki tipografi (22px-10px), chips, tombol, dan banner skor. |

### 📂 Berkas Desain Master
* **File Figma (`.fig`)**: `design/outfit_engine_ui.fig` — Dapat langsung di-import ke [Figma](https://figma.com) melalui tombol *Import file*.
* **File Figcraft (`.figcraft`)**: `design/outfit_engine_ui.figcraft` — Berkas desain native Figcraft.
* **Inspeksi Langsung**: Buka menu **🎨 Desain UI/UX** langsung di dalam aplikasi desktop!

---

## 🚀 Panduan Menjalankan Aplikasi

### 1. Instalasi Dependensi
Buka terminal / PowerShell di direktori proyek ini, lalu jalankan:
```bash
pip install -r requirements.txt
```
*(Paket yang diinstal: `flet` untuk GUI modern berbasis engine Flutter dan `pillow` untuk pemrosesan gambar).*

### 2. Muat Data Katalog Bawaan
Jalankan script ini untuk mengisi 20 pakaian kurasi dengan berbagai gaya (Earth Tone, Smart Casual, Minimalist, Streetwear):
```bash
python seed_data.py
```

### 3. Jalankan Aplikasi
```bash
python main.py
```

---

## 📸 Cara Memasukkan Aset Foto Tim Kalian Sendiri

1. Masukkan file foto baju/celana/sepatu kalian ke folder:  
   `OutfitEngine/data/images/`  
   *(Contoh: `data/images/kemeja_putih.jpg`, `data/images/jeans_biru.jpg`).*
2. Buka file `seed_data.py` atau edit data di `data/wardrobe.json`.
3. Pada item yang bersangkutan, isi parameter `image_path` dengan path fotonya:
   ```python
   image_path="data/images/kemeja_putih.jpg"
   ```
4. Jalankan kembali `python seed_data.py`. Foto kalian akan otomatis muncul di aplikasi! Jika tidak ada foto, aplikasi otomatis menampilkan badge warna estetik dengan ikon baju.

---

*Dikembangkan oleh Kelompok 3 Mahasiswa — Pemrograman Dasar 2026*
