# sabuk anyam, hwando dalam sarung di pinggul kiri, tabung panah di pinggul kanan, cincin jempol, busur tanduk (ruang sendiri: gagang di titik nol, y = panjang, z = menjauhi pemanah) -> bawaan.npy, busur.npy, cincin.npy
from toolkit import *
K=Kaku(); rng=np.random.default_rng(8); q=np.load(SINI+'luar_zirah.npz'); lo,h=q['lo'],float(q['h']); CZ=-.015; YS=-.590; T0=.0085      # tebal lempeng di atas bidang bz
F_=np.minimum(q['bz'],.2)-T0; rs=tabel_(F_,lo,h,CZ,-.74,-.44,3,3)
def Sb(t,y,o=0.): t,y=np.broadcast_arrays(np.asarray(t,float),np.asarray(y,float)); r=rs(t,np.full(np.shape(y),YS))+np.asarray(o); return np.stack([r*np.sin(t),y,CZ+r*np.cos(t)],-1)
ar=lambda Q:(Q-[0,0,CZ])*[1,0,1]
# ================= sabuk anyam lebar 4,2 cm, disimpul di depan =================
a=np.linspace(0,2*np.pi,161); b=np.linspace(-1,1,9); A_,B_=np.meshgrid(a,b,indexing='ij'); s_=A_*(.36/ (2*np.pi)*2.6)/.0105; an=np.abs(np.sin(np.pi*(s_+B_*2.1)))*np.abs(np.sin(np.pi*(s_-B_*2.1))); o=.0022+.0016*an**.5-.0014*np.abs(B_)**6
S=Sb(A_,YS+.021*B_,o); m=kisi(S); K.tambah('sabuk__sabuk_anyam',m[:3] if (m[1]*ar(m[0])).sum()>0 else (m[0],-m[1],m[2][:,::-1])); S=Sb(A_,YS+.021*B_,-.0005); m=kisi(S); K.tambah('sabuk__sabuk_anyam',m[:3] if (m[1]*ar(m[0])).sum()<0 else (m[0],-m[1],m[2][:,::-1]))
for sg in(1,-1): K.pipa('sabuk__sabuk_anyam',Sb(a[:-1],YS+sg*.021,.0012),.0017,True,ns=6)
tk=W(-8); p0=Sb(tk,YS,.0100)
nk_=u_(ar(p0)); xk_=u_(np.cross([0,1.,0],nk_)); fk=lambda Q:p0+np.asarray(Q)[...,:1]*xk_+np.asarray(Q)[...,1:2]*np.array([0,1.,0])+np.asarray(Q)[...,2:]*nk_
t=np.linspace(0,2*np.pi,25)[:-1]; balok(K,'sabuk__sabuk_anyam',np.linspace(-.017,.017,9),.0135*np.sqrt(np.clip(1-np.linspace(-.93,.93,9)**2,.05,1)),.0085*np.sqrt(np.clip(1-np.linspace(-.93,.93,9)**2,.05,1)),2.4,nn=16,ke=lambda Q:fk(Q))
KZ=Kulit(F_,lo,h); cj=np.load(SINI+'luar_atas.npz'); KJ=Kulit(np.minimum(cj['jk'],.2),cj['lo'],float(cj['h'])); GAB=lambda Q:np.where(Q[:,1]>-.800,KZ.at(Q),KJ.at(Q))
def juntai(x0,L,w,tg):      # ujung sabuk yang menggantung, berumbai
    n=26; y=np.linspace(-.012,-L,n); P_=fk(np.stack([x0*np.linspace(.4,1,n),y,.0035+0*y],1))
    for _ in range(25): d=GAB(P_); kr_=np.maximum(.0050-d,0); P_=P_+nk_*N.gaussian_filter1d(kr_,1.5)[:,None]
    P_=N.gaussian_filter1d(P_,2.,axis=0,mode='nearest'); d=GAB(P_); P_=P_+nk_*np.maximum(.0045-d,0)[:,None]; u=np.linspace(-1,1,7); U,V=np.meshgrid(np.linspace(0,1,n),u,indexing='ij'); an=np.abs(np.sin(np.pi*(U*L/.0105+V*1.5)))*np.abs(np.sin(np.pi*(U*L/.0105-V*1.5)))
    for sg in(1,-1): S=P_[:,None]+xk_*(w*V)[...,None]+nk_*(sg*(.0014+.0012*an**.5)*(1-np.abs(V)**6))[...,None]; m=kisi(S); K.tambah('sabuk__sabuk_anyam',m[:3] if (m[1]@nk_).sum()*sg>0 else (m[0],-m[1],m[2][:,::-1]))
    e=P_[-1]; 
    for x in np.linspace(-w*.9,w*.9,11): q_=np.array([e+xk_*x,e+xk_*(x*1.08)-[0,.018,0]+nk_*.001*rng.normal(),e+xk_*(x*1.2)-[0,.040+rng.uniform(-.004,.004),0]]); d=GAB(q_); q_=q_+nk_*np.maximum(.004-d,0)[:,None]; K.pipa('sabuk__sabuk_anyam',q_,.0016,ns=5)
juntai(.012,.215,.0165,1); juntai(-.014,.165,.0165,1)
# ================= hwando: gagang 18 cm, bilah 58 cm sedikit melengkung, di dalam sarung lak hitam =================
RC=2.1; KH=Kaku(); LS=.615; garis=lambda s:(np.stack([-RC*(1-np.cos(np.asarray(s,float)/RC)),RC*np.sin(np.asarray(s,float)/RC),0*np.asarray(s,float)],-1),np.stack([np.cos(np.asarray(s,float)/RC),np.sin(np.asarray(s,float)/RC),0*np.asarray(s,float)],-1))
def badan(nm,s,w,t,pang=2.4,nn=18):
    s=np.asarray(s,float); c,nx=garis(s); w,t=[np.broadcast_to(np.asarray(v,float),s.shape) for v in(w,t)]; a=np.linspace(0,2*np.pi,nn+1)[:-1]; sq=lambda v:np.sign(v)*np.abs(v)**(2/pang); S=c[:,None]+nx[:,None]*(w[:,None]*sq(np.cos(a)))[...,None]+np.array([0,0,1.])*(t[:,None]*sq(np.sin(a)))[...,None]; S=np.concatenate([0*S[:1]+S[:1].mean(1,keepdims=True),S,0*S[-1:]+S[-1:].mean(1,keepdims=True)]); KH.tambah(nm,mrk(S,S.mean(1,keepdims=True),kisi(S,True))[:3])
s=np.linspace(.004,LS,40); uj=np.sqrt(np.clip(1-np.clip((s-LS+.014)/.0145,0,1)**2,.04,1)); badan('hwando__lak_hitam',s,(.0172-.0022*s/LS)*uj,(.0098-.0018*s/LS)*uj); badan('hwando__kuningan',[.0,.001,.016,.017],[.0180,.0184,.0184,.0180],[.0106,.0110,.0110,.0106])
s=np.linspace(LS-.045,LS+.0015,10); uj=np.sqrt(np.clip(1-np.clip((s-LS+.0125)/.0145,0,1)**2,.04,1)); badan('hwando__kuningan',s,.0162*uj,.0092*uj)
SG=(.105,.300)
for s0 in SG:
    badan('hwando__kuningan',[s0-.007,s0-.006,s0+.006,s0+.007],[.0178,.0186,.0186,.0178],[.0100,.0108,.0108,.0100]); c0,n0=garis(s0); T_=np.array([-n0[1],n0[0],0]); w=np.linspace(0,2*np.pi,15)[:-1]; o0=c0-n0*(.0178+.0066); KH.pipa('hwando__kuningan',o0+np.outer(np.cos(w)*.0068,n0)+np.outer(np.sin(w)*.0068,T_),.0014,True,ns=6)
    
c0,n0=garis(-.004); t=np.linspace(0,2*np.pi,29)[:-1]; P_=np.stack([.0325*np.cos(t)*(1+.05*np.cos(4*t)),.0245*np.sin(t)*(1+.05*np.cos(4*t))],1); keping(KH,'hwando__kuningan',P_,-.0062,-.0018,lambda Q:np.stack([Q[:,0],Q[:,2],Q[:,1]],1))      # pelindung tangan kecil 6,5 cm
s=np.linspace(-.1830,-.0062,30); badan('hwando__kulit_hitam',s,.0135+.0010*np.cos(np.linspace(0,2*np.pi,30)),.0098,2.2); badan('hwando__kuningan',[-.022,-.021,-.0075,-.0065],[.0140,.0150,.0156,.0148],[.0104,.0112,.0116,.0108]); badan('hwando__kuningan',[-.1905,-.189,-.170,-.169],[.0110,.0148,.0156,.0148],[.0070,.0106,.0114,.0106])
for sg in(1,-1):
    for ph in(0,np.pi): s=np.linspace(-.166,-.026,66); w=s/.024*np.pi+ph; c,nx=garis(s); KH.pipa('hwando__tali_hijau',c+nx*(np.cos(sg*w)*.0148)[:,None]+np.array([0,0,1.])*(np.sin(sg*w)*.0108)[:,None],.0014,ns=5)
G=KH.hasil(); A=np.concatenate([titik_permukaan(m[0],m[2],.007) for m in G.values()])
B0=muat('kain.npy')|muat('zirah.npy')|muat('bahu.npy'); X=np.concatenate([titik_permukaan(m[0],m[2],.008) for n,m in B0.items() if n.startswith(('cheollik','zirah','celana','sepatu'))]+[titik_permukaan(m[0],m[2],.008) for n,m in K.hasil().items()]); ln=(np.abs(X[:,0])>.205)&(X[:,1]>-.80)&(X[:,1]<-.2)&~((np.abs(X[:,0])<.235)&(X[:,1]<-.62)); kt=cKDTree(X[~ln])
def lengan(sd):      # titik lengan pada pose siaga
    sg=1 if sd=='ki' else -1; v=np.concatenate([MANEKIN['tangan'][0],B0['cheollik__kain_biru'][0],B0['cheollik__kain_pita'][0]]); v=v*[sg,1,1]; v=v[(v[:,0]>.16)&(v[:,1]<-.25)&((v[:,0]>.235)|(v[:,1]>-.6))]; f1=u_(P['hand']-P['elbow']); pr=(v-P['elbow'])@f1; Rs,Rk=sumbu([0,0,1],16),sumbu([0,0,1],-8); bw=np.clip(pr/.04+.5,0,1)[:,None]; u=v-P['elbow']; return (((u@Rk.T)*bw+u*(1-bw)+P['elbow']-P['shoulder'])@Rs.T+P['shoulder'])*[sg,1,1]
ka=cKDTree(lengan('ki')); best=None
for yaw in(-10,0,8,16):
    for pit in(20,28,36,44,52):
        dr=np.array([np.sin(W(yaw))*np.cos(W(pit)),-np.sin(W(pit)),-np.cos(W(yaw))*np.cos(W(pit))]); up=u_(np.array([0,1.,0])-dr*dr[1]); R=np.stack([-up,dr,np.cross(-up,dr)],1)
        for zz in(.02,.06,.10):
            for x in np.arange(.150,.330,.005):
                T_=np.array([x,YS-.075,zz])-R@garis(SG[0])[0]; Q=A@R.T+T_; d,_=kt.query(Q,distance_upper_bound=.05)
                if d.min()>.0035: break
            else: continue
            dl=np.minimum(ka.query(Q,distance_upper_bound=.2)[0],.2).min(); low=Q[:,1].min(); n_=x+max(0,.015-dl)*25+max(0,yF+.10-low)*5+abs(pit-36)*.0006+abs(zz-.06)*.1+abs(yaw)*.0004
            if best is None or n_<best[0]: best=(n_,yaw,pit,zz,x,R,T_,dl,low)
_,yaw,pit,zz,x,Rt,Tt,dl,low=best; print('hwando yaw',yaw,'miring',pit,'z',zz,'x',round(x,3),'ke lengan mm',round(dl*1000,1),'terendah',round(low,3))
for n,m in G.items(): K.tambah(n,putar(m,Rt,Tt))
def gantung(nm,p1,t_=None,r=.0024):      # tali dari sabuk ke titik p1
    t_=np.arctan2(p1[0],p1[2]-CZ) if t_ is None else t_; pa,pb=Sb(t_,YS+.012,.0062),Sb(t_,YS-.022,.0062); mid=(pb+p1)/2+u_(ar(p1))*.0040; c=Cs(np.arange(4),np.array([pa,pb,mid,p1]))(np.linspace(0,3,22))
    for _ in range(25): f_=GAB(c); kr_=np.maximum(.0040-f_,0)*(np.arange(22)>5)*(np.arange(22)<21); c=c+u_(ar(c))*(N.gaussian_filter1d(kr_,1.2)*.9)[:,None]
    K.pipa(nm,c,r,ns=6); w=np.linspace(0,2*np.pi,17)[:-1]; pc=(Sb(t_,YS+.0235,.0010)+Sb(t_,YS-.0235,.0010))/2; nn_=u_(ar(pc)); K.pipa(nm,pc+np.outer(np.cos(w)*.0255,[0,1.,0])+np.outer(np.sin(w)*.0060,nn_)+nn_*.0020,r*.9,True,ns=6)
for s0 in SG: c0,n0=garis(s0); gantung('hwando__tali_hijau',Rt@(c0-n0*(.0178+.0128))+Tt)
# ================= tabung panah kulit hitam di pinggul kanan, dua belas anak panah =================
KT=Kaku(); H=.300; y=np.linspace(0,-H,12); balok(KT,'tabung__kulit_hitam',y,np.interp(y,[-H,-H*.4,0],[.050,.058,.068]),np.interp(y,[-H,0],[.0170,.0235]),2.8,nn=26)
for y0 in(-.004,-.105,-H+.006): w_=np.interp(y0,[-H,-H*.4,0],[.050,.058,.068])+.0012; t0=np.interp(y0,[-H,0],[.0170,.0235])+.0012; balok(KT,'tabung__tepi_kulit',np.array([y0-.0085,y0-.0075,y0+.0075,y0+.0085]),np.array([w_-.001,w_,w_,w_-.001]),np.array([t0-.001,t0,t0,t0-.001]),2.8,nn=26)
balok(KT,'tabung__kulit_hitam',np.array([.0046,.0050]),.0635,.0195,2.8,nn=26); [paku(KT,'tabung__kuningan',np.array([[x,-.105+dy,.0238]]),[0,0,1.],.0032,.0018) for x in(-.036,0,.036) for dy in(0,)]
for i in range(12):
    x0,z0=(-.046+.0184*(i%6),(-.0085 if i<6 else .0085)); lr=np.array([x0*.55+rng.normal(0,.004),1.,z0*.3+rng.normal(0,.01)]); L=.500+rng.uniform(-.018,.018); d=u_(np.array([lr[0]*.55,1,lr[2]*.5])); p=np.array([x0,-.002,z0]); e=p+d*L; KT.pipa('tabung__bambu',np.array([p-d*.02,p+d*L*.5,e]),.0036,ns=6); KT.pipa('tabung__tali_rusa',np.array([e-d*.004,e+d*.003]),.0041,ns=6); a0=rng.uniform(0,2)
    u1=u_(np.cross(d,[.2,0,1.])); u2=np.cross(d,u1)
    for k in range(3):
        fi=a0+k*2*np.pi/3; r_=u1*np.cos(fi)+u2*np.sin(fi); n_=np.cross(d,r_); poly=np.array([[-.125,.0032],[-.022,.0032],[-.020,.0100],[-.032,.0125],[-.095,.0100]]); keping(KT,'tabung__bulu',poly,-.0004,.0004,lambda Q,e=e,d=d,r_=r_,n_=n_:e+Q[:,:1]*d+Q[:,1:2]*r_+Q[:,2:]*n_,.0001)
for x in(-.045,.045): w=np.linspace(0,2*np.pi,13)[:-1]; KT.pipa('tabung__kuningan',np.stack([x+0*w,-.020+.0075*np.cos(w),-.0235-.0040+.0050*np.sin(w)],1),.0015,True,ns=6)
G=KT.hasil(); A=np.concatenate([titik_permukaan(m[0],m[2],.007) for m in G.values()]); kr=cKDTree(lengan('ka')); best=None
for pit in(20,30,40,50):      # panah condong ke belakang supaya tidak mengenai siku
    for yaw in(75,90,105,120):
        up=np.array([0,np.cos(W(pit)),-np.sin(W(pit))]); nz=np.array([-np.sin(W(yaw)),0,np.cos(W(yaw))]); nz=u_(nz-up*(nz@up)); R=np.stack([np.cross(up,nz),up,nz],1)
        for zz in(-.02,-.06,-.10):
            for x in np.arange(.150,.360,.005):
                T_=np.array([-x,YS-.055,zz]); Q=A@R.T+T_; d,_=kt.query(Q,distance_upper_bound=.05)
                if d.min()>.0035: break
            else: continue
            dl=np.minimum(kr.query(Q,distance_upper_bound=.2)[0],.2).min(); n_=x+max(0,.020-dl)*25+abs(pit-30)*.001
            if best is None or n_<best[0]: best=(n_,pit,yaw,zz,x,R,T_,dl)
_,pit,yaw,zz,x,Rq,Tq,dl=best; print('tabung miring',pit,'hadap',yaw,'z',zz,'x',round(x,3),'ke lengan mm',round(dl*1000,1))
for n,m in G.items(): K.tambah(n,putar(m,Rq,Tq))
for x in(-.045,.045): gantung('tabung__tepi_kulit',Rq@np.array([x,-.0135,-.0275])+Tq)
o={n:m[:3] for n,m in K.hasil().items()}; simpan('bawaan.npy',o); jumlah(o)
# ================= busur tanduk terpasang tali, 115 cm =================
KB=Kaku(); yb=np.array([0,.045,.10,.18,.27,.36,.44,.500,.535,.565]); zb=np.array([0,.001,.006,.004,-.020,-.066,-.108,-.124,-.118,-.098]); s=np.linspace(0,1,64); L=np.concatenate([[0],np.cumsum(np.hypot(np.diff(yb),np.diff(zb)))]); fy,fz=Cs(L/L[-1],yb),Cs(L/L[-1],zb)
def dahan(nm,sg,s,w,z0,z1,nn=8):      # pita tebal: x = lebar, tebal dari z0 (sisi tali) sampai z1 (sisi depan)
    p=np.stack([0*s,sg*fy(s),fz(s)],1); T_=u_(np.stack([0*s,sg*fy(s,1),fz(s,1)],1)); n_=np.stack([0*s,-T_[:,2],T_[:,1]],1); n_=n_*np.sign(n_[:,2:3]+1e-9); a=np.linspace(0,2*np.pi,nn*2+1)[:-1]; sq=lambda v:np.sign(v)*np.abs(v)**(2/3.2); S=p[:,None]+np.array([1.,0,0])*(w[:,None]*sq(np.cos(a)))[...,None]+n_[:,None]*(((z0+z1)/2)[:,None]+((z1-z0)/2)[:,None]*sq(np.sin(a)))[...,None]; S=np.concatenate([0*S[:1]+S[:1].mean(1,keepdims=True),S,0*S[-1:]+S[-1:].mean(1,keepdims=True)]); KB.tambah(nm,mrk(S,S.mean(1,keepdims=True),kisi(S,True))[:3]); return p,n_
for sg in(1,-1):
    w=np.interp(s,[0,.08,.20,.45,.72,.86,1],[.0120,.0125,.0165,.0170,.0130,.0085,.0060]); tb=np.interp(s,[0,.08,.2,.7,.86,1],[.0105,.0095,.0062,.0055,.0062,.0050]); k=s<.86; dahan('busur__tanduk',sg,s[k],w[k],-tb[k],0*s[k]); p,n_=dahan('busur__kulit_kayu',sg,s,w*.99,np.where(s<.84,-.0002,-tb*.9),tb*.62)
    e=np.array([0,sg*fy(1.),fz(1.)]); i=int(.93*63); KB.pipa('busur__senar',np.stack([.0068*np.sin(t),0*t+sg*fy(.955),fz(.955)+.0072*np.cos(t)],1) if 0 else p[i]+np.outer(np.cos(np.linspace(0,2*np.pi,13)[:-1])*(w[i]+.0014),[1,0,0])+np.outer(np.sin(np.linspace(0,2*np.pi,13)[:-1])*(tb[i]+.0014),n_[i]),.0017,True,ns=6)
    i2=np.argmin(np.abs(s-.80)); tl=np.array([p[i]-n_[i]*(tb[i]+.0014),p[i2]-n_[i2]*(tb[i2]+.0022)]); KB.isi('busur__senar',[]); 
    if sg==1: atas_=tl
    else: bawah=tl
KB.pipa('busur__senar',np.concatenate([atas_,bawah[::-1]]),.0014,ns=6); [KB.pipa('busur__senar',np.array([[0,y0-.03,atas_[1][2]],[0,y0+.03,atas_[1][2]]]) if 0 else np.array([[0,-.032,atas_[1][2]],[0,.032,atas_[1][2]]]),.0022,ns=6) for y0 in(0,)]
y=np.linspace(-.052,.052,31); balok(KB,'busur__kain_pita',y,.0142+.0006*np.sin(y*900)-.002*np.clip((np.abs(y)-.044)/.008,0,1),.0142+.0006*np.sin(y*900)-.003*np.clip((np.abs(y)-.044)/.008,0,1),2.2,z=.0-.002,nn=16)
o={n:m[:3] for n,m in KB.hasil().items()}; simpan('busur.npy',o); jumlah(o); al=np.concatenate([m[0] for m in o.values()]); print('busur cm',round(np.ptp(al[:,1])*100,1),'tali ke gagang cm',round(-atas_[1][2]*100,1))
# ================= cincin jempol kanan =================
KC=Kaku(); v=MANEKIN['tangan'][0]; a0,a1=pos[ix['jari12_ka']],pos[ix['jari13_ka']]; f=u_(a1-a0); L=np.linalg.norm(a1-a0); m0=a0+f*L*.70; w=BOBOT_M['tangan'][:,ix['jari12_ka']]+BOBOT_M['tangan'][:,ix['jari13_ka']]+BOBOT_M['tangan'][:,ix['jari11_ka']]; k=(np.abs((v-m0)@f)<.006)&(w>.5); c=v[k]-m0; c=c-np.outer(c@f,f); ps=c.mean(0); e1=u_(np.cross(f,[0,1.,0])); e2=np.cross(f,e1); an=np.arctan2((c-ps)@e2,(c-ps)@e1); r=np.linalg.norm(c-ps,axis=1); print('jempol jari-jari mm',(r.min()*1000).round(1),(r.max()*1000).round(1),k.sum())
t=np.linspace(0,2*np.pi,33); R0=np.array([r[np.abs((an-x+np.pi)%(2*np.pi)-np.pi)<.5].max() for x in t[:-1]]); R0=N.gaussian_filter1d(R0,2,mode='wrap'); R0=np.append(R0,R0[0]); x=np.array([-1,-.8,0,.8,1]); O=np.array([.0004,.0026,.0032,.0026,.0004])
S=(m0+ps)+f*(x*.0062)[None,:,None]+((R0[:,None]+.0006+O)*np.cos(t)[:,None])[...,None]*e1+((R0[:,None]+.0006+O)*np.sin(t)[:,None])[...,None]*e2; m=kisi(S); KC.tambah('cincin__cincin',m[:3] if (m[1]*(m[0]-m0-ps)).sum()>0 else (m[0],-m[1],m[2][:,::-1]))
simpan('cincin.npy',{n:m[:3] for n,m in KC.hasil().items()})
