#!/bin/bash
# Untuk Linux atau WSL. Skrip di workshop/ masih memakai alamat lama /home/claude/...; skrip ini menyusun alamat itu dari tautan ke folder yang sekarang.
# LAMA=<folder> menaruhnya di tempat lain, TANPA_C=1 melewati penyusunan pustaka C.
set -e; A="$(cd "$(dirname "$0")/.." && pwd)"; L="${LAMA:-/home/claude}"; Z="$L/zirah"
mkdir -p "$L" 2>/dev/null || true; [ -w "$L" ] || { sudo mkdir -p "$L"; sudo chown "$USER" "$L"; }
# bekas pemasangan lama: dulu keempatnya satu tautan utuh
for d in page src rakit gerak; do if [ -L "$Z/$d" ]; then rm "$Z/$d"; fi; done
# berkas yang sudah disalin ke repo boleh diganti tautan, yang belum tidak
sama(){ diff -rq "$1" "$2" >/dev/null; }
taut(){ [ -e "$1" ] || { echo "tidak ada: $1"; exit 1; }; [ -L "$2" ] && rm "$2"; if [ -e "$2" ]; then sama "$1" "$2" || { echo "bukan tautan, dan isinya beda dengan $1, jadi tidak diganti: $2"; exit 1; }; rm -r "$2"; fi; mkdir -p "$(dirname "$2")"; ln -s "$1" "$2"; }
# isi folder ditautkan satu per satu, karena sebagian isinya sekarang tinggal di folder lain
isi(){ mkdir -p "$2"; for f in "$2"/*; do if [ -L "$f" ] && [ ! -e "$f" ]; then rm "$f"; fi; done; for f in "$1"/*; do n="$(basename "$f")"; case " $3 " in *" $n "*) ;; *) taut "$f" "$2/$n";; esac; done; }
if [ -z "$TANPA_C" ] && command -v gcc >/dev/null; then
  for f in motion/gb assembly/surfaces; do gcc -O3 -march=native -ffast-math -shared -fPIC -o "$A/workshop/$f.so" "$A/workshop/$f.c" -lm || echo "gagal menyusun $f.so, tautan tetap dibuat"; done
fi
isi "$A/assets/site" "$Z/page"; taut "$A/assets/parts" "$Z/page/parts"; taut "$A/workshop/models/pages/lib" "$Z/page/lib"; taut "$A/assets/book" "$Z/src/buku"
isi "$A/workshop/assembly" "$Z/rakit"; taut "$A/assets/assembly" "$Z/rakit/hasil19"
isi "$A/workshop/motion" "$Z/gerak" results; isi "$A/workshop/motion/results" "$Z/gerak/results"; taut "$A/assets/motion" "$Z/gerak/results/situs"
taut "$A/workshop/models" "$Z/bengkel"; taut "$A/translations" "$Z/bahasa"; taut "$A/tools/compress" "$Z/padat"; taut "$A/web" "$Z/web"
for f in "$A"/workshop/models/base/*.py; do taut "$f" "$Z/$(basename "$f")"; done
taut "$A/workshop/models/helmet" "$L/helmet"; taut "$A/dist" "$L/uji_b"; taut "$A/dist" "$L/utama"; taut "$A/assets/parts" "$L/bagian_asli"; taut "$A/assets/images" "$L/pb/u"
echo "siap. Paket Python: numpy scipy trimesh opencv-python-headless Pillow numba"
