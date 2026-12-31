# zirah lempeng besar: 8 baris di depan, 7 di belakang, dan dua pelindung bahu. Arah tindihan mengikuti patung -> zirah.npy, bahu.npy
# depan: lempeng tengah paling atas. Belakang: lempeng tengah paling bawah. Baris 5 ke bawah dan pelindung bahu: baris bawah menindih baris atas.
from toolkit import *
from scipy.interpolate import RegularGridInterpolator as RG
K=Kaku(); KA=Kaku(); TB=.0032; A_=.0040; YL=-.385; CZ=-.015; XB=.160; rng=np.random.default_rng(21); LEH=lambda z:-.150-.30*z; YLAP=-.700
with antre():
    q=np.load(SINI+'luar_atas.npz'); lo,h=q['lo'],float(q['h']); n=q['jk'].shape; g=Grid(lo,lo+(np.array(n)-.5)*h,h); X,Y,Z=g.X,g.Y,g.Z; aX=np.abs(X); lg=q['lg']; S0,E0=P['shoulder'],P['elbow']; f1=u_(E0-S0); L1=np.linalg.norm(E0-S0)
    bz=g.S(g.tutup(q['bdn'],.110,.010,2,True),.010); bz=np.minimum(bz,q['bdn']+.004); bz=g.S(bz,.008)-.0060; w=ss((-.55-Y)/.12); bz=jatuh_kain(g,bz.copy(),-.60)-.010*w
    s=((aX-S0[0])*f1[0]+(Y-S0[1])*f1[1]+(Z-S0[2])*f1[2])/L1; lz=g.S(lg,.008)-.0060; lz=np.where(aX>.10,lz,.2)
    kh=np.clip(.5+.5*(lz-bz)/.022,0,1); zr=(lz*(1-kh)+bz*kh-.022*kh*(1-kh)).astype(F4); zr=np.minimum(zr,q['jk']-.0040).astype(F4); zr=g.S(zr,.006); bz=bz.astype(F4)
    leher=Y-LEH(Z); zb=np.where(Y>-.392,zr,bz); jala(g,'zirah__kulit_dalam',mx(zb,-(zb+.0060),leher,YLAP-Y,np.where(Y>-.400,aX-XB,-.2)),3600); np.savez(SINI+'luar_zirah.npz',zr=zr,bz=bz,lz=lz.astype(F4),lo=lo,h=h)
def cincin(y,a,F=bz): d=np.stack([np.sin(a),0*a,np.cos(a)],-1); return np.array([0,1.,0])*np.asarray(y)[...,None]+[0,0,CZ]+d*radius(F,lo,h,np.stack([0*a,y+0*a,0*a+CZ],-1),d,.42)[...,None]
# ================= permukaan F(sisi,c,s): c = kolom (-3,5..3,5), s = tinggi dari garis ketiak, diukur sepanjang badan =================
a=np.linspace(-np.pi,np.pi,721); q0=cincin(np.full(721,-.46),a); L=np.concatenate([[0],np.cumsum(np.linalg.norm(np.diff(q0,axis=0),axis=1))]); L-=np.interp(0,a,L); LT=L[-1]-L[0]; LK=LT/14; print('keliling zirah cm',round(LT*100,1),'lebar kolom cm',round(LK*100,2))
cs=np.linspace(-3.62,3.62,105); ta=np.stack([np.interp(cs*LK,L,a),np.interp(((7-cs)*LK+LT/2)%LT-LT/2,L,a)]); ta[1]=np.unwrap(ta[1])     # sudut kolom di depan dan belakang
sb=np.linspace(-.46,0,60); BW=np.stack([cincin(np.repeat((YL+sb)[None],len(cs),0),np.repeat(t[:,None],60,1)) for t in ta]); BW=N.gaussian_filter(BW,(0,1.5,1.5,0),mode='nearest')      # [sisi,c,s,3]
th=np.linspace(-.05,np.pi+.05,260); c0=np.array([0,YL,-.030]); dr=np.stack([0*th,np.sin(th),np.cos(th)],-1); st=np.linspace(0,.42,85); AT=np.zeros((2,len(cs),85,3)); SI=np.zeros((2,len(cs))); xk=np.clip(BW[0,:,-1,0],-XB,XB)
PR=np.stack([(c0+[x,0,0])+dr*radius(zr,lo,h,np.broadcast_to(c0+[x,0,0],dr.shape),dr,.32)[:,None] for x in xk]); PR=N.gaussian_filter(PR,(1.5,2,0),mode='nearest')
for i in range(len(cs)):
    for sisi in(0,1):
        p=PR[i] if sisi==0 else PR[i][::-1]; k0=np.argmax(p[:,1]>YL); p=p[k0:]; ig=np.argmax(p[:,1]); l=np.concatenate([[0],np.cumsum(np.linalg.norm(np.diff(p,axis=0),axis=1))]); SI[sisi,i]=l[ig]; AT[sisi,i]=np.stack([np.interp(st,l,p[:,j]) for j in range(3)],-1)
SI=N.gaussian_filter1d(SI,2,axis=1); T_=np.concatenate([BW[:,:,:-1]+(AT[:,:,:1]-BW[:,:,-1:])*np.linspace(0,1,59)[None,None,:,None]**6,AT],2); sa_=np.concatenate([sb[:-1],st]); FF=[RG((cs,sa_),T_[k],bounds_error=False,fill_value=None) for k in(0,1)]
def F(k,c,s): return FF[k](np.stack(np.broadcast_arrays(np.asarray(c,float),np.asarray(s,float)),-1)).reshape(np.broadcast(c,s).shape+(3,))
# batas atas: igir bahu atau garis leher
def atas(k):
    o=[]
    for c in cs:
        s=np.linspace(0,.42,240); p=F(k,c,s); b=p[:,1]>LEH(p[:,2]); o.append(min(np.interp(c,cs,SI[k]),s[np.argmax(b)] if b.any() else 9))
    return N.gaussian_filter1d(np.array(o),1.)
BA=[atas(0)+.0,atas(1)+.0]; ba=lambda k,c:np.interp(c,cs,BA[k]); print('batas atas depan',BA[0][::13].round(3),'belakang',BA[1][::13].round(3))
kr=lambda Q:Q-np.array([0,0,CZ])-np.stack([0*Q[...,0],Q[...,1]*0+np.minimum(Q[...,1],YL),0*Q[...,0]],-1)
def nrm(k,c,s): e=.02; du=F(k,c+e,s)-F(k,c-e,s); dv=F(k,c,s+e*.1)-F(k,c,s-e*.1); m=u_(np.cross(du,dv)); r=kr(F(k,c,s)); return m*np.sign((m*r).sum(-1,keepdims=True))
def lembar_(kk,nm,P_,N_,o,teb,warna=None):      # lembar dari kisi titik, arah luar, dan jarak o per titik
    A=P_+N_*(o+teb)[...,None]; B=P_+N_*o[...,None]; m0=len(kk.Z.get(nm,[])); na,nb_=o.shape
    def pas(G,nr): m=kisi(G); return m if (m[1].reshape(G.shape)*nr).sum()>0 else (m[0],-m[1],m[2][:,::-1])
    kk.tambah(nm,pas(A,N_)); kk.tambah(nm,pas(B,-N_)); ct=A.mean((0,1))
    for G in(np.stack([A[:,0],B[:,0]],1),np.stack([A[:,-1],B[:,-1]],1),np.stack([A[0],B[0]],1),np.stack([A[-1],B[-1]],1)): kk.tambah(nm,pas(G,(G-ct)-((G-ct)*N_.mean((0,1))).sum(-1,keepdims=True)*N_.mean((0,1))))
    if warna is not None:
        for j in range(m0,len(kk.Z[nm])): z=kk.Z[nm][j]; kk.Z[nm][j]=z[:4]+(np.full((len(z[0]),3),warna),)
BR=np.array([.226,.146,.066,-.014,-.094,-.174,-.254,-.334,-.414]); JML=[0,0]; TIN=.011; TS=.13; DAS=.0010
hem=[lambda c:-.420+.085*(np.abs(c)/3.5)**2.2,lambda c:-.345+.010*(np.abs(c)/3.5)**2]
def tumpuk(k,b):      # jarak samping: b=-1 tepi dalam (ke arah tengah), +1 tepi luar
    u=(b+1)/2; return A_*(u if k==0 else 1-u)
def lapis_tegak(i,v,brs):      # v=0 tepi atas, 1 tepi bawah
    if i<3: return A_*v                      # baris 1-3: tepi bawah di atas
    if i==3: return 0*v                      # baris 4 terjepit
    return A_*(1-v)                          # baris 5 dan seterusnya: tepi atas di atas
def satu(k,i,c0_,c1_,strap=False):      # satu lempeng: kolom c0..c1 (tepi terlihat), baris i; strap = di atas baris 1
    global JML
    m=(c0_+c1_)/2; tg=abs(m)<.1; sg=np.sign(m); nr=8-k; U=np.linspace(0,1,7); V=np.linspace(0,1,6)
    # tindihan samping: depan -> tepi dalam masuk ke bawah tetangga, belakang -> tepi luar masuk
    e0,e1=c0_,c1_
    if not tg:
        dalam=(k==0)
        if sg>0: e0,e1=(e0-TS,e1) if dalam else (e0,e1+TS*(e1<3.4))
        else: e0,e1=(e0,e1+TS) if dalam else (e0-TS*(e0>-3.4),e1)
    elif k==1: e0,e1=e0-TS,e1+TS
    C=e0+(e1-e0)*U[:,None]+0*V[None]; b=np.abs((C-m)/(c1_-c0_)*2) if tg else sg*(C-m)/(c1_-c0_)*2; b=np.clip(b,-1,1); hs=(A_+0*C if k==0 else 0*C) if tg else tumpuk(k,b)
    if strap: t0=ba(k,C)+.004; t1=BR[0]-TIN+0*C; v0=lambda v:A_*v
    else:
        t0=np.minimum(BR[i]+(TIN if 0<i<=3 else 0)+(.05*ss((1.12-np.abs(C))/.10) if i==0 and k==0 else 0),ba(k,C)-(.001 if i==0 and k==0 else 0)); t1=BR[i+1]-(TIN if 3<=i<nr-1 else 0)+0*C
        if i==nr-1: t1=hem[k](C)
    if (t0-t1).max()<.012: return
    t0=np.maximum(t0,t1+.004); S_=t0+(t1-t0)*V[None]; o=DAS+hs+(A_*V[None] if strap else lapis_tegak(i,V[None],nr))+.0020*(1-(2*U[:,None]-1)**2)+0*C; P_=F(k,C,S_); lembar_(K,'zirah__pelat',P_,nrm(k,C,S_),o,TB,rng.uniform(.80,1.)); JML[k]+=1
    f=RG((U,V),o+TB,bounds_error=False,fill_value=None); ob=lambda u,v:float(f([[u,v]])[0])
    if strap: return
    tl=(t0-t1).min(); LB=[(.2,.24),(.8,.24),(.2,.76),(.8,.76)] if i<=3 else [(.16,.5),(.84,.5)]
    for u,v in LB:
        if tl<.045: v=.5
        # letak dihitung pada bagian yang terlihat
        c=c0_+(c1_-c0_)*u; s_=np.interp(c,C[:,0],t0[:,0]); e_=np.interp(c,C[:,0],t1[:,0]); s_-=TIN*(0<i<=3); e_+=TIN*(3<=i<nr-1); z=s_+(e_-s_)*v; uu=(c-e0)/(e1-e0); vv=(np.interp(c,C[:,0],t0[:,0])-z)/(np.interp(c,C[:,0],t0[:,0])-np.interp(c,C[:,0],t1[:,0])); paku(K,'zirah__simpul',F(k,np.array([c]),np.array([z])),nrm(k,np.array([c]),np.array([z])),.0043,.0024) if 0 else paku(K,'zirah__simpul',F(k,np.array([c]),np.array([z]))+nrm(k,np.array([c]),np.array([z]))*ob(uu,vv),nrm(k,np.array([c]),np.array([z])),.0043,.0026)
def tali_(kk,F_,N_,m,s0,naik,o0,o1,lb,pj=.026):      # tali pipih tegak melewati sambungan di s0; naik = tinggi permukaan luar di atas dan di bawah sambungan
    V=np.linspace(pj,-pj,11); U=np.array([-1,0,1.]); C=m+U[:,None]*lb+0*V[None]; S_=s0+V[None]+0*C; o=np.where(V>.0125,o0,o1); o=N.maximum_filter1d(o,3); o=N.gaussian_filter1d(o,.7,mode='nearest'); o=np.where(np.abs(V)>pj*.93,np.where(V>0,o0,o1)-.0016,np.maximum(o,np.where(V>.0125,o0,o1)+.0001)); lembar_(kk,'%s__tali_merah'%naik,F_(C,S_),N_(C,S_),np.broadcast_to(o,C.shape),.0016)
XT=np.interp(XB-.004,BW[0,:,-1,0],cs); print('kolom tepi ketiak',round(XT,2))
for k in(0,1):
    nr=8-k
    for i in range(nr):
        ed=[-3.5,-2.5,-1.5,-.5,.5,1.5,2.5,3.5] if i>=3 else [-XT,-1.5,-.5,.5,1.5,XT]
        for c0_,c1_ in zip(ed[:-1],ed[1:]): satu(k,i,c0_,c1_)
    for c0_,c1_ in((-XT,-1.02),(1.02,XT)): satu(k,0,c0_,c1_,True)
    if k: satu(k,0,-1.02,1.02,True)
    for i in range(4,nr):       # tali merah di baris yang bisa bergerak
        for m in range(-3,4):
            hs=(A_ if k==0 else 0) if m==0 else A_/2; at=DAS+hs+TB+.0022+(A_*.15 if i>4 else 0); bw=DAS+hs+TB+A_*.85+.0022; tali_(K,lambda C,S_,k=k:F(k,C,S_),lambda C,S_,k=k:nrm(k,C,S_),m,BR[i],'zirah',at,bw,.075)
print('lempeng badan depan, belakang',JML)
# ================= tepi kulit di leher dan lubang lengan, kancing di dada kanan =================
def tepi(q,r,off,tutup=True,KZ=Kulit(zr,lo,h),nm='zirah__tepi_kulit',hal=1.2): q=N.gaussian_filter1d(q,hal,axis=0,mode='wrap' if tutup else 'nearest'); K.pipa(nm,KZ.tempel(q,off,2),r,tutup,ns=7)
a=np.linspace(0,2*np.pi,72,endpoint=False); d=np.stack([np.sin(a),-.30*np.cos(a),np.cos(a)],-1); c=np.array([0,LEH(CZ),CZ]); lh=c+d*radius(zr,lo,h,np.broadcast_to(c,d.shape),d,.20)[:,None]; tepi(lh,.0062,.0040); np.save(SINI+'leher.npy',lh)
for sg in(1,-1):
    v=np.linspace(-.006,.36,60); dp=F(0,np.full(60,sg*XT),v); ig=np.interp(sg*XT,cs,SI[0]); dp=dp[v<=ig]; bl=F(1,np.full(60,sg*XT),v); bl=bl[v<=np.interp(sg*XT,cs,SI[1])]; tepi(np.concatenate([dp,bl[::-1]])[::2],.0060,.0052,False)
    y=np.array([F(0,sg*c,-.013) for c in np.linspace(XT,3.5,12)]+[F(1,sg*c,-.013) for c in np.linspace(3.5,XT,12)]); tepi(y,.0052,.0030,False,Kulit(bz,lo,h))
def kancing(c,s_):      # kancing batang melewati lingkaran tali
    p=F(0,np.array(c),np.array(s_)); n_=nrm(0,np.array([c]),np.array([s_]))[0]; x=u_(F(0,np.array(c+.1),np.array(s_))-p); y=np.cross(n_,x); p=p+n_*(DAS+2*A_+TB+.0052); K.loft('zirah__simpul',np.linspace(-.013,.013,7),0*np.linspace(0,1,7),.0042*np.array([.55,.9,1,1,1,.9,.55]),.0042*np.array([.55,.9,1,1,1,.9,.55]),10) if 0 else K.pipa('zirah__simpul',p+y*np.linspace(-.014,.014,7)[:,None],.0044*np.array([.45,.9,1,.85,1,.9,.45]),ns=8); t=np.linspace(0,2*np.pi,25); K.pipa('zirah__tali_merah',p-n_*.0030+x*(.015*np.cos(t)-.013)[:,None]+y*(.0072*np.sin(t))[:,None],.0018,ns=5)
kancing(-1.5,.185); kancing(-1.5,.105)
o={nm:(m if nm.endswith('pelat') else m[:3]) for nm,m in K.hasil().items()}|{nm:m[:3] for nm,m in lapis.items()}; simpan('zirah.npy',o); jumlah(o)
# ================= pelindung bahu: 4 baris x 5 lempeng, dari igir bahu ke lengan atas =================
A=np.array([.146,YL+.012,-.033]); o1=u_(np.array([1.,0,0])-f1*f1[0]); o1=o1-[0,0,o1[2]]; o1=u_(o1); t1=np.arctan2(o1[1],o1[0]); ph=np.linspace(-W(112),W(112),61); GAB=np.minimum(zr,lz).astype(F4); RIN=[]
def cincin2(c,e): d=e*np.cos(ph)[:,None]+np.array([0,0,1.])*np.sin(ph)[:,None]; return c+d*radius(GAB,lo,h,np.broadcast_to(c,d.shape),d,.24)[:,None]
for t in np.linspace(W(94),t1,20): e=np.array([np.cos(t),np.sin(t),0]); RIN.append(cincin2(A+e*.050,e))
for d_ in np.linspace(.008,.26,26): RIN.append(cincin2(A+o1*.050+f1*d_,o1))
RIN=N.gaussian_filter(np.array(RIN),(2.5,3.,0),mode='nearest'); lp=np.concatenate([[0],np.cumsum(np.linalg.norm(np.diff(RIN[:,30],axis=0),axis=1))]); FB_=RG((lp,ph),RIN,bounds_error=False,fill_value=None); MUL=.019; PJ=.235
def FL(c,s): return FB_(np.stack(np.broadcast_arrays(MUL+np.asarray(s,float),np.asarray(c,float)*W(108)/2.5),-1)).reshape(np.broadcast(c,s).shape+(3,))
def NL(c,s): e=.03; du=FL(c+e,s)-FL(c-e,s); dv=FL(c,s+.004)-FL(c,s-.004); m=u_(np.cross(du,dv)); r=FL(c,s)-(P['shoulder']+f1*np.maximum(np.asarray(s,float)-.05,-.04)[...,None]*np.ones(3)); return m*np.sign((m*r).sum(-1,keepdims=True))
q_=FL(np.linspace(-2.5,2.5,60),np.full(60,PJ*.6)); print('pelindung bahu: lebar cm',round(np.linalg.norm(np.diff(q_,axis=0),axis=1).sum()*100,1),'panjang',PJ*100,'puncak',FL(np.array(0.),np.array(0.)).round(3),'ujung',FL(np.array(0.),np.array(PJ)).round(3))
jauh=lambda s:.0150-.0070*ss((np.asarray(s,float)-.02)/.09)      # di atas zirah badan lebih tinggi, di lengan lebih rapat
TG=PJ/4; NBH=0
for i in range(4):
    for m in range(-2,3):
        U=np.linspace(0,1,7); V=np.linspace(0,1,7); sg=np.sign(m); c0_,c1_=m-.5,m+.5; e0,e1=c0_-TS*(sg>0),c1_+TS*(sg<0); C=e0+(e1-e0)*U[:,None]+0*V[None]; b=np.clip(sg*(C-m)*2,-1,1) if m else 0*C+1; s0=i*TG; s1=(i+1)*TG+TIN*(i<3); S_=s0+(s1-s0)*V[None]+0*C; S_=S_-(.020*(np.abs(C)/2.5)**2.2*V[None] if i==3 else 0)
        o=jauh(S_)+A_*(b+1)/2+(A_*(1-V[None]) if i else 0*V[None])+.0020*(1-(2*U[:,None]-1)**2); lembar_(KA,'bahu__pelat',FL(C,S_),NL(C,S_),o,TB,rng.uniform(.80,1.)); NBH+=2; f=RG((U,V),o+TB,bounds_error=False,fill_value=None)
        for u in(.17,.83):
            c=np.array([c0_+u]); z=np.array([s0+TG*.52]); k_=float(f([[ (c[0]-e0)/(e1-e0),(z[0]-s0)/(s1-s0)]])[0]); paku(KA,'bahu__simpul',FL(c,z)+NL(c,z)*k_,NL(c,z),.0043,.0026)
        if i:
            hs=A_*(1. if m==0 else .5)+.0022; at=float(jauh(s0))+hs+TB; tali_(KA,lambda C,S_:FL(C,-S_),lambda C,S_:NL(C,-S_),m,-s0,'bahu',at,at+A_*.85,.075,.024)
# tiga tali yang menggantung pelindung bahu pada zirah badan
KZR=Kulit(np.minimum(zr,.2),lo,h)
for m in(-1.35,0,1.35):
    c=np.array([m]*2); p=FL(c,np.array([.016,.002])); n_=NL(c,np.array([.016,.002])); p=p+n_*(jauh(.01)+TB+A_*(1 if m==0 else .55)+.0024); u=p[1]-p[0]; akhir=p[1]+u_(u*[1,1,1])*.030; akhir=KZR.tempel(akhir+[-.004,0,0],.0100); q=np.stack([p[0]-n_[0]*.0024,p[1],(p[1]+akhir)/2+n_[1]*.0008,akhir]); KA.pipa('bahu__tali_merah',Cs(np.arange(4),q)(np.linspace(0,3,12)),.0026,ns=6)
B_=KA.hasil(); B_={nm:sambung([m,(lambda M:tuple(M))(cermin([m])[0])]) for nm,m in B_.items()}; B_={nm:(m if nm.endswith('pelat') else m[:3]) for nm,m in B_.items()}; simpan('bahu.npy',B_); jumlah(B_); print('lempeng seluruhnya',sum(JML)+NBH)
