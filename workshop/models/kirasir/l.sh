#!/bin/bash
# l.sh "berkas..." k N regex sudut...
cd /home/claude/zirah/bengkel/kirasir; f=$1; shift; k=$1; shift; n=$1; shift; r=$1; shift
python3 uji_lihat.py $f 2>&1 | grep -E "Error|error|EKSPOR|assert|line" ; node ../lihat.mjs kirasir -o x.png -k $k -N $n --hanya "$r" "$@" 2>&1 | grep -v "undefined.webp\|404"
