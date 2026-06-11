# Smart Hospital Monitoring System

## UAS Teknologi Big Data

**Nama:** Sabila Rizqina Majid  
**NIM:** 230104040058  
**Kelas:** TI23B  
**Mata Kuliah:** Teknologi Big Data  
**Dosen Pengampu:** Bapak Muhayat, M.IT

---

## Deskripsi Proyek

Smart Hospital Monitoring System merupakan implementasi Big Data Pipeline menggunakan Apache Spark, Parquet, Machine Learning, dan Streamlit Dashboard untuk memonitor jumlah pasien rumah sakit.

Sistem melakukan simulasi data pasien pada beberapa ruangan layanan rumah sakit kemudian mengolah data menggunakan PySpark, menyimpannya ke format Parquet, serta menampilkan visualisasi dan prediksi jumlah pasien melalui dashboard interaktif.

---

## Pipeline Sistem

```text
Patient Sensor Data
        ↓
Spark Processing
        ↓
Parquet Storage
        ↓
AI Prediction
        ↓
Streamlit Dashboard
```

---

## Teknologi yang Digunakan

- Python
- PySpark
- Apache Spark
- Parquet
- Streamlit
- Plotly
- Scikit-Learn
- Linear Regression
- VS Code
- WSL Ubuntu

---

## Struktur Project

```text
bigdata-uas-230104040058/
│
├── main_uas_230104040058.py
├── dashboard_230104040058.py
│
├── output/
│   ├── patient_total/
│   ├── patient_time/
│   └── ml_data/
│
├── images/
│   ├── pyspark.png
│   ├── streamlit.png
│   ├── icu.png
│   ├── prediksi_icu.png
│   ├── emergency.png
│   ├── prediksi_emergency.png
│   ├── pharmacy.png
│   └── prediksi_pharmacy.png
│
└── README.md
```

---

## Fitur Sistem

### Generate Dummy Data

Data yang dihasilkan terdiri dari:

- timestamp
- room
- patient_count

Ruangan yang digunakan:

- ICU
- Emergency
- Pharmacy

Jumlah pasien dibangkitkan secara acak pada rentang:

```python
5 - 80 pasien
```

dengan durasi simulasi:

```python
120 menit
```

---

## Spark Transformation

Sistem melakukan proses:

### 1. Total Pasien per Ruangan

Menghitung total pasien pada setiap ruangan.

### 2. Tren Pasien per 15 Menit

Mengelompokkan data berdasarkan interval:

```text
0 menit
15 menit
30 menit
45 menit
```

untuk melihat perubahan jumlah pasien.

### 3. Dataset AI Berbasis Jam

Membuat dataset:

```text
hour
patient_count
```

untuk kebutuhan Machine Learning.

---

## Penyimpanan Parquet

Output data disimpan ke:

```text
output/patient_total
output/patient_time
output/ml_data
```

menggunakan:

```python
mode("overwrite")
```

dan absolute path sesuai ketentuan UAS.

---

# Dokumentasi

## Hasil Eksekusi PySpark

![PySpark](images/pyspark.png)

PySpark berhasil menjalankan proses transformasi data, membuat dataset AI, serta menghasilkan file Parquet.

---

## Menjalankan Dashboard Streamlit

![Streamlit](images/streamlit.png)

Dashboard berhasil dijalankan menggunakan Streamlit dan dapat diakses melalui browser.

---

## Dashboard ICU

![Dashboard ICU](images/icu.png)

### Prediksi ICU

![Prediksi ICU](images/prediksi_icu.png)

---

## Dashboard Emergency

![Dashboard Emergency](images/emergency.png)

### Prediksi Emergency

![Prediksi Emergency](images/prediksi_emergency.png)

---

## Dashboard Pharmacy

![Dashboard Pharmacy](images/pharmacy.png)

### Prediksi Pharmacy

![Prediksi Pharmacy](images/prediksi_pharmacy.png)

---

# Machine Learning

Model yang digunakan:

```text
Linear Regression
```

Input:

```text
hour
```

Output:

```text
patient_count
```

Prediksi dilakukan menggunakan slider jam pada dashboard.

Contoh:

```text
Jam 12
Prediksi ≈ 42 pasien
```

---

# Analisis

Berdasarkan hasil simulasi:

### ICU

- Total pasien sekitar 5036 pasien
- Puncak pasien terjadi pada interval 30 menit

### Emergency

- Total pasien sekitar 5144 pasien
- Memiliki jumlah pasien tertinggi dibanding ruangan lain

### Pharmacy

- Total pasien sekitar 5100 pasien
- Menunjukkan fluktuasi pasien yang cukup tinggi

Grafik menunjukkan pola naik dan turun karena data pasien dibangkitkan secara acak menggunakan fungsi random sesuai ketentuan soal UAS.

Model Linear Regression berhasil melakukan prediksi jumlah pasien berdasarkan jam yang dipilih pengguna.

---

# Validasi UAS

| Validasi | Status |
|-----------|---------|
| Spark berhasil dijalankan | ✅ |
| File Parquet berhasil dibuat | ✅ |
| Dashboard Streamlit berjalan | ✅ |
| Grafik Plotly tampil | ✅ |
| Prediksi AI berjalan | ✅ |
| Filter Sidebar berfungsi | ✅ |

---

# Kesimpulan

Smart Hospital Monitoring System berhasil dibangun menggunakan Apache Spark, Parquet, Streamlit, Plotly, dan Machine Learning Linear Regression.

Sistem mampu melakukan pengolahan data pasien, penyimpanan data dalam format Parquet, visualisasi dashboard interaktif, serta prediksi jumlah pasien berdasarkan jam tertentu sehingga seluruh ketentuan UAS Teknologi Big Data dapat terpenuhi dengan baik.

---

## Repository

GitHub Repository:

```text
https://github.com/sabilarizqina02-coder/uas-teknologi-big-data
```
