# topeng (hoate) besi warna karat tanpa hidung, pelindung leher 4 tingkat tali rapat, tali topeng, tali dagu helm -> topeng.npy
from toolkit import *
ATAS="np.where(aX<.034,-.0605+.0285*ss((aX-.013)/.019),"; W=np.radians
exec(pinjam('head.py',dari='W=np.radians; g1=',sampai='# ================= hachimaki'))
kp=g.S(g.tutup(np.maximum(e0,-.06-Y),.05,.004,1),.003)
exec(pinjam('head.py',[("'menpo__lak'","'menpo__besi_karat'"),('topeng,8600)','topeng,4800)'),('menpo__tepi_lak','menpo__besi_karat'),('menpo__lak_merah','menpo__besi_karat'),('mk=sm(mk,ns_-.0035,.007);',''),('-.0800+','-.0815+'),('((Y+.0800)/.0125)','((Y+.0815)/.0110)'),
 ('ym=np.where(aX<.014,-.004,-.004-.028*ss((aX-.010)/.020)); ym=np.where(aX>.034,','ym=-.0605+.0285*ss((aX-.013)/.019); ym=np.where(aX>.034,'),('yt=np.where(xs<.014,-.0045,-.0045-.028*ss((xs-.010)/.020)); yt=np.where(xs>.034,','yt=-.0608+.0285*ss((xs-.013)/.019); yt=np.where(xs>.034,'),
 ("q=dikulit([[sg*.021,-.020,.098]]*2,.002,2)[0]; K.bola('menpo__besi_gelap',q,.0030,(1,1,1),1); ","")],dari='# ================= menpo: topeng besi',sampai='# kumis dan jenggot'))
# lubang keringat berbentuk ruas bambu di bawah dagu
q=dikulit([[0,-.1120,.110]]*2,.0006,2)[0]; d=u_(np.array([0,-.75,.66])); t=np.array([0,.004,.0045,.0060,.0065,.012,.0125,.0140,.0145,.0165]); r=np.array([.0050,.0048,.0058,.0058,.0048,.0047,.0057,.0057,.0050,.0050]); K.pipa('menpo__besi_karat',q+np.outer(t-.002,d),r,ns=12); K.pipa('menpo__tali_hitam',q+np.outer([.0144,.0148],d),[.0036,.0001],ns=10)
# yodare-kake: empat tingkat, tali rapat (kebiki) menutup hampir seluruh bilah
YT0,YT1=-.112,-.200
exec(pinjam('head.py',dari='def Str(a,v)',sampai="tirai(K,'menpo'"))
bilah(K,'menpo',Str,np.linspace(0,1,5),rt,nu=33,kolom=(),bahan='lak_kebiki',lebar_sisik=.0085,tumpuk=.0040,teb=.0020)
_tp=lapis['menpo__besi_karat']; _k=(_tp[0][:,1]<-.085)&(((_tp[1])*rt(_tp[0])).sum(1)>0); _kt=cKDTree(_tp[0][_k])
for a in np.linspace(-.74,.74,13):
    q1,_=tata(Str,a,.05,.0068,rt); i_=_kt.query(q1+[0,.006,0])[1]; q0=_tp[0][_k][i_]; n0=u_(_tp[1][_k][i_]); K.pipa('menpo__tali_hitam',np.array([q1,(q0+q1)/2+(n0+u_(rt(q1)))*.0022,q0+n0*.0012]),.0020,ns=5)
exec(pinjam('head.py',dari='# tali topeng ke belakang kepala',sampai='# ================= kabuto'))
exec(pinjam('head.py',dari='mu=np.minimum(mk,hr)',sampai='# ---- maedate'))
D=dict(K.hasil())
for n,m in lapis.items():
    if n in D: D[n]=(np.concatenate([np.asarray(m[0]),D[n][0]]),np.concatenate([np.asarray(m[1]),D[n][1]]),np.concatenate([np.asarray(m[2]),D[n][2]+len(m[0])]))
    else: D[n]=m
simpan('topeng.npy',D); jumlah(D)
