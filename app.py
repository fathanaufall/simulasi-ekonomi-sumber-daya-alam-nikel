import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# =====================================
# PAGE CONFIG
# =====================================

st.set_page_config(
    page_title="Simulasi Ekonomi SDA Nikel",
    layout="wide"
)

# =====================================
# CUSTOM CSS
# =====================================

st.markdown("""
<style>

/* Background utama */
.stApp {
    background-color: #0E1117;
    color: white;
}

/* Sidebar */
section[data-testid="stSidebar"] {
    background-color: #1A1C24;
}

/* Judul */
h1, h2, h3 {
    color: white;
    font-weight: bold;
}

/* Metric Card */
[data-testid="metric-container"] {
    background-color: #161B22;
    border: 1px solid #30363D;
    padding: 15px;
    border-radius: 12px;
}

/* Spacing */
.block-container {
    padding-top: 2rem;
    padding-bottom: 2rem;
}

</style>
""", unsafe_allow_html=True)

# =====================================
# DATA
# =====================================

tahun = [2015,2016,2017,2018,2019,
          2020,2021,2022,2023,2024,2025]

harga = [28000,27000,26500,25000,24000,
          22500,21000,20000,18500,17000,15500]

produksi = [300,350,400,500,600,
             700,850,950,1100,1250,1400]

# =====================================
# SIDEBAR
# =====================================

with st.sidebar:

    st.image("logo_unisba.png", width=180)

    st.markdown("---")

    st.subheader("Nama Anggota")

    st.markdown("""
    **Azrial rafsanzanni**  
    10090222067

    **Mnurhasan**  
    10090219131

    **Ali Fajar Maulana**  
    10090222056
    """)

    st.markdown("---")

    st.subheader("Nama Pembimbing")

    st.markdown("""
    Yuhka Sundaya
    """)

    st.markdown("---")

    st.subheader("⚙️ Parameter Simulasi")

    a = st.number_input(
        "Intercept Permintaan (a)",
        value=31000
    )

    b = st.number_input(
        "Koefisien Permintaan (b)",
        value=11
    )

    mc = st.number_input(
        "Marginal Cost (MC)",
        value=6000
    )

    stok_awal = st.number_input(
        "Cadangan Awal",
        value=20000
    )

    ekstraksi = st.slider(
        "Laju Ekstraksi Tahunan",
        100,
        3000,
        1000
    )

    r = st.slider(
        "Tingkat Diskonto",
        0.01,
        0.20,
        0.05
    )

    pasar = st.selectbox(
        "Mekanisme Pasar",
        [
            "Persaingan",
            "Monopoli",
            "Oligopoli"
        ]
    )

    if pasar == "Oligopoli":

        n = st.slider(
            "Jumlah Perusahaan",
            2,
            10,
            3
        )

# =====================================
# HEADER
# =====================================

st.title("📊 Simulasi Ekonomi Sumber Daya Nikel")

st.markdown("""
Dashboard simulasi ekonomi sumber daya alam nikel berdasarkan:
- Fungsi permintaan
- Mekanisme pasar
- Deplesi stok cadangan
- Hotelling Rule
""")

st.markdown("---")

# =====================================
# METRIC
# =====================================

c1, c2, c3 = st.columns(3)

c1.metric("Harga Maksimum", "31.000")

c2.metric("MUC Awal", "15.163")

c3.metric("Cadangan Awal", "20.000")

st.markdown("---")

# =====================================
# DATA HISTORIS
# =====================================

st.header("📈 Data Historis Nikel 2015–2025")

df = pd.DataFrame({
    "Tahun": tahun,
    "Harga": harga,
    "Produksi": produksi
})

col1, col2 = st.columns([1,2])

with col1:

    st.dataframe(df)

with col2:

    fig1, ax1 = plt.subplots(figsize=(10,5))

    fig1.patch.set_facecolor("#0E1117")

    ax1.set_facecolor("#0E1117")

    ax1.plot(
        tahun,
        harga,
        marker='o',
        linewidth=3,
        color='#00BFFF'
    )

    ax1.tick_params(colors='white')

    ax1.spines['bottom'].set_color('white')
    ax1.spines['top'].set_color('white')
    ax1.spines['left'].set_color('white')
    ax1.spines['right'].set_color('white')

    ax1.set_title(
        "Tren Harga Nikel",
        color='white'
    )

    ax1.set_xlabel(
        "Tahun",
        color='white'
    )

    ax1.set_ylabel(
        "Harga",
        color='white'
    )

    st.pyplot(fig1)

st.success("""
Interpretasi:
Harga nikel mengalami tren penurunan
seiring peningkatan produksi tahunan.
""")

st.markdown("---")

# =====================================
# SIMULASI KURVA PERMINTAAN
# =====================================

st.header("📉 Simulasi Kurva Permintaan")

Q = np.linspace(0,3000,100)

P = a - b*Q

fig2, ax2 = plt.subplots(figsize=(10,5))

fig2.patch.set_facecolor("#0E1117")

ax2.set_facecolor("#0E1117")

ax2.plot(
    Q,
    P,
    linewidth=3,
    color='#00FFAA'
)

ax2.tick_params(colors='white')

ax2.spines['bottom'].set_color('white')
ax2.spines['top'].set_color('white')
ax2.spines['left'].set_color('white')
ax2.spines['right'].set_color('white')

ax2.set_title(
    "Kurva Permintaan Nikel",
    color='white'
)

ax2.set_xlabel(
    "Produksi",
    color='white'
)

ax2.set_ylabel(
    "Harga",
    color='white'
)

st.pyplot(fig2)

st.info("""
Interpretasi:
Semakin tinggi produksi nikel,
harga pasar akan menurun.
""")

st.markdown("---")

# =====================================
# MEKANISME PASAR
# =====================================

st.header("🏭 Mekanisme Pasar")

if pasar == "Persaingan":

    q = (a - mc)/b
    p = mc

    interpretasi = """
    Pasar persaingan menghasilkan harga lebih rendah
    dan output lebih tinggi.
    """

elif pasar == "Monopoli":

    q = (a - mc)/(2*b)
    p = a - b*q

    interpretasi = """
    Monopoli menghasilkan harga lebih tinggi
    dan output lebih rendah.
    """

else:

    q_perusahaan = (a - mc)/(b*(n+1))

    q = q_perusahaan*n

    p = a - b*q

    interpretasi = """
    Oligopoli berada di antara pasar persaingan
    dan monopoli.
    """

hasil1, hasil2 = st.columns(2)

with hasil1:

    st.metric(
        "Harga Pasar",
        round(p,2)
    )

with hasil2:

    st.metric(
        "Produksi Optimal",
        round(q,2)
    )

st.warning(interpretasi)

st.markdown("---")

# =====================================
# DEPLESI CADANGAN
# =====================================

st.header("⛏️ Simulasi Deplesi Stok Cadangan")

tahun_dep = np.arange(0,20)

stok = stok_awal - (ekstraksi*tahun_dep)

stok = np.maximum(stok,0)

fig3, ax3 = plt.subplots(figsize=(10,5))

fig3.patch.set_facecolor("#0E1117")

ax3.set_facecolor("#0E1117")

ax3.plot(
    tahun_dep,
    stok,
    marker='o',
    linewidth=3,
    color='#FF4B4B'
)

ax3.tick_params(colors='white')

ax3.spines['bottom'].set_color('white')
ax3.spines['top'].set_color('white')
ax3.spines['left'].set_color('white')
ax3.spines['right'].set_color('white')

ax3.set_title(
    "Deplesi Cadangan",
    color='white'
)

ax3.set_xlabel(
    "Tahun",
    color='white'
)

ax3.set_ylabel(
    "Sisa Cadangan",
    color='white'
)

st.pyplot(fig3)

st.error("""
Interpretasi:
Semakin tinggi laju ekstraksi,
cadangan akan habis lebih cepat.
""")

st.markdown("---")

# =====================================
# HOTELLING RULE
# =====================================

st.header("📊 Hotelling Rule")

lambda0 = 15163

T = (1/r)*np.log((a-mc)/lambda0)

col1, col2 = st.columns(2)

with col1:

    st.metric(
        "Nilai T*",
        round(T,2)
    )

with col2:

    st.info("""
    Interpretasi:

    • Diskonto tinggi mempercepat eksploitasi SDA

    • MUC meningkat saat SDA semakin langka

    • Efisiensi dinamis penting dalam pengelolaan SDA
    """)

st.markdown("---")

# =====================================
# FOOTER
# =====================================

st.caption("""
Dashboard Simulasi Ekonomi SDA Nikel • UNISBA • 2026
""")