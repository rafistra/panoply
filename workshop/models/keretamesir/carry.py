# sabuk kulit, khopesh perunggu, pelindung pergelangan kiri, dan busur komposit 131,5 cm -> bawaan.npy, khopesh.npy, busur.npy
from toolkit import *; from bow import BENTUK
K=Kaku(); ZR=muat('zirah.npy'); D_=awan_titik(*[m for n,m in ZR.items()],h=.004)
c,nn,L=lingkar(D_[np.abs(D_[:,0])<.26],np.array([0,-.590,0]),[0,1.,0],.034,off=.0028,ikut=.35); f,fn=sabuk(K,'sabuk__kulit_sabuk',c,nn,.034,.0030); print('sabuk cm',round(L*100)); m=len(c); i0=int(np.argmax(c[:,2]))
gelung(K,'sabuk__tali_kulit',c[i0]+nn[i0]*.0030,np.array([1.,0,0]),np.array([0,1.,0]),.0125,.0195,r=.0030)
for sg in(1,-1): K.pipa('sabuk__kulit_sabuk',np.array([c[i0]+nn[i0]*.005+[sg*.004,0,0],c[i0]+nn[i0]*.009+[sg*.014,-.030,0],c[i0]+nn[i0]*.007+[sg*.020,-.085,0]]),np.array([.0048,.0044,.0052]),ns=7)
# pelindung pergelangan kiri: lembar kulit di sisi dalam lengan bawah, dua tali
q=np.load(SINI+'medan.npz'); a_,b_=P['elbow'],P['hand']; dr=u_(b_-a_); Lw=np.linalg.norm(b_-a_); print('siku ke tangan',round(Lw,3)); uu=u_(np.array([-1.,0,0])-dr*(-dr[0])); vv=np.cross(dr,uu); TA=TabungAnggota(q['dA'],np.array([-.47,yF-.04,-.40]),.004,a_,dr,uu,vv,Lw-.20,Lw-.005,.0022)
x0,x1=Lw-.170,Lw-.035; us=np.linspace(-1.25,1.25,25); vs=np.linspace(0,1,15); S=lambda u,v:TA(u*(1-.16*(2*v-1)**2),x0+(x1-x0)*v)
K.lembar('pelindung__kulit_gelang',S,us,vs,0.,.0026,TA.luar); t=np.linspace(0,1,14); tp=np.concatenate([S(np.linspace(-1.25,1.25,20),0*np.linspace(0,1,20)),S(0*t+1.25,t)[1:],S(np.linspace(1.25,-1.25,20),0*np.linspace(0,1,20)+1)[1:],S(0*t-1.25,t[::-1])[1:-1]]); K.pipa('pelindung__tali_kulit',tp+u_(TA.luar(tp))*.0016,.0022,True,ns=6)
a=np.linspace(0,2*pi,41)[:-1]
for x in(x0+.022,x1-.022): K.pipa('pelindung__tali_kulit',TA(a,0*a+x,np.where(np.abs((a+pi)%(2*pi)-pi)<1.3,.0044,.0022)),.0024,True,ns=6)
o={n:m[:3] for n,m in K.hasil().items()}; simpan('bawaan.npy',o); jumlah(o)
# khopesh 59,5 cm: gagang 12,5 cm, batang lurus, lalu bilah melengkung dengan mata di sisi cembung; +x = sisi mata, +y = ke ujung
K=Kaku(); s=np.linspace(0,1,70); gx=Cs([0,.18,.32,.45,.60,.78,.92,1.],[0,0,-.004,.010,.052,.062,.030,-.012])(s); gy=Cs([0,.18,.32,.45,.60,.78,.92,1.],[.060,.155,.215,.270,.335,.425,.495,.530])(s); T=u_(np.gradient(np.stack([gx,gy],1),axis=0)); Nn=np.stack([T[:,1],-T[:,0]],1); wi=np.interp(s,[0,.30,.42,.60,.85,.96,1.],[.0085,.0080,.0100,.0165,.0150,.0110,.0030]); tt=np.interp(s,[0,.38,.50,1.],[.0062,.0058,.0042,.0026])
k=s>.36; mt=np.where(k,1.,0)*halus01((s-.36)/.08); pr=[(-1.,0.),(-.72,.9),(.0,1.),(.55,.62),(1.,0.),(.55,-.62),(0.,-1.),(-.72,-.9)]
S=np.stack([np.stack([gx+Nn[:,0]*wi*a_*(1+.15*mt*(a_>0)),gy+Nn[:,1]*wi*a_*(1+.15*mt*(a_>0)),tt*b_*(1-.35*mt*(a_>.3))],1) for a_,b_ in pr+pr[:1]],1); m=kisi(S); ct=np.repeat(S[:,:-1].mean(1),len(pr)+1,0); ok=(m[1]*(m[0]-ct)).sum()>0; K.tambah('khopesh__perunggu',m[:3] if ok else (m[0],-m[1],m[2][:,::-1]))
for sg in(1,-1): r=np.linspace(.06,.30,16); K.pipa('khopesh__perunggu',np.stack([np.interp(r,s,gx),np.interp(r,s,gy),0*r+sg*(np.interp(r,s,tt)-.0004)],1),.0016,ns=5)
balok(K,'khopesh__perunggu',np.array([-.066,-.065,.058,.062]),np.array([.0100,.0125,.0125,.0090]),np.array([.0048,.0052,.0052,.0060]),3.,nn=16); balok(K,'khopesh__kayu_gelap',np.array([-.060,-.058,-.020,.020,.052,.055]),np.array([.0120,.0135,.0122,.0122,.0130,.0110]),np.array([.0098,.0108,.0104,.0104,.0104,.0090]),2.3,nn=18); balok(K,'khopesh__perunggu',np.array([-.072,-.071,-.064,-.0605]),np.array([.0120,.0155,.0160,.0130]),np.array([.0090,.0115,.0120,.0100]),2.2,nn=18)
o={n:m[:3] for n,m in K.hasil().items()}; simpan('khopesh.npy',o); jumlah(o); print('khopesh cm',round((gy[-1]+.072)*100,1))
# busur komposit bersudut berlapis kulit kayu
K=Kaku(); c=busur(K,'busur__kulit_kayu',BENTUK,r=(.0125,.0078),pipih=.92,tali='busur__tali_busur',n=81); d=np.linalg.norm(np.diff(c,axis=0),axis=1).sum(); print('panjang busur cm',round(d*100,1))
for y0 in np.arange(-.048,.0481,.0048): i=int(np.argmin(np.abs(c[:,0]-y0))); w=np.linspace(0,2*pi,15)[:-1]; K.pipa('busur__tali_kulit',np.stack([.0134*np.cos(w),c[i,0]+0*w,c[i,1]+.0124*np.sin(w)],1),.0025,True,ns=5)
for y0 in(.20,.34,.46): 
    for sg in(1,-1): i=int(np.argmin(np.abs(c[:,0]-sg*y0))); t_=u_(c[i+1]-c[i-1]); w=np.linspace(0,2*pi,15)[:-1]; r=.0125-.0047*(abs(y0)/.60)**1.4+.0006; [K.pipa('busur__pita_busur',np.stack([r*np.cos(w),c[i,0]+e*t_[0]-t_[1]*r*.92*np.sin(w),c[i,1]+e*t_[1]+t_[0]*r*.92*np.sin(w)],1),.0018,True,ns=5) for e in(-.006,-.003,0,.003,.006)]
for i in(1,-2): w=np.linspace(0,2*pi,13)[:-1]; [K.pipa('busur__tali_busur',np.stack([.0078*np.cos(w),c[i,0]+e+0*w,c[i,1]+.0074*np.sin(w)],1),.0015,True,ns=4) for e in(-.003,0,.003)]
o={n:m[:3] for n,m in K.hasil().items()}; simpan('busur.npy',o); jumlah(o)
