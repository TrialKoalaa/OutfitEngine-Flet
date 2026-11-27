"""
models/constants.py — Nilai konstanta dan pemetaan warna/kategori untuk OutfitEngine.
"""

# Kategori Utama
CATEGORIES = [
    "Atasan",
    "Bawahan",
    "Outer",
    "Alas Kaki",
    "Aksesoris"
]

# Ikon Representasi Kategori
CATEGORY_ICONS = {
    "Atasan": "👕",
    "Bawahan": "👖",
    "Outer": "🧥",
    "Alas Kaki": "👟",
    "Aksesoris": "🧢"
}

# Subkategori Populer per Kategori Utama
SUBCATEGORIES = {
    "Atasan": ["Kaos Polos", "Kaos Grafis", "Kemeja Formal", "Kemeja Kasual/Flanel", "Polo Shirt", "Batik"],
    "Bawahan": ["Celana Chino", "Celana Jeans", "Celana Bahan/Formal", "Celana Pendek", "Jogger/Cargo", "Rok"],
    "Outer": ["Jaket Denim", "Hoodie/Sweater", "Cardigan", "Blazer", "Jaket Bomber", "Jaket Parasut"],
    "Alas Kaki": ["Sneakers Kasual", "Sepatu Formal/Pantofel", "Loafers", "Sepatu Olahraga", "Sandal Kasual"],
    "Aksesoris": ["Topi", "Tas Ransel", "Tote Bag", "Jam Tangan", "Kacamata"]
}

# Pilihan Gaya / Vibe Penampilan
STYLE_VIBES = [
    "Semua Gaya (Bebas)",
    "Smart Casual",
    "Minimalist / Clean",
    "Earth Tone Vibe",
    "Streetwear / Kasual",
    "Formal Elegan"
]

# Preferensi Palet Warna
COLOR_PALETTES = [
    "Bebas / Semua Warna",
    "Monokrom (Hitam, Putih, Abu)",
    "Earth Tone (Khaki, Coklat, Hijau Army, Krem)",
    "Cool Tone (Navy, Denim/Biru, Putih, Abu)"
]

# Opsi Penggunaan Outer
OUTER_PREFERENCES = [
    "Fleksibel / Sesuai Kebutuhan",
    "Wajib Pakai Outer (Jaket/Blazer/Hoodie)",
    "Tanpa Outer (Atasan Saja)"
]

# Pilihan Warna & Representasi Hex Code untuk UI
COLOR_HEX_MAP = {
    "Hitam": "#1E1E1E",
    "Putih": "#F5F5F5",
    "Navy": "#1A2B4C",
    "Abu-abu": "#808080",
    "Khaki": "#C3B091",
    "Denim/Biru": "#3B6E8C",
    "Coklat": "#6E473B",
    "Hijau Army": "#4B5320",
    "Merah Maroon": "#6B1D2F",
    "Krem": "#EFEBD9",
    "Kuning Mustard": "#D4A017",
    "Pink Pastel": "#E8ADAA",
    "Lainnya": "#707B7C"
}
COLORS = list(COLOR_HEX_MAP.keys())

# Warna-warna Netral
NEUTRAL_COLORS = {"Hitam", "Putih", "Abu-abu", "Navy", "Khaki", "Krem"}

# Matriks Harmoni Warna Khusus (Pasangan warna yang sangat serasi / stylish)
SPECIAL_HARMONY_PAIRS = {
    frozenset(["Navy", "Khaki"]): 15,
    frozenset(["Hitam", "Putih"]): 15,
    frozenset(["Hitam", "Abu-abu"]): 12,
    frozenset(["Hijau Army", "Hitam"]): 12,
    frozenset(["Hijau Army", "Krem"]): 14,
    frozenset(["Merah Maroon", "Hitam"]): 13,
    frozenset(["Merah Maroon", "Abu-abu"]): 13,
    frozenset(["Denim/Biru", "Putih"]): 14,
    frozenset(["Denim/Biru", "Coklat"]): 12,
    frozenset(["Coklat", "Krem"]): 14,
    frozenset(["Kuning Mustard", "Navy"]): 14
}

# Tipe Acara / Agenda Pengguna
EVENT_PRESETS = {
    "Kuliah Santai": {
        "target_formality": 2,
        "allowed_categories": ["Atasan", "Bawahan", "Outer", "Alas Kaki"],
        "icon": "🎒"
    },
    "Presentasi / Seminar Kampus": {
        "target_formality": 4,
        "preferred_subcategories": ["Kemeja Formal", "Batik", "Blazer", "Celana Bahan/Formal", "Celana Chino", "Sepatu Formal/Pantofel", "Loafers"],
        "icon": "👔"
    },
    "Nongkrong / Hangout": {
        "target_formality": 2,
        "allowed_categories": ["Atasan", "Bawahan", "Outer", "Alas Kaki"],
        "icon": "☕"
    },
    "Acara Formal / Wisuda / Sidang": {
        "target_formality": 5,
        "preferred_subcategories": ["Kemeja Formal", "Batik", "Blazer", "Celana Bahan/Formal", "Sepatu Formal/Pantofel"],
        "icon": "🎓"
    },
    "Santai di Kos / Olahraga": {
        "target_formality": 1,
        "preferred_subcategories": ["Kaos Polos", "Celana Pendek", "Jogger/Cargo", "Sepatu Olahraga", "Sandal Kasual"],
        "icon": "🏃"
    }
}

# Kondisi Cuaca & Suhu Lingkungan
WEATHER_PRESETS = {
    "Normal / Sejuk": {
        "target_warmth": 2,
        "recommend_outer": False,
        "icon": "⛅"
    },
    "Adem & Ringan (Cuaca Terik)": {
        "target_warmth": 1,
        "recommend_outer": False,
        "icon": "☀️"
    },
    "Hangat & Nyaman (Ruangan AC / Hujan)": {
        "target_warmth": 3,
        "recommend_outer": True,
        "icon": "🌧️"
    }
}
