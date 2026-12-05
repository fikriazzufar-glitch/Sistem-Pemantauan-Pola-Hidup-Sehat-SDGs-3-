"""
Modul Kesehatan (modul_kesehatan.py)
Menangani seluruh algoritma dan rumus perhitungan kesehatan berbasis SDGs 3:
- Indeks Massa Tubuh (IMT / BMI) Standar WHO Asia-Pasifik / Kemenkes RI
- Kebutuhan Hidrasi Harian
- Evaluasi Skor Gaya Hidup Sehat (0 - 100) & Rekomendasi Preventif
"""

def hitung_bmi(berat_kg, tinggi_cm):
    """
    Menghitung Indeks Massa Tubuh (BMI) dan menentukan kategorinya.
    Rumus: BMI = Berat (kg) / (Tinggi (m))^2
    """
    tinggi_m = tinggi_cm / 100
    bmi = round(berat_kg / (tinggi_m ** 2), 2)
    
    if bmi < 18.5:
        kategori = "Berat Badan Kurang (Underweight)"
        anjuran = "Perbanyak asupan gizi seimbang dan konsumsi protein berkualitas."
    elif 18.5 <= bmi <= 22.9:
        kategori = "Berat Badan Normal / Ideal"
        anjuran = "Pertahankan pola makan bergizi dan rutin berolahraga."
    elif 23.0 <= bmi <= 24.9:
        kategori = "Kelebihan Berat Badan (Overweight)"
        anjuran = "Kontrol kalori, kurangi gula dan lemak berlebih, serta aktif berolahraga."
    else:
        kategori = "Obesitas"
        anjuran = "Konsultasikan dengan dokter/ahli gizi dan mulailah defisit kalori sehat."
        
    return bmi, kategori, anjuran

def hitung_kebutuhan_air(berat_kg):
    """
    Menghitung kebutuhan konsumsi air harian (Hydration Requirement).
    Standar umum medis: 35 ml per kilogram berat badan.
    """
    return round(berat_kg * 35)

def evaluasi_skor_kesehatan(catatan, target_air):
    """
    Menilai skor pola hidup sehat harian (skala 0 - 100) berdasarkan 4 pilar:
    1. Hidrasi (25 poin)
    2. Aktivitas Fisik (25 poin)
    3. Kualitas Tidur (25 poin)
    4. Pola Gizi Seimbang (25 poin)
    """
    # 1. Skor Hidrasi (Maks 25)
    rasio_air = catatan["air_ml"] / target_air
    skor_hidrasi = min(1.0, rasio_air) * 25
    
    # 2. Skor Olahraga (Maks 25, Target WHO: 30 menit/hari)
    rasio_olahraga = catatan["olahraga_menit"] / 30.0
    skor_olahraga = min(1.0, rasio_olahraga) * 25
    
    # 3. Skor Tidur (Maks 25, Standar: 7-9 jam)
    jam_tidur = catatan["tidur_jam"]
    if 7.0 <= jam_tidur <= 9.0:
        skor_tidur = 25.0
    elif 6.0 <= jam_tidur < 7.0 or 9.0 < jam_tidur <= 10.0:
        skor_tidur = 18.0
    elif 4.0 <= jam_tidur < 6.0:
        skor_tidur = 10.0
    else:
        skor_tidur = 5.0
        
    # 4. Skor Pola Gizi (Maks 25)
    skor_gizi = 0.0
    if catatan.get("makan_sayur_buah", False):
        skor_gizi += 10.0
    if catatan.get("hindari_junkfood", False):
        skor_gizi += 8.0
    if catatan.get("sarapan", False):
        skor_gizi += 7.0
        
    total_skor = round(skor_hidrasi + skor_olahraga + skor_tidur + skor_gizi, 1)
    
    # Menentukan predikat
    if total_skor >= 85:
        predikat = "SANGAT SEHAT (Pola Hidup Berkelanjutan Optimal)"
        badge = "⭐⭐⭐⭐⭐"
    elif total_skor >= 70:
        predikat = "CUKUP SEHAT (Sudah Baik, Perlu Sedikit Optimasi)"
        badge = "⭐⭐⭐⭐"
    elif total_skor >= 50:
        predikat = "KURANG SEHAT (Perlu Evaluasi Kebiasaan Harian)"
        badge = "⭐⭐⭐"
    else:
        predikat = "PERINGATAN KESEHATAN (Segera Perbaiki Gaya Hidup)"
        badge = "⚠️"
        
    return {
        "total": total_skor,
        "predikat": predikat,
        "badge": badge,
        "hidrasi": round(skor_hidrasi, 1),
        "olahraga": round(skor_olahraga, 1),
        "tidur": round(skor_tidur, 1),
        "gizi": round(skor_gizi, 1)
    }

def buat_rekomendasi_preventif(catatan, target_air):
    """Menghasilkan daftar saran preventif sesuai indikator yang belum optimal."""
    saran = []
    
    if catatan["air_ml"] < target_air:
        selisih = target_air - catatan["air_ml"]
        saran.append(f"• [Hidrasi] Konsumsi air masih kurang {selisih} ml. Minum air cukup penting untuk metabolisme dan ginjal.")
        
    if catatan["olahraga_menit"] < 30:
        saran.append("• [Aktivitas Fisik] Target 30 menit belum tercapai. Cobalah jalan santai atau peregangan di sela belajar.")
        
    if catatan["tidur_jam"] < 7.0:
        saran.append("• [Tidur] Istirahat kurang dari 7 jam. Kurang tidur dapat menurunkan daya ingat dan sistem kekebalan tubuh.")
    elif catatan["tidur_jam"] > 9.0:
        saran.append("• [Tidur] Tidur melebihi 9 jam. Disarankan bangun lebih pagi dan beraktivitas di bawah sinar matahari.")
        
    if not catatan.get("makan_sayur_buah", False):
        saran.append("• [Nutrisi] Jangan lupa konsumsi sayur dan buah untuk memenuhi kebutuhan serat dan vitamin.")
        
    if not catatan.get("hindari_junkfood", False):
        saran.append("• [Nutrisi] Batasi makanan cepat saji serta konsumsi tinggi gula, garam, dan lemak (GGL).")
        
    if catatan.get("mood") == "Stres / Tertekan":
        saran.append("• [Kesehatan Mental] Istirahatlah sejenak dari layar komputer, lakukan teknik pernapasan, atau berbincanglah dengan teman.")
        
    if not saran:
        saran.append("• Luar biasa! Seluruh indikator kesehatan Anda hari ini terpenuhi secara optimal. Pertahankan!")
        
    return saran
