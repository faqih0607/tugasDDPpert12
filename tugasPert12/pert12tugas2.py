
import pandas as pd
import streamlit as st
import os

st.title("Dashboard Pengeluaran Bulanan")

# Membaca data CSV

lokasi_file = os.path.join(
    os.path.dirname(__file__),
    "pengeluaran_bulanan(1).csv"
)

df = pd.read_csv(lokasi_file)

# Sidebar untuk memilih kategori
kategori = st.sidebar.selectbox(
    "Pilih Kategori Pengeluaran",
    ["Semua"] + list(df["kategori"].unique())
)

# Filter data
if kategori == "Semua":
    data = df
else:
    data = df[df["kategori"] == kategori]

# Menghitung total dan rata-rata pengeluaran
total = data["jumlah"].sum()
rata = round(data["jumlah"].mean(), 0)

# Menampilkan ringkasan
kol1, kol2 = st.columns(2)

kol1.metric(
    "Total Pengeluaran",
    f"Rp {total:,.0f}".replace(",", ".")
)

kol2.metric(
    "Rata-rata Pengeluaran",
    f"Rp {rata:,.0f}".replace(",", ".")
)

# Tab tabel dan grafik
tab1, tab2 = st.tabs(["Tabel Pengeluaran", "Grafik Pengeluaran"])

with tab1:
    st.dataframe(data, use_container_width=True)

with tab2:
    st.bar_chart(data, x="kategori", y="jumlah")
