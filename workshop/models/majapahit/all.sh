set -e
cd /home/claude/zirah/bengkel/majapahit
for a in "$@"; do timeout 590 python3 $a.py 2>&1 | grep -v Warning | tail -3 | cut -c1-400; done
