"""
Modul Data (modul_data.py)
Mengelola penyimpanan dan pemuatan data aplikasi ke berkas JSON lokal.
"""

import os
import json

# Tentukan lokasi berkas data agar selalu relatif terhadap folder proyek ini
FOLDER_PROYEK = os.path.dirname(os.path.abspath(__file__))
FILE_DATABASE = os.path.join(FOLDER_PROYEK, "data_kesehatan.json")

def muat_data():
    """
    Membaca data dari file JSON. 
    Jika file belum ada, sistem akan membuat struktur default.
    """
    if not os.path.exists(FILE_DATABASE):
        data_default = {
            "profil": None,
            "riwayat": []
        }
        simpan_data(data_default)
        return data_default
    
    try:
        with open(FILE_DATABASE, "r", encoding="utf-8") as file:
            return json.load(file)
    except Exception as error:
        print(f"[!] Gagal membaca data: {error}")
        return {"profil": None, "riwayat": []}

def simpan_data(data):
    """Menyimpan data dictionary ke file JSON secara terstruktur."""
    try:
        with open(FILE_DATABASE, "w", encoding="utf-8") as file:
            json.dump(data, file, indent=4)
        return True
    except Exception as error:
        print(f"[!] Gagal menyimpan data: {error}")
        return False
