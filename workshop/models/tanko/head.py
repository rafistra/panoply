# helm berparuh (shokakutsuki): punggung mangkuk memanjang ke depan menjadi paruh, pelindung tengkuk empat bilah -> helm.npy
from toolkit import *
class Paruh(Helm):
    def B(s,t,f,o=0.): t,f=np.broadcast_arrays(np.asarray(t,float),np.asarray(f,float)); H_=np.sin(f); c=np.cos(t); d=np.clip(c,0,1); r=s.r(H_); az=np.where(c>0,s.azf,s.azb); p=np.where(c>0,2.1-.85*d**.6,2.1); q=1/((np.abs(np.sin(t))/s.ax)**p+(np.abs(c)/az)**p)**(1/p); k=np.cos(f)**.5; rr=q*r+o*k; return np.stack([rr*np.sin(t),s.C[1]+(s.ay+o)*H_,s.C[2]+rr*c],-1)
H=Paruh(ax=.106,azf=.150,azb=.124,yp=.186,yb=.020,pang=(2.2,2.0)); k=H.K; mangkuk_halus(H); PJ=Proyeksi(H); rs=lambda Q:(Q-H.C)*[1,0,1]; V=np.asarray(MANEKIN['manekin'][0]); h=V[V[:,1]>H.C[1]]; d=h-H.C; tt=np.arctan2(d[:,0],d[:,2]); ff=np.arcsin(np.clip(d[:,1]/H.ay,0,.999)); g=np.hypot(*(H.B(tt,ff)-H.C)[:,[0,2]].T)-np.hypot(d[:,0],d[:,2]); print('ruang kepala mm',round(g.min()*1000,1))
SL=lambda a,v:H.B(np.asarray(a,float)*np.pi,0*np.asarray(a,float),.0016)*[1,0,1]+np.stack(np.broadcast_arrays(0.,.054-(.054-H.yb)*np.asarray(v,float),0.*np.asarray(a,float)),-1); us=np.linspace(-1,1,97); k.lembar('kabuto_batok__besi_pita',SL,us,np.linspace(0,1,4),0.,.0020,rs); [k.pipa('kabuto_batok__besi_pita',SL(us[:-1],v),.0019,True,ns=5) for v in(0,1.)]
fm=W(31); SM=lambda a,v:H.B(np.asarray(a,float)*np.pi,fm+W(11)*np.asarray(v,float),.0016); k.lembar('kabuto_batok__besi_pita',SM,us,np.linspace(0,1,4),0.,.0018,H.luar)
def Sc(a,v): a,v=np.broadcast_arrays(np.asarray(a,float),np.asarray(v,float)); f=W(4+158*v); w=.017+.014*np.sin(np.pi*np.clip(v*.9+.08,0,1)); return PJ(np.stack([a*w,H.ay*np.sin(f),np.where(np.cos(f)>0,H.azf,H.azb)*np.cos(f)],-1)+H.C,.0036)
uc=np.linspace(-1,1,13); vc=np.linspace(0,1,45); k.lembar('kabuto_batok__besi_pita',Sc,uc,vc,0.,.0020,H.luar); A_,V_=tepian(Sc,uc,vc); q,_=tata(Sc,A_,V_,.0010,H.luar); k.pipa('kabuto_batok__besi_pita',q,.0019,True,ns=5); q=Sc(0.,np.linspace(0,.5,25)); k.pipa('kabuto_batok__besi_pita',q+u_(q-H.C)*.0012,np.linspace(.0034,.0016,25),ns=6)
pk=lambda q,n:k.bola('kabuto_batok__besi_gelap',q+n*.0016,.0033,(1,1,1),1)
for a in np.linspace(-1,1,27)[:-1]: q=SL(np.array(a),np.array(.30)); pk(q,u_(rs(q))); q=SM(np.array(a),np.array(.5)); pk(q,u_(H.luar(q)))
for v in np.linspace(.07,.95,11): [pk(q,u_(H.luar(q))) for q in(Sc(np.array(.80),np.array(v)),Sc(np.array(-.80),np.array(v)))]
# ujung paruh yang menekuk ke depan, lalu pelindung tengkuk
c=SL(np.array(0.),np.array(1.)); k.pipa('kabuto_batok__besi_pita',np.array([c+[0,.030,.0005],c+[0,.008,.002],c+[0,-.004,.007]]),[.0026,.0032,.0022],ns=6)
H.leher(lambda k_,nm,S,n,r:papan(k_,nm,S,n,r,lak='besi',tali='tali_kulit',kolom=(-.84,-.42,0,.42,.84),nu=45,tumpuk=.0042,tepi='besi_pita',rt=.0024),4,lebar=.152,turun=.108,buka_=64,belakang=.016,depan=.126,y=.000,pang=.9); D=H.K.o if hasattr(H.K,'o') else None
H.dalam('kain_kerah'); H.dagu(titik({'m':MANEKIN['manekin']},.003),'tali_kulit',.0036); D=H.hasil(); D=ambil(D,lak='besi_gelap'); simpan('helm.npy',D); jumlah(D)
