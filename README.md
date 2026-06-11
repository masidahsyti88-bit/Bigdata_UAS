# Smart Hospital Patient Analytics System
**Ujian Akhir Semester (UAS) - Teknologi Big Data (TI23B)**

Sistem analisis cerdas berbasis Big Data Pipeline untuk memantau, mendistribusikan, dan memprediksi beban penanganan pasien di unit fungsional rumah sakit (IGD, Klinik Anak, dan Poliklinik Umum) secara real-time.

## 👤 Identitas Mahasiswa
- **Nama**: Syti Masidah
- **NIM**: 230104040060
- **Kelas**: TI23B
- **Studi Kasus**: Smart Hospital Patient Analytics (NIM Akhir Genap)

## 🛠️ Framework & Fitur Sistem
- **Data Engine (PySpark ETL)**: Melakukan ekstraksi waktu dan agregasi data secara cepat dengan komputasi terdistribusi Apache Spark.
- **Data Warehouse (Parquet)**: Menyimpan hasil olahan data ke dalam struktur penyimpanan berbasis format kolom Parquet menggunakan *absolute path* dan mode *overwrite* demi efisiensi tinggi.
- **AI Forecasting (Machine Learning)**: Memanfaatkan *Scikit-Learn Linear Regression* guna memprediksi kepadatan jumlah pasien rumah sakit berdasarkan komponen jam tertentu.
- **Visualization Layer (Streamlit & Plotly)**: Menyajikan dashboard web interaktif yang dilengkapi dengan metrik KPI utama, filter komponen ruangan via *sidebar*, serta grafik tren garis yang dinamis.

## 📂 Struktur Proyek
```text
bigdata-project/
├── scripts/
│   ├── main_uas_230104040060.py          # Engine PySpark untuk ETL & Simulasi IoT
│   └── dashboard_uas_230104040060.py    # UI Dashboard Streamlit & Pemodelan AI
├── output/                              # Folder Data Warehouse Parquet (Generated)
│   ├── patient_total/
│   ├── patient_time/
│   └── ml_data/
└── README.md                            # Dokumentasi Proyek UAS
