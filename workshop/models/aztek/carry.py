# sandal cactli, sumbat bibir dan telinga -> bawaan.npy; perisai berbulu dan macuahuitl (ruang sendiri) -> perisai.npy, pedang.npy
from toolkit import *
K=Kaku(); KN=Kain(); rng=np.random.default_rng(8); hx=lambda x:(np.array([int(x[i:i+2],16) for i in(1,3,5)])/255)**2.2
# ================= sandal: sol 1 cm, tumit tertutup, tali di antara jari, ikatan merah di mata kaki =================
with antre():
    m=irisan(yF-.03,yA+.20,('dT',)); F_=m.dT; g2=m.g; C=Kulit(np.minimum(g2.S(F_,.002),.2),g2.lo,g2.h)
    j0=int(round((yF-g2.lo[1])/g2.h)); al=F_[:,j0:j0+8].min(1); al=N.gaussian_filter(np.minimum(al,.1),1.6)-.0055; al3=np.repeat(al[:,None,:],g2.n[1],1); KN.buat(g2,'cactli__sol',np.maximum(al3,np.abs(g2.Y-(yF-.0045))-.0052),2600)
for n,m in KN.o.items(): K.tambah(n,m[:3])
v_=MANEKIN['manekin'][0]; k=(v_[:,0]>0)&(v_[:,1]<yF+.05); c=v_[k][:,[0,2]]; w_,e=np.linalg.eigh(np.cov(c.T)); d=e[:,1]*np.sign(e[1,1]); t_=np.array([d[1],-d[0]]); S_=c@d; T_=c@t_; s0,s1=S_.min(),S_.max(); L=s1-s0
def tepi(s,sg): j=np.abs(S_-s)<.010; return (T_[j].max() if sg>0 else T_[j].min())
tengah=lambda s:(tepi(s,1)+tepi(s,-1))/2; dunia_=lambda s,t,y:np.array([d[0]*s+t_[0]*t,y,d[1]*s+t_[1]*t])
def atas(s,t): y=np.linspace(yA+.045,yF,160); f=C.at(np.stack([dunia_(s,t,a) for a in y])); return y[np.argmax(f<=0)]
KK=Kaku()
def tali(P_,r,nm='cactli__tali_merah',off=None,n=26,pipih=1.):
    p=Cs(np.linspace(0,1,len(P_)),np.array(P_))(np.linspace(0,1,n)); off=r*.9 if off is None else off
    for _ in range(3): p=C.tempel(p,off); p[1:-1]=(p[:-2]+2*p[1:-1]+p[2:])/4
    p=C.tempel(p,off); KK.pipa(nm,p,r,ns=7); return p
ank=np.array([J['ankle'][0],0,J['ankle'][2]])
from scipy.interpolate import RegularGridInterpolator as RG
A_=np.linspace(-1.9,1.9,35); V_=np.linspace(0,1,13); cx=ank[0]-d[0]*.012,ank[2]-d[1]*.012; a,v=np.meshgrid(A_,V_,indexing='ij'); y=yF-.001+(yA+.012-yF-.030*np.clip(np.abs(a)-.7,0,2))*v; dr=np.stack([-d[0]*np.cos(a)+t_[0]*np.sin(a),0*a,-d[1]*np.cos(a)+t_[1]*np.sin(a)],-1); cc=np.stack([0*a+cx[0],y,0*a+cx[1]],-1); G=cc+dr*(radius(C.F,C.lo,C.h,cc,dr,.14))[...,None]; G=np.stack([N.gaussian_filter(G[...,i],(1.4,1.2),mode='nearest') for i in range(3)],-1); G[:,:3]=G[:,3:4]*[1,0,1]+G[:,:3]*[0,1,0]; fg=[RG((A_,V_),G[...,i]) for i in range(3)]; Sg=lambda a,v:np.stack([f(np.stack(np.broadcast_arrays(np.clip(a,-1.9,1.9),np.clip(v,0,1)),-1)) for f in fg],-1)
KK.isi('cactli__tumit',lembar(Sg,np.linspace(-1.85,1.85,37),np.linspace(0,1,11),.0022,.0026,lambda P_:P_-[ank[0],0,ank[2]]))
aa=np.linspace(-1.85,1.85,41); p=Sg(aa,1.); KK.pipa('cactli__tali_merah',p+u_((p-[ank[0],0,ank[2]])*[1,0,1])*.0035,.0026,ns=6)
# tali dari sela ibu jari ke ikatan depan mata kaki, dan dua tali dari tumit
sj=s1-L*.105; tj=tengah(sj)-.017*np.sign(t_[0]) ; dpn=[ank[2]+.040,yA+.010]; sb=s0+L*.40; tb=tengah(sb); IK=dunia_(sb,tb,atas(sb,tb))
tali([dunia_(sj,tj,yF+.004),dunia_(sj-.012,tj,atas(sj-.012,tj)),dunia_(sj-.055,(tj*.6+tengah(sj-.055)*.4),atas(sj-.055,tj*.6+tengah(sj-.055)*.4)),IK],.0030)
for sg in(1,-1): q1=Sg(sg*1.80,.55).reshape(3); tali([q1,(q1+IK)/2,IK],.0030); tali([dunia_(s0+L*.62,tepi(s0+L*.62,sg),yF+.003),dunia_(s0+L*.56,(tepi(s0+L*.56,sg)*.7+tengah(s0+L*.56)*.3),yF+.040),IK],.0028)
for y in(yA+.022,yA+.031):
    b=np.linspace(0,2*np.pi,45)[:-1]; dr=np.stack([np.sin(b),0*b,np.cos(b)],-1); cc=np.broadcast_to([ank[0],y,ank[2]],dr.shape)+np.stack([0*b,.004*np.cos(b),0*b],1); r=radius(C.F,C.lo,C.h,cc,dr,.12); r=N.gaussian_filter1d(np.maximum(r,N.gaussian_filter1d(r,2,mode='wrap')),1.2,mode='wrap'); KK.pipa('cactli__tali_merah',cc+dr*(r+.0030)[:,None],.0033,True,ns=7); LK=cc[0]+dr[0]*(r[0]+.0062)
tali([IK,(IK+LK)/2+[0,.002,.002],LK-[0,.004,.002]],.0032,n=12); KK.bola('cactli__tali_merah',LK,.0070,(1.1,.9,.8),2)
for sg in(1,-1):      # simpul: dua lingkar dan dua ujung panjang
    q=C.tempel(LK+np.array([[0,0,0],[sg*.016,.007,.003],[sg*.028,-.002,.004],[sg*.016,-.011,.004],[0,-.002,.002]]),.0058); q[0]=LK; q[-1]=LK; KK.pipa('cactli__tali_merah',Cs(np.arange(5),q)(np.linspace(0,4,21)),.0026,ns=6)
    q=C.tempel(LK+np.array([[0,0,0],[sg*.010,-.016,.006],[sg*.016,-.034,.012],[sg*.021,-.050,.022]]),.0048); q[0]=LK; KK.pipa('cactli__tali_merah',Cs(np.arange(4),q)(np.linspace(0,3,15)),.0026,ns=6); KK.bola('cactli__tali_merah',q[-1],.0042,(1,1.2,1),1)
for n,L_ in KK.Z.items(): K.isi(n,L_); K.isi(n,cermin(L_))
# ================= sumbat bibir batu api dan sumbat telinga jet =================
va=np.asarray(MANEKIN['manekin'][0]); s=va[(np.abs(va[:,0])<.006)&(va[:,2]>.06)]; yy=np.arange(-.110,-.050,.004); print('profil dagu',[(round(y,3),round(s[np.abs(s[:,1]-y)<.004][:,2].max(),4)) for y in yy if (np.abs(s[:,1]-y)<.004).any()])
yb=-.090; zb=s[np.abs(s[:,1]-yb)<.004][:,2].max(); R=sumbu([1,0,0],90-8); q=Kaku(); bubut(q,'x',[-.004,-.002,.002,.004,.010,.016,.019,.0205],[.002,.0072,.0074,.0052,.0056,.0050,.0032,.0004],16); m=q.hasil()['x']; K.tambah('tentetl__batu_api',putar(m[:3],R,np.array([0,yb,zb+.0005])))
te=va[(va[:,0]>.070)&(va[:,1]<-.012)&(va[:,1]>-.045)&(np.abs(va[:,2])<.05)]; lb=te[te[:,1].argmin()]; print('cuping',lb.round(3)); q=Kaku(); bubut(q,'x',[-.009,-.0085,-.006,-.004,.002,.004,.0065,.0072,.0060,.0058],[.003,.0105,.0110,.0070,.0070,.0135,.0140,.0128,.0095,.0005],24); m=putar(q.hasil()['x'][:3],sumbu([0,0,1],-90),lb+[.0005,-.0060,.001]); K.tambah('nacochtli__jet',m); K.isi('nacochtli__jet',cermin([m]))
o=K.hasil(); simpan('bawaan.npy',{n:m[:3] for n,m in o.items()}); jumlah(o)
# ================= perisai cuexyo 70 cm: titik nol di tengah muka, y ke atas, z keluar =================
H=Kaku(); RP,CB=.335,.018; cem=lambda r:CB*(1-(r/RP)**2)-CB; r=np.r_[1e-5,np.linspace(.03,RP,15)]; a=np.linspace(0,2*np.pi,73); TB=.0055
for z in(1,-1): rr,aa=np.meshgrid(r,a,indexing='ij'); X,Y=rr*np.sin(aa),rr*np.cos(aa); m=kisi(np.stack([X,Y,cem(rr)-(TB if z<0 else 0)],-1)); m=m if m[1][:,2].sum()*z>0 else (m[0],-m[1],m[2][:,::-1]); u=np.stack([X/(2*RP)+.5,.5-Y/(2*RP)],-1).reshape(-1,2); H.tambah('perisai__perisai' if z>0 else 'perisai__bambu',m[:3]+(u,))
b=a[:-1]; H.pipa('perisai__kulit',np.stack([RP*np.sin(b),RP*np.cos(b),0*b+cem(RP)-TB/2],1),.0052,True,ns=8)
B=Kaku()
def helai(nm,p0,e,n,L_,w,c1,c2,lk=0.,nv=6,nu=3,geser=0.,jalur=None):      # satu bulu: pangkal p0, arah e, muka menghadap n
    v=np.linspace(0,1,nv) if jalur is None else jalur[0]; u=np.linspace(-1,1,nu); t=np.cross(n,e); lb=w*.5*np.interp(v,[0,.15,.6,.9,1.],[.35,.75,1.,.75,.25]); c=p0+e*(L_*v)[:,None]+n*(lk*v**2)[:,None]+t*(geser*v**1.5)[:,None]; G=c[None]+t*(u[:,None]*lb[None])[...,None]-n*(.18*np.abs(u)[:,None]*lb[None])[...,None]; m=kisi(G); m=m if (m[1]@n).sum()>0 else (m[0],-m[1],m[2][:,::-1]); C_=np.broadcast_to((c1*(1-v[:,None])+c2*v[:,None] if jalur is None else jalur[1])[None],G.shape); U=np.stack(np.meshgrid((u+1)/2,v,indexing='ij'),-1); B.tambah(nm,(m[0],m[1],m[2],U.reshape(-1,2),C_.reshape(-1,3)))
nz=np.array([0,0,1.])
for lap in range(2):      # bulu pendek mengelilingi tepi, dua lapis
    for i in range(110): t=(i+.5*lap)*2*np.pi/110; e=np.array([np.sin(t),np.cos(t),0]); helai('perisai__bulu',e*(RP-.006-.002*lap)+nz*(cem(RP)+.0052*(1 if lap else -1)-(0 if lap else TB*.6)),u_(e+nz*rng.uniform(-.05,.05)),nz if lap else -nz,rng.uniform(.021,.026),.021,*(lambda c:(c*.75,c))(hx('#962226' if int(np.floor((t/(2*np.pi)+.06)*8))%2==0 else '#d6a02e')*rng.uniform(.85,1.15)),nv=4)
VJ=np.array([0,.25,.555,.565,.62,.63,.795,.805,.92,1.]); MR,PT_=hx('#962226'),hx('#e0d6bd'); UJ=[hx('#d6a02e'),hx('#2f6a50')]
for i in range(31):      # rumbai panjang menggantung di tepi bawah
    x=np.linspace(-1,1,31)[i]*.262; y=-np.sqrt(RP**2-x**2); L_=.225*rng.uniform(.94,1.04); helai('perisai__bulu',np.array([x,y+.006,cem(RP)-TB*.5+(.0035 if i%2 else -.0035)]),np.array([0,-1.,0]),nz,L_,.0245,None,None,lk=rng.uniform(-.006,.006),geser=rng.uniform(-.008,.008),jalur=(VJ,np.stack([MR*.7,MR,MR,PT_,PT_,MR,MR,UJ[i%2],UJ[i%2],UJ[i%2]])*rng.uniform(.88,1.1)))
for nm,L_ in B.Z.items(): H.isi(nm,L_)
for x in(-.17,-.062,.062,.17):      # empat batang penguat di belakang, diikat tali
    h_=np.sqrt((RP-.012)**2-x**2); y=np.linspace(-h_,h_,13); H.pipa('perisai__kayu',np.stack([0*y+x,y,cem(np.hypot(x,y))-TB-.0050],1),.0060,ns=8)
    for y0 in np.linspace(-h_*.86,h_*.86,6): z0=cem(np.hypot(x,y0))-TB; q=np.linspace(-np.pi*.5,np.pi*.5,7); H.pipa('perisai__kulit',np.stack([x+.0078*np.sin(q),0*q+y0,z0-.0050-.0072*np.cos(q)],1),.0016,ns=5)
for x in(-.0085,.0085):      # dua pegangan kulit berdampingan
    p=np.array([[x*1.8,.092,cem(.09)-TB-.001],[x*1.7,.080,-TB-.018],[x*1.2,.056,-TB-.040],[x,.0,-TB-.0455],[x*1.2,-.056,-TB-.040],[x*1.7,-.080,-TB-.018],[x*1.8,-.092,cem(.09)-TB-.001]]); H.pipa('perisai__kulit',Cs(np.arange(7),p)(np.linspace(0,6,37)),.0062,ns=9)
    for s in(1,-1): H.bola('perisai__kulit',[x*1.8,s*.094,cem(.094)-TB-.001],.0085,(1,1.2,.45),1)
o=H.hasil(); al=np.concatenate([m[0] for m in o.values()]); print('perisai cm',(np.ptp(al,axis=0)*100).round(1)); simpan('perisai.npy',o); jumlah(o)
# ================= macuahuitl 84 cm: gagang 27 cm (y -.27..0), bagian berbilah 57 cm (y 0..0.57). Titik nol di pangkal bilah =================
T=Kaku(); uv=lambda P_:np.stack([P_[:,0]/.12+.5,P_[:,1]/.60+.5],1); y=np.r_[-.270,-.2695,-.266,-.258,-.248,-.238,np.linspace(-.226,-.020,9),.0,.018,np.linspace(.045,.54,16),.556,.566,.5695,.570]; w=np.interp(y,[-.27,-.2695,-.266,-.255,-.240,-.226,-.02,.0,.018,.045,.30,.54,.556,.566,.57],[.004,.010,.0175,.0200,.0165,.0130,.0135,.0200,.0310,.0365,.0385,.0390,.0370,.0300,.004]); t=np.interp(y,[-.27,-.2695,-.266,-.255,-.240,-.226,-.02,.018,.045,.55,.566,.57],[.004,.008,.0130,.0145,.0130,.0115,.0112,.0104,.0100,.0098,.0075,.002]); balok(T,'pedang__kayu',y,w,t,pang=3.4,uv=uv,nn=28)
lbr=lambda s:np.interp(s,[.018,.045,.30,.54,.556],[.0310,.0365,.0385,.0390,.0370])
for sg in(1,-1):
    ya=.040
    for i in range(7):      # tujuh bilah obsidian per sisi, ditanam di alur berdamar
        Lb=rng.uniform(.047,.053); y0=ya+i*.0745; q=np.linspace(0,1,9); lu=.0185*np.interp(q,[0,.06,.3,.8,.95,1.],[.55,.88,1.,.98,.84,.5])*(1+.05*np.sin(q*19+i)); x0=lbr(y0+q*Lb)-.004; ys=y0+q*Lb; pr=[(0,.0030),(.35,.0030),(.62,.0019),(1.,.0001),(.62,-.0012),(.35,-.0021),(0,-.0030)]; G=np.stack([np.stack([sg*(x0+(lu+.004)*f),ys,0*ys+z],1) for f,z in pr]); Gp=np.concatenate([G,G[:1]]); cc=np.stack([sg*(x0+lu*.4),ys,0*ys],1); m=mrk(Gp,cc[None],kisi(Gp)); V0,N0,F0=[np.asarray(x) for x in m[:3]]; f=F0; tr=V0[f]; nf=u_(np.cross(tr[:,1]-tr[:,0],tr[:,2]-tr[:,0])); T.tambah('pedang__obsidian',(tr.reshape(-1,3),np.repeat(nf,3,0),np.arange(len(f)*3).reshape(-1,3)))
        for e_,jj in((0,1),(8,-1)): c0=cc[e_]; pp=G[:,e_]; n_=np.array([0,-jj*1.,0]); tr=np.concatenate([[c0],pp]); f=np.array([[0,i_+1,(i_+1)%7+1] for i_ in range(7)]); nn=np.cross(tr[f[0,1]]-tr[0],tr[f[0,2]]-tr[0]); f=f if nn@n_>0 else f[:,::-1]; T.tambah('pedang__obsidian',(tr,np.repeat([n_],8,0),f))
        q=np.linspace(y0-.004,y0+Lb+.004,9); [T.pipa('pedang__damar',np.stack([sg*(lbr(q)+.0006),q,0*q+z],1),np.r_[.0008,np.full(7,.0023),.0008],ns=6) for z in(.0036,-.0036)]
q=np.linspace(0,2*np.pi,41)[:-1]      # tali pergelangan dari lubang di pangkal gagang
p=np.array([[-.012,-.255,0],[-.016,-.268,.010],[-.020,-.300,.022],[-.012,-.345,.030],[.012,-.350,.026],[.020,-.305,.016],[.016,-.268,.006],[.012,-.255,0]]); T.pipa('pedang__kulit',Cs(np.arange(8),p)(np.linspace(0,7,43)),.0026,ns=6)
o=T.hasil(); al=np.concatenate([m[0] for n,m in o.items() if 'kulit' not in n]); print('macuahuitl cm',(np.ptp(al,axis=0)*100).round(1)); simpan('pedang.npy',{n:(m if n.endswith('__kayu') else m[:3]) for n,m in o.items()}); jumlah(o)
