# rambut panjang sampai bahu dan ikat kepala lebar -> kepala.npy
from toolkit import *
K_=Kain(); K=Kaku(); q=np.load(SINI+'luar.npz'); lo,h=q['lo'],float(q['h'])
with antre():
    m=irisan(-.40,.16,('dT','no')); d,no=m.dT,m.no; ml,mh=m.g.lo,m.g.h; g=Grid([-.165,-.315,-.215],[.165,.158,.130],.003); X,Y,Z=g.X,g.Y,g.Z; G=np.stack([X,Y,Z],-1); dT=sampel(d,ml,mh,G).astype(F4); no=sampel(no,ml,mh,G,0.).astype(F4); bj=(sampel(np.minimum(q['zr'],q['jk']),lo,h,G)-.0030).astype(F4); aX=np.abs(X); aa=np.abs(np.arctan2(X,Z+.01))
    U=np.minimum(dT,bj); hu=np.minimum(g.S(g.tutup(U,.055,.006,2,True),.008),U+.002); cap=np.minimum(g.S(g.tutup(dT,.014,.004,2,True),.005),dT+.001); w=ss((.02-Y)/.06); H=cap*(1-w)+hu*w
    fi=np.arctan2(X,-(Z-.02)); hl=.0016*np.abs(np.sin(fi*17+1.6*no+Y*7))+.0010*np.abs(np.sin(fi*41+no)); hr=H-.0030-.0070*ss((.10-Y)/.10)-hl
    gr=np.interp(aa,[0,.45,.85,1.05,1.22,1.38,np.pi],[.066,.064,.054,.034,.002,-.40,-.40]).astype(F4); UJ=-.285+.012*np.sin(fi*6+no); dep=np.where(Y<.0,np.interp(Y,[-.20,-.08,0.],[-.052,-.030,-.004])*0+(Z-np.interp(Y,[-.24,-.13,-.05,0.],[-.045,-.018,.006,.020])),-.05)
    tm=mx(gr-Y,UJ-Y,dep.astype(F4),np.where(Y<-.02,aX-np.interp(Y,[-.285,-.20,-.10,-.02],[.082,.090,.088,.110])-.006*np.sin(Y*40),-.05).astype(F4)); hr=np.minimum(hr,U-.0016).astype(F4); K_.buat(g,'rambut__rambut',mx(hr,-(hr+.0110),g.S(tm.astype(F4),.003)),16000)
    # ================= ikat kepala: pita kain miring, puncak kepala tetap terbuka =================
    bw=np.where(tm<.004,hr,cap); bw=np.minimum(bw,cap-.0008); bg=g.S(g.tutup(bw.astype(F4),.050,.006,2,True),.006); bg=np.minimum(bg,bw-.0008); v=(Y-(.046+.26*Z+.16*X))/.027; an=np.arctan2(X,Z+.01); tb=.0026+.0052*np.sqrt(np.clip(1-v**2,0,1))+.0016*np.abs(np.sin((v*1.7+.25*np.sin(an*2)+.1*np.sin(an*5))*np.pi)); ik=g.S((bg-tb).astype(F4),.0015)
    K_.buat(g,'ikat__kain_kepala',mx(ik,-(ik+.0070),np.abs(v)*.027-.027),9000,lambda c:np.stack([np.arctan2(c[:,0],c[:,2]+.01)/(2*np.pi)*10,-(c[:,1]-(.046+.26*c[:,2]+.16*c[:,0]))/.060+.5],1),10)
Fk=np.minimum(ik,.2)
# ujung kain yang tegak di atas dahi, sedikit ke kanan pemakai, dan simpulnya
a0=-W(16); C=np.array([0,.0,-.01]); y0=.046+.26*.10+.16*(-.028); r0=float(radius(Fk,g.lo,g.h,np.array([0,y0,-.01]),np.array([np.sin(a0),0,np.cos(a0)]),.16)); B0=np.array([r0*np.sin(a0),y0,-.01+r0*np.cos(a0)]); nn=np.array([np.sin(a0),0,np.cos(a0)]); tn=np.cross([0,1.,0],nn); K.bola('ikat__kain_simpul',B0+nn*.001,.0125,(1.25,1.0,.70),2)
for sg,le,mi in((1,.062,.30),(-1,.050,-.42)):
    def Sf(a,v,sg=sg,le=le,mi=mi): b=.010+.024*v; r=(np.asarray(a)*b*(1-.15*v))[...,None]; y=le*v+.010*(1-np.abs(np.sin(np.asarray(a)*np.pi*1.5)))*v; o=.004+.0055*np.sin(np.asarray(a)*np.pi*2.4+sg)*(.3+v)-.012*v**2; return B0+r*tn+np.asarray(mi*le*v)[...,None]*tn+y[...,None]*np.array([0,1.,0])+np.asarray(o)[...,None]*nn
    K.lembar('ikat__kain_simpul',Sf,np.linspace(-1,1,25),np.linspace(0,1,13),0.,.0013,lambda Q:0*Q+nn)
o=K_.o; [o.__setitem__(n,m[:3]) for n,m in K.hasil().items()]; o={n:(m if n.endswith('__kain_kepala') else m[:3]) for n,m in o.items()}; simpan('kepala.npy',o); jumlah(o)
