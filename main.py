#!/usr/bin/env python3
# Tiga semut mungil menjaga tali sepatu seperti satpam mogok kerja.
# Tugas program ini cuma satu: menulis alasan terlambat itu ke berkas keluaran.
from pathlib import Path


def rakit_alasan_semut() -> str:
    # Sepatu sudah siap berangkat, tapi tiga penjaga kecil menahan talinya.
    penjaga_tali = "Three ants picketed my shoelaces"
    # Melangkah melewati barisan itu rasanya seperti melanggar kesepakatan diam-diam.
    langkah_ragu = "crossing their line felt like betraying a union"
    # Serikatnya sendiri baru disadari setelah kaki terlanjur ragu melangkah.
    ekor_serikat = "I'd joined by accident"
    return f"{penjaga_tali}, and {langkah_ragu} {ekor_serikat}."


def tulis_ke_output() -> None:
    tujuan = Path("/output/entry.txt")
    tujuan.parent.mkdir(parents=True, exist_ok=True)
    # Satu baris saja, ditutup newline, persis seperti tali sepatu yang akhirnya dilepas.
    tujuan.write_text(rakit_alasan_semut() + "\n", encoding="utf-8")


if __name__ == "__main__":
    tulis_ke_output()
