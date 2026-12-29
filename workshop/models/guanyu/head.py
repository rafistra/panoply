# janggut panjang, rambut bergelung, ikat kepala, dan helm lempeng tegak (兜鍪) -> kepala.npy
from toolkit import *
import base64,fast_simplification as fs
W=np.radians; K=Kaku(); rng=np.random.default_rng(11)
# ================= rambut dan ikat kepala =================
with antre():
    m=irisan(-.30,.16,('dT','no')); g0=m.g; dt=m.dT; g=Grid(g0.lo,[.47,.235,.40],.004); d=np.full(g.n,.3,np.float32); s=np.minimum(g.n,dt.shape); d[:s[0],:s[1],:s[2]]=dt[:s[0],:s[1],:s[2]]
    k=int(round(.132/.004)); ix_=np.s_[k:-k]; g=Grid(g0.lo+[.132,0,.06],[.47-.128,.235,.40-.16],.004); d=d[k:k+g.n[0],:g.n[1],15:15+g.n[2]]; X,Y,Z=g.X,g.Y,g.Z; aX=np.abs(X); d=np.where(Y>.150,np.maximum(d,Y-.150),d)
GB=np.array([0,.137,-.026]); gelung=np.sqrt((X/1.18)**2+((Y-GB[1])/.92)**2+(Z-GB[2])**2)-.0235; th=np.arctan2(X,Z+.012)
smn=lambda a,b,k=.010:np.minimum(a,b)-np.maximum(k-np.abs(a-b),0)**2/(4*k); alur=.0011*np.sin(th*46+3*np.sin(Y*40))+.0007*np.sin(th*91+2)
garis=np.interp(np.abs(th),[0,.55,.95,1.25,1.50,1.75,2.10,3.15],[.066,.062,.040,-.012,.018,.012,-.066,-.078])      # garis rambut: dahi, pelipis dengan cambang, di atas telinga, tengkuk
rb=smn(g.S(d,.004)-.0052-alur,gelung-.0012*np.sin(np.arctan2(X,Z-GB[2])*10+Y*160)); rb=g.S(rb.astype(np.float32),.0025); sel=np.where(Y>.10,-1.,garis-Y); jala(g,'janggut__rambut_kepala',mx(rb,np.where(Y>.112,-1.,-(rb+.0090)).astype(np.float32),sel),4800)
gi=np.interp(np.abs(th),[0,.7,1.4,2.2,3.15],[.052,.048,.030,.004,-.006]); kl=np.minimum(g.S(smn(d-.0085,gelung-.0050),.004),np.minimum(d-.0085,gelung-.0050)+.003)-.0010*np.sin(th*7+Y*55+1.5)*ss((Y-.07)/.03); kl=kl.astype(np.float32); jala(g,'ikat__kain_ikat',mx(kl,-(kl+.0070),gi-Y),3400)
pt=np.maximum(gi-.001-Y,Y-gi-.026); jala(g,'ikat__kain_ikat2',mx(kl-.0026,-(kl+.0040),pt),1600); tk=np.abs(Y-.1265)-.0045; jala(g,'ikat__benang',mx(kl-.0024,-(kl+.004),tk),900)
KI=Kulit(kl,g.lo,g.h); c=KI.tempel(np.array([0,.012,-.13]),.0045); simpul(K,'ikat__kain_ikat',c,[0,.05,-1],[0,1,0],.020,.0040,1.3,6)
# ================= janggut: pipi dan kumis dari janggut situs, helai panjang dari dagu =================
j=json.load(open('/home/claude/zirah/page/data/beard.json')); b=lambda a,t:np.frombuffer(base64.b64decode(a),t); V=b(j['p'],'<i2').reshape(-1,3)/1e5+j['o']; F=b(j['i'],'<u2').reshape(-1,3).astype(int); c_=b(j['c'],'u1')/255.; c0=cKDTree(V); V,F=fs.simplify(V.astype(np.float32),F.astype(np.int32),target_reduction=.55); c_=c_.ravel()[c0.query(V)[1]]; jn=trimesh.Trimesh(V,F,process=False); NV=np.array(jn.vertex_normals); K.tambah('janggut__rambut',(V,NV,F,None,np.repeat(c_[:,None],3,1)))
q=np.load(SINI+'luar_zirah.npz'); KZ=Kulit(np.minimum(q['zr'],q['bz']),q['lo'],q['h']); KM=Kulit(d,g.lo,g.h)
def helai(p,n,L,r,arah,warna,nseg=7,lurus=.9):
    t=np.linspace(0,1,nseg); y=-L*t**1.05; x0=p[0]; x=x0+(x0*arah[0]-x0)*ss(t*1.15)*.9+arah[1]*np.sin(np.pi*t*1.2)*.5; z=p[2]+n[2]*.016*(1-np.exp(-t*7))+arah[2]*t; P_=np.stack([x,p[1]+y+n[1]*.004*np.minimum(t*6,1),z],1)
    P_[:,0]+=n[0]*.010*(1-np.exp(-t*7)); a=KZ.at(P_); P_[:,2]+=np.maximum(.011+r-a,0)*1.15*(P_[:,1]<-.14); P_[1:,2]=N.gaussian_filter1d(P_[:,2],.9,mode='nearest')[1:]; a=KZ.at(P_); P_[:,2]+=np.maximum(.0085+r*.6-a,0)*(P_[:,1]<-.14)
    R_=r*np.interp(t,[0,.12,.6,.9,1],[.55,1.,.92,.5,.10]); L_=pipa(P_,R_,False,4)
    for m in L_: K.tambah('janggut__rambut',(m[0],m[1],m[2],None,np.full((len(m[0]),3),warna)))
pp,fi=trimesh.sample.sample_surface(jn,24000,seed=2); nn=jn.face_normals[fi]
def pilih(k,jarak):
    i=np.where(k)[0]; o=[]
    for a in i:
        if all(np.linalg.norm(pp[a]-pp[b_])>jarak for b_ in o): o.append(a)
    return o
ax_=np.abs(pp[:,0]); dagu=(pp[:,1]<-.086)&(pp[:,2]>.030)&(ax_<.046)&(nn[:,2]>-.35); pipi=(pp[:,1]<-.050)&(ax_>.040)&(pp[:,2]>-.002)&(np.abs(nn[:,0])>.2)&(pp[:,1]>-.105)
D1,D2=pilih(dagu,.0074),pilih(pipi,.0105); print('helai dagu',len(D1),'pipi',len(D2))
for a in D1:
    p,n=pp[a],nn[a]; e=1-min(abs(p[0])/.05,1); L=(.105+.115*e)*rng.uniform(.82,1.08); helai(p-n*.002,n,L,rng.uniform(.0030,.0046),(rng.uniform(.30,.62),rng.normal(0,.006),rng.uniform(-.004,.010)),rng.uniform(.62,1.))
for a in D2: p,n=pp[a],nn[a]; helai(p-n*.002,n,rng.uniform(.055,.090),rng.uniform(.0024,.0036),(rng.uniform(.80,.98),rng.normal(0,.004),rng.uniform(.004,.016)),rng.uniform(.62,1.),6)
for sg in(1,-1):               # kumis panjang yang jatuh di kiri dan kanan mulut
    for i in range(9): u=i/8; p0=np.array([sg*(.010+.020*u),-.0545-.004*u,.0965-.010*u]); p0=KM.tempel(p0,.004); t=np.linspace(0,1,9); P_=p0+np.stack([sg*(.026*t+.006*np.sin(np.pi*t)),-.012*t-.070*t**2.0*rng.uniform(.85,1.1),.004*np.sin(np.pi*t)-.010*t],1); a=KM.at(P_); P_=P_+KM.n(P_)*np.maximum(.0075-a,0)[:,None]; r=rng.uniform(.0019,.0027); w_=rng.uniform(.6,.95); [K.tambah('janggut__rambut',(m[0],m[1],m[2],None,np.full((len(m[0]),3),w_))) for m in pipa(P_,r*np.interp(t,[0,.15,.7,1],[.5,1,.8,.1]),False,5)]
# ================= helm =================
CH=np.array([0,.034,-.010]); TB=.172; AX,AF,AB=.1075,.1210,.1200; prof=Cs([0,.18,.36,.54,.70,.84,.94,1.],[1,.990,.955,.870,.730,.535,.330,.170])
def Bh(t,q,o=0.):
    t,q=np.broadcast_arrays(np.asarray(t,float),np.asarray(q,float)); r=prof(np.clip(q,0,1)); az=np.where(np.cos(t)>0,AF,AB); lr=-prof(np.clip(q,0,1),1)*AX/TB; n=u_(np.stack([np.sin(t),lr,np.cos(t)],-1)); return np.stack([CH[0]+AX*r*np.sin(t),CH[1]+TB*q,CH[2]+az*r*np.cos(t)],-1)+n*(o[...,None] if np.ndim(o) else o)
rh=lambda Q:Q-CH-[0,.03,0]; NL_=34; dq=2*np.pi/NL_
for i in range(NL_):          # lempeng tegak dari pinggiran sampai puncak, tiap lempeng menindih tetangganya
    S=lambda a,v,i=i:Bh((i+.5+a*.66)*dq,.985*v,.0012+.0011*a+.0014*(1-a*a)); K.lembar('kabuto_batok__besi',S,np.array([-1,-.55,0,.55,1.]),np.linspace(0,1,11),0.,.0014,rh)
for q in(.13,.40,.66):        # tali kulit yang mengikat lempeng, muncul sebagai jahitan pendek
    for i in range(NL_):
        a=np.linspace(-.24,.24,3)+i+1.0; K.pipa('kabuto_batok__tali_kulit',Bh(a*dq,q,np.array([.0030,.0052,.0044])),.0015,ns=4)
a=np.linspace(0,2*np.pi,73)[:-1]; m_=kisi(np.concatenate([Bh(a[None],np.linspace(-.02,1,14)[:,None],-.0022)]),True); s=((m_[0]-CH)*m_[1]).sum(); K.tambah('kabuto_dalam__kain_helm',m_ if s<0 else (m_[0],-m_[1],m_[2][:,::-1])); K.pipa('kabuto_dalam__kain_helm',Bh(a,-.015,-.0012),.0030,True,ns=6)
# pelat dahi: dua lengkung di atas alis yang bertemu di tengah
bwh=lambda t:np.interp(np.abs(t),W(np.array([0,6,14,28,44,60,78])),[-.0215,-.0170,-.0040,.0045,.0025,-.0070,-.0130]); T8=W(np.linspace(-78,78,79)); yb_=N.gaussian_filter1d(bwh(T8),1.1,mode='nearest')
def Sd(a,v): t=np.asarray(a,float); t,v=np.broadcast_arrays(t,np.asarray(v,float)); y0=np.interp(t,T8,yb_); y1=np.interp(np.abs(t),W(np.array([0,30,78])),[.040,.032,.016]); y=y0+(y1-y0)*v; q=y/TB; p=Bh(t,np.maximum(q,0),.0052); p[...,1]=CH[1]+y; return p
rs=lambda Q:(Q-CH)*[1,0,1]; K.lembar('kabuto_dahi__besi_gelap',Sd,T8,np.linspace(0,1,7),0.,.0018,rs); A_,V_=tepian(Sd,T8,np.linspace(0,1,7)); q_,_=tata(Sd,A_,V_,.0010,rs); K.pipa('kabuto_dahi__perunggu',q_,.0021,True,ns=6)
for t in W(np.array([-66,-44,-22,0,22,44,66])): q_,_=tata(Sd,t,.70,.0020,rs); K.bola('kabuto_dahi__perunggu',q_,.0036,(1,1,1),1)
# pelindung telinga dan leher: lempeng kecil bersusun, melebar ke bawah di tengkuk
class Tirai(Kulit):
    def __init__(s): pass
    def at(s,p): p=np.asarray(p,float); q=p-CH; t=np.abs(np.arctan2(q[...,0]/AX,q[...,2]/AB)); t=np.where(np.isfinite(t),t,0); y=np.clip(-.002-q[...,1],0,.2); mek=np.interp(t,W(np.array([50,95,125,180])),[.10,.05,.34,.44]); a=.0035+mek*y; r=np.sqrt((q[...,0]/(AX+a))**2+(q[...,2]/(AB+a))**2); return (r-1)*(AX+a)
KT=Tirai(); trn=np.array([0,-1.,0])
def deret(nm,t0,t1,rows,w,h,ph_,yaw=0.):
    C,D_,H=[],[],[]
    for r,(a0,a1) in enumerate(rows):
        t=np.linspace(W(t0),W(t1),200); y=CH[1]+.012-r*ph_; p=np.stack([AX*np.sin(t),0*t+y,AB*np.cos(t)],-1)+CH*[1,0,1]; p=KT.tempel(p,0,6); f=np.linspace(0,1,200); k=(f>=a0)&(f<=a1); c,l=sebar(p[k],w*.86,False); C.append(c)
    C=np.concatenate(C); lempeng(K,nm,KT,C,np.broadcast_to(trn,C.shape),w,h,.0004,.0044,bulat=.30,na=4,nt=4,rng=rng)
for sg in(1,-1): deret('kabuto_pipi__sisik',62*sg,113*sg,[(0,1),(0,1),(.10,1),(.24,.98)],.0225,.0400,.0272)
deret('kabuto_leher__sisik',119,241,[(0,1)]*4,.0225,.0400,.0272)
def lapisan(nm,t0,t1,bawah):  # kulit di balik lempeng
    def S(a,v): a,v=np.broadcast_arrays(np.asarray(a,float),np.asarray(v,float)); t=W(t0+(t1-t0)*a); y1=np.interp(a,*bawah); y=CH[1]+.012-(.012-y1)*v*1.; p=np.stack([AX*np.sin(t),y,AB*np.cos(t)],-1)+CH*[1,0,1]; return KT.tempel(p,-.0016,6)
    us=np.linspace(0,1,17); vs=np.linspace(0,1,7); K.lembar(nm+'__kulit_dalam',S,us,vs,0.,.0014,rs); A,V=tepian(S,us,vs); k=V>.02; q_,_=tata(S,A,V,.0012,rs); K.pipa(nm+'__tepi_kulit',N.gaussian_filter1d(q_,.6,axis=0,mode='wrap'),.0030,True,ns=6); return S
Sp=[lapisan('kabuto_pipi',60*sg,115*sg,([0,.12,.30,1],[-.062,-.092,-.107,-.107])) for sg in(1,-1)]; lapisan('kabuto_leher',117,243,([0,1],[-.111,-.111]))
for sg,S in zip((1,-1),Sp):   # tali dagu dari sudut depan bawah pelindung telinga, menyusuri bawah rahang
    p0=S(np.array(.16),np.array(.93)); P_=Cs([0,1,2,3],np.array([p0,[sg*.062,-.103,.030],[sg*.030,-.122,.042],[0,-.127,.046]]))(np.linspace(0,3,24)); a_=KM.at(P_); P_=P_+KM.n(P_)*np.clip(.0045-a_,0,.03)[:,None]*np.linspace(0,1,24)[:,None]; K.pipa('kabuto_dalam__tali_kulit',P_,.0024,ns=6); K.bola('kabuto_dalam__tali_kulit',p0,.0048,(1,1,1),1)
# puncak: tutup, tabung, dan jambul bulu putih
YT=CH[1]+TB; zt=CH[2]; K.isi('kabuto_puncak__besi_gelap',pindah(putar_bubut(np.array([.0290,.0296,.0230,.0140,.0092,.0080,.0078,.0100,.0100,.0076,.0074,.0092,.0092,.0066]),np.array([-.0135,-.0100,-.0030,.0025,.0070,.0120,.0170,.0180,.0215,.0225,.0330,.0340,.0370,.0375]),26),np.eye(3),[0,YT,zt]))
K.pipa('kabuto_jambul__benang',np.array([[0,YT+.0355,zt],[0,YT+.0480,zt]]),[.0080,.0074],ns=12)
for i in range(150):
    a=rng.uniform(0,2*np.pi); d_=np.array([np.sin(a)*.8,0,np.cos(a)*.8-.30]); L=rng.uniform(.085,.125); na=rng.uniform(.45,1.1); w=np.linspace(0,1,6); q_=np.array([np.sin(a)*rng.uniform(0,.006),YT+.040,zt+np.cos(a)*rng.uniform(0,.006)]); P_=q_+np.stack([d_[0]*L*.55*w**1.3,L*(.78*na*w-1.05*w**2.2),d_[2]*L*.55*w**1.3],1); K.pipa('kabuto_jambul__bulu_putih',P_,np.interp(w,[0,.2,.8,1],[.0020,.0031,.0022,.0004]),ns=3)
o={n:(m if n=='janggut__rambut' else m[:4]) for n,m in K.hasil().items()}
for n,m in lapis.items():
    n=n.rstrip('2'); o[n]=m[:3] if n not in o else tuple(np.concatenate([o[n][i],m[i]]) for i in(0,1))+(np.concatenate([o[n][2],np.asarray(m[2])+len(o[n][0])]),)
b_=o['kabuto_batok__besi'][0]; print('helm lebar, panjang, tinggi cm',(np.ptp(b_,axis=0)*100).round(1)); kep=MANEKIN['manekin'][0]; kep=kep[kep[:,1]>.045]; print('jarak kepala ke lapisan mm',round((cKDTree(o['kabuto_dalam__kain_helm'][0]).query(kep)[0].min())*1000,1)); simpan('kepala.npy',o); jumlah(o)
