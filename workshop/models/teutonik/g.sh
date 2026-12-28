# g.sh keluaran N k sudut...   (render cepat)
cd /home/claude/zirah/bengkel; o=$1; N=$2; k=$3; shift 3; node lihat.mjs ${PAKET:-teutonik} -o $o -k $k -N $N "$@" 2>&1 | tail -1
