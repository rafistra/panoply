#!/usr/bin/env bash
# beberapa set sekaligus, paling banyak 3 bersamaan: many.sh id1 id2 ...   SUSUN="ringkas helm" untuk memilih foto
cd "$(dirname "$0")/../../.."; printf '%s\n' "$@" | xargs -P ${P:-3} -I{} sh -c 'workshop/models/eastern/run.sh {} ${SUSUN:-ringkas} > "$TMPDIR/{}.out" 2>&1; echo "== {}"; cat "$TMPDIR/{}.out" | tail -n 14'
