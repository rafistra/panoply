#!/bin/bash
# Untuk Linux atau WSL. Skrip di bengkel/, rakit/, dan gerak/ masih memakai alamat lama /home/claude/...; skrip ini menyusun alamat itu dari tautan ke folder yang sekarang.
# LAMA=<folder> menaruhnya di tempat lain, TANPA_C=1 melewati penyusunan pustaka C.
set -e; A="$(cd "$(dirname "$0")/.." && pwd)"; L="${LAMA:-/home/claude}"; Z="$L/zirah"
mkdir -p "$L" 2>/dev/null || true; [ -w "$L" ] || { sudo mkdir -p "$L"; sudo chown "$USER" "$L"; }
# bekas pemasangan lama: dulu satu tautan utuh
for d in page; do if [ -L "$Z/$d" ]; then rm "$Z/$d"; fi; done
taut(){ [ -e "$1" ] || { echo "tidak ada: $1"; exit 1; }; [ -L "$2" ] && rm "$2"; [ -e "$2" ] && { echo "bukan tautan, tidak diganti: $2"; exit 1; }; mkdir -p "$(dirname "$2")"; ln -s "$1" "$2"; }
# isi folder ditautkan satu per satu, karena sebagian isinya sekarang tinggal di folder lain
isi(){ mkdir -p "$2"; for f in "$1"/*; do n="$(basename "$f")"; case " $3 " in *" $n "*) ;; *) taut "$f" "$2/$n";; esac; done; }
if [ -z "$TANPA_C" ] && command -v gcc >/dev/null; then
  gcc -O3 -march=native -ffast-math -shared -fPIC -o "$A/gerak/gb.so" "$A/gerak/gb.c" -lm
  gcc -O3 -march=native -ffast-math -shared -fPIC -o "$A/rakit/bidang.so" "$A/rakit/bidang.c" -lm
fi
isi "$A/page" "$Z/page"; taut "$A/aset/bagian_asli" "$Z/page/bagian"
for d in src bahasa bengkel rakit gerak padat web; do taut "$A/$d" "$Z/$d"; done
for f in "$A"/bengkel/dasar/*.py; do taut "$f" "$Z/$(basename "$f")"; done
taut "$A/bengkel/helm" "$L/helm"; taut "$A/situs" "$L/uji_b"; taut "$A/situs" "$L/utama"; taut "$A/aset/bagian_asli" "$L/bagian_asli"; taut "$A/aset/gambar" "$L/pb/u"
echo "siap. Paket Python: numpy scipy trimesh opencv-python-headless Pillow numba"
