import streamlit as st
import matplotlib.pyplot as plt
import seaborn as sns
import sys
from pathlib import Path

sys.path.append(str(Path(__file__).parent.parent))

from utils.data_loader import load_and_process_data

st.set_page_config(page_title="Analisis Penyimpanan", page_icon="💾", layout="wide")

st.title("💾 Analisis Penyimpanan")

df_laptop = load_and_process_data("data/laptop_price.csv")

if df_laptop is not None:
    st.subheader("Tipe Penyimpanan per Tipe Laptop")
    fig, ax = plt.subplots(figsize=(12, 6))
    sns.countplot(
        data=df_laptop,
        x="MemoryType",
        hue="TypeName",
        palette=sns.color_palette("Paired"),
        ax=ax,
    )
    plt.title("Distribusi Tipe Penyimpanan", fontsize=14, fontweight="bold")
    plt.xlabel("Tipe Penyimpanan")
    plt.ylabel("Jumlah")
    plt.xticks(rotation=45)
    plt.legend(title="Tipe Laptop", bbox_to_anchor=(1.05, 1), loc="upper left")
    st.pyplot(fig)

    st.info(
        "**SSD** mendominasi sebagai tipe memori paling umum, diikuti oleh **HDD**."
    )

    # Extra GB Analysis
    st.markdown("---")
    df_extra_gb = df_laptop[df_laptop["ExtreGB"] > 0]

    if len(df_extra_gb) > 0:
        st.subheader("💿 GB Tambahan per Perusahaan")
        fig, ax = plt.subplots(figsize=(12, 5))
        sns.countplot(
            data=df_extra_gb,
            x="ExtreGB",
            hue="Company",
            palette=sns.color_palette("Paired"),
            ax=ax,
        )
        plt.title("Distribusi GB Tambahan", fontsize=14, fontweight="bold")
        plt.xlabel("GB Tambahan")
        plt.ylabel("Jumlah")
        plt.legend(title="Perusahaan", bbox_to_anchor=(1.05, 1), loc="upper left")
        st.pyplot(fig)

        st.info(f"**{len(df_extra_gb)}** laptop memiliki penyimpanan tambahan")
    else:
        st.warning("Tidak ada laptop dengan GB tambahan dalam dataset.")
else:
    st.error("❌ Gagal memuat data.")
