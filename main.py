"""
main.py — File Utama (Entry Point) Aplikasi OutfitEngine (Flet / Flutter).
Jalankan file ini untuk memulai aplikasi:
    python main.py
"""

import sys
import os

# Tambahkan direktori proyek ke sys.path agar impor modul berjalan lancar
PROJECT_ROOT = os.path.dirname(os.path.abspath(__file__))
if PROJECT_ROOT not in sys.path:
    sys.path.insert(0, PROJECT_ROOT)

from gui.app import OutfitEngineApp


def main() -> None:
    """Fungsi utama untuk menjalankan aplikasi OutfitEngine berbasis Flet."""
    try:
        app = OutfitEngineApp()
        app.mainloop()
    except Exception as e:
        print(f"\n[Fatal Error] Aplikasi berhenti karena kesalahan: {e}")
        import traceback
        traceback.print_exc()


if __name__ == "__main__":
    main()
