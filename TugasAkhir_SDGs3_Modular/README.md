## Judul Program

Sistem Pemantauan Pola Hidup Sehat (SDGs 3)

## Penjelasan Program

Program ini berjudul **Sistem Pemantauan Pola Hidup Sehat** Berbasis Python yang dirancang untuk mendukung **SDGs 3 - Kehidupan Sehat dan Sejahtera**, serta menggunakan JSON untuk menyimpan data pengguna / user. Sistem ini dapat membantu pengguna untuk mengevaluasi kesehatan tubuh mereka untuk mengetahui level kesehatan tubuh mereka secara efisien.

Aplikasi ini berjalan di terminal (CLI) dan menyediakan fitur lengkap mulai dari kalkulator Indeks Massa Tubuh (IMT/BMI) dan kebutuhan hidrasi harian, pencatatan lima indikator pola hidup sehat (konsumsi air, aktivitas fisik, kualitas tidur, pola gizi, serta suasana hati), evaluasi skor kesehatan skala 0–100 beserta rekomendasi tindakan preventif otomatis, hingga rekapitulasi statistik riwayat dan materi edukasi kesehatan.

## Fitur - fitur

1. **Profil Pengguna & Kalkulator IMT (BMI)** - Menampilkan data profil pengguna serta menunjukkan nilai IMT dari pengguna, jika sebelumnya sudah memasukkan nilai. Kalau tidak program akan meminta memasukkan data pengguna terlebih dahulu

2. **Catat Aktivitas & Pola Hidup Harian** - menampilkan pencatatan aktivitas dari pengguna dan pola hidup sehat seperti Pola Tidur dan Pola Gizi & Nutrisi

3. **Evaluasi Skor Pola Hidup Sehat (SDGs 3 Health Score)** - Evaluasi skor kesehatan pengguna dari Hidrasi Tubuh, Aktivitas Fisik, Durasi & Pola Tidur, Kualitas Gizi, dan Suasana Hati, serta menampilkan saran dari hasil evaluasi kesehatan.

4. **Lihat Riwayat & Analisis Statistik** - Menampilkan hasil riwayat pencatatan pengguna melalui tampilan tabel di terminal mengenai konsumsi air, waktu berolahraga, lama tidur, dan skor kesehatan selama menggunakan program ini

5. **Edukasi & Informasi Relevansi SDGs 3** - Menampilkan pesan edukasi mengenai tips hidup sehat serta langkah pencegahannya

6. **Reset / Hapus Data Aplikasi** - Untuk menghapus seluruh data yang sudah disimpan sebelumnya

## 📂 Struktur Modul & Pembagian Peran

Di dalam folder `TugasAkhir_SDGs3_Modular`, program dipecah menjadi:

TugasAkhir_SDGs3_Modular/
│
├── main.py               -> Titik masuk utama (Main Entry Point) & loop menu (± 70 baris)
├── modul_fitur.py        -> Logika antarmuka setiap menu fitur aplikasi (± 190 baris)
├── modul_kesehatan.py    -> Rumus matematika & sains SDGs 3 (IMT, Air, Skor) (± 110 baris)
├── modul_data.py         -> Pengelolaan penyimpanan & pemuatan file JSON (± 35 baris)
├── modul_utilitas.py     -> Helper validasi input (try-except) & formatting CLI (± 50 baris)
├── data_kesehatan.json   -> Berkas basis data lokal persisten (dibuat otomatis)
└── README.md             -> Dokumentasi proyek & panduan tata cara pengguna

## 🚀 Cara Menjalankan Program

### Langkah-langkah:
1. Buka Terminal atau Command Prompt (PowerShell / CMD).
2. Pindah ke direktori folder modular:
   ```powershell
   cd "d:\DOKUMEN KIDS\Fikri\MebiLink-App\TugasAkhir_SDGs3_Modular"
   ```
3. Jalankan titik masuk utama:
   ```powershell
   python main.py
4. Ikuti menu interaktif yang tersedia di layar

## Anggota Kelompok

|No|     Nama Mahasiswa       |    NIM    |
|1.| Ahmad Fikri Azzufar      | 261712069 |
|2.| Sheline Mayella Silalahi | 261712079 |
|3.| Fabianly Dimarziola      | 261712082 |
|4.| Khayara Sifa             | 261712084 |
|5.| Iren Agita Br. Barus     | 261712088 |
|6.| Muhammad Fauzan Al Hafizh| 261712081 |

| Mata Kuliah | Dasar-dasar Pemrograman |
