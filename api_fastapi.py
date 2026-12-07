# ============================================================
# API FASTAPI (ASGI)
# ============================================================
# API kedua yang mau dites, pakai FastAPI.

# async (jadi pas nunggu, dia bisa ngelayanin request lain).


import asyncio
from fastapi import FastAPI

app = FastAPI()

# Harus sama persis kayak di api_flask.py (5 milidetik), jangan diubah
WAKTU_TUNGGU_DETIK = 0.005


@app.get("/data")
async def ambil_data():
    # nunggu bentar, anggap aja lagi baca database
    await asyncio.sleep(WAKTU_TUNGGU_DETIK)
    daftar_angka = [1, 2, 3, 4, 5]
    return {"status": "ok", "pesan": "halo", "isi": daftar_angka}


@app.get("/cek")
async def cek_server():
    # buat ngecek aja, servernya udah nyala atau belum
    return {"status": "hidup"}
