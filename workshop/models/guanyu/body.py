# zirah lempeng besi berlengan pendek (筒袖鎧): lapisan kulit, baris sisik, lajur panjang di ujung lengan, tepi kulit -> badan.npy, luar_zirah.npz
from toolkit import *
W=np.radians; rng=np.random.default_rng(5); K=Kaku(); S0,E0=P['shoulder'],P['elbow']; f1=u_(E0-S0); L1=np.linalg.norm(E0-S0)
YH_=-.925; BARIS=.0300; LB,JR,TG=.0300,.0256,.0465        # kelim, jarak baris, lebar lempeng, jarak lempeng, tinggi lempeng
with antre():
    q=np.load(SINI+'luar_atas.npz'); lo,h=q['lo'],float(q['h']); n=q['jk'].shape; g=Grid(lo,lo+(np.array(n)-.5)*h,h); X,Y,Z=g.X,g.Y,g.Z; aX=np.abs(X); lg=q['lg']
    bz=g.S(g.tutup(q['bdn'],.090,.010,2,True),.008); bz=np.minimum(bz,q['bdn']+.004); bz=g.S(bz,.006)-.0050; w=ss((-.62-Y)/.10); bz=jatuh_kain(g,bz.copy(),-.66)-.006*w
    s=((aX-S0[0])*f1[0]+(Y-S0[1])*f1[1]+(Z-S0[2])*f1[2])/L1; lz=g.S(lg,.006)-.0058-.0050*ss((s-.10)/.5); lz=np.where(aX>.10,lz,.2)
    kh=np.clip(.5+.5*(lz-bz)/.022,0,1); zr=(lz*(1-kh)+bz*kh-.022*kh*(1-kh)).astype(np.float32); zr=np.minimum(zr,q['jk']-.0040).astype(np.float32); zr=g.S(zr,.004); bz=bz.astype(np.float32)
    SU=.690; leher=Y-(-.148-.34*Z); zb=np.where(Y>-.392,np.where((aX>.165)&(s>.40),.05,zr),bz); jala(g,'zirah__kulit_dalam',mx(zb,-(zb+.0080),leher,YH_-Y),5200); lz=np.minimum(lz,.05).astype(np.float32); jala(g,'lenganz__kulit_dalam',mx(lz,-(lz+.0080),(s-SU)*L1,(.30-s)*L1,.12-aX),1900)      # lengan di bawah ketiak: tabung tersendiri
    np.savez(SINI+'luar_zirah.npz',zr=zr,bz=bz,lz=lz,lo=lo,h=h)
KZ,KB,KL=Kulit(zr,lo,h),Kulit(bz,lo,h),Kulit(lz,lo,h); CZ=-.015
def cincin(F,y,n=360): a=np.linspace(0,2*np.pi,n,endpoint=False); d=np.stack([np.sin(a),0*a,np.cos(a)],-1); c=np.array([0,y,CZ]); return c+d*radius(F,lo,h,np.broadcast_to(c,d.shape),d,.42)[:,None]
YL=-.385; A=np.array([.150,YL,-.033]); turun=np.array([0,-1.,0])
C_,D_,H_=[],[],[]
def catat(p,d,t=TG): C_.append(p); D_.append(np.broadcast_to(d,p.shape)); H_.append(np.full(len(p),t))
nb_=int(round((YL-YH_)/BARIS)); 
for i in range(nb_):          # gelang penuh dari kelim sampai ketiak
    y=YH_+.006+i*BARIS+TG; a=cincin(bz,y); a=np.roll(a,-(i%2)*4,0); p,_=sebar(a,JR); catat(p,turun)
NB=sum(len(p) for p in C_)
# dada dan punggung di atas ketiak: baris diukur sepanjang lengkung badan, sampai igir bahu
xs=np.linspace(-.166,.166,84); th=np.linspace(-.05,np.pi+.05,260); c0=np.array([0,YL,-.030]); dr=np.stack([0*th,np.sin(th),np.cos(th)],-1)
PR=np.stack([(c0+[x,0,0])+dr*radius(zr,lo,h,np.broadcast_to(c0+[x,0,0],dr.shape),dr,.30)[:,None] for x in xs]); PR=N.gaussian_filter1d(PR,1.5,axis=0,mode='nearest'); sl=np.concatenate([np.zeros((len(xs),1)),np.cumsum(np.linalg.norm(np.diff(PR,axis=1),axis=2),1)],1)
igir=np.argmax(PR[...,1],1); SI=np.array([sl[i,igir[i]] for i in range(len(xs))]); NG=np.array([PR[i,igir[i]] for i in range(len(xs))]); print('tinggi igir bahu',NG[::12,1].round(3),'panjang dada',SI[::12].round(3))
def dalam(p,m=.004): return p[:,1]<-.148-.34*p[:,2]-m
for sisi in(0,1):
    S_=sl if sisi==0 else sl[:,-1:]-sl; tot=SI if sisi==0 else sl[:,-1]-SI
    for j in range(12):
        t=(j+1)*BARIS+.0165; k=t<tot+.020; q=np.array([[np.interp(min(t,tot[i]),S_[i] if sisi==0 else S_[i][::-1],PR[i,:,c] if sisi==0 else PR[i,::-1,c]) for c in range(3)] for i in range(len(xs))])
        q0=np.array([[np.interp(min(t,tot[i])-.006,S_[i] if sisi==0 else S_[i][::-1],PR[i,:,c] if sisi==0 else PR[i,::-1,c]) for c in range(3)] for i in range(len(xs))])
        if not k.any(): break
        L=np.concatenate([[0],np.cumsum(np.linalg.norm(np.diff(q,axis=0),axis=1))]); m=int(L[-1]/JR); u=(np.arange(m+(j%2))-(m-1+(j%2))/2)*JR+L[-1]/2; ok=(u>.004)&(u<L[-1]-.004); u=u[ok]; f=lambda a:np.stack([np.interp(u,L,a[:,c]) for c in range(3)],-1); p,d=f(q),f(q0)-f(q); kk=(np.interp(u,L,k*1.)>.5)&dalam(p); 
        if kk.sum(): catat(p[kk],d[kk])
# lengan pendek: bidang berputar pada garis ketiak, dari jahitan bahu sampai tegak lurus lengan
o1=u_(np.array([1.,0,0])-f1*f1[0]); fan=lambda t:np.array([np.cos(t),np.sin(t),0]); t1=np.arctan2(o1[1],o1[0]); ph=np.linspace(-W(108),W(108),160); PJ=np.linspace(-W(124),W(124),160)
def busur(t,F=zr,r0=.045,ph=ph): e=fan(t); c=A+e*r0; d=e*np.cos(ph)[:,None]+np.array([0,0,1.])*np.sin(ph)[:,None]; return c+d*radius(F,lo,h,np.broadcast_to(c,d.shape),d,.24)[:,None],e
kiri=[]; NR=7; ts=np.linspace(W(97),t1+W(4),NR+1)
for i in range(NR):
    q,e=busur(ts[i]); p,_=sebar(q,JR*.96,False); p=np.roll(p,0,0); d=np.cross(np.array([0,0,-1.]),e); hh=np.linalg.norm(p[:,:2]-A[:2],axis=1)*(ts[i]-ts[min(i+1,NR)]); kiri.append((p,np.broadcast_to(d,p.shape),np.clip(hh*1.55,.018,TG)))
for p,d,t in kiri:
    for sg in(1,-1): m=np.array([sg,1,1]); C_.append(p*m); D_.append(d*m); H_.append(t)
C=np.concatenate(C_); D=np.concatenate(D_); H=np.concatenate(H_); print('sisik',len(C)); nl=2*sum(len(k_[0]) for k_ in kiri); [lempeng(K,nm,K_,C[i],D[i],LB,H[i],.0008,.0058,na=4,nt=4,rng=rng) for nm,K_,i in(('zirah__sisik',KB,slice(0,NB)),('zirah__sisik',KZ,slice(NB,-nl)),('lenganz__sisik',KZ,slice(-nl,None)))]
# lajur panjang di ujung lengan (tampak pada patung Luoyang sebagai rusuk tegak)
s0=(A-S0)@f1/L1; a_=np.linspace(0,2*np.pi,240,endpoint=False); q1=np.cross(f1,o1)
def gelang(s,F=lz): c=S0+f1*s*L1; d=o1*np.cos(a_)[:,None]+q1*np.sin(a_)[:,None]; return c+d*radius(F,lo,h,np.broadcast_to(c,d.shape),d,.11)[:,None]
p,_=sebar(gelang(.405),.0165); tl=(SU-.405)*L1-.004
for sg in(1,-1): m=np.array([sg,1,1]); lempeng(K,'lenganz__lajur',KL,p*m,np.broadcast_to(f1*m,p.shape),.0190,tl,.0040,.0030,bulat=0,na=4,nt=4,cembung=.0020,rng=rng)
print('lajur lengan',2*len(p),'panjang mm',round(tl*1000))
# ================= tepi kulit =================
def tepi(q,r,off,nm='zirah__tepi_kulit',tutup=True,K_=KZ,ns=7,hal=1.2): q=N.gaussian_filter1d(q,hal,axis=0,mode='wrap' if tutup else 'nearest'); K.pipa(nm,K_.tempel(q,off,2),r,tutup,ns=ns)
a=np.linspace(0,2*np.pi,72,endpoint=False); d=np.stack([np.sin(a),-.34*np.cos(a),np.cos(a)],-1); c=np.array([0,-.148-.34*CZ,CZ]); lh=c+d*radius(zr,lo,h,np.broadcast_to(c,d.shape),d,.20)[:,None]; tepi(lh,.0058,.0010); np.save(SINI+'leher.npy',lh)
tepi(cincin(bz,YH_+.004,120),.0066,.0010)
for v in(.402,): 
    for sg in(1,-1): tepi(gelang(v)[::5]*[sg,1,1],.0040,.0050,'lenganz__tepi_kulit',K_=KL)
for sg in(1,-1): tepi(gelang(SU-.004)[::5]*[sg,1,1],.0054,.0012,'lenganz__tepi_kulit',K_=KL)
for sg in(1,-1):               # jahitan lengan dan igir bahu
    q,_=busur(W(98),ph=PJ); tepi(q[2:-2:4]*[sg,1,1],.0040,.0062,tutup=False)
    q=cincin(bz,YL+.004,180); q=q[(q[:,0]>.1405)]; q=q[np.argsort(q[:,2])]; tepi(q*[sg,1,1],.0040,.0035,tutup=False,K_=KB)      # tepi lubang lengan di bawah ketiak
    k=(np.abs(xs)>.066)&(xs*sg>0)&dalam(NG,-.004); tepi(NG[k],.0052,.0050,tutup=False)
# bukaan di sisi kanan pemakai: tepi depan menindih tepi belakang, diikat tiga tali
y=np.linspace(YL-.030,YH_+.006,40); sis=np.array([[cincin(bz,b,8)[6]] for b in y])[:,0]; tepi(sis,.0042,.0070,tutup=False,K_=KB)
for yy in(-.455,-.545,-.700,-.790):
    c=np.array([np.interp(yy,y[::-1],sis[::-1,i]) for i in range(3)]); n_=KB.n(c); c=KB.tempel(c,.0116); x=np.cross([0,1,0],n_)
    for s_ in(-1,1): K.bola('zirah__tali_kulit',KB.tempel(c+x*s_*.020,.0085),.0036,(1,1,1),1); K.pipa('zirah__tali_kulit',np.array([KB.tempel(c+x*s_*.020,.0095),KB.tempel(c+x*s_*.010,.0125),c+n_*.0010]),.0020,ns=5)
    simpul(K,'zirah__tali_kulit',c,n_,[0,1,0],.018,.0018,.8,5)
o={n:m[:4] for n,m in K.hasil().items()}|{n:m[:3] for n,m in lapis.items()}; simpan('badan.npy',o); jumlah(o); print('titik sisik',len(o['zirah__sisik'][0]))
