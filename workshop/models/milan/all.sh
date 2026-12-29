#!/bin/bash
# all.sh [mulai]: jalankan ulang bagian kaku berurutan lalu ekspor
cd /home/claude/zirah/bengkel/milan; set -e
for s in ${1:-legs body arms shoulders hands helmet axe export_model data}; do python3 $s.py > /tmp/milan/log_$s.txt 2>&1 || { echo GAGAL $s; tail -5 /tmp/milan/log_$s.txt; exit 1; }; done; grep EKSPOR /tmp/milan/log_export_model.txt
