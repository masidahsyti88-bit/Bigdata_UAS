from pyspark.sql import SparkSession
from pyspark.sql.functions import col, window, sum as _sum, hour
import random
from datetime import datetime, timedelta
import os
import shutil

# 1. Konfigurasi Path Absolute (Wajib sesuai aturan UAS)
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
PROJECT_ROOT = os.path.dirname(BASE_DIR)
OUTPUT_DIR = os.path.join(PROJECT_ROOT, "output")

# 2. Inisialisasi Spark Session
spark = SparkSession.builder \
    .appName("UAS_Genap_Patient_230104040060") \
    .getOrCreate()
spark.sparkContext.setLogLevel("ERROR")

print("🚀 Spark Ready... Memproses Data Pasien Rumah Sakit...")

# 3. Membersihkan Folder Output jika sudah ada sebelumnya
if os.path.exists(OUTPUT_DIR):
    shutil.rmtree(OUTPUT_DIR)
os.makedirs(OUTPUT_DIR, exist_ok=True)

# 4. Simulasi Data IoT (120 Menit, Pasien acak 5-50 orang)
rooms = ["IGD", "Klinik Anak", "Poliklinik Umum"]
start_time = datetime(2026, 6, 11, 14, 0) # Waktu saat UAS berlangsung
sensor_data = []

for i in range(120):
    for room in rooms:
        sensor_data.append((
            start_time + timedelta(minutes=i),
            room,
            random.randint(5, 50)
        ))

df = spark.createDataFrame(sensor_data, ["timestamp", "room", "patient_count"])

# 5. Spark ETL / Transformations
# - Total pasien tiap ruangan
patient_total = df.groupBy("room").agg(_sum("patient_count").alias("total_patient"))

# - Tren pasien tiap 10 menit
patient_time = df.groupBy(
    window(col("timestamp"), "10 minutes"), "room"
).agg(_sum("patient_count").alias("total_patient"))

# - Dataset AI berdasarkan komponen Jam (Hour)
ml_data = df.withColumn("hour", hour(col("timestamp")))

# 6. Simpan Hasil ke Parquet Warehouse (Wajib menggunakan nama folder sesuai instruksi UAS)
def save_parquet(df, folder_name):
    path = os.path.join(OUTPUT_DIR, folder_name)
    df.write.mode("overwrite").parquet(path)
    print(f"📂 Berhasil menyimpan ke Parquet: output/{folder_name}")

save_parquet(patient_total, "patient_total")
save_parquet(patient_time, "patient_time")
save_parquet(ml_data, "ml_data")

print("\n🔥 PIPELINE SPARK SELESAI - SEMUA DATA BERHASIL DISIMPAN!")
spark.stop()