# rambut dan janggut, lalu helm menurut Met 36.25.68: kubah rendah, pita emas, duri, dua tabung bulu, pelindung hidung geser, tirai rantai berpola wajik -> kepala.npy
from toolkit import *
import base64,fast_simplification as fs
K=Kaku(); q=np.load(SINI+'luar_atas.npz'); LO,HH=q['lo'],float(q['h'])
AX,AZ,CZ=.1015,.1105,.006; YB,HD=.034,.097; T1=.0014
sat=lambda o:np.asarray(o)[...,None] if np.ndim(o) else o
def kubah(t,ph,o=0.): t,ph=np.broadcast_arrays(np.asarray(t,float),np.asarray(ph,float)); p=np.stack([AX*np.cos(ph)*np.sin(t),HD*np.sin(ph),AZ*np.cos(ph)*np.cos(t)],-1); n=u_(p/np.array([AX,HD,AZ])**2); return p+n*sat(o)+[0,YB,CZ]
def nkub(t,ph): return u_((kubah(t,ph)-[0,YB,CZ])/np.array([AX,HD,AZ])**2)
rujuk=lambda Q:Q-[0,YB-.03,CZ]; datar=lambda Q:(Q-[0,0,CZ])*[1,0,1]; print('lingkar cm',round(2*np.pi*np.sqrt((AX**2+AZ**2)/2)*100,1),'puncak',YB+HD)
# ================= rambut pendek dan janggut (perkiraan) =================
with antre():
    m=irisan(-.32,.16,('dT','no')); g0=m.g; dt=m.dT; k=int(round(.132/.004)); g=Grid(g0.lo+[.132,0,.02],[.47-.128,.16,.40-.16],.004); d=dt[k:k+g.n[0],:g.n[1],5:5+g.n[2]].astype(F4); X,Y,Z=g.X,g.Y,g.Z; aX=np.abs(X)
    luar=lambda n:sampel(q[n],LO,HH,np.stack([X,Y,Z],-1)).astype(F4); jk,zr=luar('jk'),luar('zr'); jk=np.where(Y>-.108,np.maximum(jk,Y+.108),jk)
    th=np.arctan2(X,Z+.012); alur=.0010*np.sin(th*40+3*np.sin(Y*34))+.0007*np.sin(th*83+2+Y*60); garis=np.interp(np.abs(th),[0,.55,.95,1.25,1.50,1.75,2.10,3.15],[.064,.060,.040,-.012,.010,-.010,-.040,-.045])
    rb=np.minimum(g.S(g.tutup(np.minimum(d,np.where(Z<-.01,jk+.004,.2)),.030,.004,1,True),.004),d+.001)-.0036-alur; rbs=g.S(rb.astype(F4),.010)-.0020; rb=g.S(rb.astype(F4),.0025); jala(g,'janggut__rambut_kepala',mx(rb,-(rb+.0075),garis-Y,np.where(Z<0,-(jk-.0010),-1.)),3000)
DK_=np.minimum(d,rbs)
j=json.load(open('/home/claude/zirah/page/data/beard.json')); b=lambda a,t:np.frombuffer(base64.b64decode(a),t); V=b(j['p'],'<i2').reshape(-1,3)/1e5+j['o']; F=b(j['i'],'<u2').reshape(-1,3).astype(int); c_=b(j['c'],'u1')/255.; c0=cKDTree(V); V,F=fs.simplify(V.astype(np.float32),F.astype(np.int32),target_reduction=.62); c_=c_.ravel()[c0.query(V)[1]]; jn=trimesh.Trimesh(V,F,process=False); K.tambah('janggut__rambut',(V,np.array(jn.vertex_normals),F,None,np.repeat(c_[:,None],3,1)))
# ================= kubah baja bersulur timbul dan pita dahi emas =================
PB=np.arcsin(.0300/HD); ut=np.linspace(-np.pi,np.pi,97)
K.lembar('kabuto_kubah__kubah_ukir',lambda t,v:kubah(t,PB*.8+(np.pi/2-.002-PB*.8)*v),ut,np.linspace(0,1,19),0.,T1,rujuk,uv=lambda t,v:np.stack([t/(2*np.pi)*4,1-v],-1))
K.lembar('kabuto_dahi__pita_dahi',lambda t,v:kubah(t,PB*v),ut,np.linspace(0,1,6),.0004,T1+.0006,rujuk,uv=lambda t,v:np.stack([t/(2*np.pi)*3,1-v],-1))
a=ut[:-1]; K.pipa('kabuto_dahi__emas',kubah(a,PB,.0022),.0013,True,ns=6); K.pipa('kabuto_dahi__besi',kubah(a,0*a,.0008),.0021,True,ns=7)
for t in np.linspace(-np.pi,np.pi,61)[:-1]:      # cincin yang menggantung tirai pada lubang di tepi helm
    c=kubah(t,0.,.0010)-[0,.0022,0]; n=u_(datar(c)); w=np.linspace(0,2*np.pi,8)[:-1]; K.pipa('kabuto_dahi__besi',c+np.outer(np.cos(w),n)*.0034+np.outer(np.sin(w),[0,1.,0])*.0040,.00085,True,ns=4)
# duri di puncak: kerah emas, lalu mata duri bersegi empat
top=kubah(0.,np.pi/2); bubut(K,'kabuto_duri__emas',np.array([-.0030,.0004,.0016,.0040,.0060,.0085,.0100,.0112]),[.0170,.0168,.0125,.0060,.0058,.0078,.0066,.0036],24,T=top); bubut(K,'kabuto_duri__baja',np.array([.0095,.0105,.018,.028,.040,.052,.062,.0630]),[.0030,.0046,.0072,.0078,.0062,.0036,.0010,.0002],20,T=top,sisi=1.35)
w=np.linspace(0,2*np.pi,9)[:-1]; [K.bola('kabuto_duri__emas',kubah(x,np.pi/2-.165,.0016),.0024,(1,1,1),1) for x in w]
# ================= dua tabung bulu di kiri dan kanan depan, dengan alas berbentuk daun =================
def daun3(s,n=9):      # garis tepi alas tabung: tiga lekuk daun, menghadap ke atas
    t=np.linspace(0,2*np.pi,49)[:-1]; r=s*(.72+.28*np.abs(np.cos(1.5*(t-np.pi/2)))**.8); return np.stack([r*np.cos(t),r*np.sin(t)*1.15],1)
for sg in(1,-1):
    t0=sg*W(36); p0=W(27); c=kubah(t0,p0,T1); n=nkub(t0,p0); up=u_(kubah(t0,p0+.02)-kubah(t0,p0)); x_=np.cross(up,n)
    def ke(Q,t0=t0,p0=p0): lm=np.linalg.norm(kubah(t0,p0+.01)-kubah(t0,p0))/.01; lt=np.linalg.norm(kubah(t0+.01,p0)-kubah(t0,p0))/.01; return kubah(t0+Q[:,0]/lt,p0+Q[:,1]/lm,T1+Q[:,2])
    keping(K,'kabuto_bulu__emas',daun3(.0155),.0,.0016,ke); [paku(K,'kabuto_bulu__emas',ke(np.array([[x,y,.0014]])),n,.0019,.0014) for x,y in((-.0085,-.004),(.0085,-.004),(0,.0110))]
    d=u_(up*.90+n*.42); R=np.stack([u_(np.cross(d,[.2,.1,1.])),d,np.cross(u_(np.cross(d,[.2,.1,1.])),d)],1); R[:,0]=np.cross(R[:,1],R[:,2]); b0=c+n*.0030-up*.0040
    bubut(K,'kabuto_bulu__emas',[-.0050,-.0048,.0,.004,.0046,.0064,.0070,.030,.049,.0496,.0520,.0526,.0526,.040],[.0004,.0030,.0042,.0040,.0052,.0052,.0040,.0045,.0052,.0064,.0064,.0056,.0046,.0040],14,R,b0)
    rn=np.random.default_rng(5+sg)
    for i in range(15):      # bulu bangau hitam: helai pipih yang melengkung ke belakang
        w0=2*np.pi*i/15; e=u_(R[:,0]*np.cos(w0)+R[:,2]*np.sin(w0)); L=rn.uniform(.085,.125); s=np.linspace(0,1,11); r0=.0026*(1 if i%3 else .4); p=b0+np.outer(.030+(L+.022)*s,d)+e*(r0+.0165*s[:,None]**1.7)+np.array([sg*.006,0,-1.])*(.052*s[:,None]**2.0)-np.array([0,1.,0])*(.016*s[:,None]**3); tn=u_(np.gradient(p,axis=0)); lb=u_(np.cross(tn,e)); wd=.0017*np.sin(np.pi*np.clip(s*.86+.12,0,1))**.7+.0002; K.isi('kabuto_bulu__bulu',[Sj.pita(p,lb,.0005,wd[:,None])])
# ================= pelindung hidung: batang geser dalam rumah, ujungnya hiasan daun; terangkat seperti dipajang =================
zb=lambda y:.1240-.15*(y-.030); y=np.linspace(.040,.128,14); balok(K,'kabuto_hidung__emas',y,.0036,.0014,3.,z=zb(y),nn=12); K.bola('kabuto_hidung__emas',[0,.129,float(zb(.129))],.0044,(1,1,.7),1)
for y0,h in((.0745,.0075),(.0560,.0035)):
    z1=float(zb(y0)); zd=float(kubah(0.,np.arcsin((y0-YB)/HD),T1)[2]); balok(K,'kabuto_rumah__emas',np.array([y0-h,y0-h+.0006,y0+h-.0006,y0+h]),np.array([.0066,.0074,.0074,.0066]),np.array([.5,.54,.54,.5])*(z1+.0034-zd+.001),4.,z=(z1+.0034+zd-.001)/2,nn=16)
p0=np.arcsin((.0760-YB)/HD); lm=np.linalg.norm(kubah(0.,p0+.01)-kubah(0.,p0))/.01; lt=np.linalg.norm(kubah(.01,p0)-kubah(0.,p0))/.01; ke=lambda Q:kubah(Q[:,0]/lt,p0+Q[:,1]/lm,T1+Q[:,2])
q_=np.array([[.0,-.014],[.012,-.011],[.020,-.0125],[.027,-.006],[.0345,.0],[.027,.006],[.020,.0125],[.012,.011],[.006,.019],[0,.0235]]); q_=np.concatenate([q_,(q_*[-1,1])[1:-1][::-1]]); q_=q_*[.80,.92]; keping(K,'kabuto_rumah__emas',q_,.0,.0017,ke); paku(K,'kabuto_rumah__emas',ke(np.array([[.0200,0,.0014],[-.0200,0,.0014]])),[0,.3,1],.0021,.0015); K.bola('kabuto_rumah__baja',[.0098,.0745,float(zb(.0745))],.0034,(1.3,1,1),1)
t=np.linspace(0,1,40); half=np.stack([np.interp(t,[0,.10,.22,.34,.48,.60,.74,.86,1],[0,.0055,.0105,.0100,.0180,.0195,.0125,.0080,0]),np.interp(t,[0,.10,.22,.34,.48,.60,.74,.86,1],[.0215,.0185,.0175,.0105,.0085,-.0035,-.0110,-.0145,-.0250])],1); P_=np.concatenate([half,(half*[-1,1])[1:-1][::-1]]); kd=lambda Q:np.stack([Q[:,0],.032+Q[:,1],zb(.032+Q[:,1])+Q[:,2]],1); keping(K,'kabuto_hidung__baja',P_,-.0010,.0008,kd); K.pipa('kabuto_hidung__emas',kd(np.column_stack([P_[::2],np.full(len(P_[::2]),.0004)])),.0011,True,ns=6)
for sx in(1,-1):
    for pts in([[0,-.019],[.004,-.008],[.011,-.004],[.0135,.001],[.010,.0045],[.0065,.001]],[[0,-.006],[.0035,.004],[.0070,.0115],[.0030,.0150],[.0008,.0105]]): p=Cs(range(len(pts)),np.array(pts))(np.linspace(0,len(pts)-1,18)); K.pipa('kabuto_hidung__emas',kd(np.column_stack([p*[sx,1],np.full(18,.0010)])),np.linspace(.0010,.0006,18),ns=5)
# ================= bantalan dan lapisan dalam (perkiraan) =================
u1=np.linspace(-np.pi,np.pi,49); U,V_=np.meshgrid(u1,np.linspace(.02,1,13),indexing='ij')
for o_,nr in((-.0026,1),(-.0056,-1)): Q=kubah(U,V_*W(89.5),o_); n=nkub(U,V_*W(89.5)); m=kisi(Q); m=m if ((m[1].reshape(Q.shape)*n).sum()*nr)>0 else (m[0],-m[1],m[2][:,::-1]); K.tambah('kabuto_dalam__lapis',m[:3])
kep=MANEKIN['manekin'][0]; kp=kep[(kep[:,1]>.030)&(kep[:,1]<.060)]; dk=np.stack([np.sin(u1[:-1]),0*u1[:-1],np.cos(u1[:-1])],-1); ro=np.linalg.norm(datar(kubah(u1[:-1],.02,-.0040)),axis=1); ri=np.array([(((kp-[0,0,CZ])@e)[np.abs((kp-[0,0,CZ])@np.cross([0,1.,0],e))<.012]).max() for e in dk])+.0055; ri=N.gaussian_filter1d(ri,1,mode='wrap'); w=np.linspace(0,2*np.pi,11)[:-1]; S=(np.array([0,YB+.0145,CZ])+dk[:,None]*((ro+ri)/2+np.cos(w)*0+((ro-ri)/2)[:,None].T.T*np.cos(w)).reshape(len(dk),-1)[...,None] if False else np.array([0,YB+.0145,CZ])+dk[:,None]*(((ro+ri)/2)[:,None]+((ro-ri)/2)[:,None]*np.cos(w))[...,None]+np.array([0,1.,0])*(.0125*np.sin(w))[None,:,None]); S=np.concatenate([S,S[:1]]); c=np.array([0,YB+.0145,CZ])+np.concatenate([dk,dk[:1]])[:,None]*(np.r_[(ro+ri)/2,(ro+ri)[0]/2])[:,None,None]; K.tambah('kabuto_dalam__lapis',mrk(S,c,kisi(S,True))[:3])
# ================= tirai rantai: menutup dahi, pipi, leher, dan bahu; empat ujung lancip =================
with antre():
    t=np.arctan2(X/AX,(Z-CZ)/AZ); dy=np.clip(YB-Y,0,.35); sp_=-.0006+.045*dy+.18*np.clip(dy-.05,0,1)*np.where(Z<0,1,.45); rr=np.sqrt((X/(AX+sp_))**2+((Z-CZ)/(AZ+sp_))**2); cone=((rr-1)*(AX+sp_)-.0016*np.sin(t*14)*np.clip(dy/.08,0,1)).astype(F4)
    cone=np.minimum(cone,np.where(Y<-.01,DK_-.0085,.2)); cone=jatuh_kain(g,cone.astype(F4),-.09)
    bj=np.minimum(zr,jk)-.0062; k_=.026; hh=np.clip(.5+.5*(cone-bj)/k_,0,1); un=(cone*(1-hh)+bj*hh-k_*hh*(1-hh)).astype(F4); un=np.minimum(g.S(un,.004),bj-.0006)
    at=np.abs(np.arctan2(X,Z-.0)); ujung=np.maximum(np.clip(1-np.abs(at-W(33))/W(19),0,1),.80*np.clip(1-np.abs(at-W(152))/W(20),0,1)); bola_=np.sqrt(X**2+(Y+.095)**2+(Z+.005)**2)-.158-.082*ujung; klim=np.where(Y>-.09,-.05,bola_); xo=np.interp(Y,[-.30,-.16,-.06,.02],[.050,.056,.066,.071]); muka=np.where(Z>.0,np.minimum(xo-aX,(YB-.0185)-Y),-.05)
    jala(g,'x',mx(un,-(un+.0046),Y-(YB+.0012),klim.astype(F4),muka.astype(F4)),10000); v,n,f=[np.asarray(a) for a in lapis.pop('x')[:3]]
    NU=8; PJ=.085; uv=np.stack([np.arctan2(v[:,0]/AX,(v[:,2]-CZ)/AZ)/(2*np.pi)*NU,np.hypot(v[:,1]-YB,np.hypot(v[:,0],v[:,2]-CZ)-.105)/PJ],1); u=uv[f][...,0]; bd=(u.max(1)-u.min(1))>NU/2; k=np.unique(f[bd][u[bd]<u[bd].max(1,keepdims=True)-NU/2]); pt=np.arange(len(v)); pt[k]=len(v)+np.arange(len(k)); g_=f[bd]; f=f.copy(); f[bd]=np.where(u[bd]<u[bd].max(1,keepdims=True)-NU/2,pt[g_],g_); K.tambah('kabuto_tirai__rantai_wajik',(np.concatenate([v,v[k]]),np.concatenate([n,n[k]]),f,np.concatenate([uv,uv[k]+[NU,0]])))
UB=('__rantai_wajik','__kubah_ukir','__pita_dahi'); o={n:(m if n=='janggut__rambut' else m[:4] if n.endswith(UB) else m[:3]) for n,m in K.hasil().items()}
for n,m in lapis.items(): o[n]=tuple(np.asarray(a) for a in m[:3])
kp=kep[kep[:,1]>.03]; d_,i_=cKDTree(o['kabuto_dalam__lapis'][0]).query(kp); print('jarak kepala ke lapisan dalam mm',round(d_.min()*1000,1)); simpan('kepala.npy',o); jumlah(o)
