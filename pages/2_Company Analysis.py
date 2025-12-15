import streamlit as st
import matplotlib.pyplot as plt
import seaborn as sns
import sys
from pathlib import Path

sys.path.append(str(Path(__file__).parent.parent))

from utils.data_loader import load_and_process_data

st.set_page_config(page_title="Analisis Perusahaan", page_icon="🏢", layout="wide")

st.title("🏢 Analisis Perusahaan")

df_laptop = load_and_process_data("data/laptop_price.csv")

if df_laptop is not None:
    # Count plot
    fig, ax = plt.subplots(figsize=(12, 6))
    company_counts = df_laptop["Company"].value_counts()
    sns.countplot(
        data=df_laptop,
        x="Company",
        order=company_counts.index,
        palette=sns.color_palette("Paired"),
        ax=ax,
    )
    plt.xticks(rotation=45, ha="right")
    plt.title("Jumlah Laptop per Perusahaan", fontsize=16, fontweight="bold")
    plt.xlabel("Perusahaan")
    plt.ylabel("Jumlah")

    for i, v in enumerate(company_counts.values):
        ax.text(i, v + 5, str(v), ha="center", va="bottom", fontweight="bold")

    st.pyplot(fig)

    # Statistics
    st.info("**Dell** dan **Lenovo** mendominasi dataset dengan model terbanyak.")
else:
    st.error("❌ Gagal memuat data.")
