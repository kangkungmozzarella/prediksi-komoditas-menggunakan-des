# 🌿 Prediksi Produksi Komoditas Perkebunan di Kabupaten Bireuen
### Menggunakan Metode Double Exponential Smoothing (Holt)

![Python](https://img.shields.io/badge/Python-3.8+-3776AB?style=flat&logo=python&logoColor=white)
![Flask](https://img.shields.io/badge/Flask-2.x-000000?style=flat&logo=flask&logoColor=white)
![Jupyter](https://img.shields.io/badge/Jupyter-Notebook-F37626?style=flat&logo=jupyter&logoColor=white)
![Pandas](https://img.shields.io/badge/Pandas-150458?style=flat&logo=pandas&logoColor=white)

---

## 📋 Deskripsi Proyek

Sistem prediksi produksi komoditas perkebunan di Kabupaten Bireuen, Provinsi Aceh menggunakan metode **Double Exponential Smoothing (DES) / Metode Holt**. Sistem ini memprediksi produksi tiga komoditas unggulan:

| Komoditas | Nama Latin |
|-----------|------------|
| 🌳 Karet | *Hevea brasiliensis* |
| 🌿 Pala | *Myristica fragrans* |
| 🍃 Aren | *Arenga pinnata* |

**Periode Data:** 2020 – 2024 | **Target Prediksi:** 2025  
**Sumber Data:** Dinas Perkebunan Kabupaten Bireuen  
**Evaluasi:** MAPE, MAE, RMSE

---

## 🗂️ Struktur Proyek

```
des/
├── flask_app/
│   ├── static/
│   │   ├── css/                    # CSS framework & custom
│   │   ├── js/                     # JS framework & custom
│   │   ├── images/                 # Gambar & logo
│   │   ├── data/                   # Output JSON & CSV dari notebook
│   │   │   ├── perkebunan_bireuen_original.csv
│   │   │   ├── des_summary.json
│   │   │   ├── comparison_test.json
│   │   │   ├── prediksi_results.json
│   │   │   ├── final_results.json
│   │   │   └── data_split.json
│   │   └── models/                 # Output Pickle dari notebook
│   │       ├── prediksi_des.pkl
│   │       └── full_results.pkl
│   └── templates/
│       ├── layouts/
│       │   └── main_layout.html    # Base template dashboard
│       ├── admin/
│       │   └── login.html          # Halaman login
│       ├── dashboard/
│       │   └── index.html          # Dashboard utama
│       ├── dataset/
│       │   └── index.html          # Halaman dataset
│       ├── hasil-analisis/
│       │   └── index.html          # Halaman hasil analisis
│       ├── users/
│       │   └── index.html          # Manajemen user
│       └── tentang/
│           └── index.html          # Halaman tentang
├── venv/                           # Virtual environment
├── app.py                          # Flask application
├── des.ipynb                       # Jupyter Notebook (komputasi DES)
├── perkebunan_bireuen.csv          # Dataset utama
├── requirements.txt                # Dependencies
├── index.html                      # Halaman publik (homepage)
└── README.md
```

---

## ⚙️ Alur Sistem

```
1. Jalankan Notebook (des.ipynb)
        ↓
   Komputasi DES + Grid Search α & β
        ↓
   Generate file JSON & Pickle
        ↓
2. Jalankan Flask (app.py)
        ↓
   Load file JSON & Pickle
        ↓
   Tampilkan ke Web Browser
```

> **Penting:** Flask hanya membaca hasil dari notebook. Jika data diperbarui, cukup jalankan ulang notebook tanpa mengubah kode Flask.

---

## 🛠️ Requirements

- Python 3.8 atau lebih baru
- pip (Python package manager)
- Jupyter Notebook / JupyterLab
- Browser modern (Chrome, Firefox, Edge)

---

## 🚀 Instalasi & Menjalankan Proyek

### Langkah 1 — Clone atau Download Proyek

```bash
# Jika menggunakan Git
git clone <url-repository>
cd des

# Atau extract ZIP dan masuk ke folder proyek
cd des
```

### Langkah 2 — Buat Virtual Environment

```bash
# Buat virtual environment baru
python -m venv venv
```

### Langkah 3 — Aktifkan Virtual Environment

```bash
# Windows
.\venv\Scripts\activate

# Mac / Linux
source venv/bin/activate
```

> Jika berhasil, terminal akan menampilkan `(venv)` di depan prompt.

### Langkah 4 — Install Dependencies

```bash
pip install -r requirements.txt
```

### Langkah 5 — Jalankan Jupyter Notebook

```bash
jupyter notebook
```

Buka file `des.ipynb` di browser, lalu jalankan **semua cell secara berurutan** (Run All):

```
Cell 1  → Import Libraries & Setup Folder
Cell 2  → Load & Eksplorasi Dataset
Cell 3  → Persiapan Data (Split Train/Test)
Cell 4  → Implementasi Fungsi DES
Cell 5  → Proses DES untuk 3 Komoditas
Cell 6  → Tabel Comparison Testing
Cell 7  → Grafik Perbandingan per Komoditas
Cell 8  → Prediksi Data Baru 2025
Cell 9  → Simpan Output untuk Flask
Cell 10 → Ringkasan & Kesimpulan
```

> Setelah notebook selesai, folder `flask_app/static/data/` dan `flask_app/static/models/` akan terisi otomatis.

### Langkah 6 — Jalankan Flask

Buka terminal baru (tetap di folder proyek dengan venv aktif):

```bash
python app.py
```

Output yang muncul jika berhasil:

```
===========================================================
  Prediksi Produksi Perkebunan — Kabupaten Bireuen
===========================================================

Status file hasil notebook:
  ✅  des_summary
  ✅  prediksi_results
  ✅  comparison_test
  ✅  final_results
  ✅  data_split
  ✅  full_model
  ✅  dataset_csv

✅ Semua file siap. Flask siap dijalankan.

 * Running on http://127.0.0.1:5000
```

### Langkah 7 — Buka di Browser

```
http://127.0.0.1:5000
```

---

## 🔐 Login Dashboard

Akses halaman dashboard melalui:

```
http://127.0.0.1:5000/admin/login
```

| Field | Value |
|-------|-------|
| Username | `admin` |
| Password | `admin123` |

---

## 📄 Halaman yang Tersedia

| URL | Keterangan | Akses |
|-----|------------|-------|
| `/` | Homepage publik + form prediksi | Publik |
| `/admin/login` | Halaman login | Publik |
| `/dashboard` | Dashboard utama | Login |
| `/dataset` | Tabel dataset lengkap | Login |
| `/hasil-analisis` | Hasil analisis DES | Login |
| `/tentang` | Informasi penelitian | Publik |
| `/users` | Manajemen pengguna | Login |
| `/logout` | Logout | Login |
| `/api/predict` | API prediksi (POST) | Publik |
| `/api/summary` | API summary DES (GET) | Publik |
| `/api/comparison` | API tabel comparison (GET) | Publik |
| `/api/status` | API cek status file (GET) | Publik |

---

## 🔌 API Endpoint

### POST `/api/predict`

Prediksi produksi komoditas berdasarkan hasil notebook.

**Request Body:**
```json
{
    "komoditas": "Karet",
    "mode": "auto"
}
```

**Parameter `mode`:**
- `"auto"` → gunakan α & β hasil grid search
- `"manual"` → input α & β secara manual (tambahkan `"alpha"` dan `"beta"`)

**Response:**
```json
{
    "komoditas": "Karet",
    "mode": "auto",
    "alpha": 0.5,
    "beta": 0.3,
    "prediksi_2025": 2308.26,
    "pred_test_2024": 2480.74,
    "aktual_2024": 2308.26,
    "error_metrics": {
        "MAPE": 7.47,
        "MAE": 172.48,
        "RMSE": 172.48
    },
    "kategori_akurasi": "Sangat Baik",
    "timestamp": "17 May 2025 10:30:00"
}
```

---

## 📊 Metode Double Exponential Smoothing

### Persamaan DES (Holt's Linear Method)

```
Level:   Lₜ = α·Yₜ + (1−α)·(Lₜ₋₁ + Tₜ₋₁)
Trend:   Tₜ = β·(Lₜ − Lₜ₋₁) + (1−β)·Tₜ₋₁
Forecast: Ŷₜ₊ₘ = Lₜ + m·Tₜ
```

### Parameter
- **α (Alpha)** — Parameter pemulusan level (0 < α < 1)
- **β (Beta)** — Parameter pemulusan trend (0 < β < 1)
- Ditentukan via **Grid Search** (0.1 – 0.9) berdasarkan minimasi MAPE

### Evaluasi Akurasi

| Metrik | Formula | Keterangan |
|--------|---------|------------|
| MAPE | `mean(|Yₜ−Ŷₜ|/Yₜ) × 100%` | Persentase error |
| MAE | `mean(|Yₜ−Ŷₜ|)` | Error absolut rata-rata |
| RMSE | `√mean((Yₜ−Ŷₜ)²)` | Akar error kuadrat rata-rata |

### Kategori Akurasi MAPE

| Nilai MAPE | Kategori |
|------------|----------|
| < 10% | ✅ Sangat Baik |
| 10% – 20% | 🟡 Baik |
| 20% – 50% | 🟠 Cukup |
| > 50% | 🔴 Kurang Baik |

---

## ❗ Troubleshooting

### Virtual environment tidak aktif
```bash
# Pastikan berada di folder proyek
cd des

# Windows
.\venv\Scripts\activate

# Jika error "tidak dapat dijalankan", jalankan dulu:
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

### Flask tidak bisa import module
```bash
# Pastikan venv aktif, lalu install ulang
pip install -r requirements.txt
```

### File JSON/Pickle tidak ditemukan
```
⚠️ Beberapa file belum tersedia.
```
Artinya notebook belum dijalankan. Buka `des.ipynb` dan jalankan semua cell.

### Port 5000 sudah digunakan
```bash
# Ganti port di app.py baris terakhir
app.run(debug=True, host='0.0.0.0', port=5001)
```

### Warning Pylance di VS Code
Warning `Import "flask" could not be resolved` adalah warning dari VS Code, **bukan error**. Cara fix:
1. Tekan `Ctrl+Shift+P` → `Python: Select Interpreter`
2. Pilih interpreter yang ada tulisan `venv`

---

## 📦 Dependencies

```
Flask
numpy
pandas
matplotlib
seaborn
openpyxl
python-dotenv
```

---

## 👤 Informasi Penelitian

| | |
|--|--|
| **Judul** | Prediksi Produksi Komoditas Perkebunan di Kabupaten Bireuen Menggunakan Metode Double Exponential Smoothing |
| **Metode** | Double Exponential Smoothing (Holt) |
| **Komoditas** | Karet, Pala, Aren |
| **Wilayah** | Kabupaten Bireuen, Provinsi Aceh |
| **Periode Data** | 2020 – 2024 |
| **Target Prediksi** | 2025 |
| **Sumber Data** | Dinas Perkebunan Kabupaten Bireuen |

---

*© 2025 Prediksi Produksi Komoditas Perkebunan Kabupaten Bireuen*