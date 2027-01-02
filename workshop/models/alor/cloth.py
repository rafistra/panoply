# cawat bergaris, sabuk rotan lebar, dan rambut yang ditarik ke atas -> kain.npy, luar.npz
from toolkit import *
K_=Kain(); buat=K_.buat; K=Kaku()
with antre():
    m=irisan(-.10,.16,('dT','no')); g0=m.g; d=m.dT; k0=np.minimum(g0.S(g0.tutup(d,.012,.004,2,True),.004),d+.001).astype(F4); g=Grid([-.112,-.090,-.140],[.112,.160,.122],.002); T_=lambda q:N.map_coordinates(q,np.stack([(g.X-g0.lo[0])/.004,(g.Y-g0.lo[1])/.004,(g.Z-g0.lo[2])/.004]),order=1,mode='nearest').astype(F4); kh,no=T_(k0),T_(m.no); X,Y,Z=g.X,g.Y,g.Z; aa=np.abs(np.arctan2(X,Z+.01))
    # rambut ditarik ke simpul di puncak belakang: alurnya memusat ke sana
    garis=np.interp(aa,[0,.45,.85,1.05,1.25,1.38,1.50,1.75,1.95,2.15,2.45,np.pi],[.066,.064,.054,.034,.018,.018,.034,.036,.016,-.020,-.046,-.056]).astype(F4); t=Y-garis+.0008*no; fi=np.arctan2(X,(Z+.055)*.85+(Y-.11)*-.5); hl=.0011*np.abs(np.sin(fi*21+.8*no))*ss(t/.008); kr=kh-.0010-.0044*ss(t/.012)+hl; buat(g,'rambut__rambut',mx(kr,-(kr+.0056),-t),12000)
    # cawat
    m=irisan(-1.24,-.05); g=m.g; X,Y,Z,dT,no=m.X,m.Y,m.Z,m.dT,m.no; aX=np.abs(X); ang=np.arctan2(X,Z+.01); hp=np.minimum(g.S(g.tutup(dT,.035,.004,2,True),.005),dT+.004)
    lb=np.interp(Y,[-.845,-.80,-.74,-.655],[.024,.038,.072,.120]).astype(F4); cw=hp-.0068-.0014*np.sin(X*140+2*np.sin(Y*30))*ss((-.68-Y)/.05)-.0010*no; pt=np.abs(Y+.705)-.032-.006*np.sin(ang*2+1); gl=hp-.0062-.0050*np.sqrt(np.clip(1-((Y+.705)/.034)**2,0,1))-.0018*np.abs(np.sin(Y*190+1.5*np.sin(ang*3))); buat(g,'cawat__kain_cawat',mx(np.where(pt<0,gl,cw),-(cw+.0062),mn(pt,mx(aX-lb,Y+.68)),-.850-Y),9000)
    # sabuk rotan selebar 18 cm, melingkar di pinggang di atas cawat
    U=np.minimum(dT,np.where(pt<.002,gl,.2)); sb=g.S(g.tutup(U.astype(F4),.150,.010,2,True),.010); sb=np.minimum(sb,U+.001)-.0050; v=(Y+.565)/.090; tpk=.0034*ss((np.cos(ang-2.6)-.55)/.02); bt=sb-tpk-.0016*np.exp(-((np.abs(v)-.93)/.07)**2); buat(g,'sabuk__sabuk',mx(bt,-(sb+.0050),np.abs(v)-1),9000,lambda c:np.stack([np.arctan2(c[:,0],c[:,2]+.01)/(2*np.pi)*4,.5-(c[:,1]+.565)/.180],1),4)
    np.savez(SINI+'luar.npz',hp=np.minimum(np.where(pt<.004,gl,hp),.2).astype(F4),sb=np.minimum(np.where(np.abs(v)<1.02,bt,.2),.2).astype(F4),dT=np.minimum(dT,.2).astype(F4),d=np.minimum(np.minimum(dT,m.dA),.2).astype(F4),lo=g.lo,h=g.h)
q=np.load(SINI+'luar.npz'); lo,h=q['lo'],float(q['h']); FG=np.minimum(q['hp'],q['dT'])-.0060
# ================= ujung cawat yang menjuntai di depan, berumbai =================
le=.360; w0=.075; YP=np.linspace(-.690,-.690-le,30); Zm=np.array([max(float(radius(FG,lo,h,np.array([x,y,-.03]),np.array([0,0,1.]),.32)) for x in(-.07,-.03,.03,.07)) for y in YP]); k0=3; Zm[k0:]=np.maximum(np.maximum.accumulate(Zm[k0:]),Zm[k0]-.010); Zm=N.gaussian_filter1d(Zm,1.2,mode='nearest'); zf=lambda y:np.interp(-np.asarray(y),-YP,Zm)
def Sl(a,v): a,v=np.broadcast_arrays(np.asarray(a,float),np.asarray(v,float)); y=-.690-le*v; w=w0*(.86+.14*ss(v/.3)); return np.stack([a*w,y,-.03+zf(y)+.0050+.0042*np.cos(a*np.pi*3)*np.clip(v*4,.2,1)-.020*a**2*(1-v)+.004*v],-1)
K.lembar('cawat__kain_lidah',Sl,np.linspace(-1,1,41),np.linspace(0,1,37),0.,.0018,lambda Q:0*Q+[0,0,1.],uv=lambda a,v:np.stack([a*.5+.5,v],-1)); rng=np.random.default_rng(3)
for a in np.linspace(-.97,.97,38): p=Sl(a,1.)+[0,.004,.0008]; K.pipa('cawat__rumbai',p+np.array([[0,0,0],[rng.normal()*.001,-.022,.001],[rng.normal()*.003,-.048-.006*rng.uniform(),.001]]),[.0014,.0013,.0008],ns=4)
for n,m_ in K.hasil().items(): K_.o[n]=m_[:4] if n.endswith('__kain_lidah') else m_[:3]
simpan('kain.npy',K_.o); jumlah(K_.o)
