# rompi zirah: enam panel tegak berusuk di tiap belahan, melebar di pinggul, sayap bahu terangkat, gerigi di tengah punggung -> rompi.npy
from toolkit import *
from scipy.interpolate import RectBivariateSpline as RB
K=Kaku(); q=np.load(SINI+'luar_atas.npz'); lo,h=q['lo'],float(q['h']); CZ=-.012; F=np.minimum(np.minimum(q['bd'],q['cw']),.2)
HEM=-.800; YK_=-.385; rs=tabel_(F,lo,h,CZ,-.76,-.24,4,5)
# medan bahu: jarak permukaan dari sumbu kiri-kanan, ditembak dari luar
def bahu(x,ps,off=0.): x,ps=np.broadcast_arrays(np.asarray(x,float),np.asarray(ps,float)); d=np.stack([0*ps,np.sin(ps),np.cos(ps)],-1); r=radius(F,lo,h,np.stack([x,0*x-.27,0*x-.040],-1),d,.24); return r
xs_=np.linspace(.05,.135,12); ps_=np.radians(np.linspace(-40,220,66)); RBH=N.gaussian_filter(N.maximum_filter(bahu(*np.meshgrid(xs_,ps_,indexing='ij')),(3,3)),(1.5,2),mode='nearest'); fb=RB(xs_,ps_,RBH,kx=2,ky=2)
def lebar_(y): return ss((-.33-y)/(-.33-HEM))      # 0 di dada .. 1 di kelim
def bawah(t,y,o=0.):      # rok rompi: jarak dari sumbu badan, melebar seperti kerucut
    t,y=np.broadcast_arrays(np.asarray(t,float),np.asarray(y,float)); r=rs(t,np.clip(y,-.75,-.25)); k=np.clip((-.36-y)/(-.36-HEM),0,1); w=np.hypot(.292*np.sin(t),np.where(np.cos(t)>0,.185,.235)*np.cos(t)); el=1/np.sqrt((np.sin(t)/.292)**2+(np.cos(t)/np.where(np.cos(t)>0,.185,.235))**2); r=np.maximum(r+.004+.010*bump(y,-.68,-.52,.04,.04),r*(1-k)+el*k)+o; return np.stack([r*np.sin(t),y,CZ+r*np.cos(t)],-1)
def atas(x,ps,o=0.):      # bagian bahu; di luar x=.12 permukaannya naik menjadi sayap
    x,ps=np.broadcast_arrays(np.asarray(x,float),np.asarray(ps,float)); r=fb.ev(np.clip(x,.100,.125),ps)+.004+o; w=np.exp(-((ps-np.pi/2)/.95)**4); d=np.maximum(x-.115,0); r=r+w*(.05*d+1.30*d**2); return np.stack([x,-.27+r*np.sin(ps),-.040+r*np.cos(ps)],-1)
TS=np.radians(98)      # sambungan samping, sedikit di belakang garis lengan
a0=lambda y:np.interp(y,[HEM,-.60,-.40,-.27],[.86,.60,.46,.46])      # sudut tepi depan
NU=25; us=np.linspace(0,1,NU)
def baris(sisi):      # titik kendali [baris][u][3] dari kelim ke puncak bahu
    L=[]
    for y in np.r_[np.linspace(HEM,-.42,9),-.375,-.330]:
        if sisi=='d': t0,t1=a0(y),np.interp(y,[HEM,-.42,-.375,-.330],[TS,TS,W(80),W(62)])
        else: t0,t1=np.pi,np.interp(y,[HEM,-.42,-.375,-.330],[TS,TS,W(112),W(124)])
        L.append(bawah(t0+(t1-t0)*us,y))
    for d in (8,28,50,70,90):
        ps=W(d) if sisi=='d' else W(180-d); x0=np.interp(d,[8,28,50,70,90],[.062,.068,.076,.084,.088]) if sisi=='d' else np.interp(d,[8,28,50,70,90],[.002,.022,.056,.080,.088]); x1=np.interp(d,[8,28,50,70,90],[.152,.198,.246,.272,.280]); L.append(atas(x0+(x1-x0)*us,ps))
    return np.array(L)
def permukaan(sisi):
    B=baris(sisi); s=np.r_[0,np.cumsum(np.linalg.norm(np.diff(B,axis=0),axis=2).mean(1))]; s/=s[-1]; vv=np.linspace(0,1,70); D=np.stack([np.stack([np.interp(vv,s,B[:,j,i]) for j in range(NU)],1) for i in range(3)],-1); D=np.concatenate([D[:1],N.gaussian_filter1d(D,2.2,axis=0,mode='nearest')[1:-1],D[-1:]]); f=[RB(vv,us,D[...,i],kx=3,ky=3) for i in range(3)]
    return lambda u,v,f=f:np.stack([g.ev(np.clip(v,0,1),np.clip(u,0,1)) for g in f],-1)
SD,SB=permukaan('d'),permukaan('b'); luar=lambda Q:Q-np.array([0,-.40,-.02])*[1,1,1]+[0,.0,0]
arah=lambda Q:np.where((Q[...,1:2]>-.24),(Q-[0,-.30,-.04])*[.4,1,1],(Q-[0,0,CZ])*[1,0,1])
NP=6; o={}
for sg in(1,-1):
    C=np.array([sg,1,1.])
    for nm,S0 in(('d',SD),('b',SB)):
        S=lambda u,v,S0=S0:S0(u,v)*C; NV=61
        for i in range(NP):      # tiap panel sedikit cembung di antara dua rusuk
            u0,u1=i/NP,(i+1)/NP; uu=np.linspace(u0,u1,5); cb=lambda V,u0=u0,u1=u1:0.
            Sp=lambda u,v,u0=u0,u1=u1,S=S:S(u,v)+normal(S,u,v)*np.sign((normal(S,u,v)*arah(S(u,v)/C*C)).sum(-1,keepdims=True))*(.0034*np.sin(np.pi*np.clip((u-u0)/(u1-u0),0,1)))[...,None]
            K.lembar('rompi__timah',Sp,uu,np.linspace(0,1,NV),.0008,.0010,arah,uv=lambda u,v,u0=u0,i=i,nm=nm:np.stack([(u-u0)*NP*.25+.25*((i+(nm=='b')*2)%4),v*3.],-1),tepi=False)
        K.lembar('rompi__kulit_rompi',S,np.linspace(0,1,17),np.linspace(0,1,41),-.0020,.0024,arah)
        vv=np.linspace(0,1,56)
        for i in range(1,NP): p,n=tata(S,np.full(56,i/NP),vv,.0014,arah); K.pipa('rompi__rusuk',p,.0017,ns=6)
        r=.0036
        for u,k in((0.,1),(1.,1)):
            if nm=='b' and u==0.: 
                if sg<0: continue
            p,_=tata(S,np.full(56,u),vv,.0004,arah); K.pipa('rompi__tepi',p,r,ns=8)
        p,_=tata(S,np.linspace(0,1,30),np.zeros(30),.0004,arah); K.pipa('rompi__tepi',p,r,ns=8)
        if nm=='d': p,_=tata(S,np.linspace(0,1,24),np.ones(24),.0010,arah); K.pipa('rompi__rusuk',p,.0024,ns=6)
# gerigi di sepanjang tengah punggung
S=SB; vv=np.linspace(.03,.80,24); p,n=tata(S,np.zeros(24),vv,.0030,arah); t=u_(np.gradient(p,axis=0)); n[:,0]=0; n=u_(n)
for i in range(24):
    L_=.021; c=p[i]; e=np.linspace(0,1,7); m_=c+np.outer(e*L_,n[i])+np.outer(.010*e**1.8,t[i]); K.pipa('rompi__gerigi',m_,np.interp(e,[0,.5,1],[.0044,.0030,.0006]),ns=6)
o={n:(m[:4] if n.endswith('__timah') else m[:3]) for n,m in K.hasil().items()}; simpan('rompi.npy',o); jumlah(o)
A=np.concatenate([m[0] for m in o.values()]); print('lebar',np.ptp(A,axis=0).round(3),'y',A[:,1].min().round(3),A[:,1].max().round(3))
d=np.concatenate([titik_permukaan(m[0],m[2],.006) for n,m in o.items()]); f=sampel(np.minimum(q['jk'],q['cw']),lo,h,d); b=(f<0)&(np.abs(d[:,0])<.2); print('tembus baju mm',(-f[b]).max().round(4)*1000 if b.any() else 0,'titik',b.sum(),'dari',len(d))
