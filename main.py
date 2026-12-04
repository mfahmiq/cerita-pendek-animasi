#!/usr/bin/env python3
"""make.fun entry: Cerita Pendek Terbaik untuk Animasi AI.

Writes one short story (the tournament champion) to /output/entry.txt.
Deterministic, standard library only, no network, no randomness.
"""

import os
import sys

STORY = '''Pak Johan, penjaga pantai, mengumpulkan sandal yang tertinggal ombak dan menggantungnya di pagar bambu, seperti bendera. Sepasang sandal kecil berwarna merah sudah tergantung tiga tahun. Suatu pagi, seorang perempuan datang dan menatap sandal itu lama. "Sandal anak saya," katanya pelan. "Hilang di pantai ini." Pak Johan menurunkan sandal merah itu dengan hati-hati. Perempuan itu memeluknya erat, lalu menggantungnya kembali ke pagar. "Biar dia tetap di sini," katanya, menatap laut. "Menunggu ombak."'''


def validate(text):
    """Check the story meets the bounty limits (1-1000 chars, valid UTF-8)."""
    if not isinstance(text, str) or not 1 <= len(text) <= 1000:
        raise ValueError("story must be 1-1000 characters, got %r" % len(text))
    text.encode("utf-8")  # raises if not encodable
    return text


def write_entry(text, path="/output/entry.txt"):
    """Validate the story, then write it exactly to path."""
    text = validate(text)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    return len(text)


def check():
    """Self-test: validate the story and report its size, without writing."""
    text = validate(STORY)
    print("story OK: %d characters, %d bytes (UTF-8), within 1-1000 limit"
          % (len(text), len(text.encode("utf-8"))))
    return 0


def main(argv=None):
    if argv is None:
        argv = sys.argv[1:]
    if argv == ["--check"]:
        return check()
    if argv:
        raise SystemExit("usage: python3 main.py [--check]")
    write_entry(STORY)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
