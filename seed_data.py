"""
seed_data.py — Script untuk mengisi katalog pakaian bawaan OutfitEngine.
Katalog ini sudah dikurasi langsung oleh tim pengembang (bukan diinput manual oleh user).
Kalian bisa menambahkan file foto kalian ke folder data/images/ dan mengaitkan path-nya di sini!
Jalankan dengan:
    python seed_data.py
"""

import sys
import os
from datetime import datetime, timedelta

PROJECT_ROOT = os.path.dirname(os.path.abspath(__file__))
if PROJECT_ROOT not in sys.path:
    sys.path.insert(0, PROJECT_ROOT)

from models import TopItem, BottomItem, OuterItem, FootwearItem
from services.data_manager import DataManager


def seed():
    dm = DataManager(PROJECT_ROOT)
    today = datetime.now().date()

    print("🌱 Memulai pengisian katalog pakaian kurasi OutfitEngine...")

    curated_items = [
        # ── ATASAN (TOPS) ──
        TopItem(
            item_id="TOP-001",
            name="Kaos Putih Polos Heavyweight",
            color="Putih",
            subcategory="Kaos Polos",
            formality=1,
            warmth=1,
            times_worn=12,
            last_worn_date=(today - timedelta(days=4)).strftime("%Y-%m-%d"),
            vibe="Minimalist / Clean"
        ),
        TopItem(
            item_id="TOP-002",
            name="Kemeja Flanel Navy Kotak",
            color="Navy",
            subcategory="Kemeja Kasual/Flanel",
            formality=3,
            warmth=2,
            times_worn=8,
            last_worn_date=(today - timedelta(days=6)).strftime("%Y-%m-%d"),
            vibe="Streetwear / Kasual"
        ),
        TopItem(
            item_id="TOP-003",
            name="Kemeja Formal Oxford Putih",
            color="Putih",
            subcategory="Kemeja Formal",
            formality=5,
            warmth=2,
            times_worn=4,
            last_worn_date=(today - timedelta(days=14)).strftime("%Y-%m-%d"),
            vibe="Formal Elegan"
        ),
        TopItem(
            item_id="TOP-004",
            name="Kaos Hitam Oversized",
            color="Hitam",
            subcategory="Kaos Polos",
            formality=1,
            warmth=1,
            times_worn=15,
            last_worn_date=(today - timedelta(days=2)).strftime("%Y-%m-%d"),
            vibe="Streetwear / Kasual"
        ),
        TopItem(
            item_id="TOP-005",
            name="Kemeja Batik Solo Lengan Panjang",
            color="Coklat",
            subcategory="Batik",
            formality=5,
            warmth=2,
            times_worn=3,
            last_worn_date=(today - timedelta(days=21)).strftime("%Y-%m-%d"),
            vibe="Formal Elegan"
        ),
        TopItem(
            item_id="TOP-006",
            name="Polo Shirt Hijau Army Pique",
            color="Hijau Army",
            subcategory="Polo Shirt",
            formality=3,
            warmth=2,
            times_worn=7,
            last_worn_date=(today - timedelta(days=7)).strftime("%Y-%m-%d"),
            vibe="Earth Tone Vibe"
        ),
        TopItem(
            item_id="TOP-007",
            name="Kemeja Linen Santai Krem",
            color="Krem",
            subcategory="Kemeja Kasual/Flanel",
            formality=3,
            warmth=1,
            times_worn=5,
            last_worn_date=(today - timedelta(days=9)).strftime("%Y-%m-%d"),
            vibe="Earth Tone Vibe"
        ),

        # ── BAWAHAN (BOTTOMS) ──
        BottomItem(
            item_id="BTM-001",
            name="Celana Chino Slim Khaki",
            color="Khaki",
            subcategory="Celana Chino",
            formality=3,
            warmth=2,
            times_worn=10,
            last_worn_date=(today - timedelta(days=5)).strftime("%Y-%m-%d"),
            vibe="Earth Tone Vibe"
        ),
        BottomItem(
            item_id="BTM-002",
            name="Celana Jeans Denim Biru",
            color="Denim/Biru",
            subcategory="Celana Jeans",
            formality=2,
            warmth=2,
            times_worn=14,
            last_worn_date=(today - timedelta(days=3)).strftime("%Y-%m-%d"),
            vibe="Smart Casual"
        ),
        BottomItem(
            item_id="BTM-003",
            name="Celana Bahan Formal Ankle Hitam",
            color="Hitam",
            subcategory="Celana Bahan/Formal",
            formality=5,
            warmth=2,
            times_worn=5,
            last_worn_date=(today - timedelta(days=15)).strftime("%Y-%m-%d"),
            vibe="Formal Elegan"
        ),
        BottomItem(
            item_id="BTM-004",
            name="Celana Chino Abu-abu Gelap",
            color="Abu-abu",
            subcategory="Celana Chino",
            formality=3,
            warmth=2,
            times_worn=6,
            last_worn_date=(today - timedelta(days=7)).strftime("%Y-%m-%d"),
            vibe="Minimalist / Clean"
        ),
        BottomItem(
            item_id="BTM-005",
            name="Celana Cargo Santai Hijau Army",
            color="Hijau Army",
            subcategory="Jogger/Cargo",
            formality=2,
            warmth=2,
            times_worn=9,
            last_worn_date=(today - timedelta(days=8)).strftime("%Y-%m-%d"),
            vibe="Streetwear / Kasual"
        ),

        # ── OUTER / JAKET ──
        OuterItem(
            item_id="OUT-001",
            name="Jaket Denim Biru Klasik",
            color="Denim/Biru",
            subcategory="Jaket Denim",
            formality=2,
            warmth=2,
            times_worn=11,
            last_worn_date=(today - timedelta(days=4)).strftime("%Y-%m-%d"),
            vibe="Smart Casual"
        ),
        OuterItem(
            item_id="OUT-002",
            name="Hoodie Pullover Abu-abu Misty",
            color="Abu-abu",
            subcategory="Hoodie/Sweater",
            formality=1,
            warmth=3,
            times_worn=16,
            last_worn_date=(today - timedelta(days=2)).strftime("%Y-%m-%d"),
            vibe="Streetwear / Kasual"
        ),
        OuterItem(
            item_id="OUT-003",
            name="Blazer Semi-Formal Navy",
            color="Navy",
            subcategory="Blazer",
            formality=5,
            warmth=2,
            times_worn=2,
            last_worn_date=(today - timedelta(days=35)).strftime("%Y-%m-%d"),
            vibe="Smart Casual"
        ),
        OuterItem(
            item_id="OUT-004",
            name="Cardigan Rajut Coklat Kopi",
            color="Coklat",
            subcategory="Cardigan",
            formality=3,
            warmth=2,
            times_worn=5,
            last_worn_date=(today - timedelta(days=12)).strftime("%Y-%m-%d"),
            vibe="Earth Tone Vibe"
        ),

        # ── ALAS KAKI (FOOTWEAR) ──
        FootwearItem(
            item_id="FTW-001",
            name="Sneakers Putih Kulit Kasual",
            color="Putih",
            subcategory="Sneakers Kasual",
            formality=2,
            warmth=2,
            times_worn=20,
            last_worn_date=(today - timedelta(days=1)).strftime("%Y-%m-%d"),
            vibe="Minimalist / Clean"
        ),
        FootwearItem(
            item_id="FTW-002",
            name="Sepatu Formal Pantofel Hitam",
            color="Hitam",
            subcategory="Sepatu Formal/Pantofel",
            formality=5,
            warmth=2,
            times_worn=4,
            last_worn_date=(today - timedelta(days=16)).strftime("%Y-%m-%d"),
            vibe="Formal Elegan"
        ),
        FootwearItem(
            item_id="FTW-003",
            name="Sneakers Canvas Hitam Low",
            color="Hitam",
            subcategory="Sneakers Kasual",
            formality=2,
            warmth=2,
            times_worn=13,
            last_worn_date=(today - timedelta(days=3)).strftime("%Y-%m-%d"),
            vibe="Streetwear / Kasual"
        ),
        FootwearItem(
            item_id="FTW-004",
            name="Loafers Kulit Coklat Tua",
            color="Coklat",
            subcategory="Loafers",
            formality=4,
            warmth=2,
            times_worn=5,
            last_worn_date=(today - timedelta(days=11)).strftime("%Y-%m-%d"),
            vibe="Smart Casual"
        ),
    ]

    dm.save_wardrobe(curated_items)
    print(f"✅ Berhasil memuat {len(curated_items)} pakaian kurasi ke data/wardrobe.json!")

    # Buat beberapa riwayat pemakaian OOTD
    dummy_history = [
        {
            "id": "LOG-01",
            "date": (today - timedelta(days=4)).strftime("%Y-%m-%d"),
            "outfit_name": "Kuliah Santai Senin",
            "top": {"name": "Kaos Putih Polos Heavyweight", "color": "Putih"},
            "bottom": {"name": "Celana Jeans Denim Biru", "color": "Denim/Biru"},
            "outer": {"name": "Jaket Denim Biru Klasik", "color": "Denim/Biru"},
            "footwear": {"name": "Sneakers Putih Kulit Kasual", "color": "Putih"},
            "score": 94.0,
            "notes": "Rekomendasi kriteria Smart Casual"
        },
        {
            "id": "LOG-02",
            "date": (today - timedelta(days=2)).strftime("%Y-%m-%d"),
            "outfit_name": "Nongkrong Malam Rabu",
            "top": {"name": "Kaos Hitam Oversized", "color": "Hitam"},
            "bottom": {"name": "Celana Chino Slim Khaki", "color": "Khaki"},
            "outer": {"name": "Hoodie Pullover Abu-abu Misty", "color": "Abu-abu"},
            "footwear": {"name": "Sneakers Canvas Hitam Low", "color": "Hitam"},
            "score": 90.0,
            "notes": "Rekomendasi kriteria Streetwear"
        }
    ]

    try:
        import json
        with open(dm.history_file, "w", encoding="utf-8") as f:
            json.dump(dummy_history, f, indent=2, ensure_ascii=False)
        print("✅ Berhasil membuat 2 catatan riwayat OOTD ke data/wear_history.json!")
    except Exception as e:
        print(f"Gagal menulis riwayat dummy: {e}")

    print("\n🎉 Sukses! Katalog pakaian kurasi telah diperbarui tanpa status laundry.")
    print("Sekarang pengguna bisa langsung memilih kriteria dan menikmati rekomendasi cerdas.")


if __name__ == "__main__":
    seed()
