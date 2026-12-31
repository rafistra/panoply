# pelindung bahu (pelat besar, sayap ketiak, bilah lengan) dan pelindung lengan bawah (karwasz) dengan gelang pergelangan -> lengan.npy
from fluting import *
q=np.load(SINI+'luar_atas.npz'); rt=np.load(SINI+'luar_rantai.npz')['rt']; W=np.radians; lo,h=q['lo'],float(q['h']); LG=np.minimum(q['lg'],np.where(q['lg']<.030,rt,.2)); X0=lo[0]+h*np.arange(LG.shape[0]); LG=np.where((X0>.10)[:,None,None],LG,.2).astype(F4); SH,EL,HD=[np.array(P[k],float) for k in('shoulder','elbow','hand')]
I_=Kaku()      # sisi kiri; sisi kanan dicerminkan
def jalur(nm,G,rujuk,sisi,w=.0105,n=61,a0=-1.,a1=1.,mutiara=True):      # jalur kuningan berpola di tepi pelat
    s=np.linspace(a0,a1,n); a,b=dict(atas=(s,0*s+1),bawah=(s,0*s-1),kiri=(0*s-1,s),kanan=(0*s+1,s))[sisi]; da,db=dict(atas=(0,-1),bawah=(0,1),kiri=(1,0),kanan=(-1,0))[sisi]; e=.08; L=np.linalg.norm(G(a+da*e,b+db*e)-G(a,b),axis=1); f=np.clip(w/np.maximum(L,1e-5)*e,0,.45); v=np.linspace(0,1,4); A,B=a[:,None]+da*f[:,None]*v,b[:,None]+db*f[:,None]*v; GG=G(A,B); nn=arah_(G,rujuk,A*.995,B*.995); GG=GG+nn*.0010; m=kisi(GG); m=m if (m[1].reshape(GG.shape)*nn).sum()>0 else (m[0],-m[1],m[2][:,::-1]); s_=np.r_[0,np.cumsum(np.linalg.norm(np.diff(GG[:,0],axis=0),axis=1))]; I_.tambah(f'{nm}__emas_pola',(m[0],m[1],m[2],(np.stack([np.repeat(s_[:,None],4,1),w*v+0*A],-1)/.040).reshape(-1,2)))
    for j,r in((0,.0020),(3,.0009)): I_.pipa(f'{nm}__emas',jarak_(GG[:,j],.011)(GG[:,j]),r,ns=5)
    if mutiara: L_=(GG[:,1]+GG[:,2])/2; k=jarak_(L_,.0098); mutiara_(I_,f'{nm}__emas',k(L_),k(nn[:,1]),.0021,.0016)
# ================= bilah lengan: enam bilah, yang terbawah dipotong berbentuk S =================
f1,u1,v1=sumbu_anggota(SH,EL,[1.,0,0]); v1=v1*np.sign(v1[2]); TU=TabungAnggota(LG,lo,h,SH,f1,u1,v1,.0,.24,.0040); ru=lambda Q:TU.luar(Q)
for i in range(7):
    x0=.001+.0262*i+.011*(i==0); w=W(98-1.5*i); ofs=.0082-.0009*i
    F=lambda a,b,x0=x0,w=w,i=i:(lambda a,b:TU(w*a,x0+(.036+(.020*ss((.35-a)/.9) if i==6 else 0))*(1-b)/2+.004*(1-a**2)))(*np.broadcast_arrays(np.asarray(a,float),np.asarray(b,float))); G=pelat(I_,'bilah',F,ru,ofs,lambda a,b:.0026*np.exp(-np.abs(a)/.07),33,5,tepi=.0010); paku_garis(I_,'bilah',G,ru,np.array([-.92,-.5,.5,.92]),np.full(4,-.15),.0026,.0019)
    if i==6: jalur('bilah',G,ru,'bawah',.0095,41)
# ================= pelat bahu besar =================
pb=np.load(SINI+'luar_badan.npz'); _r=RG((pb['YS'],pb['AL']),pb['R'],bounds_error=False,fill_value=None); CZ=float(pb['CZ']); rr=lambda t,y:_r(np.stack([np.clip(y,pb['YS'][0],pb['YS'][-1]),np.mod(t,2*np.pi)],-1)); _g=RG((pb['TH'],pb['EV']),pb['RG'],bounds_error=False,fill_value=None); C0=pb['C0']; ebw=lambda t:np.interp(t,pb['tl'],pb['EB'])
AL2=W(np.linspace(-112,112,113)); XS=np.linspace(.04,.290,51); YQ,ZQ=-.430,-.022; J_=np.minimum(np.minimum(q['jk'],rt),.2).astype(F4); X_,A2=np.meshgrid(XS,AL2,indexing='ij'); D=np.stack([0*A2,np.cos(A2),np.sin(A2)],-1); R0=radius(J_,lo,h,np.stack([X_,0*X_+YQ,0*X_+ZQ],-1),D,.32)
y=np.linspace(0,.33,150); P_=np.stack([X_[...,None]+0*y,YQ+np.cos(A2)[...,None]*y,ZQ+np.sin(A2)[...,None]*y],-1); t=np.arctan2(P_[...,0],P_[...,2]-CZ); d=np.hypot(P_[...,0],P_[...,2]-CZ)-rr(t,P_[...,1]); ok=(d<0)&(P_[...,1]<np.interp(X_[...,None],[0,.05,.09,.13,.17],[-.20,-.20,-.25,-.33,-.40])); V=P_-C0; rv=np.linalg.norm(V,axis=-1); ev=np.arcsin(np.clip(V[...,1]/np.maximum(rv,1e-6),-1,1)); th=np.arctan2(V[...,0],V[...,2]); ok|=(ev>ebw(th)-.02)&(rv<_g(np.stack([th,np.clip(ev,0,pb['EV'][-1])],-1))); RP=np.where(ok.any(-1),y[149-np.argmax(ok[...,::-1],-1)],0)
RX=np.maximum(R0+.0085,RP+.0060); kap=N.gaussian_filter(N.maximum_filter(RX,(9,9)),(3,4),mode='nearest'); RX=np.maximum(N.gaussian_filter(N.maximum_filter(RX,(3,3)),(2.2,3.),mode='nearest'),RX); RX=N.gaussian_filter(np.maximum(RX,kap-.008),(1.6,2.),mode='nearest'); _h=RG((XS,AL2),RX,bounds_error=False,fill_value=None)
def Sx(x,a): x,a=np.broadcast_arrays(np.asarray(x,float),np.asarray(a,float)); r=_h(np.stack([np.clip(x,XS[0],XS[-1]),np.clip(a,AL2[0],AL2[-1])],-1)).reshape(x.shape); return np.stack([x,YQ+r*np.cos(a),ZQ+r*np.sin(a)],-1)
rbh=lambda Q:Q-np.array([.10,YQ+.04,ZQ])
def bidang(sd,xi,xo):
    sd=W(np.array(sd)); fi,fo=PC(sd,xi),PC(sd,xo)
    def F(a,b): a,b=np.broadcast_arrays(np.asarray(a,float),np.asarray(b,float)); f=(sd[0]+sd[-1])/2+(sd[-1]-sd[0])/2*b; x0,x1=fi(f),fo(f); return Sx((x0+x1)/2+(x1-x0)/2*a,f)
    return F
G=pelat(I_,'bahu',bidang([-66,-52,-34,-14,8,30,50,64],[.176,.142,.122,.112,.112,.126,.156,.192],[.210,.238,.252,.257,.257,.253,.242,.220]),rbh,.0065,lambda a,b:.0032*np.exp(-np.abs(b-.02)/.05)+.0045*ss((a-.1)/.7),29,45,tepi=.0010)
for s_ in('kiri','kanan','atas','bawah'): jalur('bahu',G,rbh,s_,.0115,53 if s_ in('kiri','kanan') else 13)
G2=pelat(I_,'bahu',bidang([38,50,63,76,85],[.160,.150,.150,.160,.180],[.236,.236,.230,.216,.198]),rbh,.0022,None,17,21,tepi=.0010); [jalur('bahu',G2,rbh,s_,.0095,25 if s_=='kiri' else 11) for s_ in('kiri','atas')]      # sayap kecil pelindung ketiak
a_,b_=np.array([-.35,.35,0.]),np.array([.02,.02,.42]); paku_garis(I_,'bahu',G,rbh,a_,b_,.0042,.0030)
# ================= karwasz: pelat panjang cekung di sisi luar lengan bawah, ujungnya menutup siku =================
f2=u_(HD-EL); L2=np.linalg.norm(HD-EL); ue=u_(f1-f2); ue=u_(ue-f2*(ue@f2)); su=np.array([1.,0,0]); su=u_(su-f2*(su@f2)); uk=u_(ue*.55+su*.85); vk=np.cross(f2,uk); LE=np.minimum(LG,.2); TK=TabungAnggota(LE,lo,h,EL-f2*.06,f2,uk,vk,.0,L2+.050,.0040,n=51); rk=lambda Q:TK.luar(Q); X1=.060+L2-.024
def Fk(a,b):      # b=1 ujung siku, b=-1 pergelangan
    a,b=np.broadcast_arrays(np.asarray(a,float),np.asarray(b,float)); s=(1-b)/2; x=.018+(X1-.018)*s; w=W(np.interp(s,[0,.10,.25,.45,.72,1],[40,66,84,88,80,72])); x=x+.030*np.clip(1-s/.30,0,1)*np.abs(a)**2.2; p=TK(w*a,x); return p+u_(rk(p))*(.0035+.0110*np.exp(-(s/.22)**2)+.0035*np.exp(-((1-s)/.12)**2))[...,None]
Gk=pelat(I_,'karwas',Fk,rk,0.,lambda a,b:.0030*np.exp(-np.abs(a)/.05),33,41,(.10,.0),4,tepi=.0010)
for s_ in('kiri','kanan','atas','bawah'): jalur('karwas',Gk,rk,s_,.0100,61 if s_ in('kiri','kanan') else 33)
for a0 in(-.55,0,.55): ke=di_atas(lambda a,b:Gk(a,b),a0*.6,-.62 if a0 else .55,.0004,rk,np.pi/4); f=np.linspace(0,2*np.pi,33)[:-1]; rm=.0105*(1+.13*np.cos(4*f)); keping(I_,'karwas__emas',np.stack([rm*np.cos(f),rm*np.sin(f)],1),0,.0013,ke,.0007); p=ke(np.array([[0,0,.0013],[0,0,.0023]])); paku(I_,'karwas__emas',p[:1],p[1]-p[0],.0046,.0032)
# gelang dua keping di sisi dalam pergelangan, berengsel pada pelat panjang, berlapis beludru
for s in(1,-1):
    t0,t1=s*W(78),s*W(176); F=lambda a,b,t0=t0,t1=t1:(lambda a,b:TK(t0+(t1-t0)*(a+1)/2,X1-.082+.080*(1-b)/2))(*np.broadcast_arrays(np.asarray(a,float),np.asarray(b,float))); G=pelat(I_,'karwas',F,rk,.0036,None,17,9,(.03,.03),8,tepi=.0010); [jalur('karwas',G,rk,s_,.0085,25 if s_ in('atas','bawah') else 13) for s_ in('atas','bawah','kiri','kanan')]
    a=np.linspace(-1.03,1.03,17); GG=np.stack([TK(t0+(t1-t0)*(a+1)/2,X1-.082+x)+u_(rk(TK(t0+(t1-t0)*(a+1)/2,X1-.082+x)))*.0018 for x in(-.0030,.040,.083)],1); m=kisi(GG); m=m if (m[1].reshape(GG.shape)*rk(GG)).sum()>0 else (m[0],-m[1],m[2][:,::-1]); I_.tambah('karwas__beludru',m[:3])
    for x in(.016,.062): p=TK(np.array(s*W(76)),np.array(X1-.082+x)); n=u_(rk(p)); I_.pipa('karwas__emas',np.array([p+n*.0058-f2*.008,p+n*.0058+f2*.008]),.0024,ns=6)
for x in(.020,.058): t=np.linspace(W(150),W(210),13); p=TK(t,0*t+X1-.082+x); n=u_(rk(p)); I_.isi('karwas__kulit',[Sj.pita(p+n*.0062,np.repeat(f2[None],13,0),.0020,.0070)]); i=6; q4=bulatkan(.014,.013,.003,4); wd=np.cross(f2,n[i]); I_.pipa('karwas__emas',p[i]+n[i]*.0085+q4[:,:1]*wd+q4[:,1:2]*f2,.0013,True,ns=5)
o={}
for n,m in I_.hasil().items(): a,b=n.split('__'); c=cermin([m])[0]; k=4 if n.endswith('pola') else 3; o[f'{a}#ki__{b}']=m[:k]; o[f'{a}#ka__{b}']=c[:k]
simpan('lengan.npy',o); jumlah(o); np.savez(SINI+'luar_bahu.npz',R=RX,XS=XS,AL=AL2)
