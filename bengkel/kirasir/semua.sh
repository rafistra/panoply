#!/bin/bash
cd /home/claude/zirah/bengkel/kirasir
if [ $# -eq 0 ]; then set -- "kain a" "kain b" badan kaki lengan bahu tangan helm senjata ekspor data; fi; for f in "$@"; do set -- $f; python3 $1.py $2 > tmp/log_$1$2.txt 2>&1 || { echo GAGAL $f; tail -5 tmp/log_$1$2.txt; exit 1; }; done
grep -h "EKSPOR\|ik k\|kerah helm\|letak sarung\|celah\|glb" tmp/log_*.txt; ls -la /home/claude/zirah/page/paket/kirasir/model.json
