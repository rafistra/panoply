set -e; cd /home/claude/zirah/bengkel/panah; for x in $1; do python3 cloth.py $x 2>&1 | tail -12; done
