import streamlit as st
from pyspark.sql import SparkSession
import plotly.express as px
from sklearn.linear_model import LinearRegression
import os

# Konfigurasi Path & Layout Halaman
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
PROJECT_ROOT = os.path.dirname(BASE_DIR)
OUTPUT_DIR = os.path.join(PROJECT_ROOT, "output")

st.set_page_config(page_title="Smart Hospital Dashboard", layout="wide")
st.title("🏥 Smart Hospital Patient Analytics Dashboard")

# Inisialisasi Spark Resource dengan Caching Streamlit
@st.cache_resource
def get_spark():
    return SparkSession.builder.appName("UAS_Dashboard_App").getOrCreate()

spark = get_spark()

# Fungsi Load Parquet
def load_data(folder):
    path = os.path.join(OUTPUT_DIR, folder)
    if not os.path.exists(path):
        st.error(f"Data Parquet '{folder}' tidak ditemukan! Silakan jalankan script main_uas terlebih dahulu.")
        st.stop()
    return spark.read.parquet(path).toPandas()

# Memuat Data ke Dataframe Pandas
pdf_total = load_data("patient_total")
pdf_time = load_data("patient_time")
pdf_ml = load_data("ml_data")

# Sidebar Filter Ruangan (Wajib sesuai Checklist UAS)
st.sidebar.header("Filter Navigasi")
selected_room = st.sidebar.selectbox("Pilih Ruangan Rumah Sakit", pdf_total["room"].unique())
filtered_total = pdf_total[pdf_total["room"] == selected_room]

# Key Performance Indicators (KPI)
st.subheader("Key Performance Indicators (Pasien Real-Time)")
c1, c2 = st.columns(2)
with c1:
    st.metric("Total Seluruh Pasien RS", int(pdf_total["total_patient"].sum()))
with c2:
    st.metric(f"Total Pasien di Ruang {selected_room}", int(filtered_total["total_patient"].sum()))

st.markdown("---")
col_a, col_b = st.columns(2)

# Grafik Tren Pasien per 10 Menit menggunakan Plotly
with col_a:
    st.subheader("Tren Kedatangan Pasien per 10 Menit")
    pdf_time["waktu_masuk"] = pdf_time["window"].apply(lambda x: x[0] if isinstance(x, tuple) else x.start)
    fig = px.line(pdf_time, x="waktu_masuk", y="total_patient", color="room", markers=True)
    st.plotly_chart(fig, use_container_width=True)

# Machine Learning: Forecasting Pasien (Linear Regression)
with col_b:
    st.subheader("🤖 AI Patient Forecasting")
    X = pdf_ml[["hour"]]
    y = pdf_ml["patient_count"]
    
    # Model Training
    model = LinearRegression().fit(X, y)
    
    # User Input Slider Jam
    hour_input = st.slider("Pilih Jam untuk Estimasi Pasien", 0, 23, 14)
    pred = model.predict([[hour_input]])
    
    # Mencegah nilai prediksi minus yang tidak logis untuk jumlah manusia
    final_pred = max(0, int(pred[0]))
    
    st.success(f"Prediksi jumlah kunjungan pasien pada jam **{hour_input}:00** adalah: **{final_pred} pasien**")