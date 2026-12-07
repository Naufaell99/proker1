# ============================================================
# CEK SPESIFIKASI LAPTOP
# ============================================================
# Ini buat nyatet spesifikasi laptop sama versi library otomatis
# ke file spesifikasi_perangkat.txt.

import os
import platform
import sys
from importlib.metadata import version, PackageNotFoundError

import psutil

baris_laporan = [
    f"Sistem Operasi : {platform.platform()}",
    f"Prosesor (CPU) : {platform.processor()}",
    f"Jumlah core    : {psutil.cpu_count(logical=False)} fisik, {os.cpu_count()} logis",
    f"RAM            : {psutil.virtual_memory().total / 1024**3:.1f} GB",
    f"Versi Python   : {sys.version.split()[0]}",
]

daftar_library = ["flask", "fastapi", "uvicorn", "waitress", "httpx", "starlette"]
for nama_library in daftar_library:
    try:
        baris_laporan.append(f"{nama_library:<15}: {version(nama_library)}")
    except PackageNotFoundError:
        pass  # librarynya belum ke-install, skip aja

teks_laporan = "\n".join(baris_laporan)
with open("spesifikasi_perangkat.txt", "w", encoding="utf-8") as file_laporan:
    file_laporan.write(teks_laporan)

print(teks_laporan)
print("\nUdah tersimpan di spesifikasi_perangkat.txt")
