import streamlit as st
import matplotlib.pyplot as plt
import seaborn as sns
import squarify
import sys
from pathlib import Path

sys.path.append(str(Path(__file__).parent.parent))

from utils.data_loader import load_and_process_data

st.set_page_config(page_title="Tipe Laptop & CPU", page_icon="💻", layout="wide")

st.title("💻 Analisis Tipe Laptop dan CPU")

df_laptop = load_and_process_data("data/laptop_price.csv")

if df_laptop is not None:
    col1, col2 = st.columns(2)

    with col1:
        st.subheader("Distribusi Tipe Laptop")
        fig, ax = plt.subplots(figsize=(8, 6))
        types = df_laptop["TypeName"].value_counts()
        labels = [f"{idx}\n({val})" for idx, val in zip(types.index, types.values)]
        squarify.plot(
            sizes=types.values, label=labels, color=sns.color_palette("Paired"), ax=ax
        )
        plt.axis("off")
        st.pyplot(fig)

    with col2:
        st.subheader("Distribusi Model CPU")
        fig, ax = plt.subplots(figsize=(8, 6))
        cpu_counts = df_laptop["Cpu_Mode"].value_counts().head(10)
        labels = [
            f"{idx}\n({val})" for idx, val in zip(cpu_counts.index, cpu_counts.values)
        ]
        squarify.plot(
            sizes=cpu_counts.values,
            label=labels,
            color=sns.color_palette("Paired"),
            ax=ax,
        )
        plt.axis("off")
        st.pyplot(fig)
else:
    st.error("❌ Gagal memuat data.")
