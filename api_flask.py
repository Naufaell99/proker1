# ============================================================
# API FLASK (WSGI)
# ============================================================
# Ini API pertama yang mau kita tes, pakai Flask.

# ============================================================
import time
from flask import Flask, jsonify

app = Flask(__name__)

# Lama nunggu pura-pura baca database (satuan detik).
# 0.005 detik = 5 milidetik.
# JANGAN DIUBAH sendiri ya, harus sama persis kayak di api_fastapi.py
# biar perbandingannya adil.
WAKTU_TUNGGU_DETIK = 0.005


@app.route("/data")
def ambil_data():
    # nunggu bentar, anggap aja lagi baca database
    time.sleep(WAKTU_TUNGGU_DETIK)
    daftar_angka = [1, 2, 3, 4, 5]
    return jsonify(status="ok", pesan="halo", isi=daftar_angka)


@app.route("/cek")
def cek_server():
    # buat ngecek aja, servernya udah nyala atau belum
    return jsonify(status="hidup")
