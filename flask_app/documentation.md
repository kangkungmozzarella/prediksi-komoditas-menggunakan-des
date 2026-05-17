# Dokumentasi Aplikasi Flask ISPA Prediction

## Deskripsi
Aplikasi ini merupakan implementasi web dari model prediksi tingkat keparahan Infeksi Saluran Pernapasan Akut (ISPA) menggunakan algoritma Support Vector Machine (SVM) dan Naive Bayes.

## Struktur Aplikasi

### Model yang Digunakan
- **SVM**: Akurasi 1.0000
- **Naive Bayes**: Akurasi 1.0000
- **Model Terbaik**: Tie

### Fitur yang Digunakan
- Umur (numerik)
- Jenis Kelamin (Laki-laki/Perempuan)
- Status Daftar (Baru/Lama)

### Endpoint
- `/` - Halaman dashboard
- `/predict` - Halaman prediksi
- `/data` - Halaman visualisasi data

### Cara Menggunakan Fitur Prediksi
1. Masukkan umur pasien
2. Pilih jenis kelamin pasien
3. Pilih status daftar pasien
4. Klik tombol "Prediksi"

## Dataset
Dataset berisi 831 pasien dari Poli Paru RSUD Fauziah Bireuen, di mana 17 di antaranya adalah kasus ISPA (Pneumonia).

## Statistik Penting
- Jumlah total pasien: 831
- Jumlah kasus ISPA: 17
- Kasus ISPA Berat: 8
- Kasus ISPA Ringan: 9

## Implementasi di Rumah Sakit
Aplikasi ini dapat digunakan oleh tenaga medis di RSUD Fauziah Bireuen untuk membantu prediksi tingkat keparahan ISPA pada pasien baru berdasarkan karakteristik dasar pasien.
