# Dashboard Gempa dan Cuaca Indonesia

Project Data Analitik – Prodi Teknologi Informasi, FST UIN Ar-Raniry.

## Anggota Kelompok dan Pembagian Tugas
| Nama | NIM | Tugas |
|---|---|---|
| faizah al adawiyah nuri | 250705119 | Pengumpulan & pembersihan data |
| fitriana | 250705120 | EDA (eda.ipynb) |
| rifqal musfirah | 250705086 | Dashboard (app.py) |
| dina fitri | 250705021 | Grafik interaktif |
| qurrata a'yun | 250705001 | Temuan utama |

## Sumber Data
- **Gempa:** USGS Earthquake Catalog (M ≥ 4,0, wilayah Indonesia, 1 Juni – 30 November 2026).
- **Cuaca:** Open-Meteo Archive API, harian untuk 12 kota (suhu maks/min, hujan, angin maks).
- Tanggal pengambilan:1 Juni sampai 29 November 2026. 
## Kamus Data (ringkas)
- `clean_gempa.csv`: waktu, bulan, latitude, longitude, depth (km), mag, magType, place, kota_terdekat, kat_kedalaman
- `clean_cuaca.csv`: kota, tanggal, suhu_max, suhu_min, suhu_rata (°C), hujan_mm, angin_max (km/jam), bulan, lat, lon

## Temuan EDA
1. Dari 1,148 gempa terfilter, magnitudo median 4,50 dan kedalaman median 10,0 km; 81,5% tergolong dangkal.
2. Kota terdekat dengan gempa terbanyak: Ruteng (284) dan Tobelo (87).
3. Hujan rata-rata tertinggi di Medan (12,4 mm/hari) dan terendah di Surabaya (1,0 mm/hari).
4. Korelasi suhu maksimum dan hujan -0,33. Hubungan gempa dan hujan tidak bisa dianggap sebab-akibat, karena gempa tektonik tidak dipengaruhi cuaca.

## Cara Menjalankan
```
pip install -r requirements.txt
python fetch_data.py        # ambil data -> data/raw_*.csv
# buka eda.ipynb di VS Code lalu Run All -> data/clean_*.csv
streamlit run app.py
```
