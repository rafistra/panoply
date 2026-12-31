# lempeng tanduk, kait, keris Moro di sisi kiri, selempang -> pelat.npy
from toolkit import *
K=Kaku(); q=np.load(SINI+'luar.npz'); lo,h=q['lo'],float(q['h']); CZ=-.012; F=np.minimum(q['bz'],.2); Fz=np.minimum(q['zr'],.2); luar=lambda Q:(Q-[0,0,CZ])*[1,0,1]; rng=np.random.default_rng(4)
rp=tabel_(F,lo,h,CZ,-.728,-.27,2.5,3); rz=tabel_(Fz,lo,h,CZ,-.46,-.150,1.6,2)
def P0(t,y,o=0.,f=rp): t,y,o=np.broadcast_arrays(np.asarray(t,float),np.asarray(y,float),np.asarray(o,float)); r=f(t,y)+o; return np.stack([r*np.sin(t),y,CZ+r*np.cos(t)],-1)
def Px(x,y,o):      # titik pada lebar x yang tetap, untuk bahu depan
    x,y=np.broadcast_arrays(np.asarray(x,float),np.asarray(y,float)); t=x/.13
    for _ in range(12): t=.5*t+.5*np.arcsin(np.clip(x/(rz(t,y)+o),-.95,.95))
    return P0(t,y,o,rz)
KZ=Kulit(N.gaussian_filter(Fz,1.6),lo,h)
def lekat(p,o,naik=.0022):      # menempelkan pelat bahu dan punggung atas ke permukaan rantai yang dihaluskan
    o=np.broadcast_to(np.asarray(o,float),p.shape[:-1])+naik
    for _ in range(8): p=p-KZ.n(p,.008)*(KZ.at(p)-o)[...,None]*.7
    return p
tt=np.linspace(0,np.pi,400); c=P0(tt,-.47); Ls=np.r_[0,np.cumsum(np.linalg.norm(np.diff(c,axis=0),axis=1))]; LT=Ls[-1]; ts=lambda s:np.interp(np.abs(s),Ls,tt)*np.sign(s); print('setengah lingkar dada',LT.round(3)); n=0
def lempeng_(S,nu=9,nv=9,ujung=None):      # lempeng tanduk: agak cembung, diikat cincin di tepi kiri dan kanan
    global n; n+=1; p=rng.integers(4); K.lembar('pelat__tanduk',S,np.linspace(0,1,nu),np.linspace(0,1,nv),0.,.0022,luar,uv=lambda u,v:np.stack([(p+u)/4,v],-1))
    L=np.linalg.norm(S(np.array(.5),np.array(0.))-S(np.array(.5),np.array(1.))); m=max(2,int(round(L/.026)))
    for u in(0.,1.):
        for v in(np.arange(m)+.5)/m: a_=S(np.array(u),np.array(v)); b_=S(np.array(.5),np.array(v)); nn=u_(luar(a_)); tn=u_(a_-b_); e=np.linspace(0,2*np.pi,9)[:-1]; K.pipa('pelat__cincin',a_+nn*.0010+np.outer(np.cos(e)*.0046,tn)+np.outer(np.sin(e)*.0032,nn),.0009,True,ns=4)
cb=lambda u:.0025*np.sin(np.pi*np.clip(u,0,1))
for sg in(1,-1):
    for s0,w,ya,yb,mr in((.0022,.080,-.302,-.556,0.),(.0950,.056,-.318,-.556,.014),(.1640,.044,-.372,-.556,.010)): lempeng_(lambda u,v,s0=s0,w=w,ya=ya,yb=yb,mr=mr:P0(ts(sg*(s0+w*u)),ya-mr*u+(yb-ya+mr*u)*v,.0012+cb(u)),nv=15)
    for ya,yb in((-.190,-.226),(-.237,-.289)): lempeng_(lambda u,v,ya=ya,yb=yb:lekat(Px(sg*(.036+.056*u),ya+(yb-ya)*v-.006*u,.0016),.0010+cb(u)),nv=5)      # dua lempeng kecil di bahu depan
    for i,sb in enumerate((.0065,.0735)):      # punggung: empat kolom, empat baris pendek yang bertindih, lalu lempeng tinggi
        for j in range(4): a=-.184-.0515*j; lempeng_(lambda u,v,a=a,sb=sb:lekat(P0(sg*(np.pi-(sb+.056*u)/.150),a-.0590*v,.0012,rz),.0008+.0100*np.clip(v,0,2)**1.4+.0050*np.sin(np.pi*np.clip(u,0,1))),nv=6)
        lempeng_(lambda u,v,sb=sb:P0(sg*(np.pi-ts(LT-0*u) + ts(LT) - (np.pi-ts(LT-(sb+.056*u)))),-.386-.170*v,.0012+cb(u)),nv=13)
    lempeng_(lambda u,v:P0(ts(sg*(LT-.196+.052*u)),-.400-.156*v,.0012+cb(u)),nv=11)
rok=np.interp
def baris(np_,s0,s1,ya,yb,jr,o0,o1,gel,sisi):      # satu tingkat rok
    w=(s1-s0)/np_
    for i in range(np_):
        a=s0+w*i+jr/2; b=w-jr
        def S(u,v,a=a,b=b): bw=1+.10*np.asarray(v); s=a+b*(.5+(np.asarray(u)-.5)*bw); return P0(np.where(s<=LT,ts(np.minimum(s,LT)),2*np.pi-ts(np.minimum(2*LT-s,LT)))*sisi,ya+(yb-ya)*v+(gel*np.abs(np.sin(np.asarray(u)*np.pi*4))*np.clip(v*6-5,0,1)),o0+(o1-o0)*v+cb(u))
        lempeng_(S,nu=17 if gel else 9,nv=13 if gel else 7)
for sg in(1,-1): baris(6,.012,LT,-.634,-.712,.013,.0014,.0034,0.,sg); baris(7,.014,LT-.033,-.722,-.846,.006,.0040,.0250,.0045,sg)
baris(1,LT-.033,LT+.033,-.722,-.846,.006,.0040,.0250,.0045,1); print('lempeng',n)
for y in(-.372,-.462):      # dua kait berbentuk daun di tengah dada
    u=np.linspace(0,1,15); at=.0135*np.sin(np.pi*u)**.8*(1-.35*u)+.0012; pts=np.concatenate([np.stack([-.024+.050*u,at+.004*u],1),np.stack([-.024+.050*u,-at*.8+.004*u],1)[::-1][1:-1]]); ke=lambda q,y=y:P0(ts(q[:,0]),y+q[:,1],.0052+q[:,2]); keping(K,'pelat__kait',pts,0.,.0016,ke,.0004)
    for x in(-.012,.014): paku(K,'pelat__cincin',P0(ts(x),y+.002,.0066),luar(P0(ts(x),y)),.0032,.0020)
# ================= keris: y=0 mulut sarung, ujung ke y negatif, hulu berkepala burung kakatua =================
KR=Kaku(); yy=np.linspace(-.530,0,26); KR.loft('keris__kayu_sarung',yy,0.,np.interp(yy,[-.53,-.05,0],[.0205,.0225,.0240]),np.interp(yy,[-.53,0],[.0088,.0105]),nj=20)
u=np.linspace(-1,1,25); wx=np.where(u>0,.088,.040)*u; yt=.030+.014*np.clip(u,0,1)**2; yb=-.004+.020*np.abs(u)**2.2; te=.0125*np.sqrt(np.clip(1-.85*np.abs(u)**4,0,1)); a=np.linspace(0,2*np.pi,17); S=np.stack([np.repeat(wx[:,None],17,1),((yt+yb)/2)[:,None]+((yt-yb)/2)[:,None]*np.sin(a),te[:,None]*np.cos(a)],-1); S=np.concatenate([0*S[:1]+S[:1].mean(1,keepdims=True),S,0*S[-1:]+S[-1:].mean(1,keepdims=True)]); KR.tambah('keris__kayu_sarung',mrk(S,S.mean(1,keepdims=True),kisi(S,True))[:3])
for y0,hh in((-.030,.010),(-.190,.008),(-.350,.008),(-.520,.012)): y_=y0+np.array([-hh,-hh*.8,hh*.8,hh]); w=np.interp(y0,[-.53,-.05,0],[.0205,.0225,.0240]); d=np.interp(y0,[-.53,0],[.0088,.0105]); KR.loft('keris__perak',y_,0.,w+np.array([0,.0016,.0016,0]),d+np.array([0,.0016,.0016,0]),nj=20)
KR.loft('keris__perak',np.linspace(.026,.050,5),0.,[.0100,.0125,.0105,.0125,.0100],[.0085,.0105,.0090,.0105,.0085],nj=16); yh=np.linspace(.048,.122,12); KR.loft('keris__tanduk_hulu',yh,0.,np.interp(yh,[.048,.09,.122],[.0100,.0125,.0105]),np.interp(yh,[.048,.09,.122],[.0090,.0110,.0098]),nj=16)
for y0 in np.linspace(.054,.112,9): e=np.linspace(0,2*np.pi,19)[:-1]; r=np.interp(y0,[.048,.09,.122],[.0102,.0127,.0107]); KR.pipa('keris__perak',np.stack([r*np.cos(e),0*e+y0,r*.89*np.sin(e)],1),.0009,True,ns=4)
t=np.linspace(0,1,24); c=Cs([0,.3,.6,1],np.array([[0,.118,0],[.006,.142,0],[.026,.156,0],[.056,.134,0]]))(t); KR.pipa('keris__gading',c,np.interp(t,[0,.15,.45,.75,1],[.0105,.0135,.0140,.0085,.0016]),ns=14); c=Cs([0,.5,1],np.array([[.008,.150,0],[-.018,.172,0],[-.044,.172,0]]))(t); KR.pipa('keris__gading',c,np.interp(t,[0,.3,1],[.0090,.0066,.0014]),ns=10)
KH=KR.hasil(); sr=np.concatenate([titik_permukaan(m[0],m[2],.004) for m in KH.values()]); pl=np.concatenate([titik_permukaan(m[0],m[2],.006) for m in K.hasil().values()]); tp=cKDTree(pl); Fk=np.minimum(F,q['jk'])
A,B_=P0(W(36),-.500,.03),P0(W(74),-.960,.03,lambda t,y:rp(t,np.maximum(y,-.70))+.02); Yk=u_(A-B_); Nk=luar(P0(W(55),-.62)); Zk=u_(Nk-Yk*(Nk@Yk)); Rk=np.stack([np.cross(Yk,Zk),Yk,Zk],1); To=A.copy()
for _ in range(400):
    p=sr@Rk.T+To; d1=sampel(Fk,lo,h,p).min(); dd,i=tp.query(p[::3]); dk=((p[::3]-pl[i])*u_(luar(pl[i]))).sum(1); d2=np.where(dd<.03,dk,1).min()
    if d1>.006 and d2>.0020: break
    To=To+Zk*.0010
print('keris ke rantai dan lempeng mm',round(d1*1000,1),round(d2*1000,1),'letak',To.round(3)); [K.tambah(n_,putar(m,Rk,To)) for n_,m in KH.items()]
# ================= selempang di pinggang, menjepit keris =================
KS=Kain(); g=Grid([-.24,-.68,-.24],[.24,-.52,.28],.0032); G=np.stack([g.X,g.Y,g.Z],-1); f_=(sampel(F,lo,h,G)-.0052).astype(F4); dk=np.full(g.n,.2,F4); L_=(G-To)@Rk; k_=(np.abs(L_[...,2])<.07)&(np.abs(L_[...,0])<.12); dk[k_]=cKDTree(np.concatenate([titik_permukaan(m[0],m[2],.0025) for m in KH.values()])@Rk.T+To).query(G[k_])[0]-.0030
U=np.minimum(f_,dk); hl=np.minimum(g.S(g.tutup(U,.070,.006,2,True),.006),U-.0012); an=np.arctan2(g.X,g.Z-CZ); v=(g.Y+.595-.006*np.sin(an*2+1))/.040; tb=.0034+.0050*np.sqrt(np.clip(1-v**2,0,1))+.0020*np.abs(np.sin((v*2.0+.28*np.sin(an*2+1)+.12*np.sin(an*5))*np.pi)); sl=g.S((hl-tb).astype(F4),.0015)
KS.buat(g,'selempang__kain_selempang',mx(sl,-(sl+.0062),np.abs(v)*.040-.040),10000)
rk=tabel_(np.minimum(F,q['jk']),lo,h,CZ,-.720,-.50,3,2,.004); tk=-W(24); cc=P0(tk,-.595,.018,rk); nn=u_(luar(cc)); K.bola('selempang__kain_selempang',cc+nn*.001,.017,(1.25,1.15,.62),3)
for s_,yb in((1,-.985),(-1,-.925)):
    w=.052; o0=.0070 if s_>0 else .0120; t1=tk+s_*W(7)
    def Se(a,v,s_=s_,yb=yb,o0=o0,t1=t1): y=-.600+(yb+.600)*v; kb=np.interp(v,[0,.10,.30,1],[.24,.50,.88,1.]); t=tk+(t1-tk)*np.clip(v/.25,0,1)**.7+a*w*kb/.180; lp=.0050*np.sin(a*np.pi*2.4+s_)*(1.15-.4*v); return P0(t,y,o0+.0085+lp+.0080*np.clip(1-v/.10,0,1)+.0310*ss((-.640-y)/.19),lambda t,y:rk(t,np.maximum(y,-.715)))
    K.lembar('selempang__ujung_selempang',Se,np.linspace(-1,1,29),np.linspace(0,1,37),0.,.0015,luar,uv=lambda a,v:np.stack([.5+a*.5,v],-1))
o=K.hasil(); o={n_:(m[:4] if n_.endswith(('__ujung_selempang','__tanduk')) else m[:3]) for n_,m in o.items()}
for n_,m in KS.o.items(): o[n_]=sambung([m[:3],o[n_]]) if n_ in o else m[:3]
simpan('pelat.npy',o); jumlah(o)
