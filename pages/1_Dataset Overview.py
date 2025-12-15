import streamlit as st
import sys
from pathlib import Path

# Tambahkan parent directory ke path
sys.path.append(str(Path(__file__).parent.parent))

from utils.data_loader import load_and_process_data

st.set_page_config(page_title="Ringkasan", page_icon="🏠", layout="wide")

st.title("📊 Ringkasan Dataset")

# Load data
df_laptop = load_and_process_data("data/laptop_price.csv")

if df_laptop is not None:
    # Metrics
    col1, col2, col3 = st.columns(3)
    with col1:
        st.metric("Total Laptop", len(df_laptop))
    with col2:
        st.metric("Total Perusahaan", df_laptop["Company"].nunique())
    with col3:
        st.metric("Harga Rata-rata (€)", f"€{df_laptop['Price_euros'].mean():.2f}")

    # Dataset preview
    st.subheader("Informasi Dataset")
    st.dataframe(df_laptop.head(10), use_container_width=True)

    # Statistical summary
    st.subheader("Ringkasan Statistik")
    st.dataframe(df_laptop.describe(), use_container_width=True)

else:
    st.error("❌ Gagal memuat data. Pastikan file data tersedia.")
