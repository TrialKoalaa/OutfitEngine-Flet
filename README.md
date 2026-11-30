# 👔 Outfit Journey (OutfitEngine)

> **Plan light. Wear right. Travel smart.**  
> Aplikasi Desktop Asisten Lemari Digital & Sistem Rekomendasi OOTD Cerdas Berbasis Multi-Kriteria Menggunakan **Python** & **Flet (Flutter)**  
> Proyek Ujian Akhir Semester (UAS) Mata Kuliah Pemrograman Dasar

---

## 🌟 Fitur Utama

1. **🏠 Beranda (Dashboard):**
   - Ringkasan status lemari (*Clean*, *Worn*), *Rewear Score*, dan generator rekomendasi OOTD cepat untuk hari ini.
2. **🎯 Rekomendasi Berbasis Kriteria (4 Parameter):**
   - Pengguna memilih kriteria melalui *interactive pill chips*:
     - **🎭 Acara / Agenda:** *Kuliah Santai*, *Nongkrong / Hangout*, *Acara Formal / Wisuda / Sidang*.
     - **🎨 Palet Warna:** *Bebas / Semua Warna*, *Monokrom (Hitam, Putih, Abu)*, *Earth Tone*, *Cool Tone*.
     - **🧥 Preferensi Outer:** *Fleksibel / Sesuai Kebutuhan*, *Wajib Pakai Outer*, *Tanpa Outer (Atasan Saja)*.
     - **🌡️ Kondisi Suhu / Cuaca:** *Normal / Sejuk*, *Adem & Ringan (Cuaca Terik)*, *Hangat & Nyaman (Ruangan AC / Hujan)*.
   - Menampilkan **Top-5 kombinasi OOTD terbaik** yang beragam lengkap dengan persentase kecocokan, *color swatches*, badge kriteria, dan catatan gaya.
3. **👗 Katalog Lemari Digital (`72 Item` Bawaan):**
   - Koleksi bawaan di `data/wardrobe.json` berisi **72 item busana** yang terbagi dalam 4 kategori utama (**26 Atasan, 18 Bawahan, 13 Outer, 15 Alas Kaki**).
   - Dilengkapi filter kategori dan dialog **Tambah Pakaian ke Katalog** dengan dukungan upload foto lokal (`PNG`, `JPG`, `WEBP`).
   - Jika suatu item belum memiliki foto, sistem otomatis menampilkan visual *fallback* warna asli pakaian beserta ikon kategorinya.
4. **🪄 Studio Mix & Match (Manekin Digital Interaktif):**
   - Merakit setelan secara visual dari atas ke bawah (**Outer $\rightarrow$ Atasan $\rightarrow$ Bawahan $\rightarrow$ Alas Kaki**) menggunakan tombol geser atau fitur **Acak Kombinasi (Shuffle)**.
   - Panel **Live Style Evaluator** dilengkapi pemilih **Untuk Acara / Agenda** yang langsung menghitung skor kecocokan, harmoni warna, dan level formalitas rata-rata (`1–5`) secara *real-time*.
5. **❤️ Setelan Favorit:**
   - Menyimpan setelan andalan dari hasil rekomendasi maupun rakitan Studio untuk dipakai kembali kapan saja.
6. **📊 Analitik Lemari & Riwayat Pemakaian:**
   - Memantau skor utilisasi lemari, pakaian yang paling sering/jarang dipakai, distribusi kategori/warna, dan riwayat OOTD harian.

---

## 🧠 Cara Kerja Algoritma Rekomendasi

Mesin rekomendasi (`services/recommendation_engine.py`) menggunakan pendekatan **Multi-Criteria Weighted Scoring** dengan 4 tahap:

1. **Candidate Pre-Selection:** Menyaring kandidat terbaik per kategori (berdasarkan warna, formalitas, suhu, dan bonus rotasi untuk item yang jarang dipakai) agar proses tetap cepat (~`0.04 detik` pada 72 item).
2. **Pembentukan Kombinasi:** Menggabungkan kandidat Atasan, Bawahan, Alas Kaki, dan Opsional Outer menggunakan `itertools.product`.
3. **Penilaian 4 Pilar (Total Bobot 100%):**
   - **Pilar 1 — Kesesuaian Acara / Formalitas (35%):** Membandingkan rata-rata formalitas outfit terhadap target acara.
   - **Pilar 2 — Kesesuaian Palet Warna (25%):** Mengecek konsistensi warna seluruh item terhadap palet pilihan pengguna.
   - **Pilar 3 — Preferensi Outer & Suhu (25%):** Evaluasi pemakaian outer (`12.5%`) dan selisih kehangatan bahan terhadap suhu (`12.5%`).
   - **Pilar 4 — Harmoni Estetika Warna (15%):** Dihitung oleh `ColorEngine` (`services/color_engine.py`) berdasarkan bobot pasangan warna yang bersentuhan langsung (mis. Atasan–Bawahan `65%` & Bawahan–Sepatu `35%` tanpa outer; atau `40% / 20% / 20% / 20%` dengan outer).
4. **Sorting & Diversity Selection:** Mengurutkan skor tertinggi lalu memilih Top-5 dengan mewajibkan **Atasan dan Bawahan unik** agar hasil tidak monoton.

---

## 📂 Struktur Proyek

```text
OutfitEngine FLET/
├── main.py                         # Entry point aplikasi Flet
├── seed_data.py                    # Script generator katalog awal
├── requirements.txt                # Dependensi (flet, pillow)
├── data/
│   ├── wardrobe.json               # Database katalog pakaian (72 item)
│   ├── wear_history.json           # Riwayat pemakaian & setelan favorit
│   └── images/                     # Aset foto pakaian lokal
├── models/
│   ├── constants.py                # Kategori, palet, warna hex, preset acara & cuaca
│   ├── clothing_item.py            # Model entitas pakaian (ClothingItem & turunannya)
│   └── outfit.py                   # Model satu setelan lengkap (Outfit)
├── services/
│   ├── data_manager.py             # Manajemen JSON & penyimpanan gambar lokal
│   ├── color_engine.py             # Mesin evaluasi harmoni pasangan warna
│   ├── recommendation_engine.py    # Mesin rekomendasi multi-kriteria & diversity filter
│   └── analytics_engine.py         # Perhitungan statistik & utilisasi lemari
└── gui/
    ├── app.py                      # Shell utama aplikasi & navigasi sidebar
    ├── theme.py                    # Token desain "Outfit Journey" (Pastel & Ivory)
    ├── components/                 # Komponen UI reusable (ItemCard, OutfitPreview, ChipSelector, dll.)
    └── pages/                      # 6 Halaman utama (Dashboard, Criteria, Wardrobe, Studio, Saved, Analytics)
```

---

## 🚀 Panduan Menjalankan Aplikasi

### 1. Instalasi Dependensi
Buka terminal / PowerShell di direktori proyek ini, lalu jalankan:
```bash
pip install -r requirements.txt
```

### 2. Jalankan Aplikasi
```bash
python main.py
```

*(Opsional)* Jika ingin mengatur ulang data katalog ke kondisi awal bawaan `seed_data.py`:
```bash
python seed_data.py
```

---

*Dikembangkan oleh Kelompok 3 Mahasiswa — Pemrograman Dasar 2026*
