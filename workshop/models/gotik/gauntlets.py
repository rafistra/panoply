# sarung tangan pelat: bilah kecil di jari, pelat buku jari kuningan berpuncak empat, lima bilah punggung tangan, manset runcing beralur bertepi kuningan -> sarung.npy (nama jala diakhiri #tulang)
from fluting import *
K={}; TB=.0011; W=np.radians; m0,B0=MANEKIN['tangan'],BOBOT_M['tangan']; q=np.load(SINI+'luar_atas.npz'); lo,h=q['lo'],float(q['h'])
JP=lambda n:np.array(pos[ix[n+'_ki']]); V=np.asarray(m0[0]); V=V[V[:,0]>0]; ki=np.asarray(m0[0])[:,0]>0; BK=B0[ki]; VK=np.asarray(m0[0])[ki]
wr=JP('tangan'); a_=u_(JP('jari31')-wr); b_=u_(JP('jari51')-JP('jari21')); nd=u_(np.cross(a_,b_)); nd=nd*np.sign(nd[0]); b_=u_(b_-a_*(a_@b_)); print('arah punggung tangan',nd.round(2))
kk=lambda t:K.setdefault(t,Kaku())
def selapis(S,us,vs,rujuk):      # satu lapis saja: bahannya dua sisi
    G=S(*np.meshgrid(us,vs,indexing='ij')); m=kisi(G); return m if (m[1].reshape(G.shape)*rujuk(G)).sum()>0 else (m[0],-m[1],m[2][:,::-1])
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
            def S(t,x): t,x=np.broadcast_arrays(np.asarray(t,float),np.asarray(x,float)); o=.0026*(1-(x-s0)/(s1-s0)); return A+ax*(L*x)[...,None]+u*((np.interp(x,[.15,.5,.85],ru)+o)*np.cos(t))[...,None]+w*((np.interp(x,[.15,.5,.85],rw)+o)*np.sin(t))[...,None]
            kk(f'jari{f}{k+1}_ki').tambah('sarung__baja',selapis(S,W(np.linspace(-98,98,11)),np.linspace(s0,s1,3),lambda Q,A=A,ax=ax:Q-A-((Q-A)@ax)[...,None]*ax))
        if k==2:      # penutup ujung jari
            r=np.array([ru[2],rw[2]]); 
            def S(t,x): t,x=np.broadcast_arrays(np.asarray(t,float),np.asarray(x,float)); c=np.sqrt(np.clip(1-x**2,0,1)); return A+ax*(L*.86+.0075*x)[...,None]+u*(ru[2]*c*np.cos(t))[...,None]+w*(rw[2]*c*np.sin(t))[...,None]
            kk(f'jari{f}3_ki').tambah('sarung__baja',selapis(S,W(np.linspace(-90,90,9)),np.linspace(0,.985,5),lambda Q,A=A,ax=ax,L=L:Q-A-ax*L*.7))
# ================= punggung tangan: tinggi permukaan dari medan tangan =================
dA=irisan(-1.0,-.60,('dA',)); FA,la=np.minimum(dA.dA,.2),dA.g.lo; pv=JP('jari21')*.5+JP('jari51')*.5; Lh=(pv-wr)@a_; w2=abs((JP('jari51')-JP('jari21'))@b_)/2; cb=(pv-wr)@b_
def dasar(x,y): return wr+a_*np.asarray(x)[...,None]+b_*(np.asarray(y)+cb)[...,None]
gx,gy=np.meshgrid(np.linspace(-.012,Lh+.030,40),np.linspace(-w2-.022,w2+.022,37),indexing='ij'); H_=radius(FA,la,.004,dasar(gx,gy)-nd*.006,nd,.055); ada=H_>.004; H_=np.where(ada,H_,0)
H_=N.maximum_filter(H_,(3,3)); H_=np.where(H_>0,H_,N.maximum_filter(H_,(9,9))*.75); H_=N.gaussian_filter(H_,(2.,2.),mode='nearest')-.006+.0042
from scipy.interpolate import RegularGridInterpolator as RG
fh=RG((gx[:,0],gy[0]),H_,bounds_error=False,fill_value=None)
def Sh(x,v): x,v=np.broadcast_arrays(np.asarray(x,float),np.asarray(v,float)); lb=w2+.0125-.004*np.clip(1-x/Lh,0,1); y=v*lb; z=fh(np.stack([x,y],-1)).reshape(x.shape)-.010*np.clip(np.abs(v)-.72,0,1)**1.5/.28**1.5; return dasar(x,y)+nd*z[...,None]
KT=kk('tangan_ki'); rj=lambda Q:0*Q+nd
def pelatH(x0,x1,o,rel=None,jns='baja',punuk=0.,nu=9,nv=33,**kw):
    def S(a,b): a,b=np.broadcast_arrays(np.asarray(a,float),np.asarray(b,float)); x=(x0+x1)/2+(x1-x0)/2*a+.0060*(1-np.abs(b))*(a>-2); p=Sh(x,b); return p+nd*(punuk*np.exp(-(a/.60)**2)*(.25+.75*np.abs(np.cos(b*np.pi*2.0))**.7))[...,None]
    return pelat(KT,'sarung',S,rj,o,rel,nu,nv,(.02,.08),6,jns=jns,tepi=.0008,**kw)
sig=lambda a,b:.0016*alur(np.abs(b)*4.5+.35*a,.8)*ss((.95-np.abs(b))/.1)*ss((1-np.abs(a))/.3)+.0016*np.exp(-np.abs(b)/.07)      # alur chevron
d=(Lh-.026)/4
for i in range(4): pelatH(-.006+d*i-.003,-.006+d*(i+1)+.004,.0008+.0010*i,sig)
pelatH(Lh-.022,Lh+.012,.0050,None,'emas',.0050,13,41)
for i in range(4): v=np.array([-.86,.86]); P_=Sh(np.full(2,.002+d*(i+.35)),v); paku(KT,'sarung__emas',P_+nd*(.0014+.0010*i),np.repeat(nd[None],2,0),.0021,.0015)
# ================= manset: dua belahan; belahan luar memanjang menjadi ujung runcing =================
el=JP('hasta')*1.0; ar=u_(JP('siku')-wr) if 0 else u_(el-wr); u1=u_(nd-ar*(nd@ar)); v1=np.cross(ar,u1); T=TabungAnggota(np.minimum(q['lg'],.2),lo,h,wr,ar,u1,v1,-.01,.190,.0060); mel=lambda x:np.interp(x,[-.02,.0,.02,.04,.08,.135,.19],[.0,.0008,.0042,.0070,.0100,.0165,.0230])
def Sc(t,x): t,x=np.broadcast_arrays(np.asarray(t,float),np.asarray(x,float)); r=np.maximum(T.r(t,x),.0345)+mel(x); return T.p+x[...,None]*T.d+r[...,None]*(np.cos(t)[...,None]*T.u+np.sin(t)[...,None]*T.v)
KC=kk('hasta_ki'); X0=-.004; x1=lambda t:.098+.062*np.exp(-np.abs(t)/.62)
def Fc(c,w): return lambda a,b:(lambda a,b:(lambda t:Sc(c+t,X0+(x1(t if c==0 else np.pi)-X0)*(1-b)/2))(w*a))(*np.broadcast_arrays(np.asarray(a,float),np.asarray(b,float)))
kip=lambda a,b:(lambda x:.0030*alur(np.abs(a)*5.5/(.55+.55*x),.8)*ss((x-.12)/.16)*ss((.93-x)/.12)*ss((.97-np.abs(a))/.06)*ss((np.abs(a)-.05)/.07)+.0030*np.exp(-np.abs(a)/.05))((1-b)/2)
G0=pelat(KC,'sarung',Fc(0.,W(108)),T.luar,.0012,kip,57,21,tepi=.0010); G1=pelat(KC,'sarung',Fc(np.pi,W(78)),T.luar,.0,None,19,9,tepi=.0010); tepi_pelat(KC,'sarung',G0,T.luar,'bawah',r=.0028,jambul=.0058)
P_=G0(np.array([-.94,-.94,.94,.94]),np.array([.6,-.6,.6,-.6])); nn=u_(T.luar(P_)); paku(KC,'sarung__emas',P_,nn,.0026,.0019)
# ================= sarung kulit yang membungkus tangan =================
o={}
for t,k in K.items():
    for nm,mm in k.hasil().items(): b=t[:-3]; o[f'{nm}#{b}_ki']=mm[:3]; o[f'{nm}#{b}_ka']=cermin([mm])[0][:3]
simpan('sarung.npy',o); g={}
for n,m in o.items(): g[n.split('#')[0]]=g.get(n.split('#')[0],0)+len(m[2])
print(g,sum(g.values()))
