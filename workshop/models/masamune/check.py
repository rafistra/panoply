import sys; sys.path.insert(0,'/home/claude/zirah/bengkel'); from modelkit import *
import io,contextlib
for t in(.5,1,2,3,4,4.6,5,6,7,7.5,7.8,8,9,10,11,11.14,11.28,11.45,11.55,11.66,11.75,11.85,11.95,12):
    with contextlib.redirect_stdout(io.StringIO()): H=cek_apung('masamune',t)
    print(t,'mengambang:',[(round(h[0],1),h[1],h[2]) for h in H if not(t<12 and False)][:4])
