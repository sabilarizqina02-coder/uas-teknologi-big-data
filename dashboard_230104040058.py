import streamlit as st
import pandas as pd
import plotly.express as px
from pyspark.sql import SparkSession
from sklearn.linear_model import LinearRegression
import os

# =====================================
# KONFIGURASI HALAMAN
# =====================================

st.set_page_config(
    page_title="Smart Hospital Monitoring System",
    page_icon="🏥",
    layout="wide"
)

# =====================================
# SPARK SESSION
# =====================================

spark = SparkSession.builder \
    .appName("Hospital Dashboard") \
    .getOrCreate()

# =====================================
# LOAD DATA PARQUET
# =====================================

base_path = os.getcwd()

patient_total = spark.read.parquet(
    f"{base_path}/output/patient_total"
).toPandas()

patient_time = spark.read.parquet(
    f"{base_path}/output/patient_time"
).toPandas()

ml_data = spark.read.parquet(
    f"{base_path}/output/ml_data"
).toPandas()

# =====================================
# HEADER
# =====================================

st.title("🏥 Smart Hospital Monitoring System")
st.markdown(
    "Dashboard Monitoring Pasien Rumah Sakit Berbasis Big Data dan Machine Learning"
)

# =====================================
# SIDEBAR
# =====================================

st.sidebar.header("Filter Data")

selected_room = st.sidebar.selectbox(
    "Pilih Ruangan",
    ["ICU", "Emergency", "Pharmacy"]
)

# =====================================
# KPI TOTAL PASIEN
# =====================================

total_pasien = patient_total[
    patient_total["room"] == selected_room
]["sum(patient_count)"].iloc[0]

col1, col2 = st.columns(2)

with col1:
    st.metric(
        label="Total Pasien",
        value=int(total_pasien)
    )

with col2:
    st.metric(
        label="Jumlah Record AI",
        value=len(ml_data)
    )

# =====================================
# DATA TREN PASIEN
# =====================================

trend_data = patient_time[
    patient_time["room"] == selected_room
].copy()

trend_data = trend_data.sort_values(
    by="interval_15"
)

# =====================================
# GRAFIK TREN PASIEN
# =====================================

st.subheader("📈 Grafik Tren Pasien per 15 Menit")

fig = px.line(
    trend_data,
    x="interval_15",
    y="total_patient",
    markers=True,
    title=f"Tren Pasien - {selected_room}"
)

fig.update_layout(
    xaxis_title="Interval 15 Menit",
    yaxis_title="Jumlah Pasien",
    height=500
)

st.plotly_chart(
    fig,
    use_container_width=True
)

# =====================================
# MACHINE LEARNING
# =====================================

X = ml_data[["hour"]]
y = ml_data["patient_count"]

model = LinearRegression()
model.fit(X, y)

# =====================================
# PREDIKSI PASIEN
# =====================================

st.subheader("🤖 Prediksi Jumlah Pasien")

jam = st.slider(
    "Pilih Jam",
    min_value=0,
    max_value=23,
    value=12
)

prediksi = model.predict([[jam]])

prediksi_bulat = round(prediksi[0])

st.success(
    f"Prediksi jumlah pasien pada jam {jam}: {prediksi_bulat} pasien"
)

# =====================================
# DATASET AI
# =====================================

st.subheader("📋 Dataset AI")

st.dataframe(
    ml_data.head(20),
    use_container_width=True
)

# =====================================
# FOOTER
# =====================================

st.markdown("---")
st.markdown(
    "UAS Teknologi Big Data - Smart Hospital Monitoring System"
)