# topeng berhidung dan berkumis dengan pelindung leher berlak emas -> topeng.npy . Bentuknya sama dengan topeng Masamune
from toolkit import *
exec(pinjam('head.py',[("silang=1,teb=.0020,tumpuk=.0046,rm=.0024,rt=.0018,","silang=1,teb=.0020,tumpuk=.0046,rm=.0024,rt=.0018,lak='lak_emas',"),("np.linspace(0,1,4),rt,nu=29","np.linspace(0,1,5),rt,nu=29")],sampai='# ================= kabuto'))
D=saring({n:m[:3] for n,m in K.hasil().items()},'menpo'); D=ambil(D,lak='topeng',tali_nila='tali_biru',tali_moegi='tali_biru',tali_hitam='tali_biru',tepi_lak_emas='emas_tua',tepi_lak='topeng'); D['menpo__topeng']=sambung([lapis['menpo__lak'][:3],D['menpo__topeng']]) if 'menpo__topeng' in D else lapis['menpo__lak'][:3]; simpan('topeng.npy',D); jumlah(D)
