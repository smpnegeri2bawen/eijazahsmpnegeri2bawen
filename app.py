import os
import pandas as pd
import streamlit as st

# Fungsi untuk load data Excel
def load_data():
    file_path = r"E:\project_nisn\data.xlsx"  # ganti sesuai lokasi file
    if not os.path.exists(file_path):
        raise FileNotFoundError(f"File tidak ditemukan: {file_path}")
    
    df = pd.read_excel(file_path, dtype=str)
    df.columns = df.columns.str.strip().str.upper()
    df = df.applymap(lambda x: x.strip() if isinstance(x, str) else x)
    return df

# Streamlit config
st.set_page_config(
    page_title="E-Ijazah SMP Negeri 2 Bawen",
    page_icon="🎓",
    layout="centered"
)

# Style background & font tegas
st.markdown("""
<style>
    body {
        background-color: #FFF8DC;  /* soft cream */
        font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
    }
    h1 {
        font-weight: bold;
    }
    .stButton>button {
        background-color: #28a745;
        color: white;
        font-weight: bold;
        border-radius: 5px;
    }
</style>
""", unsafe_allow_html=True)

# Header dengan logo sejajar
logo_path = r"E:\project_nisn\logo.png"  # path absolut logo
col1, col2 = st.columns([1,5])
with col1:
    if os.path.exists(logo_path):
        st.image(logo_path, width=100)
    else:
        st.warning("⚠️ Logo tidak ditemukan.")
with col2:
    st.markdown("<h1 style='color:#FF5733; margin-top:-20px;'>E-Ijazah SMP Negeri 2 Bawen</h1>", unsafe_allow_html=True)

st.markdown("<hr style='border:2px solid #FFBD33'>", unsafe_allow_html=True)

# Load data
try:
    df = load_data()
    nisn = st.text_input("Masukkan NISN", placeholder="Contoh: 1234567890")
    
    if nisn:
        row = df[df["NISN"] == nisn]
        if not row.empty:
            nama = row.iloc[0]["NAMA"]
            link = row.iloc[0]["LINK"]
            st.success(f"✅ Data ditemukan untuk: {nama}")
            st.markdown(
                f"<a href='{link}' style='background-color:#28a745;color:white;padding:8px 12px;border-radius:5px;text-decoration:none;font-weight:bold;'>📥 Unduh Ijazah</a>",
                unsafe_allow_html=True
            )
            st.markdown("<p style='text-align:center; color:#555; margin-top:10px;'>Tim Kurikulum SMP Negeri 2 Bawen</p>", unsafe_allow_html=True)
        else:
            st.error("❌ NISN tidak ditemukan.")
except Exception as e:
    st.error(f"⚠️ Gagal membaca file Excel: {e}")

# Footer
st.markdown("<hr style='border:1px solid #ccc'>", unsafe_allow_html=True)
st.markdown("<p style='text-align: center; color: #888;'>SMP Negeri 2 Bawen © 2025</p>", unsafe_allow_html=True)
