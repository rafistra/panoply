# tiap potongan harus menempel pada potongan lain, juga di tengah gerakan: run.py khmer/check_floating.py [t ...]
from toolkit import *
for t in [float(x) for x in sys.argv[1:]] or [7.]: print('--- t =',t); print(cek_apung('khmer',t))
