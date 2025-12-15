import streamlit as st
import matplotlib.pyplot as plt
import seaborn as sns
import sys
from pathlib import Path

sys.path.append(str(Path(__file__).parent.parent))

from utils.data_loader import load_and_process_data

st.set_page_config(page_title="Spesifikasi Hardware", page_icon="⚙️", layout="wide")

st.title("⚙️ Spesifikasi Hardware")

df_laptop = load_and_process_data("data/laptop_price.csv")

if df_laptop is not None:
    # RAM Analysis
    st.subheader("📊 Distribusi RAM per Perusahaan")
    fig, ax = plt.subplots(figsize=(12, 6))
    sns.boxplot(
        data=df_laptop, x="Company", y="Ram", palette=sns.color_palette("Paired"), ax=ax
    )
    plt.xticks(rotation=45, ha="right")
    plt.title("Distribusi RAM (GB)", fontsize=14, fontweight="bold")
    plt.xlabel("Perusahaan")
    plt.ylabel("RAM (GB)")
    st.pyplot(fig)

    col1, col2, col3 = st.columns(3)
    with col1:
        st.metric("Rata-rata RAM", f"{df_laptop['Ram'].mean():.2f} GB")
    with col2:
        st.metric("RAM Minimum", f"{df_laptop['Ram'].min()} GB")
    with col3:
        st.metric("RAM Maksimum", f"{df_laptop['Ram'].max()} GB")

    # GHZ Analysis
    st.markdown("---")
    st.subheader("⚡ Kecepatan Prosesor (GHz)")
    fig, ax = plt.subplots(figsize=(12, 4))
    sns.histplot(
        data=df_laptop,
        x="GHZ",
        bins=30,
        kde=True,
        color=sns.color_palette("Paired")[2],
        ax=ax,
    )
    plt.title("Distribusi Kecepatan Prosesor", fontsize=14, fontweight="bold")
    plt.xlabel("GHz")
    plt.ylabel("Frekuensi")
    st.pyplot(fig)

    col1, col2 = st.columns(2)
    with col1:
        st.metric("Rata-rata GHZ", f"{df_laptop['GHZ'].mean():.2f} GHz")
    with col2:
        st.metric("Standar Deviasi", f"{df_laptop['GHZ'].std():.2f}")

    # Weight Analysis
    st.markdown("---")
    st.subheader("⚖️ Distribusi Berat")
    fig, ax = plt.subplots(figsize=(12, 4))
    sns.histplot(
        data=df_laptop,
        x="Weight_kg",
        bins=30,
        kde=True,
        color=sns.color_palette("Paired")[4],
        ax=ax,
    )
    plt.title("Berat Laptop (kg)", fontsize=14, fontweight="bold")
    plt.xlabel("Berat (kg)")
    plt.ylabel("Frekuensi")
    st.pyplot(fig)

    col1, col2 = st.columns(2)
    with col1:
        st.metric("Rata-rata Berat", f"{df_laptop['Weight_kg'].mean():.2f} kg")
    with col2:
        st.metric("Berat Teringan", f"{df_laptop['Weight_kg'].min()} kg")
else:
    st.error("❌ Gagal memuat data.")
