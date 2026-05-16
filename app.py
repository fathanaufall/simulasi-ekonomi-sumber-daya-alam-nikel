import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# =========================================
# PAGE CONFIG
# =========================================

st.set_page_config(
    page_title="Simulasi Ekonomi SDA Nikel",
    layout="wide"
)

# =========================================
# CUSTOM CSS
# =========================================

st.markdown("""
<style>

/* Background utama */
.stApp {
    background-color: #F5F7FA;
    color: #1E1E1E;
}

/* Sidebar */
section[data-testid="stSidebar"] {
    background-color: #E9EEF5;
}

/* Judul */
h1, h2, h3 {
    color: #1E3A5F;
    font-weight: bold;
}

/* Metric Card */
[data-testid="metric-container"] {
    background-color: white;
    border: 1px solid #D6DCE5;
    padding: 15px;
    border-radius: 12px;
    box-shadow: 0px 2px 6px rgba(0,0,0,0.05);
}

/* Spacing */
.block-container {
    padding-top: 2rem;
    padding-bottom: 2rem;
}

</style>
""", unsafe_allow_html=True)

# =========================================
# DATA HISTORIS
# =========================================

tahun = [2015,2016,2017,2018,2019,
          2020,2021,2022,2023,2024,2025]

harga_hist = [28000,27000,26500,25000,24000,
               22500,21000,20000,18500,17000,15500]

produksi_hist = [300,350,400,500,600,
                  700,850,950,1100,1250,1400]

# =========================================
# SIDEBAR
# =========================================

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

    a = st.slider(
        "Harga Maksimum",
        20000,
        50000,
        31000
    )

    b = st.slider(
        "Koefisien Permintaan",
        1,
        20,
        11
    )

    mc = st.slider(
        "Marginal Cost",
        1000,
        15000,
        6000
    )

    green_tax = st.slider(
        "Green Taxes",
        0,
        5000,
        1000
    )

    r = st.slider(
        "Tingkat Diskonto (%)",
        1,
        20,
        5
    ) / 100

    stok_awal = st.slider(
        "Cadangan Awal",
        10000,
        50000,
        20000
    )

    pasar = st.selectbox(
        "Struktur Pasar",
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

# =========================================
# PERHITUNGAN EKONOMI
# =========================================

mc_total = mc + green_tax

if pasar == "Persaingan":

    produksi = (a - mc_total) / b
    harga = mc_total

    struktur = """
    Pasar persaingan menghasilkan:
    - harga lebih rendah,
    - produksi lebih tinggi,
    - ekstraksi lebih cepat.
    """

elif pasar == "Monopoli":

    produksi = (a - mc_total) / (2 * b)
    harga = a - b * produksi

    struktur = """
    Monopoli menghasilkan:
    - harga lebih tinggi,
    - produksi lebih rendah,
    - cadangan lebih awet.
    """

else:

    produksi_perusahaan = (a - mc_total) / (b * (n + 1))
    produksi = produksi_perusahaan * n
    harga = a - b * produksi

    struktur = """
    Oligopoli berada di antara:
    - pasar persaingan,
    - dan monopoli.
    """

# =========================================
# EKSTRAKSI & STOK
# =========================================

ekstraksi = max(100, produksi - green_tax / 5)

stok_akhir = max(0, stok_awal - ekstraksi)

waktu_habis = stok_awal / ekstraksi

# =========================================
# HEADER
# =========================================

st.title("📊 Simulasi Ekonomi Sumber Daya Nikel")

st.markdown("""
Dashboard simulasi ekonomi sumber daya alam nikel berdasarkan:
- Struktur pasar
- Tingkat diskonto
- Green taxes
- Produksi dan ekstraksi
- Deplesi stok cadangan
""")

st.markdown("---")

# =========================================
# METRICS
# =========================================

c1, c2, c3, c4 = st.columns(4)

c1.metric(
    "Harga Pasar",
    f"{harga:,.0f}"
)

c2.metric(
    "Volume Produksi",
    f"{produksi:,.0f}"
)

c3.metric(
    "Sisa Stok",
    f"{stok_akhir:,.0f}"
)

c4.metric(
    "Waktu Habis",
    f"{waktu_habis:.1f} Tahun"
)

st.markdown("---")

# =========================================
# INTERPRETASI
# =========================================

st.info(struktur)

st.warning(f"""
Green taxes sebesar {green_tax:,}
meningkatkan biaya produksi sehingga:
- produksi menurun,
- ekstraksi menurun,
- cadangan lebih awet.
""")

st.markdown("---")

# =========================================
# GRAFIK HISTORIS
# =========================================

st.header("📈 Data Historis Harga Nikel 2015–2025")

fig1, ax1 = plt.subplots(figsize=(10,5))

fig1.patch.set_facecolor("white")
ax1.set_facecolor("white")

ax1.plot(
    tahun,
    harga_hist,
    marker='o',
    linewidth=3,
    color='#1E88E5'
)

ax1.tick_params(colors='black')

ax1.spines['bottom'].set_color('black')
ax1.spines['top'].set_color('black')
ax1.spines['left'].set_color('black')
ax1.spines['right'].set_color('black')

ax1.set_title(
    "Tren Harga Nikel",
    color='black'
)

ax1.set_xlabel(
    "Tahun",
    color='black'
)

ax1.set_ylabel(
    "Harga",
    color='black'
)

st.pyplot(fig1)

st.markdown("---")

# =========================================
# KURVA PERMINTAAN
# =========================================

st.header("📉 Simulasi Kurva Permintaan")

Q = np.linspace(0,3000,100)

P = a - b * Q

fig2, ax2 = plt.subplots(figsize=(10,5))

fig2.patch.set_facecolor("white")
ax2.set_facecolor("white")

ax2.plot(
    Q,
    P,
    linewidth=3,
    color='#43A047'
)

ax2.tick_params(colors='black')

ax2.spines['bottom'].set_color('black')
ax2.spines['top'].set_color('black')
ax2.spines['left'].set_color('black')
ax2.spines['right'].set_color('black')

ax2.set_title(
    "Kurva Permintaan Nikel",
    color='black'
)

ax2.set_xlabel(
    "Produksi",
    color='black'
)

ax2.set_ylabel(
    "Harga",
    color='black'
)

st.pyplot(fig2)

st.markdown("---")

# =========================================
# PERBANDINGAN PASAR
# =========================================

st.header("🏭 Perbandingan Struktur Pasar")

pasar_data = pd.DataFrame({
    "Pasar": ["Persaingan", "Monopoli", "Oligopoli"],
    "Produksi": [
        (a - mc_total)/b,
        (a - mc_total)/(2*b),
        (a - mc_total)/(b*4)
    ],
    "Harga": [
        mc_total,
        a - b*((a - mc_total)/(2*b)),
        a - b*((a - mc_total)/(b*4))
    ]
})

fig3, ax3 = plt.subplots(figsize=(10,5))

fig3.patch.set_facecolor("white")
ax3.set_facecolor("white")

x = np.arange(len(pasar_data["Pasar"]))

ax3.bar(
    x - 0.2,
    pasar_data["Produksi"],
    width=0.4,
    label="Produksi",
    color="#42A5F5"
)

ax3.bar(
    x + 0.2,
    pasar_data["Harga"],
    width=0.4,
    label="Harga",
    color="#EF5350"
)

ax3.set_xticks(x)

ax3.set_xticklabels(
    pasar_data["Pasar"],
    color='black'
)

ax3.tick_params(colors='black')

ax3.spines['bottom'].set_color('black')
ax3.spines['top'].set_color('black')
ax3.spines['left'].set_color('black')
ax3.spines['right'].set_color('black')

ax3.legend()

ax3.set_title(
    "Perbandingan Struktur Pasar",
    color='black'
)

st.pyplot(fig3)

st.success("""
Interpretasi:
- Persaingan menghasilkan produksi tertinggi.
- Monopoli menghasilkan harga tertinggi.
- Oligopoli berada di tengah.
""")

st.markdown("---")

# =========================================
# DEPLESI CADANGAN
# =========================================

st.header("⛏️ Simulasi Deplesi Cadangan")

tahun_dep = np.arange(0,20)

stok = stok_awal - (ekstraksi * tahun_dep)

stok = np.maximum(stok,0)

fig4, ax4 = plt.subplots(figsize=(10,5))

fig4.patch.set_facecolor("white")
ax4.set_facecolor("white")

ax4.plot(
    tahun_dep,
    stok,
    marker='o',
    linewidth=3,
    color='#FB8C00'
)

ax4.tick_params(colors='black')

ax4.spines['bottom'].set_color('black')
ax4.spines['top'].set_color('black')
ax4.spines['left'].set_color('black')
ax4.spines['right'].set_color('black')

ax4.set_title(
    "Deplesi Cadangan Nikel",
    color='black'
)

ax4.set_xlabel(
    "Tahun",
    color='black'
)

ax4.set_ylabel(
    "Sisa Cadangan",
    color='black'
)

st.pyplot(fig4)

st.error(f"""
Cadangan diperkirakan habis dalam
{waktu_habis:.1f} tahun.
""")

st.markdown("---")

# =========================================
# HOTELLING RULE
# =========================================

st.header("📊 Hotelling Rule")

lambda0 = 15163

T = (1/r) * np.log((a - mc_total) / lambda0)

st.metric(
    "Nilai Hotelling Rule (T*)",
    round(T,2)
)

st.info("""
Interpretasi:
- Tingkat diskonto tinggi mempercepat eksploitasi SDA.
- Green taxes dapat mengurangi ekstraksi SDA.
- Efisiensi dinamis penting dalam pengelolaan nikel.
""")

st.markdown("---")

# =========================================
# FOOTER
# =========================================

st.caption("""
Dashboard Simulasi Ekonomi SDA Nikel • UNISBA • 2026
""")
