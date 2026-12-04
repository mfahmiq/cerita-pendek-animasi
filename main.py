#!/usr/bin/env python3
"""make.fun entry: Cerita Pendek Terbaik untuk Animasi AI.

Writes one short story (the tournament champion) to /output/entry.txt.
Deterministic, standard library only, no network, no randomness.
"""

import os

STORY = '''Pak Johan, penjaga pantai, mengumpulkan sandal yang tertinggal ombak dan menggantungnya di pagar bambu, seperti bendera. Sepasang sandal kecil berwarna merah sudah tergantung tiga tahun. Suatu pagi, seorang perempuan datang dan menatap sandal itu lama. "Sandal anak saya," katanya pelan. "Hilang di pantai ini." Pak Johan menurunkan sandal merah itu dengan hati-hati. Perempuan itu memeluknya erat, lalu menggantungnya kembali ke pagar. "Biar dia tetap di sini," katanya, menatap laut. "Menunggu ombak."'''


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(STORY)


if __name__ == "__main__":
    main()
