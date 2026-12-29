# tiap potongan harus menempel pada potongan lain, juga di tengah gerakan: run.py tadakatsu/check_floating.py [t ...]
from toolkit import *
for t in [float(x) for x in sys.argv[1:]] or [12.]: print('--- t =',t); print(cek_apung('tadakatsu',t))
