"""Pengambilan data: Gempa (USGS) dan Cuaca harian (Open-Meteo) untuk wilayah Indonesia.
Dijalankan: python fetch_data.py  -> data/raw_gempa.csv, data/raw_cuaca.csv
Aturan scraping: API publik tanpa login, tanpa data pribadi, ada jeda time.sleep, ada try/except."""
import io, os, time
import requests
import pandas as pd

os.makedirs("data", exist_ok=True)
H = {"User-Agent": "Mozilla/5.0 (tugas kuliah UIN Ar-Raniry)"}
MULAI, AKHIR = "2026-06-01", "2026-11-30"

KOTA = {  # nama: (lat, lon)
    "Banda Aceh": (5.55, 95.32), "Medan": (3.59, 98.67), "Padang": (-0.95, 100.35),
    "Jakarta": (-6.20, 106.85), "Bandung": (-6.91, 107.61), "Semarang": (-6.97, 110.42),
    "Surabaya": (-7.25, 112.75), "Denpasar": (-8.65, 115.22), "Pontianak": (-0.03, 109.33),
    "Makassar": (-5.15, 119.43), "Manado": (1.47, 124.84), "Jayapura": (-2.53, 140.72),
}

def get(url, params, tipe="json", coba=3):
    for i in range(coba):
        try:
            r = requests.get(url, params=params, headers=H, timeout=60)
            if r.status_code == 200:
                return r.json() if tipe == "json" else r.text
            print("Status", r.status_code, "- ulang", i + 1)
        except requests.RequestException as e:
            print("Error:", e)
        time.sleep(2)
    raise RuntimeError("Gagal mengambil " + url)

def ambil_gempa():
    teks = get("https://earthquake.usgs.gov/fdsnws/event/1/query", dict(
        format="csv", starttime=MULAI, endtime=AKHIR, minmagnitude=4.0, orderby="time",
        minlatitude=-11, maxlatitude=6, minlongitude=95, maxlongitude=141), tipe="text")
    df = pd.read_csv(io.StringIO(teks))
    df.to_csv("data/raw_gempa.csv", index=False)
    print("Gempa:", df.shape)

def ambil_cuaca():
    baris = []
    for kota, (lat, lon) in KOTA.items():
        d = get("https://archive-api.open-meteo.com/v1/archive", dict(
            latitude=lat, longitude=lon, start_date=MULAI, end_date=AKHIR, timezone="Asia/Jakarta",
            daily="temperature_2m_max,temperature_2m_min,precipitation_sum,wind_speed_10m_max"))["daily"]
        t = pd.DataFrame(d); t.insert(0, "kota", kota); t["lat"] = lat; t["lon"] = lon
        baris.append(t)
        time.sleep(1.5)  # jeda sopan antar permintaan
    df = pd.concat(baris, ignore_index=True)
    df.to_csv("data/raw_cuaca.csv", index=False)
    print("Cuaca:", df.shape)

if __name__ == "__main__":
    ambil_gempa()
    ambil_cuaca()
