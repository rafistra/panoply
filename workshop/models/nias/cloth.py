# kain: cawat tenun (lilitan pinggang, lidah depan dan belakang), jaket hitam berlengan panjang yang terbuka di depan -> kain.npy, luar_atas.npz
from toolkit import *
K=Kain(); LJ=lambda y:np.interp(-y,[.10,.16,.24,.34,.46,.58,.70],[.052,.058,.070,.082,.090,.096,.104])      # setengah lebar bukaan jaket
with antre():
    m=irisan(-1.12,.02); g=m.g; X,Y,Z,dT,dA,no=m.X,m.Y,m.Z,m.dT,m.dA,m.no; del m; aX=np.abs(X); ang=np.arctan2(X,Z+.01)
    # ================= cawat: kain melewati selangkangan dan lilitan di pinggang =================
    ct=g.S(np.minimum(g.S(g.tutup(dT,.020,.004,2,True),.005),dT+.002),.003)-.0042-.0010*np.sin(aX*160+Y*70+no); kak=-.868+.235*np.clip(aX/.165,0,1)**.62; K.buat(g,'cawat__kain_merah',mx(ct,-(ct+.0055),kak-Y,Y+.590).astype(F4),4200)
    pl=g.S(g.tutup(np.maximum(dT,np.abs(Y+.62)-.10),.09,.008,2,True),.008); lt=pl-.0050-.0065*np.sqrt(np.clip(1-((Y+.603)/.040)**2,0,1))-.0016*np.sin((Y+.02*np.sin(ang*2+.6))*2*np.pi/.0155+.7*no); K.buat(g,'cawat__kain_merah',mx(lt,-(pl+.0010),np.abs(Y+.603)-.039).astype(F4),6500)
    np.savez(SINI+'luar_pinggang.npz',lt=np.where(np.abs(Y+.603)<.039,lt,ct).astype(F4),dT=dT.astype(F4),lo=g.lo,h=g.h)
    # ================= jaket =================
    KB=-.690; f1=u_(P['elbow']-P['shoulder']); f2=u_(P['hand']-P['elbow']); L2=np.linalg.norm(P['hand']-P['elbow']); d1=np.maximum(dT,Y+.106); bas=g.S(g.tutup(d1,.070,.005,2,True),.010)
    s2=(aX-P['elbow'][0])*f2[0]+(Y-P['elbow'][1])*f2[1]+(Z-P['elbow'][2])*f2[2]; kr=np.exp(-((s2-.0)/.05)**2)*.0024*np.sin(s2*2*np.pi/.024+no)+np.exp(-((s2-.17)/.05)**2)*.0014*np.sin(s2*2*np.pi/.020+no)
    bdn=(bas-.0050-.006*np.clip((-.50-Y)/.20,0,1)-.0016*np.sin(ang*12+1.3*no)*ss((-.40-Y)/.10)).astype(F4); bdn=np.minimum(bdn,g.S(np.where(np.abs(Y+.603)<.050,lt,.2).astype(F4),.006)-.0045).astype(F4); lg=np.where(aX>.10,g.S(g.tutup(dA,.030,.004,2,True),.005)-.0052-.0030*ss((.18-s2)/.2)-kr,.2).astype(F4); bd2=np.where((Y<-.38)&(aX>.10),np.maximum(bdn,.004-lg),bdn); ba=np.minimum(bd2,lg); jk=np.minimum(g.S(ba,.004),ba+.002); jk=np.minimum(jk,g.S(np.where(Y>-.40,np.minimum(d1,dA),.2).astype(F4),.003)-.0040).astype(F4); del ba,bd2,bas; gc.collect()
    uj=np.where(aX>.12,s2-(L2-.022),-.2); sel=np.where((lg<bdn-.001)&(aX>.12),uj,-.2); blk=Y-(-.118-.10*np.clip(Z,-.08,.05)); bk=np.where(Z>-.005,LJ(Y)-aX,-.2); bts=np.maximum.reduce([blk,sel,KB-Y,bk])
    K.buat(g,'jaket__kain_hitam',mx(jk,-(jk+.0055),bts),12500)
    e=np.where((Z>-.005),np.abs(bk+.0075)-.0075,.2); e=np.minimum(e,np.abs(blk+.0075)-.0075); K.buat(g,'jaket__kain_merah',mx(jk-.0018,-(jk+.0070),np.maximum(e,bts-.0014)),3400)
    # pita bermotif di ujung lengan: uv keliling lengan
    p0=P['elbow']; e1=u_(np.array([1.,0,0])-f2*f2[0]); e2=np.cross(f2,e1); LP=.062
    def fu(v): q=(v*[1,1,1]-p0*[1,1,1]) if 0 else np.stack([np.abs(v[:,0]),v[:,1],v[:,2]],1)-p0; a=np.arctan2(q@e2,q@e1); return np.stack([(a/(2*np.pi)+.5)*3,1-np.clip(((q@f2)-(L2-.022-LP))/LP,0,1)],1)
    sl=mx(lg-.0018,-(lg+.0070),-(uj+LP),uj-.0012,.14-aX); K.buat(g,'jaket__pinggir',sl,2600,fu,3.)
    np.savez(SINI+'luar_atas.npz',jk=jk,bdn=bdn,lg=lg,lo=g.lo,h=g.h)
    zd=lambda F,x,y,s:None
    lo=g.lo; h=g.h; G0=np.minimum(np.where(np.abs(Y+.603)<.039,lt,.2),dT-.004).astype(F4)
# ================= lidah kain: tergantung dari lilitan, berlipat, dengan tenun bermotif =================
KK=Kaku(); trap=RG if 'RG' in globals() else None
def lidah(sg,y0,y1,w0,w1,lipat,nm,z_lebih=.004,fase=0.,x0=0.,awal=.35):
    ys=np.linspace(y0,y1,46); us=np.linspace(-1,1,61); zz=np.zeros((61,46)); wd=w0+(w1-w0)*((y0-ys)/(y0-y1))**.8
    for j,y in enumerate(ys):
        x=us*wd[j]+x0; t=np.linspace(.0,.30,150)*sg; p=np.stack([np.repeat(x[:,None],150,1),np.full((61,150),y),np.repeat(t[None],61,0)],-1); d=sampel(G0,lo,h,p); k=d<.0; zz[:,j]=np.where(k.any(1),np.abs(t)[149-np.argmax(k[:,::-1],1)],.0)
    zz=N.maximum_filter(zz,(9,1)); zz=np.maximum.accumulate(zz*1.,1) if 0 else zz
    for j in range(1,46): zz[:,j]=np.maximum(zz[:,j],zz[:,j-1]-.0022)
    zz=N.gaussian_filter(zz,(3,2),mode='nearest'); v=(y0-ys)/(y0-y1); amp=lipat*(awal+(1-awal)*v**.7); L=np.sin(us[:,None]*np.pi*4.5+fase+.5*np.sin(v*3)[None]); X_=us[:,None]*wd[None]+x0+.35*amp[None]*np.cos(us[:,None]*np.pi*4.5+fase); Z_=sg*(zz+z_lebih+amp[None]*(1+L)); S0=np.stack([X_,np.broadcast_to(ys,X_.shape)-.012*(us[:,None]**2)*v[None],Z_],-1); f=RG((us,v),S0,bounds_error=False,fill_value=None); S=lambda a,b:f(np.stack(np.broadcast_arrays(np.asarray(a,float),np.asarray(b,float)),-1)).reshape(np.broadcast(a,b).shape+(3,))
    KK.lembar('cawat__tenun',S,us,np.linspace(0,1,34),0.,.0016,lambda q:0*q+[0,0,sg],uv=lambda U,V:np.stack([(U+1)/2,1-(V*.92+.05)],-1)); r=np.random.default_rng(5)
    for u in np.linspace(-.99,.99,34): p=S(u,1.); a=r.normal(0,.0025,2); KK.pipa('cawat__kain_merah',np.array([p+[0,.003,0],p+[a[0]*.4,-.012,a[1]*.4],p+[a[0],-.030-.006*r.random(),a[1]]]),np.array([.0016,.0018,.0010]),ns=4)
    return S
lidah(1,-.628,-1.115,.085,.125,.0100,'depan'); lidah(-1,-.676,-.930,.080,.105,.0080,'belakang',z_lebih=.0005,fase=1.,awal=.05)
o=dict(K.o)
for n,m in KK.hasil().items(): o[n]=m[:4] if n=='cawat__tenun' else (sambung([o[n][:3],m[:3]]) if n in o else m[:3])
simpan('kain.npy',o); jumlah(o)
