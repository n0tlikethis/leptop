import streamlit as st
import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd
from sklearn.preprocessing import StandardScaler
from sklearn.cluster import KMeans
import sys
from pathlib import Path

sys.path.append(str(Path(__file__).parent.parent))

from utils.data_loader import load_and_process_data

st.set_page_config(page_title="Clustering", page_icon="🤖", layout="wide")

st.title("🤖 K-Means Clustering")

df_laptop = load_and_process_data("data/laptop_price.csv")

if df_laptop is not None:
    st.write(
        """
    Menggunakan K-Means clustering untuk mengelompokkan laptop dengan karakteristik serupa.
    Ini membantu mengidentifikasi segmen laptop yang berbeda berdasarkan fitur masing-masing.
    """
    )

    # Data untuk clustering
    df_kmeans = df_laptop[
        [
            "Inches",
            "Weight_kg",
            "Touchscreen",
            "HD",
            "GHZ",
            "Ram",
            "MemoryGB",
            "ExtreGB",
            "Price_euros",
        ]
    ]

    scaler = StandardScaler()
    df_laptop_scaled = scaler.fit_transform(df_kmeans)

    # Metode Elbow
    st.subheader("📊 Metode Elbow - Jumlah Cluster Optimal")

    with st.spinner("Menghitung cluster optimal..."):
        inertias = []
        K_range = range(2, 15)

        for k in K_range:
            kmeans_temp = KMeans(n_clusters=k, random_state=42)
            kmeans_temp.fit(df_laptop_scaled)
            inertias.append(kmeans_temp.inertia_)

        fig, ax = plt.subplots(figsize=(10, 6))
        ax.plot(K_range, inertias, "bo-", linewidth=2, markersize=8)
        ax.set_xlabel("Jumlah Cluster (k)", fontsize=12)
        ax.set_ylabel("Inertia (Jumlah Kuadrat dalam Cluster)", fontsize=12)
        ax.set_title("Metode Elbow untuk k Optimal", fontsize=14, fontweight="bold")
        ax.grid(True, alpha=0.3)
        ax.axvline(x=8, color="red", linestyle="--", alpha=0.5, label="Saran k=8")
        ax.legend()
        st.pyplot(fig)

    st.info(
        "**Siku** pada kurva menunjukkan jumlah cluster optimal.",
        icon=":material/info:",
    )

    st.markdown("---")

    # K-Means clustering
    st.subheader("⚙️ Jalankan Clustering")
    n_clusters = st.slider("Pilih jumlah cluster:", 2, 12, 8)

    if st.button("🚀 Jalankan K-Means Clustering", type="primary"):
        with st.spinner("Clustering sedang berlangsung..."):
            kmeans = KMeans(n_clusters=n_clusters, random_state=42)
            labels = kmeans.fit_predict(df_laptop_scaled)

            # Pusat cluster
            df_clusters = pd.DataFrame(
                data=kmeans.cluster_centers_, columns=df_kmeans.columns
            )
            df_cluster_n = scaler.inverse_transform(df_clusters)
            df_cluster_n = pd.DataFrame(data=df_cluster_n, columns=df_kmeans.columns)

            st.subheader("📋 Karakteristik Cluster (Nilai Rata-rata)")
            st.dataframe(df_cluster_n.round(2), use_container_width=True)

            # Tambahkan label cluster ke data asli
            df_clusters_final = pd.concat(
                [df_kmeans, pd.DataFrame({"cluster": labels})], axis=1
            )

            # Visualisasi cluster
            st.markdown("---")
            st.subheader("📊 Visualisasi Cluster")

            col1, col2 = st.columns(2)

            with col1:
                # Distribusi harga per cluster
                fig, ax = plt.subplots(figsize=(10, 6))
                for cluster in range(n_clusters):
                    cluster_data = df_clusters_final[
                        df_clusters_final["cluster"] == cluster
                    ]
                    ax.hist(
                        cluster_data["Price_euros"],
                        bins=20,
                        alpha=0.5,
                        label=f"Cluster {cluster}",
                        color=sns.color_palette("Paired")[
                            cluster % len(sns.color_palette("Paired"))
                        ],
                    )
                plt.xlabel("Harga (€)")
                plt.ylabel("Frekuensi")
                plt.title(
                    "Distribusi Harga per Cluster", fontsize=12, fontweight="bold"
                )
                plt.legend()
                st.pyplot(fig)

            with col2:
                # Distribusi RAM per cluster
                fig, ax = plt.subplots(figsize=(10, 6))
                sns.boxplot(
                    data=df_clusters_final,
                    x="cluster",
                    y="Ram",
                    palette=sns.color_palette("Paired"),
                    ax=ax,
                )
                plt.title("Distribusi RAM per Cluster", fontsize=12, fontweight="bold")
                plt.xlabel("Cluster")
                plt.ylabel("RAM (GB)")
                st.pyplot(fig)

            st.success(f"✅ Berhasil membuat {n_clusters} cluster!")

            # Ringkasan cluster
            st.markdown("---")
            st.subheader("📈 Ringkasan Cluster")

            for cluster in range(n_clusters):
                cluster_data = df_clusters_final[
                    df_clusters_final["cluster"] == cluster
                ]

                with st.expander(f"🔍 Cluster {cluster} ({len(cluster_data)} laptop)"):
                    col1, col2, col3 = st.columns(3)
                    with col1:
                        st.metric(
                            "Harga Rata-rata",
                            f"€{cluster_data['Price_euros'].mean():.2f}",
                        )
                    with col2:
                        st.metric(
                            "RAM Rata-rata", f"{cluster_data['Ram'].mean():.1f} GB"
                        )
                    with col3:
                        st.metric(
                            "GHZ Rata-rata", f"{cluster_data['GHZ'].mean():.2f} GHz"
                        )
else:
    st.error("❌ Gagal memuat data.")
