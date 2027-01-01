#!/usr/bin/env bash
# bangun satu set lalu foto: workshop/models/eastern/run.sh <id> [susunan foto ...]   (dijalankan dari akar repo)
cd "$(dirname "$0")/../../.."; id=$1; shift; export TMPDIR=${TMPDIR:-$HOME/.cache/panoply-zirah-baru-tmp}; F=${FOTO:-$TMPDIR/foto}; PY=${PY:-.venv/bin/python}
[ -e workshop/models/$id/medan.npz ] || ln workshop/models/eastern/medan.npz workshop/models/$id/medan.npz
if [ -z "$LEWAT" ]; then "$PY" -X utf8 workshop/models/run.py workshop/models/$id/build.py > "$TMPDIR/$id.log" 2>&1 || { echo "GAGAL $id"; grep -v "^_k" "$TMPDIR/$id.log" | tail -n 12; exit 1; }; grep -E "perisai \[|benda kanan|gantungan|EKSPOR|tanpa langkah|kurang [1-9]" "$TMPDIR/$id.log"; fi
for m in "${@:-semua}"; do timeout 110 node workshop/models/eastern/photo.mjs $id "$F/${id}_$(echo $m | tr -dc a-z0-9 | head -c 12).jpg" "$m" 2>&1 | head -n 8 & done; wait
