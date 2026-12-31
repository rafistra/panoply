# zirah lempeng kecil (chalgap): rompi 9 baris yang terbuka di sisi kanan, dan dua pelindung bahu 6 baris -> zirah.npy, bahu.npy
# tiap lempeng menindih tetangganya ke arah kiri pemakai; baris bawah berada di luar baris atas, jadi puncak bulatnya terlihat
from toolkit import *
from scipy.interpolate import RegularGridInterpolator as RG
K=Kaku(); KA=Kaku(); TB=.0014; A_=.0024; YL=-.385; CZ=-.015; XB=.160; rng=np.random.default_rng(21); LEH=lambda z:-.150-.30*z; YLAP=-.784
with antre():
    q=np.load(SINI+'luar_atas.npz'); lo,h=q['lo'],float(q['h']); n=q['jk'].shape; g=Grid(lo,lo+(np.array(n)-.5)*h,h); X,Y,Z=g.X,g.Y,g.Z; aX=np.abs(X); lg=q['lg']; S0,E0=P['shoulder'],P['elbow']; f1=u_(E0-S0); L1=np.linalg.norm(E0-S0)
    bz=g.S(g.tutup(q['bdn'],.110,.010,2,True),.010); bz=np.minimum(bz,q['bdn']+.004); bz=g.S(bz,.008)-.0060; w=ss((-.55-Y)/.12); bz=jatuh_kain(g,bz.copy(),-.60)-.012*w; bz=np.minimum(bz,q['bdn']-.0042); bz=g.S(bz.astype(F4),.006)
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
TIN=.0075; DAS=.0012; HB=.0677; BR=np.array([.198-HB*i for i in range(10)]); JML=0; print('tepi bawah zirah y',round(YL+BR[-1],3))
XT=np.interp(XB-.004,BW[0,:,-1,0],cs)
exec(open(SINI+'plate.py',encoding='utf8').read())
lw=7/37.; naik=lambda S_:DAS+0*S_
for k in(0,1):
    Fk,Nk=(lambda C,S_,k=k:F(k,C,S_)),(lambda C,S_,k=k:nrm(k,C,S_)); bb=1 if k==0 else -1
    for i in range(9):
        penuh=i>=3; cc=np.arange(-18,19)*lw*(1 if penuh else XT*2/(np.floor(XT*2/lw)*lw)); cc=cc[np.abs(cc)<=(3.51 if penuh else XT)-lw*.40]
        for c_ in cc:
            top=min(BR[i],ba(k,c_)-.004) if i<3 else BR[i]; bt=BR[i+1]-TIN*(i<8)
            if top-bt<.030: continue
            j=lempeng_(K,'zirah__pelat',Fk,Nk,c_,lw,top,bt,naik,bb=bb,warna=rng.uniform(.82,1.12)); JML+=1; H=top-BR[i+1]
            j(c_,top-.0105-.0,0,.0050,.028)                                  # tali tegak di dekat puncak
            for v in((.44,.80) if H>.05 else (.55,)): j(c_+bb*lw*.46,top-H*v,lw*.27,0,.0019)      # tali datar melewati sambungan
print('lempeng badan',JML)
# ================= tepi kulit: leher, lubang lengan, bawah, dan belahan kanan dengan empat ikatan =================
def tepi(q,r,off,tutup=True,KZ=Kulit(zr,lo,h),nm='zirah__tepi_kulit',hal=1.2): q=N.gaussian_filter1d(q,hal,axis=0,mode='wrap' if tutup else 'nearest'); K.pipa(nm,KZ.tempel(q,off,2),r,tutup,ns=7)
a=np.linspace(0,2*np.pi,72,endpoint=False); d=np.stack([np.sin(a),-.30*np.cos(a),np.cos(a)],-1); c=np.array([0,LEH(CZ),CZ]); lh=c+d*radius(zr,lo,h,np.broadcast_to(c,d.shape),d,.20)[:,None]; tepi(lh,.0048,.0030); np.save(SINI+'leher.npy',lh)
for sg in(1,-1):
    v=np.linspace(-.006,.36,60); dp=F(0,np.full(60,sg*XT),v); ig=np.interp(sg*XT,cs,SI[0]); dp=dp[v<=ig]; bl=F(1,np.full(60,sg*XT),v); bl=bl[v<=np.interp(sg*XT,cs,SI[1])]; tepi(np.concatenate([dp,bl[::-1]])[::2],.0050,.0040,False)
    y=np.array([F(0,sg*c,-.006) for c in np.linspace(XT,3.5,12)]+[F(1,sg*c,-.006) for c in np.linspace(3.5,XT,12)]); tepi(y,.0046,.0030,False,Kulit(bz,lo,h))
def bebas(P_,N_,r,nm='zirah__tepi_kulit',tutup=False): K.pipa(nm,N.gaussian_filter1d(P_+N_,1.,axis=0,mode='wrap' if tutup else 'nearest'),r,tutup,ns=7)
c=np.concatenate([np.linspace(-3.5,3.5,60)[:-1]]); hb=[(F(k,np.array([x]),np.array([BR[9]-.001]))[0],nrm(k,np.array([x]),np.array([BR[9]-.001]))[0]) for k,X_ in((0,c),(1,-c)) for x in X_]; bebas(np.array([p for p,_ in hb]),np.array([n_ for _,n_ in hb])*.0036,.0050,tutup=True)
s_=np.linspace(-.010,BR[9]+.002,40)
for k in(0,1): c_=np.full(40,-3.5+.055); bebas(F(k,c_,s_),nrm(k,c_,s_)*(DAS+A_*1.6+TB+.0006),.0036)
for s0 in(-.045,-.150,-.262,-.370):      # ikatan: dua lingkaran dan dua ujung tali
    for k in(0,1):
        tt=np.linspace(0,2*np.pi,17); cx=-3.5+.20+.17*np.cos(tt); sx=s0+.010*np.sin(tt); K.pipa('zirah__tali_rusa',F(k,cx,sx)+nrm(k,cx,sx)*(DAS+A_*2+TB+.0055),.0021,ns=5)
        t2=np.linspace(0,1,8); cx=-3.5+.03+.16*t2+.05*t2**2; sx=s0-.004-.058*t2; K.pipa('zirah__tali_rusa',F(k,cx,sx)+nrm(k,cx,sx)*(DAS+A_*2+TB+.0050)[...,None] if 0 else F(k,cx,sx)+nrm(k,cx,sx)*(DAS+A_*2+TB+.0050),.0021,ns=5)
    p=F(0,np.array([-3.5]),np.array([s0])); K.bola('zirah__tali_rusa',(p+nrm(0,np.array([-3.5]),np.array([s0]))*(DAS+A_*2+TB+.0055))[0],.0052,(1,1.2,1),2)
o={nm:(m if nm.endswith('pelat') else m[:3]) for nm,m in K.hasil().items()}|{nm:m[:3] for nm,m in lapis.items()}; simpan('zirah.npy',o); jumlah(o)
# ================= pelindung bahu: 6 baris x 25 lempeng, dari igir bahu ke lengan atas =================
A=np.array([.146,YL+.012,-.033]); o1=u_(np.array([1.,0,0])-f1*f1[0]); o1=o1-[0,0,o1[2]]; o1=u_(o1); t1=np.arctan2(o1[1],o1[0]); ph=np.linspace(-W(112),W(112),61); GAB=np.minimum(zr,lz).astype(F4); RIN=[]
def cincin2(c,e): d=e*np.cos(ph)[:,None]+np.array([0,0,1.])*np.sin(ph)[:,None]; return c+d*radius(GAB,lo,h,np.broadcast_to(c,d.shape),d,.24)[:,None]
for t in np.linspace(W(94),t1,20): e=np.array([np.cos(t),np.sin(t),0]); RIN.append(cincin2(A+e*.050,e))
for d_ in np.linspace(.008,.26,26): RIN.append(cincin2(A+o1*.050+f1*d_,o1))
RIN=N.gaussian_filter(np.array(RIN),(2.5,3.,0),mode='nearest'); lp=np.concatenate([[0],np.cumsum(np.linalg.norm(np.diff(RIN[:,30],axis=0),axis=1))]); FB_=RG((lp,ph),RIN,bounds_error=False,fill_value=None); MUL=.019; PJ=.235
def FL(c,s): return FB_(np.stack(np.broadcast_arrays(MUL+np.asarray(s,float),np.asarray(c,float)*W(108)/2.5),-1)).reshape(np.broadcast(c,s).shape+(3,))
def NL(c,s): e=.03; du=FL(c+e,s)-FL(c-e,s); dv=FL(c,s+.004)-FL(c,s-.004); m=u_(np.cross(du,dv)); r=FL(c,s)-(P['shoulder']+f1*np.maximum(np.asarray(s,float)-.05,-.04)[...,None]*np.ones(3)); return m*np.sign((m*r).sum(-1,keepdims=True))
q_=FL(np.linspace(-2.5,2.5,60),np.full(60,PJ*.6)); print('pelindung bahu: lebar cm',round(np.linalg.norm(np.diff(q_,axis=0),axis=1).sum()*100,1),'panjang',PJ*100,'puncak',FL(np.array(0.),np.array(0.)).round(3),'ujung',FL(np.array(0.),np.array(PJ)).round(3))

jauh=lambda s:.0118-.0055*ss((np.asarray(s,float)-.02)/.09); TG=PJ/6; NBH=0; nk=25; lw=5./nk
for i in range(6):
    for m in range(nk):
        c_=-2.5+lw*(m+.5); s0,s1=-i*TG,-(i+1)*TG-TIN*(i<5); rp=.016*(np.abs(c_)/2.5)**2.2
        j=lempeng_(KA,'bahu__pelat',lambda C,S_:FL(C,-S_),lambda C,S_:NL(C,-S_),c_,lw,s0,s1+(rp if i==5 else 0),lambda S_:jauh(-S_),bb=1 if FL(np.array(1.),np.array(.1))[2]<FL(np.array(-1.),np.array(.1))[2] else -1,warna=rng.uniform(.82,1.12)); NBH+=2
        j(c_,s0-.0085,0,.0040,.030); j(c_+(1 if FL(np.array(1.),np.array(.1))[2]<FL(np.array(-1.),np.array(.1))[2] else -1)*lw*.46,s0-TG*.66,lw*.27,0,.0018)
t=np.linspace(-2.5,2.5,40); ba_=lambda s_:FL(t,s_)+NL(t,s_)*(jauh(s_)+A_*1.4+TB*.5)[...,None]
bw_=PJ-.016*(np.abs(t)/2.5)**2.2; q=np.concatenate([ba_(0*t+.001),np.stack([ba_(0*t+z)[-1] for z in np.linspace(.01,PJ-.026,20)]),ba_(bw_)[::-1],np.stack([ba_(0*t+z)[0] for z in np.linspace(PJ-.026,.01,20)])]); KA.pipa('bahu__tepi_kulit',N.gaussian_filter1d(q,.8,axis=0,mode='wrap'),.0042,True,ns=7)
KZR=Kulit(np.minimum(zr,.2),lo,h)      # tiga tali kulit rusa yang menggantung pelindung bahu pada zirah badan
for m in(-1.35,0,1.35):
    c=np.array([m]*2); p=FL(c,np.array([.014,.002])); n_=NL(c,np.array([.014,.002])); p=p+n_*(jauh(.01)+TB+A_*2+.0022); u=p[1]-p[0]; akhir=p[1]+u_(u*[1,1,1])*.030; akhir=KZR.tempel(akhir+[-.004,0,0],.0088); q=np.stack([p[0]-n_[0]*.0024,p[1],(p[1]+akhir)/2+n_[1]*.0008,akhir]); KA.pipa('bahu__tali_rusa',Cs(np.arange(4),q)(np.linspace(0,3,12)),.0024,ns=6)
B_=KA.hasil(); B_={nm:sambung([m,(lambda M:tuple(M))(cermin([m])[0])]) for nm,m in B_.items()}; B_={nm:(m if nm.endswith('pelat') else m[:3]) for nm,m in B_.items()}; simpan('bahu.npy',B_); jumlah(B_); print('lempeng seluruhnya',JML+NBH)
