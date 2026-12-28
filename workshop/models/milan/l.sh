#!/bin/bash
# l.sh "berkas..." k N sudut...
cd /home/claude/zirah/bengkel/milan; f=$1; shift; k=$1; shift; n=$1; shift
python3 uji_lihat.py $f 2>&1 | grep -E "Error|error|EKSPOR|assert" ; node ../lihat.mjs milan -o x.png -k $k -N $n "$@" 2>&1 | grep -v "undefined.webp\|404"
