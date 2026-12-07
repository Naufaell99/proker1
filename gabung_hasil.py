# ============================================================
# GABUNG HASIL
# ============================================================
# Nah ini buat gabungin hasil_flask.csv dan hasil_fastapi.csv
# jadi satu tabel: data_mentah.csv
# File data_mentah.csv ini yang nanti dikasih ke Anggota 2.

import pandas as pd

tabel_flask = pd.read_csv("hasil_flask.csv")
tabel_fastapi = pd.read_csv("hasil_fastapi.csv")

tabel_gabungan = tabel_flask.merge(tabel_fastapi, on="Sesi")

urutan_kolom = ["Sesi", "Flask_Latensi_ms", "FastAPI_Latensi_ms", "Flask_RPS", "FastAPI_RPS"]
tabel_gabungan = tabel_gabungan[urutan_kolom]

tabel_gabungan.to_csv("data_mentah.csv", index=False)
print("Oke, data_mentah.csv udah jadi.")
print(tabel_gabungan.head())
