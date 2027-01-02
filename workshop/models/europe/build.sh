#!/usr/bin/env bash
# bangun dan foto satu zirah lewat antrean, paling banyak SLOT (bawaan 3) bersamaan: workshop/models/europe/build.sh <id> [susunan foto ...]
# Giliran berurutan menurut waktu datang; zirah yang belum punya model didahulukan. LEWAT=1 untuk foto saja tanpa membangun ulang. Foto ada di $TMPDIR/foto
cd "$(dirname "$0")/../../.."; export TMPDIR=${TMPDIR_EROPA:-$HOME/.cache/panoply-eropa-tmp}; export CHROME=${CHROME:-$(ls -d $HOME/.cache/ms-playwright/chromium-*/chrome-linux64/chrome 2>/dev/null | tail -1)}; mkdir -p "$TMPDIR/foto" "$TMPDIR/giliran"
UTAMA=1; [ -e "assets/site/armours/$1/model.json" ] || UTAMA=0
TIKET="$TMPDIR/giliran/$UTAMA.$(date +%s%N).$$"; : > "$TIKET"; trap 'rm -f "$TIKET"' EXIT
terdepan(){ local t; for t in "$TMPDIR"/giliran/*; do [ "$t" = "$TIKET" ] && return 0; kill -0 "${t##*.}" 2>/dev/null && return 1; rm -f "$t"; done; return 0; }
while :; do
  if terdepan; then for n in $(seq 1 ${SLOT:-3}); do
    exec 9>"$TMPDIR/antre.$n"
    if flock -n 9; then [ "$(awk '/MemAvailable/{print int($2/1024)}' /proc/meminfo)" -gt 2600 ] && { rm -f "$TIKET"; workshop/models/eastern/run.sh "$@"; exit $?; }; flock -u 9; fi
  done; fi; sleep 3
done
