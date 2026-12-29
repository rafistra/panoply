# sambungan kain kesemek dari lengan ke bahu, dengan rantai di ketiak (wakibiki) -> bahu.npy
from toolkit import *
exec(pinjam('shoulders.py',[('kote__kain_hitam','kote__kain_kesemek'),('tali_jingga','kulit_nila')],sampai='L={n:m[:3] for n,m in lapis.items()}'))
yr=g.S(np.asarray(yk,np.float32),.003)-.0058; ra=np.maximum(Y+.300,.140-X)   # hanya di bawah lipatan ketiak
jala(g,'kote__rantai',mx(yr,-(yr+.0070),dalam+.004,bawah+.006,lengan+.004,ra),1700)
exec(pinjam('shoulders.py',dari='L={n:m[:3] for n,m in lapis.items()}'))
