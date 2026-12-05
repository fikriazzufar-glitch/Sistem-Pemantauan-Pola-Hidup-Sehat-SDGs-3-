"""
================================================================================
TUGAS AKHIR SEMESTER 1 - PEMROGRAMAN DASAR (TEKNIK INFORMATIKA)
Topik        : Sistem Pemantauan Pola Hidup Sehat (SDGs 3 Health Monitor)
Arsitektur   : Pemrograman Modular Berbasis CLI (Terminal) Python
================================================================================
File ini merupakan 'Main Entry Point' (titik masuk utama program).
Kode telah dimodularisasi ke dalam modul-modul terpisah:
- modul_utilitas.py  : Fungsi pembantu CLI & validasi input
- modul_data.py      : Pengelolaan database JSON
- modul_kesehatan.py : Algoritma IMT, hidrasi, dan skor SDGs 3
- modul_fitur.py     : Alur antarmuka setiap menu aplikasi
================================================================================
"""

import sys
from datetime import datetime

# Mengimpor modul-modul yang telah dipisahkan
from modul_data import muat_data
from modul_utilitas import bersihkan_layar, cetak_garis, jeda
from modul_fitur import (
    menu_profil,
    menu_catat_harian,
    menu_evaluasi_harian,
    menu_riwayat_dan_statistik,
    menu_edukasi_sdgs3,
    menu_reset_data
)

def tampilkan_menu_utama(nama_user):
    """Menampilkan antarmuka menu utama di terminal."""
    bersihkan_layar()
    cetak_garis("=")
    print("  SISTEM PEMANTAUAN POLA HIDUP SEHAT (SDGs 3 MONITOR)  ".center(65))
    print("  Program Modular - Semester 1 Teknik Informatika  ".center(65))
    cetak_garis("=")
    print(f" Pengguna Aktif : {nama_user}")
    print(f" Tanggal Sistem : {datetime.now().strftime('%A, %d %B %Y')}")
    cetak_garis("-")
    print(" [1] Profil Pengguna & Kalkulator IMT (BMI)")
    print(" [2] Catat Aktivitas & Pola Hidup Harian")
    print(" [3] Evaluasi Skor Pola Hidup Sehat (SDGs 3 Health Score)")
    print(" [4] Lihat Riwayat & Analisis Statistik")
    print(" [5] Edukasi & Informasi Relevansi SDGs 3")
    print(" [6] Reset / Hapus Data Aplikasi")
    print(" [0] Keluar dari Program")
    cetak_garis("=")

def main():
    """Fungsi utama pengendali jalannya program (Main Loop)."""
    while True:
        # Muat data terbaru dari berkas JSON
        data = muat_data()
        profil = data.get("profil")
        nama_user = profil["nama"] if profil else "Tamu (Belum Diatur)"
        
        tampilkan_menu_utama(nama_user)
        pilihan = input("Masukkan pilihan menu [0-6]: ").strip()
        
        if pilihan == "1":
            menu_profil(data)
        elif pilihan == "2":
            menu_catat_harian(data)
        elif pilihan == "3":
            menu_evaluasi_harian(data)
        elif pilihan == "4":
            menu_riwayat_dan_statistik(data)
        elif pilihan == "5":
            menu_edukasi_sdgs3()
        elif pilihan == "6":
            menu_reset_data(data)
        elif pilihan == "0":
            bersihkan_layar()
            cetak_garis("=")
            print(" Terima kasih telah menggunakan SDGs 3 Health Monitor! ".center(65))
            print(" 'Kesehatan yang baik adalah fondasi masa depan gemilang.' ".center(65))
            cetak_garis("=")
            sys.exit(0)
        else:
            print("\n[!] Pilihan tidak valid. Silakan masukkan angka 0 sampai 6.")
            jeda()

if __name__ == "__main__":
    main()
