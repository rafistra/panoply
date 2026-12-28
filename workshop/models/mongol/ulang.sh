#!/bin/bash
# ulang.sh skrip: ulangi bila dibunuh karena memori penuh
for i in 1 2 3 4 5 6; do python3 "$@" > /tmp/mgl_$$.txt 2>&1; r=$?; if [ $r -eq 137 ] || grep -q MemoryError /tmp/mgl_$$.txt; then echo "ulang ($i)"; sleep 15; else break; fi; done; tail -${BARIS:-12} /tmp/mgl_$$.txt; rm -f /tmp/mgl_$$.txt; exit $r
