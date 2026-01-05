import streamlit as st
import pandas as pd
import numpy as np

# Konfigurasi halaman
st.set_page_config(page_title="Sistem Beasiswa (Metode SAW)", layout="wide")

st.title("🎓 Sistem Penentuan Penerima Beasiswa")
st.caption("Metode: Simple Additive Weighting (SAW)")
st.markdown("---")

# ---------------------------------------------------
# 1️⃣ Data Mahasiswa
# ---------------------------------------------------
st.subheader("1️⃣ Data Mahasiswa")

data_default = {
    "Nama Mahasiswa": ["Mei", "Bimo", "Simfrosa", "Dedi", "Eko"],
    "Rata-rata Nilai Raport": [88, 92, 85, 90, 95],
    "Penghasilan Orang Tua (juta/bulan)": [5, 3, 4, 2, 6],
    "Jumlah Tanggungan Orang Tua": [2, 3, 2, 4, 1]
}

df = pd.DataFrame(data_default)
st.dataframe(df, use_container_width=True)

# ---------------------------------------------------
# 2️⃣ Bobot dan Jenis Kriteria
# ---------------------------------------------------
st.subheader("2️⃣ Bobot dan Jenis Kriteria")

col1, col2 = st.columns(2)

with col1:
    bobot_raport = st.number_input("Bobot Rata-rata Nilai Raport", 0.0, 1.0, 0.5, 0.05)
    bobot_penghasilan = st.number_input("Bobot Penghasilan Orang Tua", 0.0, 1.0, 0.3, 0.05)
    bobot_tanggungan = st.number_input("Bobot Jumlah Tanggungan Orang Tua", 0.0, 1.0, 0.2, 0.05)

with col2:
    jenis_raport = "Benefit"
    jenis_penghasilan = "Cost"
    jenis_tanggungan = "Benefit"

bobot = np.array([bobot_raport, bobot_penghasilan, bobot_tanggungan])
jenis = [jenis_raport, jenis_penghasilan, jenis_tanggungan]

# Normalisasi bobot agar total = 1
if bobot.sum() != 1:
    bobot = bobot / bobot.sum()

# ---------------------------------------------------
# 3️⃣ Normalisasi Matriks Keputusan
# ---------------------------------------------------
st.subheader("3️⃣ Normalisasi Matriks Keputusan")

matriks = df.iloc[:, 1:].values.astype(float)
R = np.zeros_like(matriks)

for j in range(matriks.shape[1]):
    if jenis[j].lower() == "benefit":
        R[:, j] = matriks[:, j] / matriks[:, j].max()
    else:
        R[:, j] = matriks[:, j].min() / matriks[:, j]

df_norm = pd.DataFrame(R, columns=df.columns[1:])
df_norm.insert(0, "Nama Mahasiswa", df["Nama Mahasiswa"])
st.dataframe(df_norm, use_container_width=True)

# ---------------------------------------------------
# 4️⃣ Hitung Nilai Preferensi (V)
# ---------------------------------------------------
st.subheader("4️⃣ Nilai Preferensi (V)")

V = np.dot(R, bobot)
df_result = pd.DataFrame({
    "Nama Mahasiswa": df["Nama Mahasiswa"],
    "Nilai Preferensi (V)": V
}).sort_values(by="Nilai Preferensi (V)", ascending=False)

st.dataframe(df_result, use_container_width=True)

# ---------------------------------------------------
# 5️⃣ Hasil Akhir
# ---------------------------------------------------
st.subheader("5️⃣ Hasil Akhir")

best = df_result.iloc[0]
st.success(f"🏆 Mahasiswa dengan nilai tertinggi adalah **{best['Nama Mahasiswa']}** "
           f"dengan nilai preferensi **{best['Nilai Preferensi (V)']:.4f}**")

st.write("Mahasiswa tersebut direkomendasikan **mendapatkan beasiswa** berdasarkan hasil perhitungan metode SAW.")

# ---------------------------------------------------
# 📘 Penjelasan Metode
# ---------------------------------------------------
with st.expander("📘 Penjelasan Metode SAW"):
    st.markdown("""
    **Langkah-langkah metode SAW:**
    1. Menentukan kriteria dan bobot tiap kriteria.
    2. Menentukan jenis kriteria:
       - *Benefit* → semakin besar nilainya semakin baik.
       - *Cost* → semakin kecil nilainya semakin baik.
    3. Melakukan normalisasi matriks keputusan:
       - Benefit = nilai / nilai maksimum  
       - Cost = nilai minimum / nilai  
    4. Menghitung nilai preferensi setiap alternatif:  
       \\( V_i = \\sum (w_j * r_{ij}) \\)
    5. Mengurutkan hasil dan memilih nilai tertinggi sebagai penerima beasiswa.
    """)
