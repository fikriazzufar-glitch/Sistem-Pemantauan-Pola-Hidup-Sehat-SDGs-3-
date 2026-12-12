"""
Modul Utilitas (modul_utilitas.py)
Berisi fungsi-fungsi pembantu untuk antarmuka terminal (CLI) dan validasi input.
"""

import os

def bersihkan_layar():
    """Membersihkan layar terminal."""
    os.system('cls' if os.name == 'nt' else 'clear')

def jeda():
    """Menahan tampilan sampai pengguna menekan Enter."""
    input("\nTekan [ENTER] untuk melanjutkan...")

def cetak_garis(karakter="=", panjang=65):
    """Mencetak garis pemisah visual."""
    print(karakter * panjang)

def cetak_header(judul):
    """Mencetak judul halaman dengan format rapi."""
    bersihkan_layar()
    cetak_garis("=")
    print(f" {judul.upper()} ".center(65, "="))
    cetak_garis("=")
    print()

def input_angka_positif(pesan, tipe=float, izinkan_nol=False):
    """
    Validasi input angka positif (atau non-negatif jika izinkan_nol=True)
    dengan error handling (try-except) agar program tidak crash.
    """
    while True:
        try:
            nilai = tipe(input(pesan))
            if izinkan_nol:
                if nilai < 0:
                    print("[!] Nilai tidak boleh negatif. Coba lagi.")
                    continue
            else:
                if nilai <= 0:
                    print("[!] Nilai harus lebih dari 0. Coba lagi.")
                    continue
            return nilai
        except ValueError:
            print("[!] Input harus berupa angka. Silakan ulangi.")

def input_integer_rentang(pesan, min_val, max_val):
    """Validasi input bilangan bulat dalam rentang tertentu."""
    while True:
        try:
            nilai = int(input(pesan))
            if min_val <= nilai <= max_val:
                return nilai
            print(f"[!] Masukkan angka antara {min_val} sampai {max_val}.")
        except ValueError:
            print("[!] Harap masukkan bilangan bulat.")
