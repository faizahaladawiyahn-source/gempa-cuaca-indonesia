import pandas as pd
import plotly.express as px
import os
import streamlit as st

st.set_page_config(page_title="Gempa & Cuaca Indonesia", layout="wide")

_raw = "data/raw_gempa.csv"
TGL_AMBIL = (pd.Timestamp(os.path.getmtime(_raw), unit="s").strftime("%d-%m-%Y")
             if os.path.exists(_raw) else "Desember 2026")
fmt = lambda x, n=1: f"{x:.{n}f}".replace(".", ",")

@st.cache_data
def muat():
    g = pd.read_csv("data/clean_gempa.csv", parse_dates=["waktu"])
    c = pd.read_csv("data/clean_cuaca.csv", parse_dates=["tanggal"])
    return g, c
gempa, cuaca = muat()

# ---------- Header & sumber data ----------
st.title("🌋🌦️ Dashboard Gempa dan Cuaca Indonesia")
st.write("Eksplorasi gempa bumi (M ≥ 4,0) dan cuaca harian 12 kota di Indonesia, Juni–November 2026.")
st.caption("Sumber: USGS Earthquake Catalog (earthquake.usgs.gov) dan Open-Meteo Archive API (open-meteo.com). "
           f"Tanggal pengambilan: {TGL_AMBIL}.")

# ---------- Filter dinamis (sidebar) ----------
st.sidebar.header("Filter")
tmin, tmax = gempa["waktu"].dt.date.min(), gempa["waktu"].dt.date.max()
rentang = st.sidebar.date_input("Rentang tanggal", (tmin, tmax), min_value=tmin, max_value=tmax)
if len(rentang) != 2:
    st.stop()
mag = st.sidebar.slider("Magnitudo", float(gempa.mag.min()), float(gempa.mag.max()),
                        (float(gempa.mag.min()), float(gempa.mag.max())), 0.1)
kdal = st.sidebar.multiselect("Kategori kedalaman", gempa.kat_kedalaman.unique().tolist(),
                              default=gempa.kat_kedalaman.unique().tolist())
cari = st.sidebar.text_input("Cari lokasi gempa (mis. Aceh)")
kota = st.sidebar.multiselect("Kota (cuaca)", sorted(cuaca.kota.unique()), default=sorted(cuaca.kota.unique()))

d0, d1 = pd.to_datetime(rentang[0]), pd.to_datetime(rentang[1]) + pd.Timedelta(days=1)
g = gempa[(gempa.waktu >= d0) & (gempa.waktu < d1) & gempa.mag.between(*mag) & gempa.kat_kedalaman.isin(kdal)]
if cari:
    g = g[g.place.str.contains(cari, case=False, na=False)]
c = cuaca[(cuaca.tanggal >= d0) & (cuaca.tanggal < d1) & cuaca.kota.isin(kota)]

# ---------- KPI ----------
k1, k2, k3, k4 = st.columns(4)
k1.metric("Jumlah gempa", f"{len(g):,}")
k2.metric("Magnitudo tertinggi", f"{g.mag.max():.1f}" if len(g) else "-")
k3.metric("Rata-rata kedalaman (km)", f"{g.depth.mean():.0f}" if len(g) else "-")
k4.metric("Rata-rata hujan harian (mm)", f"{c.hujan_mm.mean():.1f}" if len(c) else "-")

# ---------- Grafik interaktif ----------
a, b = st.columns(2)
with a:
    st.subheader("Peta sebaran gempa")
    if len(g):
        f = px.scatter_map(g, lat="latitude", lon="longitude", color="mag", size="mag",
                              hover_name="place", hover_data=["depth", "waktu"], zoom=3,
                              map_style="open-street-map", color_continuous_scale="YlOrRd")
        st.plotly_chart(f, use_container_width=True)
with b:
    st.subheader("Gempa per kota terdekat (Top 10)")
    top = g.kota_terdekat.value_counts().head(10).reset_index()
    top.columns = ["kota_terdekat", "jumlah"]
    st.plotly_chart(px.bar(top, x="jumlah", y="kota_terdekat", orientation="h"), use_container_width=True)

a, b = st.columns(2)
with a:
    st.subheader("Curah hujan harian per kota")
    st.plotly_chart(px.box(c, x="kota", y="hujan_mm", labels={"hujan_mm": "Hujan (mm)"}), use_container_width=True)
with b:
    st.subheader("Tren bulanan: jumlah gempa vs rata-rata hujan")
    bg = g.groupby("bulan").size().rename("jumlah_gempa")
    bc = c.groupby("bulan").hujan_mm.mean().rename("rata_hujan_mm")
    t = pd.concat([bg, bc], axis=1).reset_index()
    st.plotly_chart(px.line(t, x="bulan", y=["jumlah_gempa", "rata_hujan_mm"], markers=True), use_container_width=True)

# ---------- Tabel & temuan ----------
st.subheader("Data gempa terfilter")
st.dataframe(g[["waktu", "place", "mag", "depth", "kat_kedalaman"]].head(200), use_container_width=True)
st.subheader("Temuan utama")
kt = g.kota_terdekat.value_counts().drop("Tidak diketahui", errors="ignore")
if len(g) and len(c) and len(kt) >= 2:
    hj = c.groupby("kota").hujan_mm.mean().sort_values(ascending=False)
    r = c.suhu_max.corr(c.hujan_mm)
    st.markdown(f"""
1. Dari **{len(g):,}** gempa terfilter, magnitudo median **{fmt(g.mag.median(), 2)}** dan kedalaman median **{fmt(g.depth.median())} km**; {fmt((g.depth < 70).mean() * 100)}% tergolong dangkal.
2. Kota terdekat dengan gempa terbanyak: **{kt.index[0]}** ({kt.iloc[0]}) dan **{kt.index[1]}** ({kt.iloc[1]}).
3. Hujan rata-rata tertinggi di **{hj.index[0]}** ({fmt(hj.iloc[0])} mm/hari) dan terendah di **{hj.index[-1]}** ({fmt(hj.iloc[-1])} mm/hari).
4. Korelasi suhu maksimum dan hujan **{fmt(r, 2)}**. Hubungan gempa dan hujan tidak bisa dianggap sebab-akibat, karena gempa tektonik tidak dipengaruhi cuaca.
""")
else:
    st.info("Data terlalu sedikit untuk dirangkum. Longgarkan filter di sidebar.")
