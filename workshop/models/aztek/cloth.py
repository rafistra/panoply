# kain: maxtlatl katun putih, baju katun berlapis (ichcahuipilli), dan kain dasar baju elang -> kain.npy, luar_atas.npz
from toolkit import *
from scipy.interpolate import RegularGridInterpolator as RG
K=Kain()
with antre():
    m=irisan(-1.27,.02); g=m.g; X,Y,Z,dT,dA,no=m.X,m.Y,m.Z,m.dT,m.dA,m.no; del m; aX=np.abs(X); ang=np.arctan2(X,Z+.01)
    # ================= maxtlatl: melewati selangkangan dan melilit pinggang =================
    ct=g.S(np.minimum(g.S(g.tutup(dT,.040,.006,2,True),.012),dT+.002),.007)-.0050-.0007*np.sin(aX*110+Y*60); kak=-.872+.225*np.clip(aX/.165,0,1)**.62; K.buat(g,'maxtlatl__katun',mx(ct,-(ct+.0050),kak-Y,Y+.600).astype(F4),3600)
    pl=g.S(g.tutup(np.maximum(dT,np.abs(Y+.62)-.10),.09,.008,2,True),.008); lt=pl-.0045-.0045*np.sqrt(np.clip(1-((Y+.612)/.036)**2,0,1))-.0012*np.sin((Y+.02*np.sin(ang*2+.6))*2*np.pi/.0165+.7*no); K.buat(g,'maxtlatl__katun',mx(lt,-(pl+.0010),np.abs(Y+.612)-.035).astype(F4),4600)
    lt_=np.where(np.abs(Y+.612)<.040,lt,.2)
    # ================= ichcahuipilli: katun setebal kira-kira 2 cm, tanpa lengan, sampai pangkal paha; jahitan ketupat =================
    d1=np.maximum(dT,Y+.112); bas=g.S(g.tutup(d1,.080,.005,2,True),.012); bas=np.minimum(bas,g.S(lt_.astype(F4),.008)); s_=ang*.155; ktp=np.minimum(np.abs(((s_+Y)/.052)%1-.5),np.abs(((s_-Y)/.052)%1-.5)); gb=.0050*np.clip(ktp*2/.55,0,1)**.55
    ic=(bas-.0135-gb-.010*np.clip((-.55-Y)/.20,0,1)).astype(F4); ic=np.minimum(ic,g.S(bas,.024)-.0165-.010*np.clip((-.55-Y)/.20,0,1)-gb).astype(F4); ic=g.S(ic,.0022); leh=Y-(-.152-.16*np.clip(Z,-.06,.06)); lgn=aX-(.158+.02*np.clip((-.24-Y)/.1,-1,1)); lgn=np.where(Y>-.40,lgn,-.2); kel=-.752-Y
    K.buat(g,'ichcahuipilli__katun_tebal',mx(ic,-(ic+.0120),leh,lgn,kel),13000)
    e=mn(np.abs(leh+.004)-.0050,np.where(Y>-.405,np.abs(lgn+.004)-.0050,.2),np.abs(kel+.004)-.0060); K.buat(g,'ichcahuipilli__kulit',mx(ic-.0004,-(ic+.0140),e,np.maximum.reduce([leh,lgn,kel])-.0020),3600)
    # ================= baju elang: badan dan paha, berlengan panjang; selangkangan terbuka seperti pada patung =================
    icp=np.where((leh<.026)&(lgn<.030)&(Y>-.802),ic+.026*ss((-.750-Y)/.048)+.028*ss((np.maximum(lgn,leh)-.002)/.028),.2).astype(F4); bdn=g.S(np.minimum(np.minimum(g.S(g.tutup(d1,.060,.005,2,True),.008)-.006,g.S(icp,.008)-.0065),.2).astype(F4),.005)
    f1=u_(P['elbow']-P['shoulder']); f2=u_(P['hand']-P['elbow']); L2=np.linalg.norm(P['hand']-P['elbow']); s2=(aX-P['elbow'][0])*f2[0]+(Y-P['elbow'][1])*f2[1]+(Z-P['elbow'][2])*f2[2]
    lg=np.where(aX>.10,g.S(g.tutup(dA,.030,.004,2,True),.005)-.0100,.2).astype(F4); bd2=np.where((Y<-.39)&(aX>.11),np.maximum(bdn,.007-lg),bdn)
    pj=np.minimum(g.S(g.tutup(dT,.030,.006,2,True),.006),dT+.004)-.0110-.004*bump(Y,-1.10,-.86,.10,.10); pj=np.where(Y<-.60,pj,.2).astype(F4); pj=np.maximum(pj,.0045-aX-.10*ss((Y+.86)/.04))
    ba=np.minimum(np.minimum(bd2,lg),np.where(Y<-.735,pj,.2)); jk=np.minimum(g.S(ba.astype(F4),.005),ba+.002).astype(F4)
    uj=np.where(aX>.12,s2-(L2-.020),-.2); sel=np.where((lg<bdn-.001)&(aX>.12),uj,-.2); blk=Y-(-.128-.14*np.clip(Z,-.08,.05))
    lb=.094*ss((-.722-Y)/.05)-.030*ss((-.86-Y)/.05); buka_=np.where(Y<-.722,lb-aX,-.2); buka_=np.where(Y<-.93,-.2,buka_)      # bukaan di selangkangan, depan dan belakang
    bts=np.maximum.reduce([blk,sel,-1.196-Y,buka_]).astype(F4); K.buat(g,'baju__kain_dasar',mx(jk,-(jk+.0082),bts),14000)
    np.savez(SINI+'luar_atas.npz',jk=jk,bts=bts,lg=lg,bdn=bdn.astype(F4),lo=g.lo,h=g.h)
    lo=g.lo; h=g.h; G0=np.minimum(np.where(bts<.004,jk,.2),dT-.004).astype(F4); G0=np.where(Y<-.885,G0,np.minimum(dT-.004,ct)).astype(F4)
# ================= ujung maxtlatl yang menggantung di depan dan belakang =================
KK=Kaku()
def lidah(sg,y0,y1,w0,w1,lipat,z_lebih=.004,fase=0.,awal=.3,ny=34,nx=45):
    ys=np.linspace(y0,y1,ny); us=np.linspace(-1,1,nx); zz=np.zeros((nx,ny)); wd=w0+(w1-w0)*((y0-ys)/(y0-y1))**.8
    for j,y in enumerate(ys):
        x=us*wd[j]; t=np.linspace(.0,.30,150)*sg; p=np.stack([np.repeat(x[:,None],150,1),np.full((nx,150),y),np.repeat(t[None],nx,0)],-1); k=sampel(G0,lo,h,p)<.0; zz[:,j]=np.where(k.any(1),np.abs(t)[149-np.argmax(k[:,::-1],1)],.0)
    zz=N.maximum_filter(zz,(7,1))
    for j in range(1,ny): zz[:,j]=np.maximum(zz[:,j],zz[:,j-1]-.0030)
    zz=N.gaussian_filter(zz,(2.5,1.6),mode='nearest'); v=(y0-ys)/(y0-y1); amp=lipat*(awal+(1-awal)*v**.7); X_=us[:,None]*wd[None]+.35*amp[None]*np.cos(us[:,None]*np.pi*3.5+fase); Z_=sg*(zz+z_lebih+amp[None]*(1+np.sin(us[:,None]*np.pi*3.5+fase+.5*np.sin(v*3)[None]))); f=RG((us,v),np.stack([X_,np.broadcast_to(ys,X_.shape)-.010*(us[:,None]**2)*v[None],Z_],-1),bounds_error=False,fill_value=None); S=lambda a,b:f(np.stack(np.broadcast_arrays(np.asarray(a,float),np.asarray(b,float)),-1)).reshape(np.broadcast(a,b).shape+(3,))
    KK.lembar('maxtlatl__katun',S,us,np.linspace(0,1,26),0.,.0018,lambda q:0*q+[0,0,sg]); r=np.random.default_rng(5)
    for u in np.linspace(-.98,.98,26): p=S(u,1.); a=r.normal(0,.002,2); KK.pipa('maxtlatl__katun',np.array([p+[0,.003,0],p+[a[0]*.4,-.010,a[1]*.4],p+[a[0],-.024-.005*r.random(),a[1]]]),np.array([.0016,.0018,.0010]),ns=4)
lidah(1,-.738,-1.050,.076,.090,.0075); lidah(-1,-.738,-.995,.072,.086,.0065,fase=1.)
o=dict(K.o)
for n,m in KK.hasil().items(): o[n]=sambung([o[n][:3],m[:3]])
simpan('kain.npy',o); jumlah(o)
