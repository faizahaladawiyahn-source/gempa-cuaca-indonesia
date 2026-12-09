# Dashboard Gempa dan Cuaca Indonesia

Project Data Analitik – Prodi Teknologi Informasi, FST UIN Ar-Raniry.

## Anggota Kelompok dan Pembagian Tugas
| Nama | NIM | Tugas |
|---|---|---|
| (isi) | (isi) | Pengumpulan & pembersihan data |
| (isi) | (isi) | EDA (eda.ipynb) |
| (isi) | (isi) | Dashboard (app.py) |
| (isi) | (isi) | Dokumentasi & demo |

## Sumber Data
- **Gempa:** USGS Earthquake Catalog (M ≥ 4,0, wilayah Indonesia, 1 Juni – 30 November 2026).
- **Cuaca:** Open-Meteo Archive API, harian untuk 12 kota (suhu maks/min, hujan, angin maks).
- Tanggal pengambilan: (isi tanggal kamu menjalankan fetch_data.py). Data publik, tanpa data pribadi.

## Kamus Data (ringkas)
- `clean_gempa.csv`: waktu, bulan, latitude, longitude, depth (km), mag, magType, place, kota_terdekat, kat_kedalaman
- `clean_cuaca.csv`: kota, tanggal, suhu_max, suhu_min, suhu_rata (°C), hujan_mm, angin_max (km/jam), bulan, lat, lon

## Temuan EDA
(salin poin kesimpulan dari bagian 6 `eda.ipynb` setelah dijalankan)

## Cara Menjalankan
```
pip install -r requirements.txt
python fetch_data.py        # ambil data -> data/raw_*.csv
# buka eda.ipynb di VS Code lalu Run All -> data/clean_*.csv
streamlit run app.py
```
