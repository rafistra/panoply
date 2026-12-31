# sarung tangan berpelat mengikuti temuan no. 3: sarung kulit, bilah kecil di tiap ruas jari, pelat buku jari, pelat punggung tangan, manset berbilah panjang -> sarung.npy (nama jala diakhiri #tulang)
from toolkit import *
K={}; TB=.0011; W=np.radians; m0,B0=MANEKIN['tangan'],BOBOT_M['tangan']; q=np.load(SINI+'luar_atas.npz'); lo,h=q['lo'],float(q['h'])
JP=lambda n:np.array(pos[ix[n+'_ki']]); V=np.asarray(m0[0]); V=V[V[:,0]>0]; ki=np.asarray(m0[0])[:,0]>0; BK=B0[ki]; VK=np.asarray(m0[0])[ki]
wr=JP('tangan'); a_=u_(JP('jari31')-wr); b_=u_(JP('jari51')-JP('jari21')); nd=u_(np.cross(a_,b_)); nd=nd*np.sign(nd[0]); b_=u_(b_-a_*(a_@b_)); print('arah punggung tangan',nd.round(2))
kk=lambda t:K.setdefault(t,Kaku())
# ================= bilah kecil di jari =================
for f in range(1,6):
    J_=[JP(f'jari{f}{k}') for k in(1,2,3)]; k3=ix[f'jari{f}3_ki']; vu=VK[BK[:,k3]>.6]; ax=u_(J_[2]-J_[1]); uj=J_[2]+ax*((vu-J_[2])@ax).max(); J_.append(uj); d0=nd if f>1 else u_(nd*.55-b_*.95)
    for k in range(3):
        A,E=J_[k],J_[k+1]; ax=u_(E-A); L=np.linalg.norm(E-A); u=u_(d0-ax*(d0@ax)); w=np.cross(ax,u); vb=VK[BK[:,ix[f'jari{f}{k+1}_ki']]>.45]; s=(vb-A)@ax; y=(vb-A)-s[:,None]*ax; atas=(y@u)>0; sg=np.clip(s/L,0,1)
        pc=lambda z,m,c,p:next(np.percentile(z[m&(np.abs(sg-c)<e)],p) for e in(.3,.5,.9,9.) if (m&(np.abs(sg-c)<e)).sum()>4); ru=np.array([pc(y@u,atas,c,96) for c in(.15,.5,.85)])+.0030; rw=np.array([pc(np.abs(y@w),atas|True,c,94) for c in(.15,.5,.85)])+.0030
        if k==0: A0=.34 if f>1 else .10
        else: A0=-.10
        n=3; ujung=.90 if k==2 else 1.02
        for i in range(n):
            s0=A0+(ujung-A0)*i/n-.05; s1=A0+(ujung-A0)*(i+1)/n+.06
            def S(t,x): t,x=np.broadcast_arrays(np.asarray(t,float),np.asarray(x,float)); o=.0011*(1-(x-s0)/(s1-s0)); return A+ax*(L*x)[...,None]+u*((np.interp(x,[.15,.5,.85],ru)+o)*np.cos(t))[...,None]+w*((np.interp(x,[.15,.5,.85],rw)+o)*np.sin(t))[...,None]
            kk(f'jari{f}{k+1}_ki').lembar('sarung__besi',S,W(np.linspace(-98,98,13)),np.linspace(s0,s1,4),0.,TB*.9,lambda Q,A=A,ax=ax:Q-A-((Q-A)@ax)[...,None]*ax)
        if k==2:      # penutup ujung jari
            r=np.array([ru[2],rw[2]]); 
            def S(t,x): t,x=np.broadcast_arrays(np.asarray(t,float),np.asarray(x,float)); c=np.sqrt(np.clip(1-x**2,0,1)); return A+ax*(L*.86+.0075*x)[...,None]+u*(ru[2]*c*np.cos(t))[...,None]+w*(rw[2]*c*np.sin(t))[...,None]
            kk(f'jari{f}3_ki').lembar('sarung__besi',S,W(np.linspace(-90,90,11)),np.linspace(0,.985,6),0.,TB*.9,lambda Q,A=A,ax=ax,L=L:Q-A-ax*L*.7)
# ================= punggung tangan: tinggi permukaan dari medan tangan =================
dA=irisan(-1.0,-.60,('dA',)); FA,la=np.minimum(dA.dA,.2),dA.g.lo; pv=JP('jari21')*.5+JP('jari51')*.5; Lh=(pv-wr)@a_; w2=abs((JP('jari51')-JP('jari21'))@b_)/2; cb=(pv-wr)@b_
def dasar(x,y): return wr+a_*np.asarray(x)[...,None]+b_*(np.asarray(y)+cb)[...,None]
gx,gy=np.meshgrid(np.linspace(-.012,Lh+.030,40),np.linspace(-w2-.022,w2+.022,37),indexing='ij'); H_=radius(FA,la,.004,dasar(gx,gy)-nd*.006,nd,.055); ada=H_>.004; H_=np.where(ada,H_,0)
H_=N.maximum_filter(H_,(3,3)); H_=np.where(H_>0,H_,N.maximum_filter(H_,(9,9))*.75); H_=N.gaussian_filter(H_,(2.,2.),mode='nearest')-.006+.0042
from scipy.interpolate import RegularGridInterpolator as RG
fh=RG((gx[:,0],gy[0]),H_,bounds_error=False,fill_value=None)
def Sh(x,v): x,v=np.broadcast_arrays(np.asarray(x,float),np.asarray(v,float)); lb=w2+.0125-.004*np.clip(1-x/Lh,0,1); y=v*lb; z=fh(np.stack([x,y],-1)).reshape(x.shape)-.010*np.clip(np.abs(v)-.72,0,1)**1.5/.28**1.5; return dasar(x,y)+nd*z[...,None]
KT=kk('tangan_ki'); rj=lambda Q:0*Q+nd
def pelatH(x0,x1,o,gul=None,punuk=0.):
    def S(a,b): x=(x0+x1)/2+(x1-x0)/2*a; p=Sh(x,b); return p+nd*(punuk*np.exp(-(a/.55)**2)*(.35+.65*np.abs(np.cos(b*np.pi*2.0))))[...,None]
    pelat_tepi(KT,'sarung',lambda a,b:S(*np.broadcast_arrays(np.asarray(a,float),np.asarray(b,float))),o,rj,'besi',15,25,(.02,.10),6,TB,.0009)
pelatH(Lh-.014,Lh+.020,.0036,punuk=.0032); pelatH(Lh-.034,Lh-.008,.0024); pelatH(Lh-.054,Lh-.028,.0012); pelatH(-.006,Lh-.048,.0000)
for x,o in((Lh-.011,.0036),(Lh-.031,.0024),(Lh-.051,.0012),(.004,.0)):
    v=np.array([-.80,.80]); P_=Sh(np.full(2,x),v); paku(KT,'sarung__paku',P_+nd*(o+TB-.0004),np.repeat(nd[None],2,0),.0022,.0015)
# ================= manset: kerucut kulit dan bilah besi memanjang =================
el=JP('hasta')*1.0; ar=u_(el-wr); F=np.minimum(np.minimum(q['lg'],.2),.2); u1=u_(nd-ar*(nd@ar)); v1=np.cross(ar,u1); T=TabungAnggota(np.minimum(q['lg'],.2),lo,h,wr,ar,u1,v1,-.01,.135,.0030); mel=lambda x:np.interp(x,[-.02,.0,.03,.08,.135],[.0,.0008,.0035,.0110,.0200])
def Sc(t,x): t,x=np.broadcast_arrays(np.asarray(t,float),np.asarray(x,float)); r=np.maximum(T.r(t,x),.0335)+mel(x); return T.p+x[...,None]*T.d+r[...,None]*(np.cos(t)[...,None]*T.u+np.sin(t)[...,None]*T.v)
KC=kk('hasta_ki'); X0,X1=-.004,.132; KC.lembar('sarung__kulit_tangan',Sc,np.linspace(-np.pi,np.pi,49),np.linspace(X0,X1,12),-.0014,.0014,T.luar); e=Sc(np.linspace(-np.pi,np.pi,49)[:-1],X1); KC.pipa('sarung__kulit_tangan',e,.0019,True,ns=7)
n=15
for i in range(n):
    c=-W(150)+W(300)*i/(n-1); hw=W(300)/(n-1)*.44; F_=lambda a,b,c=c,hw=hw:Sc(c+hw*a,(X0+X1)/2+.002+(X1-X0-.012)/2*b); pelat_tepi(KC,'sarung',F_,.0002,T.luar,'besi',7,13,(.0,.03),6,TB,0.); P_=Sc(np.array([c,c]),np.array([X0+.014,X1-.014])); nn=u_(T.luar(P_)); paku(KC,'sarung__paku',P_+nn*(TB+.0002),nn,.0021,.0014)
for x in(X0+.026,X1-.010):      # pita kulit keliling dengan gesper di sisi dalam
    a=np.linspace(-np.pi,np.pi,49); p=Sc(a,np.full(49,x)); nn=u_(T.luar(p)); 
    if x>.05: KC.isi('sarung__kulit_tepi',[Sj.pita(p+nn*.0030,np.repeat(ar[None],49,0),.0020,.0055)])
# ================= sarung kulit yang membungkus tangan =================
o={}
for t,k in K.items():
    for nm,mm in k.hasil().items(): b=t[:-3]; o[f'{nm}#{b}_ki']=mm[:3]; o[f'{nm}#{b}_ka']=cermin([mm])[0][:3]
simpan('sarung.npy',o); g={}
for n,m in o.items(): g[n.split('#')[0]]=g.get(n.split('#')[0],0)+len(m[2])
print(g,sum(g.values()))
