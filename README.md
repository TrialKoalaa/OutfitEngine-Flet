# 👔 Outfit Journey (OutfitEngine)

> **Plan light. Wear right. Travel smart.**  
> Aplikasi Desktop Asisten Lemari Digital & Sistem Rekomendasi OOTD Cerdas Berbasis Multi-Kriteria Menggunakan **Python** & **Flet (Flutter)**  
> Proyek Ujian Akhir Semester (UAS) Mata Kuliah Pemrograman Dasar

---

## 🌟 Fitur Utama

1. **🔐 Autentikasi Lokal & Isolasi Lemari Multi-Pengguna (`LoginPage`):**
   - Antarmuka *Editorial Split-Screen* responsif (Deep Navy + Warm Alabaster) dengan keamanan hash **PBKDF2-HMAC-SHA256** + random salt per pengguna.
   - Mendukung **Masuk**, **Daftar Akun** (dengan indikator kekuatan sandi & pilihan lemari *Katalog Demo 72 Item* atau *Lemari Kosong*), opsi **Ingat Sesi Saya**, serta **Mode Tamu (Demo)** langsung tanpa registrasi.
   - Akun bawaan siap uji: `admin` / `admin123` (setiap akun memiliki folder penyimpanan lemari, riwayat, favorit, dan foto terpisah di `data/users/<user_id>/`).
2. **🏠 Beranda (`Dashboard & OOTD`):**
   - Menampilkan 4 kartu metrik pastel (**Total Busana**, **Koleksi Atasan**, **Koleksi Bawahan**, dan **Rewear Score**), *Outfit Conflict Detector*, serta generator cepat **Today's Outfit Planner** berdasarkan agenda dan prakiraan suhu.
3. **🎯 Rekomendasi Berbasis Kriteria (`Smart Recommender` — 4 Parameter):**
   - Pengguna memilih kriteria melalui *interactive pill chips*:
     - **🎭 Acara / Agenda:** *Kuliah Santai*, *Nongkrong / Hangout*, *Acara Formal / Wisuda / Sidang*.
     - **🎨 Palet Warna:** *Bebas / Semua Warna*, *Monokrom (Hitam, Putih, Abu)*, *Earth Tone*, *Cool Tone*.
     - **🧥 Preferensi Outer:** *Fleksibel / Sesuai Kebutuhan*, *Wajib Pakai Outer*, *Tanpa Outer (Atasan Saja)*.
     - **🌡️ Kondisi Suhu / Cuaca:** *Normal / Sejuk*, *Adem & Ringan (Cuaca Terik)*, *Hangat & Nyaman (Ruangan AC / Hujan)*.
   - Menampilkan **Top-5 kombinasi OOTD terbaik** yang beragam lengkap dengan persentase kecocokan, *color swatches*, badge kriteria, dan *Stylist Note*.
4. **👗 Katalog Lemari Digital (`Wardrobe` — `72 Item` Bawaan):**
   - Koleksi starter di `data/wardrobe.json` berisi **72 item busana** yang terbagi dalam 4 kategori utama (**26 Atasan, 18 Bawahan, 13 Outer, 15 Alas Kaki**).
   - Dilengkapi pencarian real-time, filter kategori pil, dialog **Tambah Busana Baru** dengan dukungan upload foto lokal (`PNG`, `JPG`, `WEBP`) ber-path relatif portabel, serta hapus pakaian aman.
   - Jika item belum memiliki foto, sistem otomatis menampilkan visual *fallback* warna asli pakaian beserta ikon kategorinya.
5. **🪄 Studio Mix & Match (Manekin Digital Interaktif):**
   - Merakit setelan secara visual dari atas ke bawah (**Outer → Atasan → Bawahan → Alas Kaki**) menggunakan tombol geser atau fitur **Acak Kombinasi (Shuffle)**.
   - Panel **Live Style Evaluator** dilengkapi pemilih **Untuk Acara / Agenda** yang langsung menghitung skor kecocokan, harmoni warna, dan level formalitas rata-rata (`1–5`) secara *real-time* sekaligus menyimpannya sesuai acara terpilih.
6. **❤️ Koleksi Favorit (`Saved Outfits`):**
   - Menyimpan setelan andalan dari hasil rekomendasi maupun rakitan Studio untuk dipakai kembali atau dihapus kapan saja.
7. **📊 Analitik Lemari & Riwayat Pemakaian (`Analisis & Summary`):**
   - Memantau persentase utilisasi lemari, distribusi warna dominan, pakaian paling sering dipakai (*MVP*), pakaian terlupakan (`> 30 hari`), dan riwayat OOTD harian.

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
4. **Sorting & 3-Pass Diversity Selection:** Mengurutkan skor tertinggi lalu memilih **Top-5** dengan mewajibkan **Atasan dan Bawahan unik** agar hasil tidak monoton.

---

## 📂 Struktur Proyek

```text
OutfitEngine FLET/
├── main.py                         # Entry point aplikasi Flet
├── seed_data.py                    # Script sinkronisasi/reset katalog awal (default & tamu)
├── requirements.txt                # Dependensi (flet, flet-desktop)
├── data/
│   ├── wardrobe.json               # Template katalog starter (72 item)
│   ├── users.json                  # Database akun terdaftar (password ter-hash PBKDF2)
│   ├── wear_history.json           # Template riwayat pemakaian OOTD
│   ├── saved_outfits.json          # Template setelan favorit
│   ├── images/                     # Aset foto pakaian bawaan (path relatif portabel)
│   └── users/<user_id>/            # Penyimpanan lemari terisolasi per akun (USR-DEFAULT, USR-GUEST, dll.)
├── models/
│   ├── constants.py                # Kategori, palet, warna hex, preset acara & cuaca
│   ├── clothing_item.py            # Model entitas pakaian (ClothingItem & turunannya)
│   ├── outfit.py                   # Model satu setelan lengkap (Outfit)
│   └── user.py                     # Model entitas akun pengguna (User)
├── services/
│   ├── auth_service.py             # Autentikasi lokal, registrasi, sesi, & Mode Tamu
│   ├── data_manager.py             # Manajemen JSON multi-user & penyimpanan gambar portabel
│   ├── color_engine.py             # Mesin evaluasi harmoni pasangan warna
│   ├── recommendation_engine.py    # Mesin rekomendasi multi-kriteria & diversity filter
│   └── analytics_engine.py         # Perhitungan statistik & utilisasi lemari
├── gui/
│   ├── app.py                      # Shell utama aplikasi, auth flow, sidebar & status bar
│   ├── theme.py                    # Token desain terpusat "Outfit Journey" (Theme & LoginTheme)
│   ├── components/                 # Komponen UI reusable (ItemCard, OutfitPreview, ChipSelector, dll.)
│   └── pages/                      # 7 Halaman UI (Login, Dashboard, Criteria, Wardrobe, Studio, Saved, Analytics)
├── design/                         # Design system, token JSON, dan mockup visual terbaru
└── docs/
    └── PRD_Outfit_Journey.md       # Dokumen perencanaan & PRD lengkap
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

*(Opsional)* Jika ingin mereset ulang katalog akun `admin` & `Mode Tamu` dari template master `72 item` di `data/wardrobe.json`:
```bash
python seed_data.py
```
*(Gunakan `python seed_data.py --minimal` hanya jika ingin membuat ulang katalog minimal `20 item` dari nol.)*

---

*Dikembangkan oleh Kelompok 3 Mahasiswa — Pemrograman Dasar 2026*
