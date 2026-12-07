# ============================================================
# UJI BEBAN (LOAD TEST)
# ============================================================
# Program ini simulasi jadi 100 orang yang buka server barengan,
# terus nyatet dua hal:
#   - Latensi = rata-rata lama nunggu tiap request (ms)
#               -> makin kecil makin bagus
#   - RPS     = berapa request yang kelayani per detik
#               -> makin gede makin bagus
#
# 1 sesi = 100 orang buka server selama sekian detik.
# Sesinya diulang 30 kali biar datanya cukup buat dianalisis.
#
# Cara jalaninnya:
#   python uji_beban.py --nama Flask   --alamat http://127.0.0.1:5000/data
#   python uji_beban.py --nama FastAPI --alamat http://127.0.0.1:8000/data
#
# Mau coba cepat dulu (buat ngecek jalan atau nggak):
#   python uji_beban.py --nama Flask --alamat http://127.0.0.1:5000/data --jumlah_sesi 3 --durasi 5 --durasi_pemanasan 3
# ============================================================
import argparse
import asyncio
import csv
import statistics
import time

import httpx


async def satu_pengguna(klien, alamat, waktu_selesai, daftar_latensi):
    # Satu orang buka server terus-terusan sampai waktu habis,
    # tiap request dicatat berapa lama nunggunya
    while time.perf_counter() < waktu_selesai:
        waktu_mulai = time.perf_counter()
        jawaban = await klien.get(alamat)
        jawaban.raise_for_status()  # kalau servernya error, langsung berhenti
        lama_ms = (time.perf_counter() - waktu_mulai) * 1000
        daftar_latensi.append(lama_ms)


async def jalankan_satu_sesi(alamat, jumlah_pengguna, durasi_detik):
    # Jalanin 1 sesi. Hasilnya: (rata-rata latensi ms, RPS)
    daftar_latensi = []
    batas_koneksi = httpx.Limits(
        max_connections=jumlah_pengguna,
        max_keepalive_connections=jumlah_pengguna,
    )
    async with httpx.AsyncClient(limits=batas_koneksi, timeout=30) as klien:
        waktu_awal = time.perf_counter()
        waktu_selesai = waktu_awal + durasi_detik

        # Nyalain semua pengguna barengan
        tugas_semua_pengguna = [
            satu_pengguna(klien, alamat, waktu_selesai, daftar_latensi)
            for _ in range(jumlah_pengguna)
        ]
        await asyncio.gather(*tugas_semua_pengguna)

        total_detik = time.perf_counter() - waktu_awal

    rata_rata_latensi = statistics.mean(daftar_latensi)
    rps = len(daftar_latensi) / total_detik
    return rata_rata_latensi, rps


async def utama(args):
    # 1) PEMANASAN dulu biar servernya gak kaget. Hasilnya dibuang.
    print(f"[{args.nama}] Lagi pemanasan {args.durasi_pemanasan} detik...")
    await jalankan_satu_sesi(args.alamat, args.jumlah_pengguna, args.durasi_pemanasan)

    # 2) PENGUKURAN beneran, diulang sebanyak jumlah_sesi
    hasil_semua_sesi = []
    for nomor_sesi in range(1, args.jumlah_sesi + 1):
        latensi, rps = await jalankan_satu_sesi(
            args.alamat, args.jumlah_pengguna, args.durasi
        )
        hasil_semua_sesi.append((nomor_sesi, round(latensi, 2), round(rps, 1)))
        print(f"  Sesi {nomor_sesi:02d} | latensi = {latensi:.2f} ms | RPS = {rps:.1f}")

        # Istirahat bentar biar sesi yang satu gak ngaruh ke sesi berikutnya
        await asyncio.sleep(args.jeda_antar_sesi)

    # 3) SIMPAN hasilnya ke file CSV
    nama_file = f"hasil_{args.nama.lower()}.csv"
    with open(nama_file, "w", newline="") as file_csv:
        penulis = csv.writer(file_csv)
        penulis.writerow(["Sesi", f"{args.nama}_Latensi_ms", f"{args.nama}_RPS"])
        penulis.writerows(hasil_semua_sesi)
    print(f"Udah selesai! Hasilnya disimpan di: {nama_file}")


if __name__ == "__main__":
    pembaca = argparse.ArgumentParser(description="Uji beban Flask vs FastAPI")
    pembaca.add_argument("--nama", required=True, choices=["Flask", "FastAPI"])
    pembaca.add_argument("--alamat", required=True, help="contoh: http://127.0.0.1:5000/data")
    pembaca.add_argument("--jumlah_pengguna", type=int, default=100)
    pembaca.add_argument("--jumlah_sesi", type=int, default=30)
    pembaca.add_argument("--durasi", type=float, default=15, help="detik per sesi")
    pembaca.add_argument("--durasi_pemanasan", type=float, default=15, help="detik")
    pembaca.add_argument("--jeda_antar_sesi", type=float, default=5, help="detik")
    asyncio.run(utama(pembaca.parse_args()))
