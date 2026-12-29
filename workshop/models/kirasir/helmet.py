"""helm tertutup "Savoyard" menurut Met 14.25.516: batok berjambul, alis lengkung, muka bermata bulat, dagu, kerah depan dan belakang, lapik"""
from toolkit import *
from scipy.spatial import Delaunay
k=Kaku()
# ---- permukaan dasar: irisan mendatar pada tinggi y; depan zf, belakang zb, samping w ----
Yh=[-.160,-.135,-.122,-.108,-.091,-.066,-.042,0,.029,.054,.083,.104,.124,.136,.1425]
W_=pch(Yh,[.071,.0735,.0765,.0800,.0870,.0980,.1060,.1100,.1085,.1030,.0880,.0700,.0440,.0220,.0005])
F_=pch(Yh,[.060,.0660,.0820,.1060,.1140,.1235,.1310,.1350,.1330,.1260,.1080,.0850,.0520,.0250,.0005])   # diukur dari z0
Bk_=pch(Yh,[.074,.0745,.0760,.0800,.0870,.0980,.1080,.1160,.1170,.1140,.1010,.0830,.0540,.0260,.0005]); z0=lambda y:-.004+0*np.asarray(y,float)
def Bs(t,y,o=0.,lunas=0.):   # t sudut: 0 depan, 90 kiri pemakai
    t,y=np.broadcast_arrays(np.asarray(t,float),np.asarray(y,float)); s,c=np.sin(t),np.cos(t); z=np.where(c>0,F_(y),Bk_(y)); n=2.08; r=1/((np.abs(s)/W_(y))**n+(np.abs(c)/z)**n)**(1/n); q=np.stack([r*s,y,z0(y)+r*c],-1); ke=lunas*np.exp(-np.abs(q[...,0])/.012)*(c>0); q[...,2]+=ke
    if np.any(np.asarray(o)!=0):
        e=1e-3; f=lambda T,Y:Bs(T,Y); du=f(t+e,y)-f(t-e,y); dv=f(t,np.minimum(y+e,.1424))-f(t,y-e); nn=u_(np.cross(dv,du)); nn=nn*np.sign((nn*(q-[0,.01,-.004])).sum(-1,keepdims=True)); q=q+nn*np.broadcast_to(np.asarray(o,float),t.shape)[...,None]
    return q
lu=lambda p:p-np.array([0,.0,-.004]); T_=np.linspace(-np.pi,np.pi,73)
# batas batok: ke bawah sampai leher di belakang; di muka terbuka
tb=pch([-.150,-.128,-.110,-.085,-.050,-.010,.020,.045,.066,.074,.080],R_([98,96,94,92,90,86,74,56,30,12,0]))   # tepi bukaan muka (sudut dari depan) per tinggi
yh=np.concatenate([np.linspace(-.128,.066,26),np.linspace(.066,.1424,17)[1:]])
G=[]; av=np.linspace(0,1,37)
for y in yh:
    t0=tb(min(y,.080)) if y<.080 else 0.; G.append(t0+(2*np.pi-2*t0)*av)
G=np.array(G).T; Yg=np.broadcast_to(yh,G.shape); Pb=Bs(G,Yg)
def kulit(nm,P_,teb=.0020):   # lembar bebas (n,m,3): sisi luar dan sisi dalam
    m=kisi(P_); s=(m[1]*lu(m[0])).sum()>0; m=m if s else (m[0],-m[1],m[2][:,::-1]); k.tambah(nm,m); return m
kulit('kabuto_batok__besi',Pb); inn=Bs(G,Yg,-.0018); m=kisi(inn); s=(m[1]*lu(m[0])).sum()<0; k.tambah('kabuto_batok__dalam',m if s else (m[0],-m[1],m[2][:,::-1]))
ed=np.concatenate([Pb[0][::-1],Pb[-1]]) ; k.pipa('kabuto_batok__tepi',renggang(np.concatenate([Pb[0],Pb[-1][::-1]])-0,.004),.0013,False,6)
# jambul: sirip dari dahi ke tengkuk
yj=np.concatenate([np.linspace(.050,.1415,16),np.linspace(.1415,-.030,26)[1:]]); dep=np.r_[np.ones(16),np.zeros(25)].astype(bool); pj=np.array([Bs(np.array(0. if d else np.pi),np.array(y))[[1,2]] for y,d in zip(yj,dep)]); pj=np.stack([np.interp(np.linspace(0,1,70),np.linspace(0,1,41),pj[:,i]) for i in(0,1)],1); s_=np.concatenate([[0],np.cumsum(np.linalg.norm(np.diff(pj,axis=0),axis=1))]); s_/=s_[-1]; pj=np.stack([g1(pj[:,i],1.2) for i in(0,1)],1)
tg=np.gradient(pj,axis=0); nj=np.stack([-tg[:,1],tg[:,0]],1); nj=nj/np.linalg.norm(nj,axis=1)[:,None]; nj=nj*np.sign((nj*(pj-[.01,-.004])).sum(1,keepdims=True)); hj=.0185*np.sin(np.pi*np.clip(s_,0,1)**.92)**.62
prof=np.array([[.0095,-.002],[.0050,.10],[.0030,.40],[.0024,.95],[-.0024,.95],[-.0030,.40],[-.0050,.10],[-.0095,-.002]]); Gj=np.stack([np.stack([np.full(70,x),pj[:,0]+nj[:,0]*(hj*h if h>0 else h),pj[:,1]+nj[:,1]*(hj*h if h>0 else h)],1) for x,h in prof],1); m=kisi(Gj); c=np.repeat(np.stack([0*s_,pj[:,0],pj[:,1]],1),8,0); k.tambah('kabuto_batok__besi',m if ((m[0]-c)*m[1]).sum()>0 else (m[0],-m[1],m[2][:,::-1]))
q=np.stack([0*s_,pj[:,0]+nj[:,0]*hj*.96,pj[:,1]+nj[:,1]*hj*.96],1); pilin(k,'kabuto_batok__tepi',q,.0036,False,.0020,.0085)
# ---- alat lembar berlubang: titik (t,y) di dalam poligon, segitiga Delaunay ----
from matplotlib.path import Path
def lubang(nm,luarP,lub,S,sp,o=.0,teb=.0018,dalam=True):
    """luarP dan lub: poligon di ruang datar (u=t*R, y). S(t,y,o)."""
    Rr=.11; E=[np.asarray(p,float) for p in [luarP]+lub]; E=[rata(np.c_[p[:,0]*Rr,p[:,1],0*p[:,0]],sp*(.55 if i else .8),True)[:,:2] for i,p in enumerate(E)]; lo_,hi_=E[0].min(0),E[0].max(0); gx=np.arange(lo_[0],hi_[0],sp); gy=np.arange(lo_[1],hi_[1],sp*.866); X,Y=np.meshgrid(gx,gy); X[1::2]+=sp/2; p=np.c_[X.ravel(),Y.ravel()]; ins=Path(E[0]).contains_points(p)
    for h in E[1:]: ins&=~Path(h).contains_points(p)
    p=p[ins]; al=np.concatenate(E); d=cKDTree(al).query(p)[0]; p=p[d>sp*.45]; p=np.concatenate([al,p]); D_=Delaunay(p); c=p[D_.simplices].mean(1); ok=Path(E[0]).contains_points(c)
    for h in E[1:]: ok&=~Path(h).contains_points(c)
    F=D_.simplices[ok]; t,y=p[:,0]/Rr,p[:,1]
    for off,sg,mt in((o+teb,1,nm+'__besi'),(o,-1,nm+'__dalam')):
        if sg<0 and not dalam: continue
        V=S(t,y,off); e=.0008; n=u_(np.cross(S(t,y+e,off)-S(t,y-e,off),S(t+e*9,y,off)-S(t-e*9,y,off))); n=n*np.sign((n*lu(V)).sum(1,keepdims=True))*sg; f=F.copy(); fn=np.cross(V[f[:,1]]-V[f[:,0]],V[f[:,2]]-V[f[:,0]]); b=(fn*n[f[:,0]]).sum(1)<0; f[b]=f[b][:,::-1]; k.tambah(mt,(V,n,f))
    return [(q[:,0]/Rr,q[:,1]) for q in E]
# ---- muka ----
def Sm(t,y,o=0.): return Bs(t,y,np.asarray(o)+.0024,.0050*1)   # berusuk tengah
piv=np.array([R_(93),.030]); kiri=[]
bwh=lambda t:-.1085+.0010+.118*np.clip((np.abs(t)-R_(4))/R_(88),0,1)**1.12     # tepi bawah: naik ke poros
atm=lambda t:.050-.012*(np.abs(t)/R_(93))**2
tt=np.linspace(-R_(90),R_(90),121); Pm=np.concatenate([np.c_[tt,np.array([bwh(a) for a in tt])],np.c_[tt[::-1],atm(tt[::-1])]])
def mata(s,g=1.):   # lubang mata: lonjong, sudut dalam turun
    a=np.linspace(0,2*np.pi,48,endpoint=False); x=.0280*g*np.cos(a); y=.0205*g*np.sin(a); y=np.where(y>0,y*.86,y*1.05); th=R_(-10); X=x*np.cos(th)-y*np.sin(th); Y=x*np.sin(th)+y*np.cos(th); return np.c_[s*(.0455+X)/.118,.003+Y]
mu=np.array([[-.0125,.0032],[-.004,.0032],[0,.0012],[.004,.0032],[.0125,.0032],[.0125,-.0018],[.0045,-.0022],[0,-.0062],[-.0045,-.0022],[-.0125,-.0018]]); mu=np.c_[mu[:,0]/.125,mu[:,1]-.074]
E=lubang('kabuto_muka',Pm,[mata(1),mata(-1),mu],Sm,.0062)
p=Sm(E[0][0],E[0][1],.0010); k.pipa('kabuto_muka__tepi',renggang(p,.0034,True),.0011,True,6)
for e in E[1:3]: pilin(k,'kabuto_muka__tepi',Sm(e[0],e[1],.0020),.0023,True,.0016,.0062)
for s in(1,-1):   # cincin lebar datar di bawah mata, dan garis tepi
    q=mata(s,1.34); k.pipa('kabuto_muka__tepi',renggang(Sm(q[:,0],q[:,1],.0019),.004,True),.0007,True,5)
p=Sm(E[3][0],E[3][1],.0014); k.pipa('kabuto_muka__tepi',renggang(p,.003,True),.0007,True,5)
ur=np.linspace(-.108,-.014,30); q=Sm(0*ur,ur,.0021); k.pipa('kabuto_muka__tepi',q[np.abs(ur+.075)>.008][:9] if False else q[ur<-.084],.0013,False,6); k.pipa('kabuto_muka__tepi',q[ur>-.066],.0013,False,6)
# ---- dagu: menutup pipi bawah dan leher depan, ditindih muka ----
def Sd_(t,y,o=0.): return Bs(t,y,np.asarray(o)+.0004)
t2=np.linspace(-R_(97),R_(97),101); atd=lambda t:np.minimum(-.088+.118*np.clip((np.abs(t)-R_(2))/R_(88),0,1)**1.12,.030); Pd=np.concatenate([np.c_[t2,0*t2-.134],np.c_[t2[::-1],atd(t2[::-1])]]); Ed=lubang('kabuto_dagu',Pd,[],Sd_,.0075); p=Sd_(Ed[0][0],Ed[0][1],.0010); k.pipa('kabuto_dagu__tepi',renggang(p,.004,True),.0010,True,5)
# ---- poros: paku besar berkelopak di pelipis, semua bagian bergerak bertemu di sini ----
for s in(1,-1):
    a,y=s*R_(89.),.030; c=Bs(np.array(a),np.array(y),.0062); n=u_(Bs(np.array(a),np.array(y),.01)-Bs(np.array(a),np.array(y),0.)); 
    if n@lu(c)<0: n=-n
    kepala(k,'kabuto_poros__tepi',c,n,.0092,.55,16); s1=u_(np.cross(n,[0,1.,0])); s2=np.cross(n,s1); k.pipa('kabuto_poros__besi',np.stack([c-n*.013,c+n*.002]),.0035,False,8)
    for i in range(8): t=i*np.pi/4; d=s1*np.cos(t)+s2*np.sin(t); k.pipa('kabuto_poros__tepi',np.stack([c+n*.0052+d*.0012,c+n*.0040+d*.0050,c+n*.0006+d*.0088]),[.0008,.0012,.0009],False,5)
# lengan muka dan dagu menuju poros: pelat bulat di pelipis
for nm,o in(('kabuto_dagu',.0004),('kabuto_muka',.0026),('kabuto_alis',.0046)):
    for s in(1,-1):
        S=lambda a,b,s=s:Bs(s*(R_(89)+np.asarray(b)*.0155*np.cos(np.asarray(a))/.110),.030+np.asarray(b)*.0155*np.sin(np.asarray(a)),0.); aa=np.linspace(0,2*np.pi,25); pelat(k,nm+'__besi',S,aa,np.linspace(.02,1,4),o,.0017,lu,'d',.0009,nm+'__tepi')
# ---- alis: pita di dahi, dua lengkung menjorok seperti kelopak mata, bertemu lancip di pangkal hidung ----
atas=lambda t:.074-.036*(np.abs(t)/R_(96))**1.6
def tepiA(t):   # tepi bawah pita di dahi: dua lengkung di atas mata, turun di tengah dan di samping
    x=np.abs(t)*.118; return .0215*np.exp(-((x-.050)/.034)**4)+.004-.030*np.exp(-(x/.011)**1.3)+.016*sm((x-.085)/.02)
def Sa(a,b): t=np.asarray(a,float)*R_(94); y=atas(t)+(tepiA(t)-atas(t))*np.asarray(b,float); t,y=np.broadcast_arrays(t,y); return Bs(t,y,.0046,.0050)
ua=np.linspace(-1,1,77); vb_=np.linspace(0,1,9); pelat(k,'kabuto_alis__besi',Sa,ua,vb_,0.,.0018,lu,'c',.0011,'kabuto_alis__tepi')
def Sh(a,b):   # kelopak: menjorok ke depan dari tepi bawah
    t=np.asarray(a,float)*R_(94); b=np.asarray(b,float); t,b=np.broadcast_arrays(t,b); x=np.abs(t)*.118; p=Bs(t,tepiA(t),.0046,.0050); jl=.030*np.exp(-((x-.040)/.036)**4)+.013*np.exp(-(x/.012)**2)+.0008; d=u_(np.stack([.30*np.sin(t),-.16-.35*np.exp(-(x/.016)**2)+0*t,np.cos(t)*.95+.10],-1)); q=p+d*(jl*b)[...,None]; q[...,1]-=(.0065*np.clip(b,0,None)**2.2*np.exp(-((x-.050)/.040)**4)+.010*b*np.exp(-(x/.010)**2)); return q
lk=lambda p:np.broadcast_to([0,1.,.15],np.shape(p)); uh=np.linspace(-.80,.80,81); pelat(k,'kabuto_alis__besi',Sh,uh,np.linspace(0,1,7),0.,.0016,lk,'',.001); m=None
U_,V_=np.meshgrid(uh,np.linspace(0,1,7),indexing='ij'); q=Sh(U_,V_)-[0,.0006,0]; m=kisi(q); s=(m[1]*[0,1,0]).sum()<0; k.tambah('kabuto_alis__dalam',m if s else (m[0],-m[1],m[2][:,::-1]))
p=Sh(np.linspace(-.80,.80,240),np.ones(240)); pilin(k,'kabuto_alis__tepi',p,.0023,False,.0017,.0062)
# ---- kerah depan (menyatu dengan dagu) dan belakang (menyatu dengan batok) ----
def kerah(nm,t0,t1,o):
    def S(a,b):
        t=t0+(t1-t0)*np.asarray(a,float); b=np.asarray(b,float); t,b=np.broadcast_arrays(t,b); w=(np.cos(t)+1)/2; p=Bs(t,-.126+0*t,o); ct=np.cos(t); ke=.025+.009*np.clip(ct,0,1)+.011*np.clip(-ct,0,1); tr=.0095+.0425*np.clip(ct,0,1)**1.3+.0165*np.clip(-ct,0,1)**1.3; r=u_(p*[1,0,1]+[0,0,.004]); b=np.clip(b,0,None); g=b**1.12; q=p+r*(ke*(.10*b+.90*g))[...,None]; q[...,1]-=tr*(b**.86); return q
    aa=np.linspace(0,1,41); lk=lambda p:np.stack([p[...,0],0*p[...,1]+.06,p[...,2]],-1); pelat(k,nm+'__besi',S,aa,np.concatenate([np.linspace(0,.70,7),np.linspace(.70,1,4)[1:]]),0.,.0018,lk,'',.001); U_,V_=np.meshgrid(aa,np.linspace(0,1,8),indexing='ij'); q=S(U_,V_)-[0,.0005,0]; m=kisi(q); s=(m[1]*[0,-1,0]).sum()>0; k.tambah(nm+'__dalam',m if s else (m[0],-m[1],m[2][:,::-1]))
    p=S(np.linspace(0,1,200),np.ones(200))+[0,.0009,0]; pilin(k,nm+'__tepi',p,.0025,False,.0019,.0068); t=np.linspace(.05,.95,9); [paku(k,nm+'__tepi',S,[a],[.80],.0018,lk,.0034) for a in t]
    q=S(np.linspace(0,1,60),np.full(60,.66)); k.pipa(nm+'__tepi',renggang(q+[0,.0016,0],.004),.0008,False,5); return S
SD=kerah('kabuto_dagu',-R_(97),R_(97),.0012); SB=kerah('kabuto_batok',R_(93),R_(267),.0002)
[paku(k,'kabuto_dagu__tepi',lambda a,b:Bs(np.asarray(a),np.asarray(b),.0004),[s*R_(46)],[-.118],.0020,lu,.0030) for s in(1,-1)]
# ---- kait pengunci di kanan pemakai ----
c=Bs(np.array(-R_(72)),np.array(-.098),.0030); n=u_(Bs(np.array(-R_(72)),np.array(-.098),.01)-c); e1=u_(np.array([0,1.,0])-n*n[1]); e2=np.cross(n,e1); kepala(k,'kabuto_kait__tepi',c,n,.0052,.6,12); k.pipa('kabuto_kait__tepi',np.stack([c+n*.004,c+n*.006+e2*.010+e1*.004,c+n*.005+e2*.020+e1*.007,c+n*.001+e2*.026+e1*.006,c-n*.002+e2*.027+e1*.004]),.0021,False,7); k.bola('kabuto_kait__tepi',c+n*.0085+e2*.010+e1*.004,.0035)
# ---- lapik: linen berisi di dalam batok ----
tl=np.linspace(R_(80),R_(280),33); yl=np.concatenate([np.linspace(-.080,.066,14),np.linspace(.066,.1385,9)[1:]]); L=[]
for y in yl: t0=max(tb(min(y,.080)) if y<.080 else 0.,0)+R_(6)*(y<.080); L.append(t0+(2*np.pi-2*t0)*np.linspace(0,1,33))
L=np.array(L).T; Y2=np.broadcast_to(yl,L.shape); jh=.0020*np.abs(np.sin(L*9)); P_=Bs(L,Y2,-.0040); P2=Bs(L,Y2,-.0115+jh); 
for G_,sg in((P_,1),(P2,-1)): m=kisi(G_); s=(m[1]*lu(m[0])).sum()*sg>0; k.tambah('kabuto_lapik__wolgelap',m if s else (m[0],-m[1],m[2][:,::-1]))
k.pipa('kabuto_lapik__wolgelap',renggang((P_[0]+P2[0])/2,.005),.0040,False,6); k.pipa('kabuto_lapik__wolgelap',renggang((P_[-1]+P2[-1])/2,.005),.0040,False,6); k.pipa('kabuto_lapik__wolgelap',renggang((P_[:,0]+P2[:,0])/2,.005),.0040,False,6)
[print('NaN',n,i) for n,L in k.Z.items() for i,m in enumerate(L) if not np.isfinite(m[0]).all()]
# bayangan: selubung gelap di depan wajah, pengganti gelapnya bagian dalam helm
kb=Kaku(); tb_=np.linspace(-R_(78),R_(78),25); yb_=np.linspace(-.118,.045,15); Gt,Gy=np.meshgrid(tb_,yb_,indexing='ij'); m=kisi(Bs(Gt,Gy,-.0045)); kb.tambah('bayang__gelap',m if (m[1]*lu(m[0])).sum()>0 else (m[0],-m[1],m[2][:,::-1])); simpan('bayang',kb)
Z=simpan('helm',k)
# periksa: jarak ke kepala dan ke zirah di bawahnya
hd=trimesh.Trimesh(v,Fb,process=False); V=np.concatenate([m[0] for n,m in Z.items() if 'lapik' not in n]); T3=cKDTree(titik_permukaan(v,Fb[(v[Fb][:,:,1].min(1)>-.2)],.004)); print('jarak ke kepala mm',(T3.query(V[::7])[0].min()*1000).round(1))
V=np.concatenate([m[0] for n,m in Z.items() if n.split('__')[0] in('kabuto_dagu','kabuto_batok')]); V=V[V[:,1]<-.09]; d=hD(V); print('ke jaket mm',(d.min()*1000).round(1),V[d.argmin()].round(3))
bw=[m[:3] for f in('gorget','badan','punggung','bahu') for m in muat(f)[0].values()]; Bz=benda(bw,(-.20,-.30,-.20),(.20,-.10,.20),.0025); kr=np.concatenate([m[0] for n,m in Z.items()]); kr=kr[kr[:,1]<-.12]; d=Bz(kr); print('kerah helm ke zirah mm',(d.min()*1000).round(1),kr[d.argmin()].round(3),'yang tembus',(d<0).sum(),len(d))
