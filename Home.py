import streamlit as st

st.set_page_config(
    page_title="Halo Lagi!",
    page_icon="👋",
    layout="wide",
    initial_sidebar_state="expanded",
)

st.title("👋 Halo Lagi!")
st.markdown(
    "Project ini dibuat untuk memenuhi tugas mata kuliah Sistem Pendukung Keputusan."
)

st.header("Overview")
st.markdown(
    "Setiap orang memiliki kebutuhan, selera, dan budget yang berbeda. Oleh karena itu, perlu dilakukan analisis terhadap keputusan yang harus diambil seseorang berdasarkan data."
)

st.info(
    "Perlu diketahui bahwa analisis ini hanya bersifat referensi dan tidak bersifat mutlak.",
    icon=":material/info:",
)
