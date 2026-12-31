# pelindung kaki: sepatu runcing (sabaton), pelindung betis, lutut, dan paha -> kaki.npy
from fluting import *
W=np.radians; q=np.load(SINI+'luar_kaki.npz'); lo,h=q['lo'],float(q['h']); KC=q['kc']; A=Kaku(); KN,AN,HP=[np.array(J[k],float) for k in('knee','ankle','hip')] if 'hip' in J else [np.array(J['knee'],float),np.array(J['ankle'],float),np.array(pos[ix['paha_ki']] if 'paha_ki' in ix else [.166,-.725,-.029])]
KC1=np.where(np.broadcast_to((lo[0]+h*np.arange(KC.shape[0]))[:,None,None]>.004,KC.shape),KC,.2).astype(F4)
# ================= betis: tabung dari bawah lutut sampai mata kaki, terbuka di tumit =================
f,u,v=sumbu_anggota(KN,AN,[0,0,1.]); v=v*np.sign(v[0]); Lb=np.linalg.norm(AN-KN); TB_=TabungAnggota(KC1,lo,h,KN,f,u,v,.02,Lb+.02,.0046); r0=lambda Q:TB_.luar(Q); print('panjang betis',Lb.round(3))
xb0=lambda t:.062-.030*np.cos(t)*0+.012*np.cos(2*t); xb1=lambda t:Lb-.030+.004*np.cos(t)
def Fbt(c,w):      # dua belahan: depan-luar dan belakang
    return lambda a,b:(lambda t:TB_(t,xb0(t)+(xb1(t)-xb0(t))*(1-b)/2))(c+w*np.asarray(a,float))
lunas=lambda t,s=.10,k=.0045:k*np.exp(-np.abs(np.mod(t+np.pi,2*np.pi)-np.pi)/s)
G=pelat(A,'betis',Fbt(0.,W(94)),r0,.0010,lambda a,b:lunas(W(94)*a),25,17,us=np.sort(np.r_[rapat(18),-.06,-.03,0,.03,.06])); G2=pelat(A,'betis',Fbt(np.pi,W(92)),r0,.0,None,17,17)
bw=G(np.linspace(-1,1,40),np.full(40,-1.)); 
for s_ in(1,-1):
    for b in(.72,-.72): e=G(np.array([s_*.95]),np.array([b])); paku(A,'betis__emas',e,r0(e),.0034,.0024)
p=np.concatenate([Fbt(0.,W(94))(np.linspace(-1,1,40),np.full(40,-1.)),Fbt(np.pi,W(92))(np.linspace(-1,1,40),np.full(40,-1.))[1:-1]]); p=p+u_(r0(p))*.0016; A.pipa('betis__baja',p,.0024,True,ns=6)      # tepi bawah digulung
# mata kaki
for s_ in(1,-1): t=s_*W(96); c=TB_(np.array(t),np.array(Lb-.052)); n=u_(r0(c)); A.bola('betis__baja',c-n*.0035,.012,sub=2)
# ================= lutut: tutup berlunas, dua bilah di atas dan bawah, sayap hati di sisi luar, pelat runcing ke bawah =================
fk=u_(u_(KN-HP)+u_(AN-KN)); uk=u_(np.array([0,0,1.])-fk*fk[2]); vk=np.cross(fk,uk); vk=vk*np.sign(vk[0]); TK=TabungAnggota(KC1,lo,h,KN-fk*.14,fk,uk,vk,.0,.28,.0060); rk=lambda Q:TK.luar(Q); X0=.14
kub=lambda t,x:.0125*np.exp(-((x-X0-.004)/.036)**2)*np.clip(np.cos(t*.62),0,1)**1.5+.0050*np.exp(-np.abs(t)/.12)*np.exp(-((x-X0)/.055)**2)
def Flt(x0,x1,wt,ct=0.,naik=0.): return lambda a,b:(lambda t,x:TK(t,x,0.)+u_(rk(TK(t,x)))*kub(t,x)[...,None])(*np.broadcast_arrays(ct+wt*np.asarray(a,float),(x0+x1)/2-(x1-x0)/2*np.asarray(b,float)+naik*np.abs(np.asarray(a,float))**1.5))
# urutan dari dalam: pelat runcing bawah dan atas, bilah, tutup lutut
def runcing(y0,panjang,sg):      # pelat bertepi kuningan yang meruncing di garis tengah
    def F(a,b): a,b=np.broadcast_arrays(np.asarray(a,float),np.asarray(b,float)); t=W(88)*a; x1=X0+sg*(y0+panjang*(1-np.abs(a))**.85); x0=X0+sg*.036; x=x0+(x1-x0)*(1-b)/2 if sg>0 else x1+(x0-x1)*(1-b)/2; return TK(t,x)+u_(rk(TK(t,x)))*kub(t,x)[...,None]
    return F
Gb=pelat(A,'paha',runcing(.058,.052,1),rk,.0006,None,31,11); tepi_pelat(A,'paha',Gb,rk,'bawah')
for i,(x0,x1,o) in enumerate([(.030,.056,.0014),(.017,.042,.0024)]):
    pelat(A,'paha',Flt(X0+x0,X0+x1,W(90),naik=-.006),rk,o,None,23,5); pelat(A,'paha',Flt(X0-x1,X0-x0,W(90),naik=.006),rk,o,None,23,5)
GL=pelat(A,'paha',Flt(X0-.026,X0+.026,W(96)),rk,.0036,None,29,13,(.02,.16),4)
for s_ in(1,-1):
    for x in(-.044,-.029,.029,.044): e=Flt(X0+x-.001,X0+x+.001,W(84))(np.array(s_*1.),np.array(0.)); n=u_(rk(e)); paku(A,'paha__emas',(e+n*.0024)[None],n[None],.0030,.0022)
# sayap hati di sisi luar
def Fsy(a,b):      # bentuk hati mendatar yang melingkar ke belakang
    a,b=np.broadcast_arrays(np.asarray(a,float),np.asarray(b,float)); r=np.sqrt(np.clip(1-b**2,0,1)); t=W(92)+W(40)*(a*.98+.10)*(.30+.70*r)-W(8)*np.abs(b)**2; x=X0+.047*b*(1-.10*a); c=TK(t,x); return c+u_(rk(c))*(.0078+.0070*np.exp(-(((a+.1)/.5)**2+(b/.5)**2))+.010*np.clip(a,0,1)**2)[...,None]
Gs=pelat(A,'paha',Fsy,rk,0.,lambda a,b:.0020*alur(np.arctan2(b,a+.15)/W(20))*ss((np.hypot(a,b)-.30)/.3),23,21,(.0,.0)); s=np.linspace(-1,1,60)
aa=np.concatenate([s,0*s+1,s[::-1],0*s-1]); bb=np.concatenate([0*s-1,s,0*s+1,s[::-1]]); P_=Gs(aa,bb); k=np.r_[True,np.linalg.norm(np.diff(P_,axis=0),axis=1)>1e-5]; P_=P_[k]; n=arah_(Gs,rk,aa*.97,bb*.97)[k]; c=Gs(np.array(-.1),np.array(0.)); tepi_emas(A,'paha',P_,n,c-P_); e=Gs(np.array([-.1]),np.array([0.])); paku(A,'paha__emas',e,arah_(Gs,rk,np.array([-.1]),np.array([0.])),.0050,.0040)
# ================= paha: pelat utama beralur, pita kuningan, lima bilah berkerawang, pelat luar yang membungkus ke belakang =================
fp=u_(KN-HP); up=u_(np.array([0,0,1.])-fp*fp[2]); vp=np.cross(fp,up); vp=vp*np.sign(vp[0]); Lp=np.linalg.norm(KN-HP); P0=.105; TP=TabungAnggota(KC1,lo,h,HP-fp*P0,fp,up,vp,.0,Lp+P0,.0056,n=71,halus=(5,3)); rp=lambda Q:TP.luar(Q); print('panjang paha',Lp.round(3))
XM0,XM1=P0+.150,P0+Lp-.036      # batas pelat utama; sisi luar bilah menyapu naik ke pinggul
sapu=lambda a:-.088*np.clip(a,0,1)**1.25-.014*np.clip(-a,0,1)
atas_=lambda a:XM0+sapu(a); bawah_=lambda a:XM1-.030*(1-np.abs(a))**.9+.004*np.abs(a)
TL,TR=W(86),W(76); dalam=lambda x:np.interp(x,[.03,.09,.14,.20,.255,.29],[W(0),W(10),W(28),W(52),W(72),TR])      # tepi dalam dipotong miring ke lipat paha
def tt(a,x): return np.where(a>0,TL*a,dalam(x)*a)
def Fpu(a,b): a,b=np.broadcast_arrays(np.asarray(a,float),np.asarray(b,float)); x=atas_(a)+(bawah_(a)-atas_(a))*(1-b)/2; return TP(tt(a,x),x)
def alur_paha(a,b):      # alur menyapu dari atas-luar dan atas-dalam menuju ujung bawah
    x=(1-b)/2; f=np.where(a>0,(a-.10)/(1.06-.94*x**.8),(-a-.10)/(1.06-.90*x**.8)); g=np.clip(f,0,1.2)*6.; return .0030*alur(g,.8)*ss((f-.10)/.14)*ss((1.02-f)/.12)*ss((x-.10)/.16)*ss((1.0-x)/.10)+.0036*np.exp(-np.abs(a)/.05)
Gp=pelat(A,'paha',Fpu,rp,.0014,alur_paha,69,29); tepi_pelat(A,'paha',Gp,rp,'bawah')
Gl=[]; d=.0262
for i in range(6):      # bilah ke-i; yang paling bawah paling luar
    of=.0022+.0007*(5-i)
    def F(a,b,i=i): a,b=np.broadcast_arrays(np.asarray(a,float),np.asarray(b,float)); x1=atas_(a)+.006-d*i; x=np.maximum(x1-(d*1.5 if i<5 else d*1.05)*(b+1)/2,.046-.012*a); return TP(tt(a,x),x)
    G_=pelat(A,'paha',F,rp,of,lambda a,b:.0034*np.exp(-np.abs(a)/.05),29,4,sisi='b'); Gl.append(G_)
    if i==0: tepi_pelat(A,'paha',G_,rp,'bawah',r=.0030,jambul=.0060)
    else: K_=di_atas(lambda a,b,G_=G_:G_(a,b),0.,-1.,.0004,rp); bakung(A,'paha',lambda q,K_=K_:K_(q),.024,.030)
    paku_garis(A,'paha',G_,rp,np.array([-.93,.93]),np.array([-.30,-.30]))
K_=di_atas(lambda a,b:Gl[0](a,b),0.,-1.,.0010,rp); bakung(A,'paha',lambda q:K_(np.asarray(q)*[1,-1,1]),.026,.022,jns='emas',lubang=False)
# kelim miring di tepi dalam: pita beralur dengan paku
x=np.linspace(.046,XM0+.010,70); t=-dalam(x); Pd=TP(t,x)+u_(rp(TP(t,x)))*.0064; tp=u_(np.gradient(Pd,axis=0)); nn=u_(rp(Pd)); sd_=u_(np.cross(nn,tp)); sd_=sd_*np.sign((sd_*(TP(t+.1,x)-TP(t,x))).sum(1,keepdims=True))
def Fk(a,b): a,b=np.broadcast_arrays(np.asarray(a,float),np.asarray(b,float)); j=(a+1)/2*69; I=lambda V:np.stack([np.interp(j,np.arange(70),V[:,k]) for k in range(3)],-1); return I(Pd)+I(sd_)*(.0065*(b+1))[...,None]+I(nn)*(.0016*(1-b**2)+.0011*alur(j/69*17+b*.35,.8))[...,None]
pelat(A,'paha',Fk,rp,.0,None,69,4,tepi=.0009)
e=np.linspace(-.92,.92,9); paku_garis(A,'paha',Fk,rp,e,0*e+.05,.0030,.0024)
# pelat luar berengsel, beralur rapat, membungkus ke belakang paha
def Flu(a,b): a,b=np.broadcast_arrays(np.asarray(a,float),np.asarray(b,float)); t=TL-.05+(W(158)-TL+.05)*(a+1)/2; x0=XM0-.088+.050*np.clip((a+1)/2,0,2)**1.2; x1=XM1-.004-.018*((a+1)/2)**2; return TP(t,x0+(x1-x0)*(1-b)/2)
Glu=pelat(A,'paha',Flu,rp,.0004,lambda a,b:.0026*alur((1-b)/2*13+.9*(a+1)/2*1.6+.5,.8)*ss((a+.86)/.2)*ss((1.0-a)/.12)*ss((1-np.abs(b))/.06),13,66,(.05,.03))
paku_garis(A,'paha',Glu,rp,0*np.linspace(-.9,.9,6)-.88,np.linspace(-.9,.9,6))
def engsel(G,a,b,ru):
    ke=di_atas(G,a,b,.0012,ru); keping(A,'paha__emas',bulatkan(.020,.011,.003,3),0,.0014,ke,.0004); paku(A,'paha__emas',ke(np.array([[-.006,0,.0014],[.006,0,.0014]])),ke(np.array([[-.006,0,.0114],[.006,0,.0114]]))-ke(np.array([[-.006,0,.0014],[.006,0,.0014]])),.0022,.0016)
for b in(.62,-.62): engsel(Glu,-.93,b,rp)
# tali kulit di belakang paha dan lutut
for T_,x,t0,t1,ru,g_ in((TP,XM0+.055,W(150),2*np.pi-W(70),rp,.0),(TK,X0+.002,W(118),2*np.pi-W(88),rk,.0)):
    a=np.linspace(t0,t1,33); p=T_(a,np.full(33,x)); n=u_(ru(p)); p=p+n*np.interp(np.arange(33),[0,4,28,32],[.0022,-.0034,-.0034,.0060])[:,None]; fv=T_.d; A.isi('paha__kulit',[Sj.pita(p,np.repeat(fv[None],33,0),.0022,.0085)]); i=17; wd=u_(np.cross(fv,n[i])); q4=bulatkan(.018,.023,.004,4); A.pipa('paha__emas',p[i]+n[i]*.0030+q4[:,:1]*wd+q4[:,1:2]*fv,.0016,True,ns=6); A.pipa('paha__emas',np.array([p[i]+n[i]*.0036+fv*s_ for s_ in(-.0115,.0115)]),.0012,ns=5)
# ================= sepatu runcing =================
ZH=-.097; xs=[.06,.08,.10,.12,.14,.16,.18,.20,.22,.24,.262,.285,.32,.38,.44,.462]; fH=PC(xs,[.130,.124,.118,.102,.084,.072,.063,.056,.050,.044,.037,.029,.0195,.0105,.0050,.0016]); fW=PC(xs,[.047,.048,.0475,.049,.052,.0545,.056,.056,.0535,.047,.037,.0265,.0155,.0082,.0036,.0014]); fC=PC(xs,[-.0065,-.0055,0.,.0015,.0025,.003,.0015,0.,-.001,-.004,-.006,-.006,-.003,.004,.012,.015]); fY=PC(xs,[-1.6425]*10+[-1.6415,-1.640,-1.638,-1.636,-1.637,-1.638]); XC=.2038
def Sp(t,x): t,x=np.broadcast_arrays(np.asarray(t,float),np.asarray(x,float)); s_,c_=np.sin(t),np.cos(t); pw=lambda v,e:np.sign(v)*np.abs(v)**e; return np.stack([XC+.0+fC(x)+fW(x)*pw(s_,.86),fY(x)+.0012+fH(x)*np.clip(c_,0,1)**.92,ZH+x+0*t],-1)
rs=lambda Q:Q-np.stack([XC+0*Q[...,0],-1.640+0*Q[...,1],Q[...,2]-.02],-1); H9=W(87)
x0_=lambda a:.119-.040*np.abs(a)**1.4
Gk=pelat(A,'betis',lambda a,b:(lambda a,b:Sp(H9*a,x0_(a)+(.134-x0_(a))*(1-b)/2))(*np.broadcast_arrays(np.asarray(a,float),np.asarray(b,float))),rs,.0012,None,29,7,(.02,.0))
n=10; XA,XB=.128,.224; gr=np.linspace(XA,XB,n+1); vs=np.sort(np.concatenate([gr[:-1]+.0002,gr[:-1]+.0040,gr[1:]-.0009,gr[1:]-.0002])); bv=lambda x:1-2*(x-XA)/(XB-XA); gig=lambda x:.0018*np.mod((XB-x)/(XB-XA)*n,1)**.8
pelat(A,'betis',lambda a,b:(lambda a,b:Sp(H9*a,XA+(XB-XA)*(1-b)/2))(*np.broadcast_arrays(np.asarray(a,float),np.asarray(b,float))),rs,.0002,lambda a,b:gig(XA+(XB-XA)*(1-b)/2)+.0020*np.exp(-np.abs(a)/.05),19,0,vs=np.sort(bv(vs)))
lun=lambda a:.0045*np.exp(-np.abs(a)/.06)
pelat(A,'betis',lambda a,b:(lambda a,b:Sp(H9*a,.219+.055*(1-b)/2))(*np.broadcast_arrays(np.asarray(a,float),np.asarray(b,float))),rs,.0014,lambda a,b:lun(a)*ss((1-b)/.6),21,7,tepi=.0008)
x=np.linspace(0,1,18)**.85*.194+.268; a=np.linspace(0,2*np.pi,13); R_=np.stack([np.stack([XC+fC(x)+fW(x)*np.sign(np.sin(q))*np.abs(np.sin(q))**.86*(1.03),fY(x)+.0012+np.where(np.cos(q)>0,fH(x)*(1.05+.10*np.exp(-min(q,2*np.pi-q)/.12))*np.abs(np.cos(q))**.92,-.0012*np.abs(np.cos(q))),ZH+x],-1) for q in a],1); m=kisi(R_); ct=np.repeat(np.stack([XC+fC(x),fY(x)+fH(x)*.4,ZH+x],-1),13,0); A.tambah('betis__baja',m[:3] if ((m[0]-ct)*m[1]).sum()>0 else (m[0],-m[1],m[2][:,::-1]))
for s_ in(1,-1):
    x=np.linspace(.134,.216,9); P_=Sp(s_*W(80),x); paku(A,'betis__emas',P_+u_(rs(P_))*.0016,rs(P_),.0026,.0020)
p=Sp(0.,np.array([.128,.244])); paku(A,'betis__emas',p+[[0,.0028,0],[0,.0060,0]],[[0,.8,.5]],.0030,.0024)
o=A.hasil(); E={n:sambung([m[:3],cermin([m])[0][:3]]) for n,m in o.items()}; simpan('kaki.npy',E); jumlah(E)
