# helm zunari: pelat tengah memanjang dari dahi ke belakang, batang hiasan kosong; topeng pipi dan dagu tanpa hidung -> topeng.npy, helm.npy
from toolkit import *
M={n:tuple(m[:3]) for n,m in dasar('topeng').items() if n.startswith('menpo')}; m=M['menpo__besi_karat']; M=ambil(M,besi_karat='topeng',tali_hitam='tali_teh',lak_kebiki='lak'); simpan('topeng.npy',M); jumlah(M)
H=Helm(ax=.109,azf=.123,azb=.130,yp=.190,pang=(2.3,2.0)); k=H.K; t6=np.linspace(0,2*np.pi,73)[:-1]; fs=np.linspace(0,W(89.4),20); k.tambah('kabuto_batok__lak',putar_jala(H.B(t6[:,None],fs[None]),H.luar)); k.tambah('kabuto_batok__lak',putar_jala(H.B(t6[:,None],fs[None],-.0026),lambda Q:-H.luar(Q)))
def Sc(a,v): a,v=np.broadcast_arrays(np.asarray(a,float),np.asarray(v,float)); f=W(7+166*v); q=np.stack([0*f,H.ay*np.sin(f),H.azf*np.cos(f)],-1)+H.C; w=.036-.008*v+.006*np.exp(-(v/.10)**2); return proyeksi(H,q+np.stack([a*w,0*a,0*a],-1),.0016)
us=np.linspace(-1,1,13); vs=np.linspace(0,1,41); k.lembar('kabuto_batok__lak',Sc,us,vs,0.,.0030,H.luar); A_,V_=tepian(Sc,us,vs); q,_=tata(Sc,A_,V_,.0018,H.luar); k.pipa('kabuto_batok__tepi_lak',q,.0024,True,ns=6)
for v in np.linspace(.06,.94,9):
    for sg in(1,-1): q,_=tata(Sc,sg*.84,v,.0042,H.luar); k.bola('kabuto_batok__besi_gelap',q,.0032,(1,1,1),1)
H.ikat(); H.visor('lak','tepi_lak',paku_='besi_gelap'); p=Sc(np.array(0.),np.array(.05)); k.pipa('kabuto_batok__besi_gelap',np.array([p+[0,0,.003],p+[0,.012,.010],p+[0,.020,.011]]),.0050,ns=8); p=Sc(np.array(0.),np.array(.47)); k.pipa('kabuto_batok__besi_gelap',np.array([p,p+[0,.020,.002],p+[0,.062,.004]]),[.0044,.0036,.0026],ns=7); k.bola('kabuto_batok__besi_gelap',p+[0,.003,0],.0085,(1,.5,1),2)      # batang penahan hiasan yang sudah hilang
H.leher(lambda k_,nm,S,n,r:papan(k_,nm,S,n,r,tali='tali_teh',kolom=np.linspace(-.93,.93,13),nu=49,tumpuk=.0046,rt=.0023,hishi=('tali_merah',2)),4,lebar=.186,turun=.108,buka_=60,belakang=.014,depan=.144,pang=.80); H.sayap('kulit_kerut','tepi_lak',w=.030,p=.040,uv=None); H.dalam(); H.dagu(np.concatenate([titik({'m':MANEKIN['manekin']},.003),titik(saring(M,'menpo__topeng'),.003)]),'tali_hijau',.0060)
D=H.hasil(); simpan('helm.npy',D); jumlah(D)
