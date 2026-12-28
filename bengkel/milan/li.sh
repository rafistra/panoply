#!/bin/bash
# li.sh keluaran k N sudut... : gambar tanpa pesan 404 lambang
cd /home/claude/zirah/bengkel/milan; o=$1; k=$2; n=$3; shift 3; node ../lihat.mjs milan -o $o -k $k -N $n "$@" 2>&1 | grep -v "undefined.webp\|404"
