# dua keris, lilitan kain batik di pinggang, sabuk pedang, dan pedang -> pelat.npy
from toolkit import *
K=Kaku(); q=np.load(SINI+'luar.npz'); lo,h=q['lo'],float(q['h']); CZ=-.012; ur=lambda v:np.asarray(v,float); luar=lambda Q:(Q-[0,0,CZ])*[1,0,1]
FB=np.minimum(q['bd'],q['kb']); F=np.minimum(np.minimum(q['jk'],q['kb']),.2)      # FB: badan tanpa lengan
rp=tabel_(FB,lo,h,CZ,-.98,-.36,3,3,.004)
def P0(t,y,o=0.,f=rp): t,y,o=np.broadcast_arrays(ur(t),ur(y),ur(o)); r=f(t,y)+o; return np.stack([r*np.sin(t),y,CZ+r*np.cos(t)],-1)
# ================= keris: ruang lokal, y=0 mulut sarung, ujung ke y negatif =================
KR=Kaku(); yy=np.linspace(-.355,0,24); KR.loft('keris__kayu_gandar',yy,0.,np.interp(-yy,[0,.05,.33,.355],[.0150,.0140,.0100,.0050]),np.interp(-yy,[0,.05,.355],[.0085,.0078,.0050]),nj=16)
u=np.linspace(-1,1,25); a=np.linspace(0,2*np.pi,17); w=.052*u; b=.0175*np.sqrt(np.clip(1-np.abs(u)**2.6,0,1))+.0006; te=.0105*np.sqrt(np.clip(1-np.abs(u)**3,0,1))+.0004; mid=.004+.006*u**2+.010*u; S=np.stack([np.repeat(w[:,None],17,1),mid[:,None]+b[:,None]*np.sin(a),te[:,None]*np.cos(a)],-1); S=np.concatenate([S[:1]*0+S[:1].mean(1,keepdims=True),S,S[-1:]*0+S[-1:].mean(1,keepdims=True)]); KR.tambah('keris__kayu_warangka',mrk(S,S.mean(1,keepdims=True),kisi(S,True))[:3])      # warangka lonjong
KR.loft('keris__emas',np.array([.018,.022,.026,.030]),0.,[.0085,.0110,.0110,.0080],[.0080,.0105,.0105,.0080],nj=14)
t=np.linspace(0,1,26); c=Cs([0,.35,.7,1],np.array([[0,.026,0],[-.003,.052,0],[-.016,.082,0],[-.036,.104,0]]))(t); KR.pipa('keris__kayu_hulu',c,np.interp(t,[0,.06,.2,.5,.8,.94,1],[.0075,.0090,.0100,.0118,.0125,.0095,.0030]),ns=12)
KH=KR.hasil(); sr=np.concatenate([titik_permukaan(m[0],m[2],.004) for m in KH.values()]); KP=[]
for nama,ta,ya,tb,yb in(('kanan',-W(50),-.470,-W(38),-.86),('kiri',W(20),-.452,W(40),-.86)):
    A,B_=P0(ta,ya,.010),P0(tb,np.array(yb),.030); Yk=u_(A-B_); Nk=luar(P0(.5*(ta+tb),-.62)); Zk=u_(Nk-Yk*(Nk@Yk)); Rk=np.stack([np.cross(Yk,Zk),Yk,Zk],1); To=A.copy()
    for _ in range(200):
        d=sampel(F,lo,h,sr@Rk.T+To).min()
        if d>.0030: break
        To=To+Zk*.0015
    print('keris',nama,'ke kain mm',round(d*1000,1),'letak',To.round(3)); [K.tambah(n,putar(m,Rk,To)) for n,m in KH.items()]; KP.append((Rk,To))
# ================= lilitan kain batik di pinggang yang menjepit kedua keris =================
KS=Kain(); g=Grid([-.24,-.70,-.24],[.24,-.46,.26],.0032); G=np.stack([g.X,g.Y,g.Z],-1); f_=(sampel(FB,lo,h,G)-.0036).astype(F4); dk=np.full(g.n,.2,F4)
for Rk,To in KP: k_=(np.abs((G-To)@Rk[:,2])<.07)&(np.abs((G-To)@Rk[:,0])<.09); dk[k_]=np.minimum(dk[k_],cKDTree(np.concatenate([titik_permukaan(m[0],m[2],.0025) for m in KH.values()])@Rk.T+To).query(G[k_])[0]-.0028)
U=np.minimum(f_,dk); hl=np.minimum(g.S(g.tutup(U,.080,.006,2,True),.006),U-.0010); an=np.arctan2(g.X,g.Z-CZ); v=(g.Y+.592-.004*np.sin(an+1))/.050; tb=.0030+.0034*np.sqrt(np.clip(1-v**2,0,1))+.0016*np.abs(np.sin((v*2.0+.25*np.sin(an*2+1)+.12*np.sin(an*5))*np.pi)); sl=g.S((hl-tb).astype(F4),.0015); KS.buat(g,'lilit__batik',mx(sl,-(sl+.0062),np.abs(v)*.050-.050),12000,lambda c:np.stack([np.arctan2(c[:,0],c[:,2]-CZ)/(2*np.pi)*4,-c[:,1]/.33+.4],1),4)
# ================= sabuk pedang hitam emas, miring turun ke kanan pemakai, ujungnya menjuntai =================
Fs=np.minimum(sl,.2); al=np.linspace(-np.pi,np.pi,145); ya=lambda a:-.612+.018*np.sin(a+.3); dr=np.stack([np.sin(al),0*al,np.cos(al)],-1); r=np.max([radius(Fs,g.lo,g.h,np.stack([0*al,ya(al)+d,0*al+CZ],-1),dr,.30) for d in(-.024,-.012,0,.012,.024)],0)[:-1]; r=np.maximum(r,N.gaussian_filter1d(N.maximum_filter1d(r,5,mode='wrap'),2.5,mode='wrap')); r=np.r_[r,r[:1]]+.0014
def Sb(a,v): a,v=np.broadcast_arrays(ur(a),ur(v)); rr=np.interp(a,al,r); return np.stack([rr*np.sin(a),ya(a)+.027*v,CZ+rr*np.cos(a)],-1)
K.lembar('sabuk__sabuk',Sb,al,np.linspace(-1,1,5),0.,.0030,luar,uv=lambda a,v:np.stack([.5-ur(v)*.5,ur(a)/(2*np.pi)*8],-1))
a0=-W(24); p0=Sb(a0,0.); r0=float(np.hypot(p0[0],p0[2]-CZ)); D0=np.array([-.60,-.62,.0])
def Uj(s,v): s,v=np.broadcast_arrays(ur(s),ur(v)); a=a0-s*W(52); y=ya(a0)-.150*np.clip(s,0,None)**1.25; rb=np.maximum(np.interp(a,al,r),rp(a,np.clip(y,-.97,-.37))+.012)+.0045+.030*s*(1-.2*s); w=.027; e=u_(np.array([.45,1.,0])); return np.stack([rb*np.sin(a),y+w*v*(1-.25*s*0),CZ+rb*np.cos(a)],-1)
K.lembar('sabuk__sabuk',Uj,np.linspace(0,1,33),np.linspace(-1,1,5),0.,.0030,luar,uv=lambda s,v:np.stack([.5-ur(v)*.5,ur(s)*1.5],-1))
p=Sb(a0,0.); n=u_(luar(p)); tx=u_(np.cross([0,1.,0],n)); fk=lambda x,y,z:p+tx*x+np.array([0,1.,0])*y+n*z; K.pipa('sabuk__emas',np.array([fk(-.006,-.032,.0085),fk(-.006,.032,.0085),fk(.006,.032,.0085),fk(.006,-.032,.0085)]),.0024,True,ns=7); K.pipa('sabuk__emas',np.array([fk(0,-.028,.0085),fk(0,.0,.0115),fk(0,.034,.0100)]),.0022,ns=6)
# ================= pedang di sisi kiri pemakai =================
ta=W(84); A=P0(ta,-.640,.030); dn=u_(np.array([.09,-.93,-.26])); kl=u_(np.array([1.,0,.0])-dn*dn[0]); M=np.stack([np.cross(-dn,kl),-dn,kl],1); ke=lambda c:A+np.asarray(c)@M.T; bl=lambda nm,y,w,t,pg=2.6,x=0.,nn=16:balok(K,nm,ur(y),w,t,pg,0.,x,nn=nn,ke=ke)
y=np.linspace(-.720,-.10,30); bl('pedang__sarung_pedang',y,np.interp(y,[-.72,-.70,-.10],[.006,.0125,.0180]),np.interp(y,[-.72,-.70,-.10],[.004,.0075,.0095])); y=np.linspace(-.165,.012,12); bl('pedang__kayu_warangka',y,np.interp(y,[-.165,-.13,-.06,.012],[.019,.026,.036,.030]),.0125,2.8); a_=np.linspace(0,2*np.pi,25)[:-1]
for yy,w in((-.160,.0200),(.010,.0308)): K.pipa('pedang__tepi_pucat',ke(np.stack([w*np.sign(np.cos(a_))*np.abs(np.cos(a_))**.72,0*a_+yy,.0130*np.sign(np.sin(a_))*np.abs(np.sin(a_))**.72],1)),.0022,True,ns=6)
bl('pedang__emas',np.linspace(.013,.022,5),[.026,.030,.030,.028,.020],[.010,.0125,.0125,.012,.010]); c=Cs([0,.4,.75,1],np.array([[0,.020,0],[.002,.070,0],[-.006,.112,0],[-.030,.138,0]]))(np.linspace(0,1,24)); K.pipa('pedang__hulu_hitam',ke(c),np.interp(np.linspace(0,1,24),[0,.08,.4,.75,.93,1],[.0100,.0125,.0112,.0150,.0135,.0040]),ns=13)
K.pipa('pedang__emas',ke(np.array([[-.030,-.012,.0],[-.026,-.012,.0125],[.0,-.012,.0150],[.026,-.012,.0125],[.030,-.012,.0],[.026,-.012,-.0125],[0,-.012,-.0150],[-.026,-.012,-.0125]])),.0028,True,ns=6); K.pipa('pedang__hulu_hitam',np.array([Sb(ta-.16,-.2)+u_(luar(Sb(ta-.16,0.)))*.004,ke(np.array([0,-.012,-.0150])),Sb(ta+.18,-.2)+u_(luar(Sb(ta+.18,0.)))*.004]),.0036,ns=7)
o=K.hasil(); o={n:(m if n.endswith('__sabuk') else m[:3]) for n,m in o.items()}; o.update(KS.o); simpan('pelat.npy',o); jumlah(o)
