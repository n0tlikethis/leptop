import streamlit as st
import matplotlib.pyplot as plt
import seaborn as sns
import sys
from pathlib import Path

sys.path.append(str(Path(__file__).parent.parent))

from utils.data_loader import load_and_process_data
from utils.statistics import df_mean_prices

st.set_page_config(page_title="Analisis Harga", page_icon="💰", layout="wide")

st.title("💰 Analisis Harga")

df_laptop = load_and_process_data("data/laptop_price.csv")

if df_laptop is not None:
    # Price distribution
    st.subheader("📈 Distribusi Harga")
    fig, ax = plt.subplots(figsize=(12, 4))
    sns.histplot(
        data=df_laptop,
        x="Price_euros",
        bins=50,
        kde=True,
        color=sns.color_palette("Paired")[0],
        ax=ax,
    )
    plt.title("Distribusi Harga Laptop (€)", fontsize=14, fontweight="bold")
    plt.xlabel("Harga (€)")
    plt.ylabel("Frekuensi")
    st.pyplot(fig)

    col1, col2 = st.columns(2)
    with col1:
        st.metric("Harga Rata-rata", f"€{df_laptop['Price_euros'].mean():.2f}")
    with col2:
        st.metric("Harga Termahal", f"€{df_laptop['Price_euros'].max():.2f}")

    # Average price by company
    st.markdown("---")
    st.subheader("🏢 Harga Rata-rata per Perusahaan")
    companys = df_mean_prices(df_laptop, "Company")
    fig, ax = plt.subplots(figsize=(10, 6))
    plt.barh(
        companys.Company, companys.Price_mean, color=sns.color_palette("Paired")[0]
    )
    for i, v in enumerate(companys.Price_mean):
        plt.text(v + 20, i, f"€{v:.0f}", va="center", fontweight="bold")
    plt.xlabel("Harga Rata-rata (€)")
    plt.title("Harga Rata-rata per Perusahaan", fontsize=14, fontweight="bold")
    st.pyplot(fig)

    # Price by CPU
    st.markdown("---")
    st.subheader("🔧 Harga Rata-rata per Merek CPU")
    cpu_prices = df_mean_prices(df_laptop, "Cpu")
    fig, ax = plt.subplots(figsize=(10, 4))
    plt.barh(
        cpu_prices.Cpu, cpu_prices.Price_mean, color=sns.color_palette("Paired")[2]
    )
    for i, v in enumerate(cpu_prices.Price_mean):
        plt.text(v + 20, i, f"€{v:.0f}", va="center", fontweight="bold")
    plt.xlabel("Harga Rata-rata (€)")
    plt.title("Harga Rata-rata per Merek CPU", fontsize=14, fontweight="bold")
    st.pyplot(fig)

    # Price vs RAM scatter
    st.markdown("---")
    st.subheader("🔍 Perbandingan Harga Laptop dengan Penyimpanan yang Didapat")
    fig, ax = plt.subplots(figsize=(12, 6))
    sns.scatterplot(
        data=df_laptop,
        x="Price_euros",
        y="Ram",
        hue="MemoryType",
        palette=sns.color_palette("Paired"),
        s=100,
        alpha=0.6,
        ax=ax,
    )
    plt.title(
        "Harga vs Penyimpanan berdasarkan Tipe Storage", fontsize=14, fontweight="bold"
    )
    plt.xlabel("Harga (€)")
    plt.ylabel("Storage (GB)")
    plt.legend(title="Tipe Storage")
    st.pyplot(fig)
else:
    st.error("❌ Gagal memuat data.")
