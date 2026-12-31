# gelang, hiasan pinggang, ujung cawat, pedang bersarung dengan bola jimat, tombak, perisai baluse -> bawaan.npy, gelang.npy, tombak.npy, perisai.npy
from toolkit import *
q=np.load(SINI+'luar_atas.npz'); lo,h=q['lo'],float(q['h']); CZ=-.012; F=np.minimum(np.minimum(q['bd'],q['cw']),.2); luar=lambda Q:(Q-[0,0,CZ])*[1,0,1]; K=Kaku(); rng=np.random.default_rng(7)
rs=tabel_(F,lo,h,CZ,-.74,-.50,2,3,.004)
def Sb(t,y,o=0.): t,y=np.broadcast_arrays(np.asarray(t,float),np.asarray(y,float)); r=rs(t,y)+o; return np.stack([r*np.sin(t),y,CZ+r*np.cos(t)],-1)
# ================= hiasan pinggang: pita berlubang dengan sulur =================
t=np.linspace(0,2*np.pi,121)[:-1]; yb=lambda t:-.600+.010*np.exp(-(np.arctan2(np.sin(t),np.cos(t))/.5)**2)
for d in(-.024,.024): K.pipa('pinggang__kuningan_tua',Sb(t,yb(t)+d,.0024),.0024,True,ns=7)
n=34
for i in range(n):      # sulur S berulang di antara dua kawat
    a0=i*2*np.pi/n; s=np.linspace(0,1,15); a=a0+(s-.5)*2*np.pi/n*1.02; y=yb(a)+.0225*np.sin((s-.5)*np.pi)*(1 if i%2 else -1); K.pipa('pinggang__kuningan_tua',Sb(a,y,.0024),.0017,ns=5); g=np.linspace(0,4.6,12); rr=.0085*(1-.62*g/4.6); K.pipa('pinggang__kuningan_tua',Sb(a0+rr*np.cos(g)/.15,yb(a0)+rr*np.sin(g)+(.010 if i%2 else -.010),.0026),.0013,ns=5)
K.lembar('pinggang__kain_pinggang',lambda a,v:Sb(a,yb(a)+.0235*v),np.linspace(0,2*np.pi,97),np.linspace(-1,1,5),.0002,.0012,luar)
# ================= ujung cawat berlipit yang menjuntai di depan =================
ym=np.arange(-1.0,-.60,.01); m=irisan(-1.24,-.50,('dT',)); gl,gh=m.g.lo,m.g.h
def depan(x,y): return float(radius(np.minimum(m.dT,.2),gl,gh,np.array([x,y,-.05]),np.array([0,0,1.]),.34))-.05
XP=np.linspace(-.095,.095,25); YP=np.linspace(-.640,-1.12,33); Z0=np.array([[max(depan(x,y),-.02) for x in np.linspace(-.13,.13,9)] for y in YP]).max(1); Z0=np.maximum.accumulate(Z0); Z0=N.gaussian_filter1d(Z0,1.5,mode='nearest'); zc=lambda y:np.interp(-np.asarray(y),-YP,Z0)
def Su(a,v): y=-.632-.485*v; w=.052+.038*ss(v/.35); x=a*w; k=np.clip(v/.06,0,1); z0=zc(y)+.010; z1=Sb(np.arctan2(x,.16),-.632,.0060)[...,2]; return np.stack([x,y,z1*(1-k)+z0*k+.0055*np.sin(a*np.pi*3.5)*np.clip(v*3,0,1)+.010*v],-1)
K.lembar('ujung__kain_ujung',Su,np.linspace(-1,1,57),np.linspace(0,1,41),0.,.0016,lambda Q:0*Q+[0,0,1.],uv=lambda a,v:np.stack([a*.5+.5,v],-1))
for a in np.linspace(-1,1,47): p=Su(np.array(a),np.array(1.)); K.pipa('ujung__rumbai_cawat',np.stack([p+[0,.003,.0008],p+[0,-.012,.001],p+[.002*np.sin(a*40),-.034,.002]]),[.0013,.0014,.0006],ns=5)
# ================= pedang (balato) di dalam sarung bergelang, bola jimat bertaring di mulut sarung =================
KP=Kaku(); LS,LH=.445,.135      # sumbu y dari ujung sarung (-) ke hulu (+); y=0 di mulut sarung
y=np.linspace(-LS,.004,40); u=-y/LS; w=np.interp(u,[0,.3,.85,1],[.0250,.0225,.0270,.0240]); balok(KP,'pedang__sarung_kayu',y,w,np.interp(u,[0,1],[.0115,.0085]),3.,x=-.020*u**2,nn=22)
for i,yy in enumerate(np.linspace(-.035,-LS+.020,11)): 
    e=yy+np.array([-.0085,-.0075,.0075,.0085]); v=-e/LS; w=np.interp(v,[0,.3,.85,1],[.0250,.0225,.0270,.0240]); balok(KP,'pedang__kuningan_tua',e,w+np.array([.0004,.0014,.0014,.0004]),np.interp(v,[0,1],[.0115,.0085])+np.array([.0004,.0014,.0014,.0004]),3.,x=-.020*v**2,nn=22)
y=np.linspace(.002,LH*.62,16); balok(KP,'pedang__kuningan_tua',np.linspace(.003,.026,5),[.0165,.0175,.0170,.0160,.0150],[.0105,.0112,.0110,.0102,.0096],2.4,nn=18); balok(KP,'pedang__kayu_hulu',np.linspace(.022,LH*.66,14),np.interp(np.linspace(0,1,14),[0,.5,1],[.0128,.0118,.0140]),np.interp(np.linspace(0,1,14),[0,.5,1],[.0100,.0098,.0112]),2.2,nn=18)
for s_ in(1,-1):      # hulu bercabang seperti rahang terbuka
    e=np.linspace(0,1,12); L=np.stack([s_*(.004+.030*e**1.3)+.0*e,LH*.62+.050*e-(.010*e**3 if s_>0 else -.004*e),0*e],1); KP.pipa('pedang__kayu_hulu',L,np.interp(e,[0,.6,1],[.0118,.0098,.0040]),ns=12)
KP.bola('pedang__kuningan_tua',[.010,LH*.72,.0095],.0036,(1,1,.7),1); KP.bola('pedang__kuningan_tua',[.010,LH*.72,-.0095],.0036,(1,1,.7),1)
RB_=.036; c=np.array([.004,-.052,.0360]); KP.bola('pedang__anyaman',c,RB_,(1,1,.82),2)      # bola jimat: keranjang anyam dililit taring
KP.pipa('pedang__tali_kumis',np.stack([np.sin(np.linspace(0,2*np.pi,20)[:-1])*.030,np.full(19,-.052),np.cos(np.linspace(0,2*np.pi,20)[:-1])*.0165],1),.0030,True,ns=6)
for i in range(13):
    a=i*2*np.pi/13; e=np.linspace(0,1,12); th=W(16)+W(104)*e; d=np.stack([np.sin(th)*np.cos(a+.45*e),np.sin(th)*np.sin(a+.45*e),np.cos(th)*.86],1); KP.pipa('pedang__taring',c+d*(RB_+.0040+.0035*np.sin(np.pi*e))[:,None],np.interp(e,[0,.15,.6,1],[.0028,.0058,.0048,.0010]),ns=8)
KP.bola('pedang__taring',c+[0,0,RB_*.86+.003],.0072,(1,1,.7),1); G=KP.hasil(); A=np.concatenate([titik_permukaan(x[0],x[2],.006) for x in G.values()]); al=np.concatenate([x[0] for x in G.values()]); print('pedang cm',round(np.ptp(al[:,1])*100,1))
V=muat('rompi.npy'); X=np.concatenate([titik_permukaan(x[0],x[2],.006) for n,x in (V|muat('kain.npy')|{n:x for n,x in K.hasil().items()}).items()]+[titik_permukaan(MANEKIN['manekin'][0],MANEKIN['manekin'][2],.006)]); X=X[(X[:,1]<-.45)&~((np.abs(X[:,0])>.24)&(X[:,1]>-.80)&(X[:,1]<-.45)&False)]
aw_=np.concatenate([np.abs(X[:,0])*0]); lengan=(np.abs(X[:,0])>.235)&(X[:,1]>-.98)&(np.abs(X[:,2])<.14); vs=cKDTree(np.concatenate([titik_permukaan(x[0],x[2],.006) for x in V.values()])); lengan&=vs.query(X)[0]>.004; kt=cKDTree(X[~lengan]); best=None; A0=A[::max(1,len(A)//450)]
for tur in(30,38,46,54,62):
    for az in(100,112,124,136,148,160):      # arah ujung sarung: turun ke kiri belakang
        dr=np.array([np.sin(W(az))*np.cos(W(tur)),-np.sin(W(tur)),np.cos(W(az))*np.cos(W(tur))]); 
        for pt in(-20,0,20):
            z0=u_(np.array([.0,.0,1.])-dr*dr[2]); Z_=sumbu(dr,pt)@z0; R=np.stack([np.cross(-dr,Z_),-dr,Z_],1)
            for x in(-.05,-.02,.01):
                for yy in(-.655,-.675,-.70):
                    for z in np.arange(.120,.215,.005):
                        if best is not None and z>best[0]: continue
                        T=np.array([x,yy,z]); d=kt.query(A0@R.T+T,distance_upper_bound=.02)[0].min()
                        if d>.0045: break
                    else: continue
                    n_=z+abs(tur-42)*.0006+abs(x+.02)*.1+abs(yy+.67)*.2+abs(pt)*.0003
                    if best is None or n_<best[0]: best=(n_,tur,az,pt,x,yy,z,R,T,d)
_,tur,az,pt,x,yy,z,R,T,d=best; d=kt.query(A@R.T+T)[0].min(); print('pedang turun',tur,'arah',az,'putar',pt,'letak',round(x,3),yy,round(z,3),'jarak mm',round(d*1000,1),'ujung',(R@[0,-LS,0]+T).round(3))
for n,x_ in G.items(): K.tambah(n,putar(x_,R,T))
for yl in(-.016,-.100):      # dua tali dari hiasan pinggang ke sarung
    p1=R@np.array([0,yl,-.0135])+T; t1=np.arctan2(p1[0],p1[2]-CZ); a=Sb(t1,-.590,.0050); mid=(a+p1)/2+u_(luar(p1))*.004; K.pipa('pedang__tali_kumis',Cs(range(4),np.array([Sb(t1,-.578,.0030),a,mid,p1]))(np.linspace(0,3,16)),.0024,ns=6); e=np.linspace(0,2*np.pi,21)[:-1]; K.pipa('pedang__tali_kumis',np.stack([.0268*np.cos(e),np.full(20,yl),.0136*np.sin(e)],1)@R.T+T,.0024,True,ns=6)
o={n:(x[:4] if n.endswith('__kain_ujung') else x[:3]) for n,x in K.hasil().items()}; simpan('bawaan.npy',o); jumlah(o); json.dump(dict(R=R.tolist(),T=T.tolist()),open(SINI+'placement.json','w'))
# ================= gelang bertumpuk di lengan bawah kanan =================
KG=Kaku(); f2=u_((P['hand']-P['elbow'])*mir); E=P['elbow']*mir; a1=u_(np.cross(f2,[0,0,1.])); a2=np.cross(f2,a1); lg=q['lg']; e=np.linspace(0,2*np.pi,49)[:-1]; dr=np.cos(e)[:,None]*a1+np.sin(e)[:,None]*a2
for i,s in enumerate((.104,.115,.126,.137,.148)):
    c=E+f2*s
    for _ in range(4): r=radius(lg,lo,h,np.broadcast_to(c,dr.shape),dr,.09); c=c+(dr*r[:,None]).mean(0)
    r=radius(lg,lo,h,np.broadcast_to(c,dr.shape),dr,.09); rg=r.max()+.0066+.0016*np.sin(i*np.pi/4); KG.pipa('gelang__kima',c+dr*rg,.0064,True,ns=10)
    if i==0: print('jari-jari gelang mm',round(rg*1000,1),'celah',round((rg-r.min())*1000,1))
simpan('gelang.npy',{n:x[:3] for n,x in KG.hasil().items()})
# ================= tombak: mata ramping, gagang kayu berlilit rotan; y=0 di genggaman =================
KT=Kaku(); YP,YU=-1.115,.665; KT.loft('tombak__kayu_tombak',np.linspace(YP,YU,30),0.,np.interp(np.linspace(0,1,30),[0,.05,1],[.0085,.0110,.0100]),np.interp(np.linspace(0,1,30),[0,.05,1],[.0085,.0110,.0100]),nj=14)
for y0,n in((.30,7),(.44,7),(.60,12),(-.45,7),(-.75,7)):
    for i in range(n): e=np.linspace(0,2*np.pi,17)[:-1]; KT.pipa('tombak__rotan',np.stack([.0112*np.cos(e),np.full(16,y0+i*.0040),.0112*np.sin(e)],1),.0021,True,ns=5)
s=np.linspace(0,1,34); w=np.interp(s,[0,.10,.16,.34,.80,1],[.0062,.0068,.0125,.0165,.0110,.0006]); tb=np.interp(s,[0,.12,.3,1],[.0062,.0060,.0040,.0008]); YB=YU-.030; LB=.330
S=np.stack([np.stack([w*c_,YB+LB*s,tb*z_],1) for c_,z_ in((1,0),(.30,.72),(0,1),(-.30,.72),(-1,0),(-.30,-.72),(0,-1),(.30,-.72))],1); KT.tambah('tombak__besi_tombak',mrk(S,S.mean(1,keepdims=True),kisi(S,True))[:3]); KT.loft('tombak__besi_tombak',np.linspace(YP-.012,YP+.05,6),0.,[.0050,.0098,.0104,.0104,.0104,.0100],[.0050,.0098,.0104,.0104,.0104,.0100],nj=14)
simpan('tombak.npy',{n:x[:3] for n,x in KT.hasil().items()}); al=np.concatenate([x[0] for x in KT.hasil().values()]); print('tombak cm',round(np.ptp(al[:,1])*100,1))
# ================= baluse: daun kayu 128 x 30 cm, tonjolan bundar menutup lubang tangan, lilitan rotan; titik nol di tengah tonjolan, Z keluar =================
KB=Kaku(); YA,YZ=.500,-.783; yy_=np.array([.500,.470,.40,.28,.14,0,-.14,-.30,-.46,-.60,-.70,-.783]); ww=np.array([.004,.030,.072,.118,.146,.151,.136,.100,.064,.040,.026,.012]); wf=lambda y:np.interp(y,yy_[::-1],ww[::-1]); fw=Cs(yy_[::-1],ww[::-1]); wf=lambda y:np.clip(fw(y),.004,.1515)
TK=.0095; RT=.073
def zd(x,y,t=1.): x,y=np.asarray(x,float),np.asarray(y,float); w=wf(y); a=np.clip(np.abs(x)/w,0,1); r=np.hypot(x,y); return -.030*(x/.15)**2-.055*(y/.64)**2+t*(.0115*np.exp(-(x/.0085)**2)*(1-ss((RT+.012-r)/.012)))
def tonjol(r): return .058*np.sqrt(np.clip(1-(r/RT)**2.4,0,1))
aa=np.linspace(-1,1,41); vy=np.unique(np.r_[np.linspace(YZ,YA,90),np.linspace(-.09,.09,27)]); A_,Y_=np.meshgrid(aa,vy,indexing='ij'); Xs=A_*wf(Y_); r=np.hypot(Xs,Y_); Zd=zd(Xs,Y_)+tonjol(r)*(r<RT); Zb=np.where(r<RT-.008,zd(0*Xs,0*Y_,0)-TK+.058*np.sqrt(np.clip(1-(r/(RT-.008))**2.4,0,1)),zd(Xs,Y_,0)-TK)
arah=lambda m,s_:m[:3] if m[1][:,2].sum()*s_>0 else (m[0],-m[1],m[2][:,::-1])
KB.tambah('perisai__kayu_baluse',arah(kisi(np.stack([Xs,Y_,Zd],-1)),1)); KB.tambah('perisai__kayu_baluse',arah(kisi(np.stack([Xs,Y_,Zb],-1)),-1))
for i in(0,-1): S=np.stack([np.stack([Xs[i],Y_[i],Zd[i]],1),np.stack([Xs[i],Y_[i],Zb[i]],1)],1); m_=kisi(S); KB.tambah('perisai__kayu_baluse',m_[:3] if (m_[1][:,0].sum()*(1 if i else -1))>0 else (m_[0],-m_[1],m_[2][:,::-1]))
for j in(0,-1): S=np.stack([np.stack([Xs[:,j],Y_[:,j],Zd[:,j]],1),np.stack([Xs[:,j],Y_[:,j],Zb[:,j]],1)],1); m_=kisi(S); KB.tambah('perisai__kayu_baluse',m_[:3] if (m_[1][:,1].sum()*(1 if j else -1))>0 else (m_[0],-m_[1],m_[2][:,::-1]))
for y0 in(.40,.30,.20,.11,-.11,-.20,-.30,-.40,-.50,-.60,-.69):      # rotan melintang: depan lalu balik lewat belakang
    for d in(-.0036,0,.0036): y=y0+d; w=float(wf(y)); x=np.linspace(-w,w,17); p=np.concatenate([np.stack([x,0*x+y,zd(x,y)+.0010],1),np.stack([x[::-1],0*x+y,zd(x,y,0)[::-1]-TK-.0010],1)]); KB.pipa('perisai__rotan',p,.0020,True,ns=4)
HG=-.0085-TK*.0; KB.pipa('perisai__kayu_baluse',np.stack([0*np.linspace(0,1,9),np.linspace(-.069,.069,9),np.full(9,-.0165)],1),np.interp(np.linspace(0,1,9),[0,.2,.8,1],[.0100,.0088,.0088,.0100]),ns=12)
simpan('perisai.npy',{n:x[:3] for n,x in KB.hasil().items()}); jumlah(KB.hasil()); print('perisai cm',round((YA-YZ)*100,1),round(2*float(wf(vy).max())*100,1))
