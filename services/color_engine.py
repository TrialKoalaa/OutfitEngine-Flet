"""
services/color_engine.py — Mesin Evaluasi Harmoni Warna Pakaian.
Menerapkan logika percabangan, dictionary lookup, tuple/set operations untuk menilai keserasian warna.
"""

from typing import Tuple, List
from models.constants import NEUTRAL_COLORS, SPECIAL_HARMONY_PAIRS


class ColorEngine:
    """Mesin yang menghitung kecocokan warna antar pakaian."""

    # Pasangan warna yang sebaiknya dihindari (clashing/bentrok)
    CLASHING_PAIRS = {
        frozenset(["Merah Maroon", "Hijau Army"]),
        frozenset(["Kuning Mustard", "Pink Pastel"]),
        frozenset(["Coklat", "Hitam"]),  # Beberapa aliran gaya menganggap coklat gelap & hitam kurang kontras
    }

    @classmethod
    def get_pair_score(cls, color1: str, color2: str) -> float:
        """
        Menghitung skor kecocokan antara 2 warna pakaian.
        Skala: 10 (kurang serasi) s/d 30 (sangat serasi/sempurna).
        """
        if not color1 or not color2:
            return 20.0

        pair = frozenset([color1, color2])

        # 1. Cek pasangan harmoni khusus berbobot tinggi (Special Pairs)
        if pair in SPECIAL_HARMONY_PAIRS:
            return 30.0

        # 2. Cek apakah ada pasangan warna yang bertabrakan (Clashing)
        if pair in cls.CLASHING_PAIRS:
            return 12.0

        # 3. Warna Monokromatik (Warna yang sama, misal All Black atau Navy-on-Navy)
        if color1 == color2:
            if color1 in NEUTRAL_COLORS:
                return 28.0  # All black / all white sangat aman & keren
            return 22.0      # Warna mencolok yang sama dari atas ke bawah cukup berani

        # 4. Kombinasi Netral + Netral (Contoh: Putih + Hitam, Khaki + Navy, Abu-abu + Putih)
        if color1 in NEUTRAL_COLORS and color2 in NEUTRAL_COLORS:
            return 27.0

        # 5. Kombinasi Satu Netral + Satu Warna Aksen (Paling umum & disarankan)
        # Contoh: Kaos Putih Netral + Celana Merah Maroon, atau Baju Mustard + Celana Hitam Netral
        if (color1 in NEUTRAL_COLORS) or (color2 in NEUTRAL_COLORS):
            return 25.0

        # 6. Dua warna non-netral berbeda (Bisa serasi tapi berisiko terlalu ramai)
        return 18.0

    @classmethod
    def calculate_outfit_color_score(
        cls,
        top_color: str,
        bottom_color: str,
        shoes_color: str,
        outer_color: str = None
    ) -> Tuple[float, str]:
        """
        Menghitung total skor keserasian warna satu set outfit utuh (Maksimal 35 Poin).
        Mengembalikan tuple: (skor_warna, catatan_evaluasi).
        """
        # Evaluasi pasangan utama: Atasan vs Bawahan (Paling dominan)
        score_top_bottom = cls.get_pair_score(top_color, bottom_color)

        # Evaluasi pasangan alas kaki: Sepatu vs Bawahan
        score_bottom_shoes = cls.get_pair_score(bottom_color, shoes_color)

        # Evaluasi outer jika ada
        if outer_color:
            score_outer_top = cls.get_pair_score(outer_color, top_color)
            score_outer_bottom = cls.get_pair_score(outer_color, bottom_color)
            # Rata-rata bobot warna dengan outer
            avg_pair = (score_top_bottom * 0.4) + (score_bottom_shoes * 0.2) + (score_outer_top * 0.2) + (score_outer_bottom * 0.2)
        else:
            # Tanpa outer, bobot terpusat di top vs bottom dan bottom vs shoes
            avg_pair = (score_top_bottom * 0.65) + (score_bottom_shoes * 0.35)

        # Konversi ke skala 35 poin
        # avg_pair berkisar antara 10 s/d 30 -> dipetakan ke 10 s/d 35
        normalized_score = ((avg_pair - 10) / 20) * 25 + 10
        normalized_score = max(5.0, min(35.0, normalized_score))

        # Feedback naratif
        if normalized_score >= 30:
            feedback = "Kombinasi warna sangat harmonis dan berkelas."
        elif normalized_score >= 24:
            feedback = "Perpaduan warna seimbang dan aman dipandang."
        else:
            feedback = "Warna agak kontras, pertimbangkan memadukan dengan warna netral."

        return normalized_score, feedback
