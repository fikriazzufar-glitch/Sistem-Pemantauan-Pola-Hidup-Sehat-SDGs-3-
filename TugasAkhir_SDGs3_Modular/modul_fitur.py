"""
Modul Fitur (modul_fitur.py)
Mengatur alur interaksi antarmuka pengguna untuk setiap menu di aplikasi:
1. Pengaturan & Tampilan Profil (Kalkulator BMI)
2. Pencatatan Aktivitas Pola Hidup Harian
3. Evaluasi Skor SDGs 3 Harian & Saran Preventif
4. Riwayat & Analisis Statistik Pemantauan
5. Informasi Edukasi Terkait SDGs 3
6. Reset / Pengosongan Data
"""

from datetime import datetime
from modul_utilitas import (
    jeda, cetak_garis, cetak_header, 
    input_angka_positif, input_integer_rentang
)
from modul_data import simpan_data
from modul_kesehatan import (
    hitung_bmi, hitung_kebutuhan_air, 
    evaluasi_skor_kesehatan, buat_rekomendasi_preventif
)

def menu_profil(data):
    """Menampilkan dan memperbarui data profil pengguna serta status BMI."""
    cetak_header("Profil Pengguna & Kalkulator IMT (BMI)")
    profil = data.get("profil")
    
    if profil:
        print("[ Data Profil Pengguna Saat Ini ]")
        print(f"Nama Lengkap        : {profil['nama']}")
        print(f"Usia                : {profil['usia']} tahun")
        print(f"Jenis Kelamin       : {profil['gender']}")
        print(f"Tinggi Badan        : {profil['tinggi']} cm")
        print(f"Berat Badan         : {profil['berat']} kg")
        
        bmi, kategori, anjuran = hitung_bmi(profil['berat'], profil['tinggi'])
        target_air = hitung_kebutuhan_air(profil['berat'])
        
        cetak_garis("-")
        print(f"Nilai IMT / BMI     : {bmi}")
        print(f"Kategori Status     : {kategori}")
        print(f"Target Kebutuhan Air: {target_air} ml / hari")
        print(f"Anjuran SDGs 3      : {anjuran}")
        cetak_garis("-")
        
        ubah = input("\nApakah Anda ingin memperbarui profil? (y/n): ").strip().lower()
        if ubah != 'y':
            return
            
    print("\nSilakan masukkan data profil Anda:")
    nama = input("Nama Pengguna         : ").strip()
    while not nama:
        print("[!] Nama tidak boleh kosong!")
        nama = input("Nama Pengguna         : ").strip()
        
    usia = input_integer_rentang("Usia (tahun)          : ", 5, 120)
    
    print("\nPilih Jenis Kelamin:")
    print("1. Laki-laki")
    print("2. Perempuan")
    pilih_jk = input_integer_rentang("Pilihan (1/2)         : ", 1, 2)
    gender = "Laki-laki" if pilih_jk == 1 else "Perempuan"
    
    tinggi = input_angka_positif("Tinggi Badan (cm)     : ", float)
    berat = input_angka_positif("Berat Badan (kg)      : ", float)
    
    data["profil"] = {
        "nama": nama,
        "usia": usia,
        "gender": gender,
        "tinggi": tinggi,
        "berat": berat,
        "terakhir_update": datetime.now().strftime("%Y-%m-%d %H:%M")
    }
    
    simpan_data(data)
    print("\n[+] Profil berhasil disimpan!")
    jeda()

def menu_catat_harian(data):
    """Mencatat kebiasaan dan aktivitas hidup sehat harian."""
    cetak_header("Pencatatan Pola Hidup Harian")
    
    if not data.get("profil"):
        print("[!] Anda belum mengisi profil.")
        print("Silakan lengkapi profil terlebih dahulu di Menu [1].")
        jeda()
        return

    tanggal_hari_ini = datetime.now().strftime("%Y-%m-%d")
    print(f"Mencatat data untuk tanggal: {tanggal_hari_ini}\n")
    
    # Cek apakah tanggal hari ini sudah pernah dicatat sebelumnya
    riwayat = data.get("riwayat", [])
    catatan_lama = None
    for item in riwayat:
        if item.get("tanggal") == tanggal_hari_ini:
            catatan_lama = item
            break
            
    if catatan_lama:
        print(f"[i] Sudah ada catatan untuk hari ini ({tanggal_hari_ini}).")
        ganti = input("Apakah Anda ingin memperbarui data hari ini? (y/n): ").strip().lower()
        if ganti != 'y':
            return

    target_air = hitung_kebutuhan_air(data["profil"]["berat"])
    
    print("\n--- 1. Hidrasi Tubuh ---")
    print(f"Target kebutuhan air harian Anda: {target_air} ml")
    air_ml = input_angka_positif("Jumlah air yang sudah diminum (ml): ", float)
    
    print("\n--- 2. Aktivitas Fisik / Olahraga (Rekomendasi WHO: Min. 30 Menit) ---")
    jenis_olahraga = input("Jenis olahraga / aktivitas (cth: Lari, Jalan, Bersepeda, Senam): ").strip()
    if not jenis_olahraga:
        jenis_olahraga = "Aktivitas Ringan"
    durasi_olahraga = input_angka_positif("Durasi olahraga (menit, isi 0 jika istirahat): ", float)
    
    print("\n--- 3. Pola Istirahat & Tidur ---")
    durasi_tidur = input_angka_positif("Total durasi tidur semalam (jam, cth: 7.5): ", float)
    print("Kualitas tidur yang Anda rasakan:")
    print("1. Sangat Nyenyak & Bugar")
    print("2. Cukup Nyenyak")
    print("3. Sering Terbangun / Kurang Nyenyak")
    pilih_tidur = input_integer_rentang("Pilih (1-3): ", 1, 3)
    kualitas_map = {1: "Sangat Nyenyak", 2: "Cukup Nyenyak", 3: "Kurang Nyenyak"}
    kualitas_tidur = kualitas_map[pilih_tidur]
    
    print("\n--- 4. Pola Gizi & Nutrisi ---")
    print("Jawab pertanyaan berikut dengan (y/n):")
    makan_sayur = input("- Apakah Anda makan sayur dan buah hari ini? (y/n): ").strip().lower() == 'y'
    hindari_junk = input("- Apakah Anda berhasil membatasi makanan tinggi gula/garam/lemak (junk food)? (y/n): ").strip().lower() == 'y'
    sarapan = input("- Apakah Anda sarapan bergizi sebelum beraktivitas? (y/n): ").strip().lower() == 'y'
    
    print("\n--- 5. Evaluasi Kesejahteraan Mental (SDGs 3 Mood Check) ---")
    print("Bagaimana tingkat stres / suasana hati Anda hari ini?")
    print("1. Rileks & Bahagia")
    print("2. Biasa Saja (Stabil)")
    print("3. Agak Tertekan / Stres")
    pilih_mood = input_integer_rentang("Pilih (1-3): ", 1, 3)
    mood_map = {1: "Rileks & Bahagia", 2: "Stabil", 3: "Stres / Tertekan"}
    mood = mood_map[pilih_mood]
    
    catatan_baru = {
        "tanggal": tanggal_hari_ini,
        "air_ml": air_ml,
        "olahraga_jenis": jenis_olahraga,
        "olahraga_menit": durasi_olahraga,
        "tidur_jam": durasi_tidur,
        "tidur_kualitas": kualitas_tidur,
        "makan_sayur_buah": makan_sayur,
        "hindari_junkfood": hindari_junk,
        "sarapan": sarapan,
        "mood": mood,
        "waktu_input": datetime.now().strftime("%H:%M:%S")
    }
    
    if catatan_lama:
        riwayat.remove(catatan_lama)
    riwayat.append(catatan_baru)
    data["riwayat"] = riwayat
    
    simpan_data(data)
    print("\n[+] Catatan harian berhasil disimpan!")
    jeda()

def menu_evaluasi_harian(data):
    """Menampilkan evaluasi skor kesehatan dan rekomendasi preventif SDGs 3."""
    cetak_header("Evaluasi Skor Pola Hidup Sehat (SDGs 3 Score)")
    
    if not data.get("profil"):
        print("[!] Profil belum diisi. Silakan lengkapi di Menu [1].")
        jeda()
        return
        
    riwayat = data.get("riwayat", [])
    if not riwayat:
        print("[!] Belum ada catatan harian.")
        print("Silakan catat kebiasaan hari ini di Menu [2].")
        jeda()
        return
        
    tanggal_hari_ini = datetime.now().strftime("%Y-%m-%d")
    catatan = next((item for item in riwayat if item.get("tanggal") == tanggal_hari_ini), None)
    
    if not catatan:
        catatan = riwayat[-1]
        print(f"[i] Menampilkan evaluasi catatan terakhir ({catatan['tanggal']})\n")
    else:
        print(f"[i] Evaluasi Pola Hidup Hari Ini ({tanggal_hari_ini})\n")
        
    target_air = hitung_kebutuhan_air(data["profil"]["berat"])
    skor = evaluasi_skor_kesehatan(catatan, target_air)
    
    print(f"Nama Pengguna : {data['profil']['nama']}")
    print(f"Total Skor    : {skor['total']} / 100  {skor['badge']}")
    print(f"Predikat      : {skor['predikat']}")
    cetak_garis("-")
    print("Rincian Poin Indikator:")
    print(f"1. Hidrasi Tubuh        : {skor['hidrasi']} / 25.0 (Tercapai {int(catatan['air_ml'])} dari target {target_air} ml)")
    print(f"2. Aktivitas Fisik      : {skor['olahraga']} / 25.0 (Durasi {int(catatan['olahraga_menit'])} mnt - {catatan['olahraga_jenis']})")
    print(f"3. Durasi & Pola Tidur  : {skor['tidur']} / 25.0 (Durasi {catatan['tidur_jam']} jam - {catatan['tidur_kualitas']})")
    print(f"4. Kualitas Gizi/Nutrisi: {skor['gizi']} / 25.0")
    print(f"5. Suasana Hati / Mental: {catatan['mood']}")
    cetak_garis("-")
    
    print("\n[ Saran & Tindakan Preventif SDGs 3 ]:")
    daftar_saran = buat_rekomendasi_preventif(catatan, target_air)
    for s in daftar_saran:
        print(s)
        
    jeda()

def menu_riwayat_dan_statistik(data):
    """Menampilkan tabel rekap catatan harian dan perhitungan rata-rata statistik."""
    cetak_header("Riwayat & Statistik Pemantauan")
    
    riwayat = data.get("riwayat", [])
    if not riwayat:
        print("[!] Belum ada data riwayat yang tersimpan.")
        jeda()
        return
        
    target_air = hitung_kebutuhan_air(data.get("profil", {}).get("berat", 60))
    print(f"Total Hari Tercatat: {len(riwayat)} Hari")
    cetak_garis("-")
    
    print(f"{'No':<3} | {'Tanggal':<10} | {'Air (ml)':<8} | {'Olahraga':<10} | {'Tidur':<6} | {'Skor':<5} | {'Mood':<12}")
    cetak_garis("-")
    
    total_air = sum(item["air_ml"] for item in riwayat)
    total_olahraga = sum(item["olahraga_menit"] for item in riwayat)
    total_tidur = sum(item["tidur_jam"] for item in riwayat)
    total_skor = 0
    
    for i, item in enumerate(riwayat, 1):
        info_skor = evaluasi_skor_kesehatan(item, target_air)
        skor = info_skor["total"]
        total_skor += skor
        
        olahraga_str = f"{int(item['olahraga_menit'])} mnt"
        tidur_str = f"{item['tidur_jam']} j"
        print(f"{i:<3} | {item['tanggal']:<10} | {int(item['air_ml']):<8} | {olahraga_str:<10} | {tidur_str:<6} | {skor:<5} | {item['mood']:<12}")
        
    cetak_garis("-")
    n = len(riwayat)
    print("[ Ringkasan Rata-Rata ]")
    print(f"• Rata-rata Konsumsi Air    : {round(total_air / n, 1)} ml / hari")
    print(f"• Rata-rata Durasi Olahraga : {round(total_olahraga / n, 1)} menit / hari")
    print(f"• Rata-rata Durasi Tidur    : {round(total_tidur / n, 1)} jam / malam")
    print(f"• Rata-rata Skor Kesehatan  : {round(total_skor / n, 1)} / 100")
    cetak_garis("-")
    jeda()

def menu_edukasi_sdgs3():
    """Menampilkan wawasan singkat mengenai relevansi program dengan SDGs 3."""
    cetak_header("Edukasi SDGs 3: Kehidupan Sehat dan Sejahtera")
    print("""
TENTANG SUSTAINABLE DEVELOPMENT GOALS (SDGs) NOMOR 3:
"Memastikan kehidupan yang sehat dan mendukung kesejahteraan bagi
 semua orang untuk semua usia."

Fokus Program: Target 3.4 (Pencegahan Penyakit Tidak Menular / PTM)
------------------------------------------------------------------
Penyakit seperti diabetes, hipertensi, obesitas, dan penyakit jantung
kini meningkat pada usia muda akibat gaya hidup kurang gerak (sedentary),
sering begadang saat tugas, dan konsumsi makanan instan.

TIPS HIDUP SEHAT MAHASISWA TEKNIK INFORMATIKA:
1. Selalu sediakan air minum di samping laptop saat ngoding.
2. Terapkan aturan 20-20-20 (tiap 20 menit menatap layar, istirahatkan
   mata dengan melihat jarak 20 kaki selama 20 detik).
3. Lakukan peregangan (stretching) agar terhindar dari nyeri punggung.
4. Jaga kualitas tidur 7 - 9 jam demi memelihara fokus & daya ingat.
""")
    jeda()

def menu_reset_data(data):
    """Mereset data aplikasi jika pengguna ingin memulai dari awal."""
    cetak_header("Reset / Hapus Data Aplikasi")
    print("[PERINGATAN] Seluruh data profil dan riwayat akan dihapus permanen!")
    konfirmasi = input("Ketik 'HAPUS' untuk melanjutkan reset: ").strip()
    
    if konfirmasi == "HAPUS":
        data["profil"] = None
        data["riwayat"] = []
        simpan_data(data)
        print("\n[+] Data berhasil direset kembali ke kondisi awal.")
    else:
        print("\n[i] Reset dibatalkan. Data Anda tetap tersimpan aman.")
    jeda()
