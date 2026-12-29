# lapisan lunak dari medan jarak: cawat, dasar kulit zirah dada, ikat kepala; medan yang dipakai hard_parts.py disimpan ke /tmp/maja_f.npz
import sys; sys.path.insert(0,'/home/claude/zirah/bengkel'); from modelkit import *
Q=np.load('/tmp/maja_medan.npz'); h=float(Q['h']); lo=Q['lo']; D0=Q['d0']; g0=Grid(lo,lo+np.array(D0.shape)*h-1e-6,h)
def potong_kisi(y0,y1,xm=None):   # bagian kisi yang diperlukan saja
    j0,j1=int((y0-lo[1])/h),int((y1-lo[1])/h); i0=0 if xm is None else int((-xm-lo[0])/h); i1=D0.shape[0] if xm is None else int((xm-lo[0])/h); a=np.array([lo[0]+i0*h,lo[1]+j0*h,lo[2]]); g=Grid(a,a+np.array([i1-i0,j1-j0,D0.shape[2]])*h-1e-6,h); f=lambda n:Q[n][i0:i1,j0:j1]; return g,f
o={}
with antre():
    # ---- cawat: kain panjang lewat selangkangan, dililit di pinggang ----
    g,f=potong_kisi(-.98,-.50,.30); X,Y,Z=g.X,g.Y,g.Z; dT,no=f('dT'),f('no'); hp=np.minimum(g.S(g.tutup(dT,.035,.004,2,True),.005),dT+.004); luar=hp-.0035-.0006*no; rng_=np.interp
    lb=np.interp(Y,[-.845,-.80,-.74,-.655],[.022,.034,.060,.088])+.004*no*0; lipat_=.0022*np.sin(X*150)*ss((-.64-Y)/.05); luar=luar-lipat_
    pita_=np.abs(Y+.625+.006*np.sin(np.arctan2(X,Z)*2))-.026; strip=mx(np.abs(X)-lb,Y+.61); c=mn(pita_,strip)
    jala(g,'cawat__katun',mx(luar,-(luar+.0060),c,-.850-Y),5200)
    # ---- dasar kulit zirah dada (kisi halus 2 mm) ----
    from shapes import *
    g,f=potong_kisi(-.56,-.10,.30); dT=f('dT'); tb=np.minimum(g.S(g.tutup(dT,.060,.004,2,True),.008),dT+.0015); jk=(tb-.0042).astype(np.float32); np.savez('/tmp/maja_jaket.npz',jk=jk,lo=g.lo,h=h)
    a=np.array([-.19,-.50,-.17]); g2=Grid(a,[.19,-.10,.12],.002); jh=N.map_coordinates(jk,np.stack([(g2.X-g.lo[0])/h,(g2.Y-g.lo[1])/h,(g2.Z-g.lo[2])/h]),order=1,mode='nearest').astype(np.float32); X,Y,Z=g2.X,g2.Y,g2.Z
    samping=np.abs(X)-xlengan(Y).astype(np.float32); leher=(Y-yleher(X,Z).astype(np.float32))*.75; th=np.abs(np.arctan2(X,Z+.03)); celah=np.where(Y<-.36,(.5*(AB-AD)-np.abs(th-.5*(AB+AD)))*.14,-1)
    pot=g2.S(mx(samping,leher,celah).astype(np.float32),.004); jala(g2,'zirah__kulit',mx(jh,-(jh+.0060),pot,-.478-Y),9000)
    # ---- rambut (disisir ke belakang menuju gelung) dan pita ikat kepala, kisi halus 2 mm ----
    g,f=potong_kisi(-.09,.158,.16); d=f('d0'); k0=np.minimum(g.S(g.tutup(d,.020,.004,2,True),.004),d+.001).astype(np.float32); no0=f('no')
    a_=np.array([-.112,-.080,-.128]); g2=Grid(a_,[.112,.150,.122],.002); T_=lambda q:N.map_coordinates(q,np.stack([(g2.X-g.lo[0])/h,(g2.Y-g.lo[1])/h,(g2.Z-g.lo[2])/h]),order=1,mode='nearest').astype(np.float32); kh,nn=T_(k0),T_(no0); X,Y,Z=g2.X,g2.Y,g2.Z
    a=np.arctan2(X,Z+.01); aa=np.abs(a); garis=np.interp(aa,[0,.5,.9,1.15,1.35,1.9,2.10,2.45,np.pi],[.064,.062,.052,.034,.017,.016,.000,-.040,-.052]).astype(np.float32); t=Y-garis+.0015*nn
    q0=np.array([0,.045,-.005]); sb=u_([0,.62,-.78]); e2=np.cross(sb,[1.,0,0]); fi=np.arctan2(X,(Y-q0[1])*e2[1]+(Z-q0[2])*e2[2])     # sudut mengelilingi sumbu gelung: helai rambut bertemu di gelung
    helai=.0013*np.abs(np.sin(fi*17+.5*nn)); kr=kh-.0012-.0040*ss(t/.022)+helai*ss(t/.012)*.9
    jala(g2,'rambut__rambut',mx(kr,-(kr+.0060),-t),13000)
    halus=kh-.0012-.0040*ss(t/.022)
    np.savez('/tmp/maja_kepala.npz',k=halus,lo=g2.lo,h=.002)
np.save('/tmp/maja_kain.npy',np.array(lapis,dtype=object),allow_pickle=True)
