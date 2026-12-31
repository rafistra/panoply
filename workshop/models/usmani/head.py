# helm sorban: kubah beralur miring (Met 04.3.210), pelindung hidung geser dan tirai rantai yang menutup wajah (Met 50.87) -> kepala.npy
from toolkit import *
K=Kaku(); q=np.load(SINI+'luar_atas.npz'); LO,HH=q['lo'],float(q['h']); CZ=.004; YB=-.012; T1=.0014; NF=38
sat=lambda o:np.asarray(o)[...,None] if np.ndim(o) else o
PY=np.array([0,.012,.045,.052,.066,.090,.115,.136,.148,.153,.196,.204,.225,.240,.2555]); PR=np.array([.1105,.1108,.1110,.1112,.1140,.1168,.1130,.1005,.0900,.0868,.0560,.0500,.0330,.0205,.0085]); fR=Cs(PY,PR); fr=lambda s:np.interp(s,np.linspace(0,.2555,200),N.gaussian_filter1d(np.interp(np.linspace(0,.2555,200),PY,PR),3,mode='nearest')); SA,SB_=.050,.150
def alur(t,s):      # alur miring berujung lengkung di antara dua pita: gigir membulat, lembah sempit
    w=np.clip((s-SA)/(SB_-SA),0,1); m=.62*(w-.10*np.sin(2*np.pi*w)); fz=(np.mod((t+m)*NF/(2*np.pi),1.)-.5)*2; amp=np.clip(np.minimum(w,1-w)/.07,0,1)**.6; return amp*(.0052*np.sqrt(np.clip(1-fz**2,0,1))-.0030)
def kub(t,s,o=0.):
    t,s=np.broadcast_arrays(np.asarray(t,float),np.asarray(s,float)); r=fr(s)+alur(t,s)+(np.asarray(o) if np.ndim(o)==0 else o); return np.stack([r*np.sin(t),YB+s,CZ+r*np.cos(t)],-1)
datar=lambda Q:(Q-[0,0,CZ])*[1,0,1]
# ================= mangkuk: tepi bawahnya dilubangi dua lengkung mata =================
XM=.0325; lk=lambda t:.0345*np.sqrt(np.clip(1-((np.abs(.1107*np.sin(t))-XM)/.0225)**2,0,1))*(np.cos(t)>0)
tm=np.arcsin(np.clip(np.r_[XM-.0225,XM+.0225]/.1107,-1,1)); ut=np.unique(np.round(np.concatenate([np.linspace(-np.pi,np.pi,NF*4+1),*[sg*np.linspace(tm[0],tm[1],25) for sg in(1,-1)]]),5)); Sb=lambda t,v:(lambda t,v:kub(t,lk(t)+(SA-lk(t))*v))(*np.broadcast_arrays(np.asarray(t,float),np.asarray(v,float)))
def uvk(t,s): w=np.clip((s-SA)/(SB_-SA),0,1); m=.62*(w-.10*np.sin(2*np.pi*w)); return np.stack([(t+m)/(2*np.pi)*NF/10,1-np.interp(s,[0,SA,SB_,.197,.2555],[0,.185,.555,.73,1.])],-1)
rjk=lambda Q:datar(Q)+[0,.02,0]
K.lembar('kabuto_kubah__kubah',Sb,ut,np.linspace(0,1,5),0.,T1,datar,uv=lambda t,v:uvk(t,lk(t)+(SA-lk(t))*v)); K.lembar('kabuto_kubah__kubah',kub,np.linspace(-np.pi,np.pi,NF*7+1),np.r_[np.linspace(SA,SB_,17)],0.,T1,datar,uv=uvk); K.lembar('kabuto_kubah__kubah',kub,np.linspace(-np.pi,np.pi,73),np.linspace(SB_,.2545,13),0.,T1,rjk,uv=uvk)
u2=np.linspace(-np.pi,np.pi,97)[:-1]
for s0 in(SA-.0006,SB_+.0006): K.pipa('kabuto_kubah__emas',kub(u2,s0,T1+.0002)*1.,.0015,True,ns=6)
u3=ut[:-1]; tp=kub(u3,lk(u3),T1*.5); K.pipa('kabuto_kubah__besi',tp,.0023,True,ns=7)
for sg in(1,-1): x=np.linspace(-1,1,25); t=sg*np.arcsin((XM+x*.0265)/.1107); s=.0405*np.sqrt(np.clip(1-x**2,0,1)); K.pipa('kabuto_kubah__emas',kub(t,s,T1+.0003),.0013,ns=6)      # bingkai lengkung mata
for t in np.linspace(-np.pi,np.pi,65)[:-1]:      # lubang kait di tepi bawah
    if lk(np.array([t]))[0]>.002: continue
    c=kub(t,0.,.0010)-[0,.0022,0]; n=u_(datar(c)); w=np.linspace(0,2*np.pi,8)[:-1]; K.pipa('kabuto_kubah__besi',c+np.outer(np.cos(w),n)*.0034+np.outer(np.sin(w),[0,1.,0])*.0040,.00085,True,ns=4)
# ================= puncak: sumbat bersegi berlubang empat, lalu kerucut pipih =================
top=np.array([0,YB+.2525,CZ]); bubut(K,'kabuto_puncak__perak',np.array([0,.001,.004,.006,.0065]),[.0098,.0112,.0104,.0086,.0050],20,T=top)
P_=.0098; tb=trimesh.creation.box((2*P_,2*P_,2*P_)); V_=np.array([[a*P_,b*P_,0] for a in(1,-1) for b in(1,-1)]+[[a*P_,0,b*P_] for a in(1,-1) for b in(1,-1)]+[[0,a*P_,b*P_] for a in(1,-1) for b in(1,-1)]); hu=trimesh.Trimesh(V_).convex_hull; f=np.array(hu.faces); v=np.array(hu.vertices)[f].reshape(-1,3); n=np.repeat(np.array(hu.face_normals),3,0); K.tambah('kabuto_puncak__baja',(v+top+[0,.0135,0],n,np.arange(len(v)).reshape(-1,3)))
for d in([1,0,0],[-1,0,0],[0,0,1],[0,0,-1]): d=np.array(d,float); c=top+[0,.0135,0]+d*P_; e=np.cross(d,[0,1.,0]); w=np.linspace(0,2*np.pi,13)[:-1]; K.pipa('kabuto_puncak__emas',c+np.outer(np.cos(w),e)*.0034+np.outer(np.sin(w),[0,1.,0])*.0034,.0008,True,ns=5); fan=np.vstack([c+d*.0003+np.outer(np.cos(w),e)*.0032+np.outer(np.sin(w),[0,1.,0])*.0032,[c+d*.0003]]); i=np.arange(12); fc=np.stack([i,(i+1)%12,0*i+12],1); fc=fc if np.cross(fan[1]-fan[0],fan[12]-fan[0])@d>0 else fc[:,::-1]; K.tambah('kabuto_puncak__lubang',(fan,np.tile(d,(13,1)),fc))
bubut(K,'kabuto_puncak__perak',np.array([.0215,.0225,.0250,.0275,.0320,.0390,.0450,.0475]),[.0060,.0125,.0135,.0120,.0072,.0034,.0016,.0002],24,T=top)
# ================= pelindung hidung: batang geser dalam rumah di dahi, kepala bundar berlubang di atas =================
zb=lambda y:.1290+.0060*ss((-.004-np.asarray(y))/.018); y=np.linspace(-.062,.150,20); w=np.interp(y,[-.062,-.050,-.020,.0,.150],[.0105,.0120,.0075,.0052,.0044]); balok(K,'kabuto_hidung__baja',y,w,.0015,3.,z=zb(y),nn=14); K.bola('kabuto_hidung__baja',[0,-.063,.1350],.0060,(1.5,.9,.45),1)
c=np.array([0,.170,.1290]); a=np.linspace(0,2*np.pi,41)[:-1]; ring=lambda r:c+np.stack([r*np.sin(a),r*np.cos(a),0*a],1); K.pipa('kabuto_hidung__perak',ring(.0215),.0024,True,ns=8); K.pipa('kabuto_hidung__perak',ring(.0085),.0017,True,ns=7)
for i in range(6): b=i*np.pi/3+np.pi/6; t=np.linspace(0,1,14); p=c+np.stack([(.0085+.013*t)*np.sin(b+.55*np.sin(np.pi*t)),(.0085+.013*t)*np.cos(b+.55*np.sin(np.pi*t)),0*t],1); K.pipa('kabuto_hidung__perak',p,.0014,ns=6)
for y0,hh in((.030,.0070),(.0165,.0030)):
    zd=float(kub(0.,y0-YB)[2]); balok(K,'kabuto_rumah__emas',np.array([y0-hh,y0-hh+.0008,y0+hh-.0008,y0+hh]),np.array([.0082,.0092,.0092,.0082]),np.array([.5,.54,.54,.5])*(.1325-zd+.001),4.,z=(.1325+zd-.001)/2,nn=16)
paku(K,'kabuto_rumah__perak',kub(np.array([-.12,.12]),np.array([.042,.042]),T1),datar(kub(np.array([-.12,.12]),.042)),.0030,.0018); K.bola('kabuto_rumah__baja',[.0112,.030,.1295],.0036,(1.3,1,1),1)
# ================= topi kapas di dalam (perkiraan) =================
kep=MANEKIN['manekin'][0]; hd=kep[(kep[:,1]>-.02)]; 
u1=np.linspace(-np.pi,np.pi,49); v1=np.linspace(0,1,13); y0t=lambda t:np.interp(np.cos(t),[-1,.2,.75,1],[.004,.010,.040,.044]); AX,AZ,HT_=.0915,.1075,.142
def topi(t,v,o=0.): t,v=np.broadcast_arrays(np.asarray(t,float),np.asarray(v,float)); a0=np.arcsin(np.clip((y0t(t)+.012)/HT_,0,1)); ph=a0+(np.pi/2-.002-a0)*v; return np.stack([(AX+o)*np.cos(ph)*np.sin(t),-.012+(HT_+o)*np.sin(ph),(AZ+o)*np.cos(ph)*np.cos(t)+.0],-1)
K.lembar('kabuto_dalam__lapis_katun',topi,u1,v1,0.,.0050,lambda Q:Q-[0,.02,0])
# bantalan yang mengisi celah antara topi dan pita bawah helm
w=np.linspace(0,2*np.pi,11)[:-1]; t=u1[:-1]; ro=.1118; ps=.026; 
G=[]
for a_ in t:
    e=np.array([np.sin(a_),0,np.cos(a_)]); yy=YB+.052; pi_=topi(np.array(a_),np.linspace(0,1,40),.0050); ri=np.interp(yy,pi_[:,1],np.linalg.norm((pi_)[:,[0,2]],axis=1)); r2=np.linalg.norm(kub(a_,.052)[[0,2]]); G.append(np.array([0,yy,0])+e*((r2+ri)/2+(r2-ri)/2*np.cos(w))[:,None]*1.+np.array([0,1.,0])*(.012*np.sin(w))[:,None])
G=np.array(G); G=np.concatenate([G,G[:1]]); K.tambah('kabuto_dalam__lapis_katun',mrk(G,G.mean(1,keepdims=True),kisi(G,True))[:3])
# ================= tirai rantai: melingkar penuh, menutup wajah di bawah mata sampai dada dan bahu =================
F4=np.float32
with antre():
    m=irisan(-.32,.16,('dT','no')); g=m.g; X,Y,Z,d,no=m.X,m.Y,m.Z,m.dT.astype(F4),m.no; luar=lambda n:sampel(q[n],LO,HH,np.stack([X,Y,Z],-1)).astype(F4); jk,zr=luar('jk'),luar('zr'); t=np.arctan2(X,Z-CZ); rr=np.hypot(X,Z-CZ); dy=np.clip(YB-Y,0,.4)
    cone=(rr-(.1105+.050*dy+.25*np.clip(dy-.07,0,1)*np.where(Z<0,1,.55))-.0018*np.sin(t*13)*np.clip(dy/.06,0,1)).astype(F4); cone=np.minimum(cone,np.where(Y<-.004,d-.0070,.2)); cone=jatuh_kain(g,cone.astype(F4),-.055)
    bj=np.minimum(zr,jk)-.0066; k_=.026; hh=np.clip(.5+.5*(cone-bj)/k_,0,1); un=(cone*(1-hh)+bj*hh-k_*hh*(1-hh)).astype(F4); un=np.minimum(g.S(un,.004),bj-.0008); un=np.minimum(un,np.where(Y<-.004,d-.0056,.2)).astype(F4)
    at=np.abs(t); bola_=np.sqrt(X**2+(Y+.06)**2+(Z*.96)**2)-.182-.010*np.cos(at*8)*.5; klim=np.where(Y>-.10,-.05,bola_)
    jala(g,'x',mx(un,-(un+.0050),Y-(YB+.0010),klim.astype(F4)),12000); K.tambah('kabuto_tirai__rantai',[np.asarray(a) for a in lapis.pop('x')[:3]])
o={n:(m[:4] if n.endswith('__kubah') else m[:3]) for n,m in K.hasil().items()}; kp=kep[kep[:,1]>-.005]; d_,i_=cKDTree(o['kabuto_dalam__lapis_katun'][0]).query(kp); print('kepala ke topi mm',round(d_.min()*1000,1)); al=np.concatenate([m[0] for n,m in o.items() if not n.startswith(('kabuto_tirai','kabuto_hidung'))]); print('tinggi mangkuk cm',round((al[:,1].max()-al[:,1].min())*100,1),'garis tengah',round(np.ptp(al[:,0])*100,1)); r_=np.hypot(kep[:,0],kep[:,2]-CZ); [print('  y',yy,'celah kepala ke helm mm',round((float(fr(yy-YB))-r_[np.abs(kep[:,1]-yy)<.006].max())*1000,1)) for yy in(-.005,.02,.05,.08,.10)]
simpan('kepala.npy',o); jumlah(o)
