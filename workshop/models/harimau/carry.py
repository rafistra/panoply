# perisai rotan 88 x 25 cm (perisai.npy: muka +z, pusat bidang tepi di titik nol) dan pedang bergagang lak merah (pedang.npy: gagang di titik nol, mata +x, ujung +y)
from toolkit import *
pi=np.pi; K=Kaku(); RP,HP=.440,.250; zf=lambda r:HP*(.5+.5*np.cos(pi*np.clip(np.asarray(r,float)/RP,0,1)**.92))
t=np.linspace(0,2*pi,97); r=np.r_[0,.012,np.linspace(.03,RP,32)]
def cangkang(nm,off,sg):
    Z=zf(r); dz=np.gradient(Z,r); nn=np.stack([-dz,1+0*dz],1); nn/=np.linalg.norm(nn,axis=1)[:,None]; q=np.stack([r,Z],1)+nn*off; S=np.stack([q[:,0][:,None]*np.sin(t),q[:,0][:,None]*np.cos(t),np.repeat(q[:,1][:,None],len(t),1)],-1); m=kisi(S); k=(m[1].reshape(S.shape)[...,2]).sum()*sg>0; m=m if k else (m[0],-m[1],m[2][:,::-1]); v=m[0]; K.tambah(nm,(v,m[1],m[2],np.stack([.5+v[:,0]/RP*.485,.5-v[:,1]/RP*.485],1)))
cangkang('perisai__rotan_muka',0.,1); cangkang('perisai__rotan_belakang',-.0110,-1)
K.pipa('perisai__rotan_tepi',np.stack([(RP+.001)*np.sin(t[:-1]),(RP+.001)*np.cos(t[:-1]),0*t[:-1]-.0045],1),.0085,True,ns=10)
for i in range(132): a=i*2*pi/132; w=np.linspace(0,2*pi,9)[:-1]; d=np.array([np.sin(a),np.cos(a),0]); K.pipa('perisai__rotan_tepi',d*(RP+.001)+[0,0,-.0045]+np.outer(np.cos(w),d)*.0094+np.outer(np.sin(w),[0,0,.0094]),.0011,True,ns=3)
# rumbai merah di tengah
rng=np.random.default_rng(4); z0=zf(0); bubut(K,'perisai__besi',[0,.001,.006,.011,.014],[.030,.031,.027,.016,.004],22,R=np.array([[1,0,0],[0,0,-1],[0,1,0.]]),T=np.array([0,0,z0+.0005]))
for i in range(120): a=i*2.39996; q=.35+.65*np.sqrt(rng.uniform()); d=np.array([np.cos(a),np.sin(a),0]); L=.100+rng.uniform(-.014,.014); p0=np.array([0,0,z0+.012])+d*.004; p1=p0+d*.022*q+[0,0,.020*(1-.4*q)]; p2=p1+d*.022*q+[0,-.36*L,.004-.012*q]; p3=p2+d*.005+[0,-.64*L,0]; p2[2]=max(p2[2],zf(np.hypot(*p2[:2]))+.010); p3[2]=max(p3[2],zf(np.hypot(*p3[:2]))+.007); K.pipa('perisai__rambut_merah',np.array([p0,p1,p2,p3]),.0026,ns=5)
# palang kayu tegak, diikat rotan ke dinding dalam
zk=.052; yb=np.linspace(-.305,.305,31); K.pipa('perisai__kayu',np.stack([0*yb,yb,zk-.018*np.exp(-(yb/.16)**4)+.0],1),.0115,ns=10)
for y0 in(-.262,.262):
    zb=float(zf(abs(y0)))-.014
    for dy in(-.016,-.008,0,.008,.016): w=np.linspace(0,2*pi,17)[:-1]; K.pipa('perisai__rotan_tepi',np.stack([.0150*np.cos(w),y0+dy+0*w,(zk+zb)/2-.004+((zb-zk)/2+.016)*np.sin(w)],1),.0026,True,ns=5)
for y0 in np.linspace(-.046,.046,16): w=np.linspace(0,2*pi,13)[:-1]; K.pipa('perisai__tali_hitam',np.stack([.0125*np.cos(w),y0+.003*np.cos(w),zk-.018+.0125*np.sin(w)],1),.0019,True,ns=4)
o={n:(m[:4] if 'rotan_muka' in n or 'belakang' in n else m[:3]) for n,m in K.hasil().items()}; simpan('perisai.npy',o); jumlah(o)
# ---------------- pedang 94 cm ----------------
K=Kaku(); lk=lambda q:-.050*np.clip(q/.73,0,1.02)**2      # bilah melengkung menjauhi mata
y=np.r_[.112,.113,np.linspace(.13,.80,24),.818,.832,.842,.847]; u=np.r_[0,.0,np.linspace(.02,.69,24),.706,.72,.73,.735]; wb=np.interp(u,[0,.45,.66,.70,.72,.735],[.0172,.0165,.0165,.0130,.0075,.0004]); g=np.interp(u,[0,.66,.735],[0,0,-.0165]); K0=Kaku(); balok(K0,'pedang__baja',y,wb,np.interp(u,[0,.66,.735],[.0036,.0026,.0004]),1.35,x=lk(u)+g,nn=16); K.tambah('pedang__baja',K0.hasil()['pedang__baja'][:3])
balok(K,'pedang__besi',np.array([.1005,.1015,.1065,.1075]),np.array([.0370,.0395,.0395,.0370]),np.array([.0345,.0370,.0370,.0345]),2.,nn=28); balok(K,'pedang__kuningan',np.array([.1075,.1085,.119,.120]),np.array([.0185,.0200,.0192,.0180]),np.array([.0060,.0072,.0066,.0055]),2.6,nn=16)
y=np.linspace(-.095,.1005,24); balok(K,'pedang__lak_merah',y,np.interp(y,[-.095,-.06,.02,.1005],[.0165,.0150,.0142,.0155]),np.interp(y,[-.095,-.06,.02,.1005],[.0125,.0112,.0108,.0118]),2.3,x=-.012*np.clip(-(y-.02)/.11,0,1)**2*-1,nn=16); balok(K,'pedang__besi',np.array([-.106,-.1045,-.096,-.0945]),np.array([.0130,.0178,.0182,.0165]),np.array([.0095,.0135,.0138,.0122]),2.3,x=.012,nn=16)
c=np.array([[.012,-.100,.0135],[.014,-.118,.020],[.010,-.150,.021],[.013,-.200,.018],[.010,-.245,.019]]); K.pipa('pedang__tali_biru',Cs(np.arange(5),c)(np.linspace(0,4,24)),.0026,ns=6)
for i in range(16): a=i*2.4; d=np.array([np.cos(a),0,np.sin(a)])*.006*np.sqrt((i+1)/16); K.pipa('pedang__tali_biru',c[-1]+np.array([d*.3,d+[0,-.030,0],d*1.25+[0,-.070,0]]),.0016,ns=4)
o={n:m[:3] for n,m in K.hasil().items()}; simpan('pedang.npy',o); jumlah(o); al=np.concatenate([o[n][0] for n in o if 'tali' not in n]); print('pedang cm',round(np.ptp(al[:,1])*100,1))
