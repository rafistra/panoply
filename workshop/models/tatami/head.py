# helm bersekat dengan hiasan setengah bulan dan pelindung leher karuta -> helm.npy
from toolkit import *
H=Helm(ax=.110,azf=.124,azb=.126,yp=.184); H.mangkuk(32,.0028); H.lubang('lak',susun=((.0030,1.),(.0022,.78))); H.ikat(); H.visor('lak_coklat',turun=.80,keluar=1.05,panjang=.064,ujung=.45,paku_='lak')
rv=lambda Q:np.array([0,1,.4])+0*Q; H.K.isi('kabuto_visor__lak_merah',[m for i,m in enumerate(lembar(H.SV,np.linspace(-.985,.985,33),np.linspace(.02,.985,7),-.0008,.0006,rv)) if i==1])      # sisi bawah merah
def karuta_leher(k,nm,S,n,r):
    us,vs=np.linspace(-1,1,49),np.linspace(0,1,10); k.isi(nm+'__brokat',muka(S,us,vs,0.,.0016,r)); k.isi(nm+'__rantai',muka(S,us,vs,.0022,.0010,r)); A_,V_=tepian(S,us,vs); q,_=tata(S,A_,V_,.0014,r); k.pipa(nm+'__tepi_pucat',q,.0032,True,ns=6)
    for i in range(4):
        m=13
        for a in np.linspace(-.90,.90,m): w=.044 if i else .050; karuta(k,nm,S,a-w,a+w,.085+i*.232,.085+i*.232+.165,.0036,r,.0017,.0014)
H.leher(karuta_leher,4,lebar=.168,turun=.165,buka_=52,belakang=.014,depan=.140,blk=.176,pang=.80); H.sayap('lak_emas','emas_tua',w=.030,p=.036,hadap=.45,lengkung=.006,uv=False); H.dalam('kain_kyahan'); H.dagu(np.concatenate([titik({'m':MANEKIN['manekin']},.003),titik(saring(muat('topeng.npy'),'menpo__topeng'),.003)]),'kain_ungu',.0058)
# setengah bulan 29 x 11 cm, rebah ke belakang mengikuti helm
k=H.K; z0=H.C[2]+H.azf*float(H.r((.100-H.C[1])/H.ay))+.016; tl=W(33); rj=lambda Q:0*Q+[0,.3,1.]
def Sb(a,v): a,v=np.broadcast_arrays(np.asarray(a,float),np.asarray(v,float)); x=.145*np.sin(a*np.pi/2); c=np.cos(a*np.pi/2); at=.110+.012*(x/.145)**2; bw=at-.110*c**.85; h=at+(bw-at)*v; return np.stack([x,.092+h*np.cos(tl)+.010*c*0,z0-h*np.sin(tl)+.010*(x/.145)**2*0],-1)
us,vs=np.linspace(-.985,.985,45),np.linspace(0,1,7); k.lembar('kabuto_hias__emas_tua',Sb,us,vs,0.,.0022,rj); A_,V_=tepian(Sb,us,vs); q,_=tata(Sb,A_,V_,.0011,rj); k.pipa('kabuto_hias__emas_tua',q,.0018,True,ns=5)
p0=H.B(0.,W(14),.001); q=np.array([p0,p0+[0,.014,.010],Sb(0.,.86)+[0,0,-.002],Sb(0.,.62)+[0,0,-.0015]]); k.pipa('kabuto_hias__besi_gelap',q,[.0055,.0052,.0045,.0040],ns=8)
D=H.hasil(); D=ambil(D,lakkecil='lak_emas'); simpan('helm.npy',D); jumlah(D)
