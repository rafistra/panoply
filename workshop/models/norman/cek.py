import sys; sys.path.insert(0,'/home/claude/zirah/bengkel'); from bengkel import *
for t in map(float,sys.argv[2:]): cek_apung(sys.argv[1],t)
