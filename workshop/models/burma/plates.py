# selendang pinggang, lempeng depan dan belakang, kerah awan, kalung pangkat, dan dha -> pelat.npy
from toolkit import *
import cv2
K=Kaku(); KS=Kain(); q=np.load(SINI+'luar.npz'); lo,h=q['lo'],float(q['h']); CZ=-.012; ur=lambda v:np.asarray(v,float); luar=lambda Q:(Q-[0,0,CZ])*[1,0,1]
FB=np.minimum(q['jp'],q['bd'])      # badan tanpa lengan
# ================= selendang merah muda di pinggang, simpul di depan =================
g=Grid([-.25,-.68,-.25],[.25,-.50,.25],.0032); G=np.stack([g.X,g.Y,g.Z],-1); f_=sampel(FB,lo,h,G).astype(F4); hl=np.minimum(g.S(g.tutup(f_,.080,.006,2,True),.006),f_-.0016); an=np.arctan2(g.X,g.Z-CZ); YS=-.588; v=(g.Y-YS)/.036; tb=.0024+.0040*np.sqrt(np.clip(1-v**2,0,1))+.0016*np.abs(np.sin((v*1.8+.25*np.sin(an*2+1)+.12*np.sin(an*5))*np.pi)); sl=g.S((hl-tb).astype(F4),.0015); KS.buat(g,'selempang__selendang',mx(sl,-(sl+.0068),np.abs(v)*.036-.036),6500,lambda c:np.stack([np.arctan2(c[:,0],c[:,2]-CZ)/(2*np.pi)*6,-c[:,1]/.12],1),6)
from scipy.interpolate import RegularGridInterpolator as RG
def muka(Fl,l0,h0,xs,ys,arah=1.,hal=1.5): Xg,Yg=np.meshgrid(xs,ys,indexing='ij'); o=np.stack([Xg,Yg,0*Xg],-1).reshape(-1,3); r=radius(Fl,l0,h0,o,np.broadcast_to([0,0,arah],o.shape),.36).reshape(Xg.shape); r=N.gaussian_filter(np.where(np.isfinite(r),r,0),hal,mode='nearest'); f=RG((xs,ys),r,bounds_error=False,fill_value=None); return lambda c:np.stack([c[...,0],c[...,1],arah*(f(c[...,:2]).reshape(c.shape[:-1])+c[...,2])],-1)
xs=np.linspace(-.14,.14,57); FD=muka(FB,lo,h,xs,np.linspace(-.80,-.52,57),1.,2.); PS=muka(np.minimum(sl,.2),g.lo,g.h,np.linspace(-.06,.06,25),np.linspace(YS-.03,YS+.03,13))
p0=PS(np.array([.0,YS,.0])); print('simpul',p0.round(3))
for sg,L in((-1,.60),(1,.55)):
    def Uj(a,v,sg=sg,L=L): a,v=np.broadcast_arrays(ur(a),ur(v)); vv=np.clip(v,0,1); y=YS-.004-L*v; x=sg*(.012+.040*vv**.8)+a*(.012+.030*vv**.6); b=FD(np.stack([x,np.maximum(y,-.765),0*x],-1)); z0=np.maximum(b[...,2]+.0060+.0055*ss((vv-.10)/.15),p0[2]*(1-ss(vv/.12))+.0); return np.stack([x,y,z0+.0060*np.sin(a*np.pi*1.6+sg)*np.clip(vv*3,.1,1)+.004*(sg>0)],-1)
    K.lembar('selempang__selendang',Uj,np.linspace(-1,1,21),np.linspace(0,1,49),0.,.0020,lambda Q:0*Q+[0,0,1.],uv=lambda a,v:np.stack([ur(a)*.35+.5,ur(v)*5],-1))
n0=p0+[0,0,.004]; K.bola('selempang__sutra',n0,.0165,(1.05,1.25,.75),3)
for sg in(-1,1):
    e=np.linspace(0,2*np.pi,25)[:-1]; K.pipa('selempang__sutra',n0+np.stack([sg*(.034-.030*np.cos(e)),-.006+.017*np.sin(e)-.008*(1-np.cos(e))/2,.002+.006*np.sin(e)],1),.0062,True,ns=9)
# ================= lempeng berbentuk awan: kontur dua dimensi yang ditempel mengikuti badan =================
def sdf2(Ps,x0,x1,y0,y1,px=.0008):      # jarak bertanda dari gabungan poligon (negatif di dalam)
    W,H=int((x1-x0)/px),int((y1-y0)/px); im=np.zeros((H,W),np.uint8)
    for p in Ps: cv2.fillPoly(im,[np.int32(np.stack([(p[:,0]-x0)/px,(p[:,1]-y0)/px],1))],255)
    d=(cv2.distanceTransform(255-im,cv2.DIST_L2,5)-cv2.distanceTransform(im,cv2.DIST_L2,5))*px; f=RG((y0+(np.arange(H)+.5)*px,x0+(np.arange(W)+.5)*px),d,bounds_error=False,fill_value=.05); return lambda X,Y:f(np.stack([Y,X],-1)).astype(F4)
def awan(w,t,b,nl,runcing=0.):      # pita awan: tepi atas rata bergelombang, tepi bawah berlekuk
    u=np.linspace(-1,1,161); dn=-b*np.sqrt(np.clip(1-np.abs(u)**2.4,0,1))-.0075*np.abs(np.sin((u+1)*nl*np.pi/2))*(1-u**6)-runcing*np.exp(-(u/.16)**2); up=t*(1-u**8)-.004*np.cos(u*np.pi*2)-.0045*np.abs(np.sin((u+1)*2.5*np.pi)); return np.concatenate([np.stack([u*w,up],1),np.stack([u*w,dn],1)[::-1]])
def kait(sg,H,w):      # kait berbentuk S yang menggulung keluar
    c=Cs(np.linspace(0,1,6),np.array([[.030,.0],[.036,.32*H],[.040,.62*H],[.056,.92*H],[.080,.90*H],[.080,.68*H]])*[1,1])(np.linspace(0,1,60)); t=np.gradient(c,axis=0); t/=np.linalg.norm(t,axis=1,keepdims=True); n=np.stack([-t[:,1],t[:,0]],1); r=np.interp(np.linspace(0,1,60),[0,.4,.75,.95,1],[w*1.35,w,w*.85,w*.62,w*.3])[:,None]; P_=np.concatenate([c+n*r,(c-n*r)[::-1]]); P_[:,0]*=sg; return P_
def lempeng(nm,yc,sk,arah,Fl,l0,h0,HK):
    g=Grid([-.125,yc-.135*sk,.0 if arah>0 else -.26],[.125,yc+.03+HK+.02,.28 if arah>0 else -.0],.0026); X,Y,Z=g.X,g.Y,g.Z; f_=sampel(Fl,l0,h0,np.stack([X,Y,Z],-1)).astype(F4); f_=np.minimum(g.S(g.tutup(f_,.060,.006,2,True),.006),f_-.0008); y=Y-yc
    T=[([awan(.088*sk,.016,.034*sk,5),kait(1,HK,.0185*sk),kait(-1,HK,.0185*sk)],.0060),([awan(.080*sk,.004,.066*sk,5)],.0036),([awan(.060*sk,-.030,.100*sk,3,.014)],.0012)]
    uv=lambda c:np.stack([c[:,0]/.10,-c[:,1]/.10],1)
    for Ps,z in T:
        s=sdf2(Ps,-.125,.125,-.15,HK+.06)(X,y); t=np.clip(-s/.005,0,1)**.5*.0022; KS.buat(g,nm+'__tepi_hijau',mx(f_-(z+.0010),-(f_-(z-.0040 if z<.002 else z-.0052)),s),2000); KS.buat(g,nm+'__payet',mx(f_-(z+.0016+t),-(f_-(z-.0006)),s+.0055),2200,uv)
FJ=np.minimum(q['jp'],q['bd'])
lempeng('lempeng',-.425,.92,1,FJ,lo,h,.088); lempeng('lempeng',-.440,1.08,-1,FJ,lo,h,.120)
# tali merah lempeng: melingkar badan di atas selendang
al=np.linspace(-np.pi,np.pi,145)[:-1]; dr=np.stack([np.sin(al),0*al,np.cos(al)],-1)
for dy in(-.004,.004):
    y=-.452+dy; r=radius(FJ,lo,h,np.stack([0*al,y+0*al,0*al+CZ],-1),dr,.30); r=np.maximum(r,N.gaussian_filter1d(N.maximum_filter1d(r,5,mode='wrap'),2.,mode='wrap')); K.pipa('lempeng__permata',np.stack([(r+.0022)*np.sin(al),y+0*al,CZ+(r+.0022)*np.cos(al)],1),.0030,True,ns=6)
# ================= kerah awan tiga tingkat =================
g=Grid([-.262,-.40,-.22],[.262,-.075,.23],.0030); X,Y,Z=g.X,g.Y,g.Z; G=np.stack([X,Y,Z],-1); ft=sampel(np.minimum(np.minimum(q['jp'],q['bd']),q['jb']),lo,h,G).astype(F4); fc=np.minimum(g.S(g.tutup(ft,.120,.008,2,True),.009),ft-.0010).astype(F4); aX=np.abs(X); a=np.arctan2(aX,Z+.018).astype(F4)
D=np.sqrt((aX*np.interp(a,[0,1.57,3.14],[1.,.86,1.]))**2+((Y+.128)*.95)**2+(Z+.018)**2*np.interp(a,[0,1.2,1.57,1.9,3.14],[.60,.8,1.,.8,.60])).astype(F4); leher=(Y-(-.128+.13*np.clip(-Z,-.05,.06))).astype(F4); bel=np.where(Z>0,.0022-aX,-.05).astype(F4)
Rm=np.interp(a,[0,.35,.9,1.57,2.3,2.85,3.14],[.182,.170,.172,.196,.180,.178,.192]).astype(F4); uvk=lambda c:np.stack([np.arctan2(c[:,0],c[:,2]+.018)/(2*np.pi)*8,np.sqrt(c[:,0]**2+((c[:,1]+.128)*.95)**2+(c[:,2]+.018)**2)/.12],1)
for i,(kr,z) in enumerate(((1.,.0030),(.79,.0066),(.58,.0102))):
    nl=9-i*2; e=(D-Rm*kr-.0105*np.abs(np.sin(a*nl+1.57))-.012*np.exp(-(a/.09)**2)).astype(F4)
    KS.buat(g,'kerah__tepi_hijau',mx(fc-(z+.0008),-(fc-(z-.0042 if i==0 else z-.0050)),e,leher,bel,aX-.255),4800); s=np.clip(-(e+.0055)/.006,0,1)**.5*.0018; KS.buat(g,'kerah__payet',mx(fc-(z+.0014+s),-(fc-(z-.0006)),e+.0058,leher+.004,bel+.0030),6000,uvk,8)
Fk=np.minimum(fc-.0125,.2); lk,hk=g.lo,g.h
# lidah api yang berdiri di bahu, tiga di tiap sisi
def lidah(nm,B0,ax,up,L,w,kr,tb=.0034):
    n=u_(np.cross(ax,up)); up=np.cross(n,ax); c=lambda v:B0+(v*L)[...,None]*ax+(kr*np.sin(np.pi*v*.8)-kr*1.4*v**3)[...,None]*up; lw=lambda v:np.interp(v,[-.2,0,.2,.45,.7,.88,1],[w*.9,w,w*.96,w*.70,w*.40,w*.16,.0006])
    for s,d,m_ in((1.,0.,'tepi_hijau'),(.74,tb*.55,'payet')):
        for ds in((1,-1) if m_=='payet' else (0,)):
            Sf=lambda u,v,s=s,ds=ds:(lambda u,v:c(v*(s if s==1. else .90)+(0 if s==1. else .02))+(u*lw(v*(1 if s==1. else .97))*s)[...,None]*up+(ds*d*np.ones_like(u))[...,None]*n)(*np.broadcast_arrays(ur(u),ur(v))); K.lembar(nm+'__'+m_,Sf,np.linspace(-1,1,9),np.linspace(0,1,25),0.,tb if m_=='tepi_hijau' else tb*.8,lambda Q,ds=ds:0*Q+n*(ds or 1),**({'uv':lambda u,v:np.stack([ur(u)*.2+.3,ur(v)*.9],-1)} if m_=='payet' else {}))
for sg in(1,-1):
    for x,z,L,w,t in((.108,-.030,.105,.021,.35),(.150,-.034,.125,.024,.62),(.192,-.036,.150,.027,.90)):
        o_=np.array([[sg*x,-.36,z]]); y=-.36+float(radius(Fk,lk,hk,o_,np.array([[0,1.,0]]),.32)[0]); d_=u_(np.array([sg*np.sin(t),np.cos(t),-.22])); lidah('kerah',np.array([sg*x,y-.007,z]),d_,u_(np.array([-sg*np.cos(t),np.sin(t),0])),L,w,.016)
yb=radius(Fk,lk,hk,np.array([[0,-.175,-.05]]),np.array([[0,0,-1.]]),.25)[0]; lidah('kerah',np.array([0,-.205,-.05-yb+.004]),u_(np.array([0,1.,-.10])),np.array([0,0,-1.]),.105,.020,.010)      # jambul di belakang leher
# ================= salwe: lima belas rantai emas dari bahu kiri ke pinggul kanan =================
KL=KS.o
Fa=sampel; TP=np.concatenate([titik_permukaan(np.asarray(m[0]),np.asarray(m[2]),.003) for n,m in list(KL.items()) if n.startswith(('kerah','lempeng','selempang'))]); kt=cKDTree(TP)
nn=u_(np.array([-.66,.62,.06])); O=np.array([.0,-.415,CZ]); e1=u_(np.array([-.62,-.66,0])-nn*(np.array([-.62,-.66,0])@nn)); e2=np.cross(nn,e1); al=np.linspace(0,2*np.pi,181)[:-1]; NS=15; RR=[]
g2=Grid([-.27,-.80,-.27],[.27,-.08,.28],.005); G2=np.stack([g2.X,g2.Y,g2.Z],-1); f2_=np.minimum(sampel(FJ,lo,h,G2),kt.query(G2.reshape(-1,3),distance_upper_bound=.03)[0].reshape(g2.n).clip(0,.03)-.0015).astype(F4)
for i in range(NS):
    of=(i-(NS-1)/2)*.0025; dr=np.cos(al)[:,None]*e1+np.sin(al)[:,None]*e2; RR.append(radius(f2_,g2.lo,g2.h,O+nn*of+0*dr,dr,.42))
RR=np.array(RR); RR=np.where(np.isfinite(RR),RR,0); r=N.maximum_filter(RR,(15,5),mode=('nearest','wrap')).max(0)
v2=O+r[:,None]*(np.cos(al)[:,None]*e1+np.sin(al)[:,None]*e2)      # lilitan kencang: selubung cembung di bidangnya
from scipy.spatial import ConvexHull
xy=np.stack([r*np.cos(al),r*np.sin(al)],1); H_=xy[ConvexHull(xy).vertices]; H_=np.vstack([H_,H_[:1]]); th=np.unwrap(np.arctan2(H_[:,1],H_[:,0])); 
def rh(t):      # jari-jari selubung pada sudut t
    d=np.stack([np.cos(t),np.sin(t)],-1); A,B=H_[:-1],H_[1:]; E=B-A; den=d[...,0,None]*E[:,1]-d[...,1,None]*E[:,0]; s=(A[:,0]*E[:,1]-A[:,1]*E[:,0])/np.where(np.abs(den)<1e-9,1e-9,den); w=(A[:,0]*d[...,1,None]-A[:,1]*d[...,0,None])/np.where(np.abs(den)<1e-9,1e-9,den); ok=(s>0)&(w>=-1e-6)&(w<=1+1e-6); return np.where(ok,s,0).max(-1)
rr=.45*rh(al)+.55*np.maximum(r,0); rr=np.maximum(rr,N.gaussian_filter1d(np.maximum(rr,r),2.,mode='wrap')); rr=np.maximum(rr,r)+.0024
print('salwe keliling cm',round(float(np.linalg.norm(np.diff(np.vstack([rr[:,None]*np.stack([np.cos(al),np.sin(al)],1)]*1),axis=0),axis=1).sum()*100)))
P_=lambda t,of,o=0.:O+nn*of+((np.interp(t,al,rr,period=2*np.pi)+o)[...,None] if np.ndim(t) else (np.interp(t,al,rr,period=2*np.pi)+o))*(np.multiply.outer(np.cos(t),e1)+np.multiply.outer(np.sin(t),e2))
for i in range(NS): K.pipa('salwe__rantai',P_(al[::3],(i-(NS-1)/2)*.0025),.00140,True,ns=4)
for k,t in enumerate((np.pi*.5,np.pi*1.5,np.pi*.0,np.pi)):
    c=P_(t,0.,.0030); d=np.cos(t)*e1+np.sin(t)*e2; M=np.stack([nn,d,np.cross(nn,d)],1); s=1.15 if k<2 else 1.; bubut(K,'salwe__emas',np.array([-.0045,0,.003,.005,.0052]),np.array([.0230,.0235,.0210,.0130,.001])*s,24,M,c)
    for j in range(8): b=j*np.pi/4; K.bola('salwe__permata',c+(M[:,0]*np.cos(b)+M[:,2]*np.sin(b))*.0155*s+d*.0042,.0036,(1,1,1),1)
    K.bola('salwe__permata_hijau',c+d*.0055,.0058,(1,1,1),2)
# ================= dha: pedang bermata satu, terselip di selendang sisi kiri =================
A=np.array([.0,0,0]); ta=W(62); r_=float(radius(np.minimum(sl,.2),np.array([-.25,-.68,-.25]),.0032,np.array([[0,YS,CZ]]),np.array([[np.sin(ta),0,np.cos(ta)]]),.30)[0]); A=np.array([np.sin(ta)*(r_+.0175),YS+.012,CZ+np.cos(ta)*(r_+.0175)]); dn=u_(np.array([.20,-.72,-.66])); kl_=u_(np.array([np.sin(ta),0,np.cos(ta)])-dn*(dn@np.array([np.sin(ta),0,np.cos(ta)]))); M=np.stack([np.cross(-dn,kl_),-dn,kl_],1); lk_=lambda y:-.030*(ur(y)/.6)**2; ke=lambda c:A+(np.asarray(c,float)+np.stack([lk_(np.asarray(c,float)[...,1]),0*np.asarray(c,float)[...,1],0*np.asarray(c,float)[...,1]],-1))@M.T
bl=lambda nm,y,w,t,pg=2.4,nn=16:balok(K,nm,ur(y),w,t,pg,0.,0.,nn=nn,ke=ke); y=np.linspace(-.585,.055,34); bl('pedang__sarung_kulit',y,np.interp(y,[-.585,-.57,.055],[.0190,.0210,.0170]),np.interp(y,[-.585,-.57,.055],[.0085,.0095,.0100])); an_=np.linspace(0,2*np.pi,21)[:-1]; cc=lambda yy,w,t:np.stack([w*np.sign(np.cos(an_))*np.abs(np.cos(an_))**.83,0*an_+yy,t*np.sign(np.sin(an_))*np.abs(np.sin(an_))**.83],1)
for yy in np.linspace(-.56,-.075,20): K.pipa('pedang__lilit_hitam',ke(cc(yy,np.interp(yy,[-.57,.055],[.0212,.0172]),np.interp(yy,[-.57,.055],[.0098,.0102]))),.0011,True,ns=5)
for yy in np.linspace(-.052,-.020,6): K.pipa('pedang__tali_hijau',ke(cc(yy,.0195,.0122)),.0030,True,ns=7)
bl('pedang__perak',np.linspace(.030,.058,5),[.0182]*5,[.0112]*5); y=np.linspace(.058,.300,18); bl('pedang__gading',y,np.interp(y,[.058,.18,.30],[.0125,.0120,.0135]),np.interp(y,[.058,.18,.30],[.0100,.0100,.0115]),2.1); bl('pedang__perak',np.linspace(.056,.084,4),[.0138,.0138,.0134,.0130],[.0112]*4,2.1); bl('pedang__perak',np.linspace(.270,.302,5),[.0142,.0142,.0144,.0148,.0148],[.0125]*5,2.1)
y=np.linspace(.302,.340,9); bl('pedang__perak',y,np.interp(y,[.302,.310,.322,.334,.340],[.0150,.0175,.0140,.0050,.0008]),np.interp(y,[.302,.310,.322,.334,.340],[.0130,.0155,.0125,.0050,.0008]),2.1)
c=Cs([0,.3,.6,1],np.array([[.0,-.036,.0135],[.030,-.085,.016],[.022,-.150,.016],[.002,-.200,.0135]]))(np.linspace(0,1,30)); K.pipa('pedang__tali_hijau',ke(c),.0030,ns=7); K.bola('pedang__tali_hijau',ke(np.array([.002,-.205,.0145])),.0085,(1,1.2,.9),2)
o={n:(m if n.endswith(('__payet','__selendang')) else m[:3]) for n,m in K.hasil().items()}
for n,m in KS.o.items():
    m=m if n.endswith(('__payet','__selendang')) else m[:3]; o[n]=sambung([o[n],m]) if n in o else m
simpan('pelat.npy',o); jumlah(o)
