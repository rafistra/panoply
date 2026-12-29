# tasbih besar, pedang tachi di pinggul kiri, tombak Tonbokiri -> bawaan.npy, bawaan.json
from toolkit import *
W=np.radians; K=Kaku(); D=muat('badan.npy'); kaki=muat('kaki.npy'); bahu=muat('bahu.npy'); tp=muat('topeng.npy')
rng=np.random.default_rng(4)
RB,TB=.0130,.0092       # setengah lebar dan setengah tebal manik sempoa (perkiraan dari foto)
# letak tasbih dicari dari luar: dari titik di dalam badan ditarik sinar keluar, manik berhenti di permukaan zirah yang paling luar
hal=np.concatenate([titik_permukaan(X[n][0],X[n][2],.004) for X in(D,bahu) for n in X]); u3=lambda a,b_:[np.sin(W(a))*np.cos(W(b_)),np.sin(W(b_)),np.cos(W(a))*np.cos(W(b_))]
JR=[([.050,-.508,0],u3(0,0)),([-.005,-.435,0],u3(0,0)),([-.060,-.350,0],u3(0,0)),([-.100,-.270,-.02],u3(0,5)),([-.112,-.240,-.035],u3(0,45)),([-.112,-.240,-.045],u3(0,90)),([-.112,-.240,-.055],u3(0,135)),([-.100,-.270,-.06],u3(180,5)),([-.045,-.350,-.04],u3(180,0)),([.030,-.430,-.02],u3(180,0)),([.080,-.490,-.02],u3(165,0)),([.080,-.512,.0],u3(130,0)),([.080,-.518,.0],u3(90,0)),([.080,-.520,.01],u3(45,0)),([.078,-.518,.0],u3(12,0))]
tt_=np.arange(len(JR)+1); As=Cs(tt_,np.array([q[0] for q in JR]+[JR[0][0]],float),bc_type='periodic'); Ds=Cs(tt_,np.array([q[1] for q in JR]+[JR[0][1]],float),bc_type='periodic'); tq=np.linspace(0,len(JR),361)[:-1]; A0,D0=As(tq),u_(Ds(tq)); rr=np.zeros(len(tq))
for i in range(len(tq)):
    v=hal-A0[i]; l=v@D0[i]; lat=np.linalg.norm(v-l[:,None]*D0[i],axis=1); k=(lat<RB)&(l>0); rr[i]=(l[k]+np.sqrt(np.maximum((RB*.8)**2-np.maximum(lat[k]-.002,0)**2*.64,0))).max()
rr=N.maximum_filter1d(rr,7,mode='wrap'); rr=np.maximum(N.gaussian_filter1d(rr,4,mode='wrap'),rr-.0015); p=A0+D0*N.gaussian_filter1d(rr,1.5,mode='wrap')[:,None]
bm=type('BM',(),{'at':staticmethod(lambda q:cKDTree(hal).query(q)[0])})()
print('tasbih ke pelindung leher topeng mm',round(cKDTree(np.concatenate([titik_permukaan(tp[n][0],tp[n][2],.004) for n in tp if n.startswith('menpo')])).query(p)[0].min()*1000,1))
d=bm.at(p); print('tasbih jarak mm',(d.min()*1000).round(1),(d.max()*1000).round(1)); s=np.concatenate([[0],np.cumsum(np.linalg.norm(np.diff(np.vstack([p,p[:1]]),axis=0),axis=1))]); print('keliling tasbih cm',round(s[-1]*100,1))
pc=np.vstack([p,p[:1]]); ttk=lambda x:np.stack([np.interp(np.asarray(x)%s[-1],s,pc[:,i]) for i in range(3)],-1); i0=int(np.argmin(p[:,1]+.35*np.abs(p[:,0]-.055)-(p[:,2]>0)*.2)); s0=s[i0]
def manik(nm,c,ax,r=RB,t=TB,ns=10):
    """manik sempoa: dua kerucut tumpul bertemu di tengah"""
    ax=u_(ax); a=u_(np.cross(ax,[.3,.2,.93])); b_=np.cross(ax,a); f=np.arange(ns)*2*np.pi/ns; y=np.array([-1,-.92,-.42,0,.42,.92,1])*t; R_=np.array([.34,.52,.90,1,.90,.52,.34])*r; S=c+y[:,None,None]*ax+R_[:,None,None]*(np.cos(f)[:,None]*a+np.sin(f)[:,None]*b_); m=kisi(S,True); K.tambah(nm,m if ((m[0]-c)*m[1]).sum()>0 else (m[0],-m[1],m[2][:,::-1]))
K.pipa('tasbih__tali_hitam',p[::3],.0026,True,ns=5); n=60; L=s[-1]; big=1.30; satu=L/(58+2*big)
print('jarak antar manik mm',round(satu*1000,1)); x=s0+satu*big/2
for g_ in range(2):
    for i in range(29): c=ttk(x+satu/2); manik('tasbih__emas_daun',c,ttk(x+satu/2+.004)-ttk(x+satu/2-.004),RB,min(TB,satu*.47)); x+=satu
    c=ttk(x+satu*big/2); manik('tasbih__emas_daun',c,ttk(x+satu*big/2+.004)-ttk(x+satu*big/2-.004),RB*1.28,satu*big*.47); x+=satu*big
# dua untai yang tergantung dari manik induk depan, jatuh mengikuti badan dan rok
c0=ttk(s0); rok=np.concatenate([titik_permukaan(D[n][0],D[n][2],.004) for n in D]); rok=rok[(rok[:,2]>0)]; kr=cKDTree(rok[:,:2])
def depan(x,y,r): i=kr.query_ball_point([x,y],r); return max([rok[j,2] for j in i],default=0)
for sg in(1,-1):
    y=np.linspace(c0[1]-.006,c0[1]-.330,60); xx=c0[0]+sg*(.0165*ss((c0[1]-y)/.05)); z=np.array([max(depan(a,b_,.013)+.0150,0) for a,b_ in zip(xx,y)]); z=np.maximum(z,c0[2]*np.clip(1-(c0[1]-y)/.05,0,1)); z=np.maximum.accumulate(z); z=N.gaussian_filter1d(np.maximum(z,c0[2]-.004),3); q=np.stack([xx,y,z],1); q[0]=c0; ss2=np.concatenate([[0],np.cumsum(np.linalg.norm(np.diff(q,axis=0),axis=1))]); at2=lambda t:np.stack([np.interp(t,ss2,q[:,i]) for i in range(3)],-1); arah2=lambda t:at2(t+.004)-at2(t-.004)
    K.pipa('tasbih__tali_hitam',at2(np.linspace(0,.142,16)),.0024,ns=5); t=.036
    for i in range(4): manik('tasbih__emas_daun',at2(t),arah2(t),RB*.92,.0100); t+=.0212
    c=at2(t+.002); K.tambah('tasbih__emas_daun',pindah(putar_bubut(np.array([.0022,.0070,.0092,.0086,.0050,.0012]),np.array([.0140,.0070,.0,-.0050,-.0095,-.0115]),14),np.eye(3),c)[0]); t+=.016
    K.bola('tasbih__rumbai_merah',at2(t+.004),.0072,(1,1.1,1),1); m=12; tt=np.linspace(t+.006,t+.120,m); R_=np.interp(np.linspace(0,1,m),[0,.08,.14,.3,1],[.0062,.0076,.0058,.0078,.0105]); K.pipa('tasbih__rumbai_merah',at2(tt),R_,ns=12); K.pipa('tasbih__rumbai_merah',at2(tt[2:4]),.0066,ns=10)
    f=np.linspace(0,2*np.pi,11)[:-1]
    for r_ in(.0085,.0045):
        for a in f+r_*100: e=np.array([np.cos(a),0,np.sin(a)]); K.pipa('tasbih__rumbai_merah',np.array([at2(tt[-3])+e*r_*.95,at2(tt[-1])+e*r_,at2(tt[-1]+.010)+e*r_*1.08]),.0016,ns=4)
# ================= tachi: digantung di pinggul kiri, mata bilah ke bawah =================
KT=Kaku(); _K=K; K=KT; exec(pinjam('weapons.py',[('W=np.radians; K=Kaku()','W=np.radians'),('tali_nila','tali_hitam')],sampai='TS={}'))
L,LT,sori=.660,.235,.0170; tk=pedang('tachi',L,LT,sori,.0385); sarung('tachi',tk,L,False)
for a in(.095,.300): K.isi('tachi__emas',batang(tk,[a-.012,a-.011,a+.011,a+.012],[.0206,.0218,.0214,.0202],[.0134,.0146,.0143,.0131],16))
e_=L+.028; K.isi('tachi__emas',batang(tk,[e_-.050,e_-.049,e_-.012,e_-.003,e_+.001],[.0184,.0194,.0186,.0140,.0070],[.0118,.0128,.0122,.0092,.0046],16))
A=np.concatenate([m[0][::3] for m in KT.hasil().values()]); tahan=np.concatenate([titik_permukaan(X[n][0],X[n][2],.005) for X in(D,kaki) for n in X if n.startswith(('do__','obi','haidate'))]+[K_[::2] for n,K_ in[(0,_K.hasil()['tasbih__emas_daun'][0])]]); kt=cKDTree(tahan[tahan[:,0]>0]); best=None
kote=muat('kote.npy'); ln=np.concatenate([kote[n][0] for n in kote]+[bahu[n][0] for n in bahu]); ln=ln[ln[:,0]>.17]; Rs=sumbu([0,0,1],20); Rk_=sumbu([0,0,1],-8); q=ln.copy(); pr=(ln-P['elbow'])@u(P['hand']-P['elbow']); bw=np.clip(pr/.04+.5,0,1)[:,None]; q=(ln-P['elbow'])@Rk_.T*bw+(ln-P['elbow'])*(1-bw)+P['elbow']; q=(q-P['shoulder'])@Rs.T+P['shoulder']; ka=cKDTree(q)
for yaw in range(-14,15,4):
    for pit in(4,10,16,22,28):
        dr=np.array([np.sin(W(yaw))*np.cos(W(pit)),-np.sin(W(pit)),-np.cos(W(yaw))*np.cos(W(pit))]); up=u_(np.array([0,1.,0])-dr*dr[1]); R=np.stack([up,dr,np.cross(up,dr)],1)     # sisi -X (mata) ke bawah
        for x in np.arange(.17,.34,.004):
            T_=np.array([x,-.600,.030])-R@tk(np.array(.12)); Q=A@R.T+T_; d,_=kt.query(Q,distance_upper_bound=.05)
            if d.min()>.004 and (np.abs(Q[:,0])>0).all(): break
        else: continue
        dl=np.minimum(ka.query(Q,distance_upper_bound=.2)[0],.2).min(); n_=x+max(0,.012-dl)*20+abs(pit-12)*.0008
        if best is None or n_<best[0]: best=(n_,yaw,pit,x,R,T_,dl)
_,yaw,pit,x,Rt,Tt,dl=best; print('tachi yaw',yaw,'pitch',pit,'x',round(x,3),'jarak lengan mm',round(dl*1000,1)); K=_K
for n,m in KT.hasil().items():
    if n!='tachi__baja': K.tambah(n,(m[0]@Rt.T+Tt,m[1]@Rt.T,m[2]))
do=muat('badan.npy')['obi__kain_putih'][0]; kd=cKDTree(do)
for a in(.095,.300):   # dua tali gantungan ke tali pinggang
    c=Rt@tk(np.array(a),-.0+.0,.0)+Tt; top_=Rt@tk(np.array(a),.0225,.0)+Tt; o=do[kd.query([.150,-.560,min(max(top_[2],-.10),.10)])[1]]; o=o+u_(o*[1,0,1])*.003; K.pipa('tachi__tali_hitam',Cs([0,1,2],np.array([o,(o+top_)/2+[.004,-.006,0],top_]))(np.linspace(0,2,14)),.0030,ns=6); K.bola('tachi__tali_hitam',o,.0052,(1,1,1),1); K.pipa('tachi__emas',np.array([top_-[0,.004,0],top_+[0,.003,0]]),.0040,ns=8)
# ================= Tonbokiri: bilah 43,6 cm x 3,6 cm x 1,06 cm, gagang 3,94 m =================
KS=Kaku(); G0,G1=0.,3.94; rg=.0140
def bubut(nm,y,r,ns=20,uv=None):
    y,r=np.asarray(y,float),np.asarray(r,float); a=np.linspace(0,2*np.pi,ns+1); S=np.stack([r[:,None]*np.cos(a),np.repeat(y[:,None],ns+1,1),r[:,None]*np.sin(a)],-1); m=kisi(S); m=m if (m[1]*(m[0]*[1,0,1])).sum()>0 else (m[0],-m[1],m[2][:,::-1]); KS.tambah(nm,m+((np.stack([np.repeat(a[None]/(2*np.pi),len(y),0),np.repeat(y[:,None]/.176,ns+1,1)],-1).reshape(-1,2),) if uv else ()))
bubut('tombak__lak',np.linspace(.09,3.02,24),np.full(24,rg)); bubut('tombak__lak_raden',np.linspace(3.02,G1-.13,10),np.full(10,rg+.0002),uv=True); bubut('tombak__besi_gelap',[0,.0005,.012,.085,.092,.0925],[.0001,.009,.0135,.0162,.0162,.0138]); bubut('tombak__tali_hitam',np.linspace(G1-.135,G1-.045,46),rg+.0012+.0008*np.sin(np.linspace(0,22*np.pi,46)))
for y in(3.02,G1-.14,G1-.042): bubut('tombak__emas',[y-.0065,y-.006,y+.006,y+.0065],[rg-.001,rg+.0022,rg+.0022,rg-.001])
bubut('tombak__besi_gelap',[G1-.046,G1-.045,G1-.012,G1+.004,G1+.0045],[rg-.001,rg+.0016,rg+.0012,rg-.0008,.003])
# bilah daun bambu: pangkal menyempit, melebar di dua pertiga, ujung runcing; penampang segitiga pipih dengan alur di sisi rata
bl=.436; yb=G1+.050; t=np.concatenate([np.linspace(0,.86,34),np.linspace(.86,1,12)[1:]]); w=np.interp(t,[0,.05,.20,.38,.55,.68,.80,.90,.96,1.],[.0085,.0092,.0108,.0140,.0170,.0180,.0165,.0110,.0055,.0003]); w=Cs(np.linspace(0,1,24),np.interp(np.linspace(0,1,24),t,w))(t); w=np.clip(N.gaussian_filter1d(w,1.2,mode='nearest'),.0003,.0180); w[-1]=.0003; th=.0106*np.clip(w/.0150,.03,1)**.6; y=yb+bl*t
q=np.linspace(-1,1,17); al=np.clip(1-np.abs(q)/.30,0,1); al=np.clip(al*2.2,0,1); mx_=np.clip((.80-t)/.05,0,1)*np.clip((t-.10)/.04,0,1)
for sisi in(1,-1):
    z=(th*.66)[:,None]*(1-np.abs(q))[None] if sisi>0 else -(th*.34)[:,None]*np.clip((1-np.abs(q))/.22,0,1)[None]+(.0024*mx_)[:,None]*al[None]
    S=np.stack([w[:,None]*q[None],np.repeat(y[:,None],17,1),z],-1); m=kisi(S); KS.tambah('tombak__baja',m if m[1][:,2].sum()*sisi>0 else (m[0],-m[1],m[2][:,::-1]))
bubut('tombak__baja',[G1-.002,yb-.012,yb-.011,yb-.004,yb+.004],[.0078,.0084,.0104,.0104,.0070],14)
o={n:m[:3] for n,m in K.hasil().items()}|{n:m for n,m in KS.hasil().items()}; simpan('bawaan.npy',o); jumlah(o)
