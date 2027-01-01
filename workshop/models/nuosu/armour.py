# zirah kulit berlak: lima lempeng besar di depan dan lima di belakang (terbuka di sisi kanan), rok enam baris sisik dengan tali kulit tegak, pelindung lengan kiri -> zirah.npy, lengan.npy
from toolkit import *
import plates as PL
pi=np.pi; K=Kaku(); rng=np.random.default_rng(4); R=Rompi(jarak=.0075,leher=lambda z:-.140-.30*z,XB=.172,pinggang=.0,tutup=.150); LK=R.LK; SB=-.205; YW_=R.YL+SB; print('pinggang y',round(YW_,3)); KZ=Kulit(np.minimum(R.zr,.2),R.lo,R.h); XT=3.5*LK
def smooth(x): x=np.clip(x,0,1); return x*x*(3-2*x)
def lempeng_besar(k,skala,o0,naik):
    Gx=lambda a,b:a*(PL.BW+(PL.BA_-PL.BW)*b)*skala; Gs=lambda a,b:PL.Y0+b*(PL.YC+(PL.YP-PL.YC)*(1-np.abs(a))+naik-PL.Y0)
    F=lambda a,b:R.F(k,Gx(a,b)/LK,Gs(a,b)); N_=lambda a,b:R.N(k,Gx(a,b)/LK,Gs(a,b)); xs=lambda a,b:(Gx(a,b)/skala,PL.Y0+(Gs(a,b)-PL.Y0)*(PL.YP-PL.Y0)/(PL.YP+naik-PL.Y0))
    def o(a,b): x,s=xs(a,b); d=PL.jarak_tepi(x,s); l=np.sqrt(np.clip(1-(np.abs(x)/.026)**2,0,1)); return o0+.0015*smooth(d/.006)+.0060*smooth((d-.020)/.011)+.0040*smooth((np.clip(1-np.hypot(x/.026,np.maximum(s-PL.Y0-.030,0)/.026),0,1))/.35)*(s<PL.Y0+.06)
    a_=np.linspace(-1,1,45); b_=np.r_[0,.02,np.linspace(.05,.95,30),.98,1]; kk=Kaku(); relief_(kk,'zirah__lak_dada',F,N_,a_,b_,o,.0034); m=kk.hasil()['zirah__lak_dada']; t=np.asarray(m[3]); a,b=t[:,0]*2-1,t[:,1]; x,s=xs(a,b); K.tambah('zirah__lak_dada',(m[0],m[1],m[2],PL.uv(x,s)))
    e=np.concatenate([np.stack([a_,0*a_+1],1),np.stack([0*b_[::-1]+1,b_[::-1]],1),np.stack([a_[::-1],0*a_],1),np.stack([0*b_-1,b_],1)]); tepi_pipa(K,'zirah__lak_merah',di_permukaan(F,N_,e[:,0],e[:,1],o0+.0016),.0024,halus=.4); return F,N_,Gx,Gs
def panel(k,x0,x1,s0,s1,o,na,nb_,nm='zirah__lak_bingkai'):      # lempeng kecil; s1 boleh fungsi x
    f1=s1 if callable(s1) else (lambda x:0*x+s1); Gx=lambda a,b:x0+(x1-x0)*a; Gs=lambda a,b:s0+b*(f1(Gx(a,b))-s0); F=lambda a,b:R.F(k,Gx(a,b)/LK,Gs(a,b)); N_=lambda a,b:R.N(k,Gx(a,b)/LK,Gs(a,b)); oo=lambda a,b:o+.0022*smooth(np.minimum(np.minimum(a,1-a)*abs(x1-x0),np.minimum(b,1-b)*.14)/.010)
    a_,b_=np.linspace(0,1,na),np.linspace(0,1,nb_); relief_(K,nm,F,N_,a_,b_,oo,.0030); e=np.concatenate([np.stack([a_,0*a_+1],1),np.stack([0*b_+1,b_[::-1]],1),np.stack([a_[::-1],0*a_],1),np.stack([0*b_,b_],1)]); tepi_pipa(K,'zirah__lak_merah',di_permukaan(F,N_,e[:,0],e[:,1],o+.0014),.0019,halus=.4); return F,N_
def jahit(k,x,s,dx,ds,o,nm='zirah__tali_kulit',w=.0042):      # satu jahitan tali kulit mentah yang melengkung di atas lempeng
    t=np.linspace(-1,1,9); xx,ss_=x+dx*t,s+ds*t; P0=R.F(k,xx/LK,ss_); n=R.N(k,xx/LK,ss_); Pq=P0+n*(o+.0022*(1-t**2)-.0035*np.abs(t)**6)[:,None]; pita_di(K,nm,Pq,n,w,.0018)
PL_=0
for k,sk_,nk_ in((0,1.,.0),(1,1.07,.034)):
    F,N_,Gx,Gs=lempeng_besar(k,sk_,.0055,nk_); PL_+=1
    for sg in(1,-1):
        xj=.116*sk_; panel(k,sg*.022,sg*(xj+.004),SB,PL.Y0+.010,.0030,13,13); panel(k,sg*(xj-.006),sg*(XT-(.000 if sg>0 or k==0 else -.006)),SB,lambda x,xj=xj:np.interp(np.abs(x),[xj-.006,xj+.022,XT],[.030,.022,-.030]),.0002 if k==0 or sg>0 else .0036,17,13); PL_+=2
        for s in(SB+.030,SB+.075,SB+.115): jahit(k,sg*xj,s,.010,.0,.0088)      # lempeng tengah ke lempeng samping
        jahit(k,sg*.060,PL.Y0+.006,.018,0,.0130); jahit(k,sg*(xj-.008),PL.Y0+.004,.0,.016,.0130)
    # anyaman tali di celah tengah, di atas alas kulit
    panel(k,-.026,.026,SB+.002,PL.Y0+.006,.0004,5,9,'zirah__kulit_dalam'); s=np.linspace(SB+.010,PL.Y0-.006,81)
    for fs in(0,pi): 
        for hw,nn in((.0115,4),(.0070,4)): x=hw*np.sin((s-s[0])/(s[-1]-s[0])*nn*2*pi+fs); q=R.F(k,x/LK,s)+R.N(k,x/LK,s)*(.0066+.0012*np.cos((s-s[0])/(s[-1]-s[0])*nn*4*pi+fs))[:,None]; K.pipa('zirah__tali_kulit',q,.0019,ns=5)
    for x in(-.0155,.0155): q=R.F(k,0*s+x/LK,s)+R.N(k,0*s+x/LK,s)*.0066; K.pipa('zirah__tali_kulit',q,.0021,ns=5)
print('lempeng besar',PL_); assert PL_==10
for s in np.linspace(SB+.025,-.050,5): t=np.linspace(-1,1,9); xx=XT+.013*t; q=np.array([R.F(0,np.array(min(x,XT)/LK),np.array(s)) if x<=XT else R.F(1,np.array((2*XT-x)/LK),np.array(s)) for x in xx]); n=np.array([R.N(0,np.array(3.5),np.array(s))]*9); pita_di(K,'zirah__tali_kulit',q+n*(.0068+.0015*(1-t**2))[:,None],n,.0042,.0018)
for s0 in(SB+.030,SB+.085,-.055):      # ikatan di sisi kanan
    p0=R.F(0,np.array(-3.44),np.array(s0)); n_=R.N(0,np.array(-3.44),np.array(s0)); tx=u_(R.F(0,np.array(-3.2),np.array(s0))-p0); p0=p0+n_*.0015; K.bola('zirah__tali_kulit',p0+n_*.0100,.0056,(1,1,1),1)
    for d in(1,-1): K.pipa('zirah__tali_kulit',np.array([p0+n_*.0095,p0+n_*.0105+tx*d*.018,p0+n_*.0070+tx*d*.034]),.0026,ns=5); K.pipa('zirah__tali_kulit',np.array([p0+n_*.0100,p0+n_*.0125+tx*d*.008-[0,.020,0],p0+n_*.0125+tx*d*.013-[0,.046,0]]),.0022,ns=5)
for sg in(1,-1): tali_bahu(K,'zirah__tali_kulit',R,KZ,sg*.088/LK,PL.YC+.008,PL.YC+.040,setengah=.0055,o=.0100,teb=.0022)      # dua tali kulit di bahu
# ---- rok: enam baris
q=np.load(SINI+'luar_atas.npz'); qb=np.load(SINI+'luar_bawah.npz'); lo,h=q['lo'],float(q['h']); Y0,Y1=YW_+.006,-.872; n=q['bdn'].shape; loB=np.array([lo[0],lo[1]-np.ceil(max(lo[1]-(Y1-.03),0)/h)*h,lo[2]]); FB=np.full((n[0],int(round((Y0+.07-loB[1])/h)),n[2]),.2,F4)
def campur(A_,l_,geser=0.):
    i=np.rint((l_-loB)/h).astype(int); j=np.maximum(-i,0); i=np.maximum(i,0); m=[min(A_.shape[k]-j[k],FB.shape[k]-i[k]) for k in range(3)]
    if min(m)>0: w=tuple(slice(i[k],i[k]+m[k]) for k in range(3)); FB[w]=np.minimum(FB[w],A_[tuple(slice(j[k],j[k]+m[k]) for k in range(3))]-geser)
yy=lo[1]+h*np.arange(n[1]); campur(np.where(yy[None,:,None]>YW_-.006,R.bz-.0060,.2).astype(F4),lo); campur(q['bdn'],lo); campur(qb['kaki'],qb['lo'])
RK=Rok(FB,loB,h,Y1-.01,Y0+.03,ruang=.0020,kembang=.052); e=np.linspace(Y0,Y1,7); T=2*pi; NB=42; lw=T/NB; jl=0; t0=-pi/2
for i in range(6):
    C=t0+lw*(np.arange(NB)+.5); ds=.0012+.0032*i; lamela(K,'zirah__lak_sisik' if i<5 else 'zirah__lak_tepi',RK.F,RK.N,C,lw,0*C+e[i]+.020,0*C+e[i+1],bawah_luar=False,bulat=(0.,.0),dasar=ds,A=.0030,V=.0026,bb=1,ol=.30,teb=.0026,cembung=.0014,nu=4,nv=4,ragam=4 if i<5 else 1,rng=rng); jl+=NB
    for t in C:      # tali kulit tegak di tiap sisik
        y=np.linspace(e[i]+.004,e[i+1]+(.003 if i<5 else .026),5); u=np.linspace(-1,1,5); Pq=RK.F(0*y+t,y)+RK.N(0*y+t,y)*(ds+.0078+.0022*(1-u**2))[:,None]; Nq=RK.N(0*y+t,y); pita_di(K,'zirah__tali_kulit',Pq,Nq,.0030,.0015)
    a=np.linspace(-pi/2+.02,1.5*pi-.02,121); K.pipa('zirah__tali_kulit',RK.F(a,0*a+e[i]+.0035)+RK.N(a,0*a+e[i]+.0035)*(ds+.0070),.0017,ns=5)
print('sisik',jl,'keliling bawah cm',round(RK.keliling(Y1)*100)); a=np.linspace(-pi/2+.01,1.5*pi-.01,145); K.pipa('zirah__lak_merah',RK.F(a,0*a+Y1+.001)+RK.N(a,0*a+Y1+.001)*(.0012+.0032*5+.0035),.0030,ns=6)
for y in(Y0-.020,Y0-.110,Y0-.200):
    p0=RK.F(np.array(-pi/2),np.array(y)); n_=RK.N(np.array(-pi/2),np.array(y)); o_=.0120+.0032*6*(Y0-y)/(Y0-Y1); p0=p0+n_*o_; K.bola('zirah__tali_kulit',p0,.0052,(1,1,1),1)
    for d in(1,-1): K.pipa('zirah__tali_kulit',np.array([p0,p0+n_*.002+[0,-.002,d*.016],p0-n_*.004+[0,0,d*.030]]),.0024,ns=5); K.pipa('zirah__tali_kulit',np.array([p0,p0+n_*.003+[0,-.018,d*.007],p0+n_*.004+[0,-.040,d*.010]]),.0021,ns=5)
o={n:m[:4] if n.endswith(('dada','bingkai','sisik','lak_tepi')) else m[:3] for n,m in K.hasil().items()}; simpan('zirah.npy',o); jumlah(o)
# ---- pelindung lengan kiri: tabung di pergelangan, lidah panjang di sisi luar sampai dekat siku
K=Kaku(); E0,H0=P['elbow'],P['hand']; ax=u_(H0-E0); LU=np.linalg.norm(H0-E0); luar=u_(np.array([1.,.0,-.35])-ax*(ax@np.array([1.,.0,-.35]))); k2=np.cross(ax,luar); dT=np.load(SINI+'medan.npz')['dA']; lT=np.array([-.47,yF-.04,-.40]); ga=np.linspace(-pi,pi,49); gs=np.linspace(0,1,25); SA,SZ=LU-.012,.018      # dari pergelangan ke arah siku
s_=SA+(SZ-SA)*gs; d=np.cos(ga)[:,None]*luar+np.sin(ga)[:,None]*k2; c=E0+np.outer(s_,ax); r=radius(dT,lT,.004,c[None]+0*d[:,None],d[:,None]+0*c[None],.085); r=np.clip(r,.020,.062); r[-1]=r[0]; r=N.gaussian_filter(np.concatenate([r[:-1]]*3),(6,3),mode='nearest')[48:97]; r=np.maximum(r,N.maximum_filter1d(r,5,axis=1)*.98)+.0065+.0110*np.exp(-((s_-SA)/.010)**2)[None]+.010*np.clip((gs-.45)/.55,0,1)[None]**2
T_=c[None]+d[:,None]*r[...,None]; Fa=dari_tabel(ga,gs,T_); Na=arah_luar(Fa,lambda Q:Q-(E0+((Q-E0)@ax)[...,None]*ax),.03,.02)
bt=lambda a:.66+.34*np.exp(-(a/1.25)**4)      # batas atas: penuh di sisi luar, pendek di sisi dalam
def FL(a,b): return Fa(a,b*bt(a))
def NL_(a,b): return Na(a,b*bt(a))
relief_(K,'lengan__lak_lengan',FL,NL_,ga,np.linspace(0,1,29),0.,.0032); e_=ga[:-1]; tepi_pipa(K,'lengan__lak_merah',di_permukaan(FL,NL_,e_,0*e_,.0016),.0036,halus=.6); tepi_pipa(K,'lengan__lak_merah',di_permukaan(FL,NL_,e_,0*e_+1,.0016),.0034,halus=.6)
e_=np.linspace(-pi,pi,41)[:-1]; i=np.arange(40); Pq=di_permukaan(Fa,Na,e_,0*e_+.47,.0036); nq=Na(e_,0*e_+.47); pita_di(K,'lengan__tali_kulit',np.vstack([Pq,Pq[:1]]),np.vstack([nq,nq[:1]]),.0055,.0022); K.bola('lengan__tali_kulit',Pq[0]+nq[0]*.004,.0060,(1,1,1),1)
for d_ in(1,-1): K.pipa('lengan__tali_kulit',np.array([Pq[0]+nq[0]*.004,Pq[0]+nq[0]*.008+[0,-.018,d_*.008],Pq[0]+nq[0]*.006+[0,-.042,d_*.012]]),.0024,ns=5)
o={n:m[:4] if n.endswith('lak_lengan') else m[:3] for n,m in K.hasil().items()}; simpan('lengan.npy',o); jumlah(o)
