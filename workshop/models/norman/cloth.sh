cd /home/claude/zirah/bengkel/norman; for x in $1; do timeout 290 python3 cloth.py $x 2>&1 | grep "pisah\|Err\|line"; done
