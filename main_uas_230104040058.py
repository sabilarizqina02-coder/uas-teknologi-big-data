from pyspark.sql import SparkSession
from pyspark.sql.functions import minute, floor, sum, hour
from datetime import datetime, timedelta
import random
import os
import pandas as pd
from sklearn.linear_model import LinearRegression

# =====================================
# MEMBUAT SPARK SESSION
# =====================================

spark = SparkSession.builder \
    .appName("Smart Hospital Monitoring System") \
    .getOrCreate()

print("Spark berhasil dijalankan")

# =====================================
# GENERATE DUMMY DATA
# =====================================

rooms = ["ICU", "Emergency", "Pharmacy"]

start_time = datetime.now()

data = []

for minute_num in range(120):

    current_time = start_time + timedelta(minutes=minute_num)

    for room in rooms:

        patient_count = random.randint(5, 80)

        data.append(
            (
                current_time,
                room,
                patient_count
            )
        )

# =====================================
# MEMBUAT DATAFRAME SPARK
# =====================================

df = spark.createDataFrame(
    data,
    ["timestamp", "room", "patient_count"]
)

print("\nJumlah Data :", df.count())

df.show(10, False)

# =====================================
# TOTAL PASIEN PER RUANGAN
# =====================================

patient_total = df.groupBy("room") \
    .sum("patient_count")

print("\n=== TOTAL PASIEN PER RUANGAN ===")

patient_total.show()

# =====================================
# TREN PASIEN PER 15 MENIT
# =====================================

patient_time = df.withColumn(
    "interval_15",
    floor(minute("timestamp") / 15) * 15
)

patient_time = patient_time.groupBy(
    "room",
    "interval_15"
).agg(
    sum("patient_count").alias("total_patient")
)

print("\n=== TREN PASIEN PER 15 MENIT ===")

patient_time.show()

# =====================================
# DATASET AI BERBASIS JAM
# =====================================

ml_data = df.withColumn(
    "hour",
    hour("timestamp")
)

ml_data = ml_data.select(
    "hour",
    "patient_count"
)

print("\n=== DATASET AI BERBASIS JAM ===")

ml_data.show(10)

# =====================================
# SIMPAN KE PARQUET
# =====================================

base_path = os.getcwd()

patient_total.write \
    .mode("overwrite") \
    .parquet(f"{base_path}/output/patient_total")

patient_time.write \
    .mode("overwrite") \
    .parquet(f"{base_path}/output/patient_time")

ml_data.write \
    .mode("overwrite") \
    .parquet(f"{base_path}/output/ml_data")

print("\nFILE PARQUET BERHASIL DIBUAT")

print(f"{base_path}/output/patient_total")
print(f"{base_path}/output/patient_time")
print(f"{base_path}/output/ml_data")

# =====================================
# MACHINE LEARNING
# =====================================

pdf = ml_data.toPandas()

X = pdf[['hour']]
y = pdf['patient_count']

model = LinearRegression()

model.fit(X, y)

prediction_hour = pd.DataFrame({
    'hour': [8, 9, 10, 11, 12, 13, 14, 15]
})

predictions = model.predict(prediction_hour)

prediction_hour['predicted_patient'] = predictions

print("\n=== HASIL PREDIKSI LINEAR REGRESSION ===")

print(prediction_hour)

print("\nSEMUA PROSES BERHASIL")