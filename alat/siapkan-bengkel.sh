#!/bin/bash
# Untuk Linux atau WSL. Skrip di bengkel/, rakit/, dan gerak/ masih memakai alamat lama /home/claude/...; skrip ini membuat tautan ke folder ini.
set -e; A="$(cd "$(dirname "$0")/.." && pwd)"; sudo mkdir -p /home/claude/zirah /home/claude/pb; sudo chown -R "$USER" /home/claude
for d in page src bahasa arsip bengkel rakit gerak padat; do ln -sfn "$A/$d" /home/claude/zirah/$d; done
for f in "$A"/*.py "$A"/bengkel/dasar/*.py; do ln -sf "$f" /home/claude/zirah/; done
ln -sfn "$A/bengkel/helm" /home/claude/helm; ln -sfn "$A/situs" /home/claude/uji_b; ln -sfn "$A/situs" /home/claude/utama; ln -sfn "$A/aset/bagian_asli" /home/claude/bagian_asli; ln -sfn "$A/aset/gambar" /home/claude/pb/u
command -v gcc >/dev/null && { gcc -O3 -march=native -ffast-math -shared -fPIC -o "$A/gerak/gb.so" "$A/gerak/gb.c" -lm; gcc -O3 -march=native -ffast-math -shared -fPIC -o "$A/rakit/bidang.so" "$A/rakit/bidang.c" -lm; }
echo "siap. Paket Python: numpy scipy trimesh opencv-python-headless Pillow numba"
