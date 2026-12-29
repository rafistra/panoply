# janggut pendek, rambut, dan helm Gjermundbu: pita dahi, empat lempeng kubah, pita silang, duri, pelindung mata, cincin dan tirai rantai -> kepala.npy
from toolkit import *
import base64,fast_simplification as fs
W=np.radians; K=Kaku(); rng=np.random.default_rng(17); F4=np.float32
q=np.load(SINI+'luar_atas.npz'); LO,HH=q['lo'],float(q['h'])
# ================= rambut dan janggut =================
with antre():
    m=irisan(-.30,.16,('dT','no')); g0=m.g; dt=m.dT; k=int(round(.132/.004)); g=Grid(g0.lo+[.132,0,.02],[.47-.128,.16,.40-.16],.004); d=dt[k:k+g.n[0],:g.n[1],5:5+g.n[2]].astype(F4); X,Y,Z=g.X,g.Y,g.Z; aX=np.abs(X)
    luar=lambda n:sampel(q[n],LO,HH,np.stack([X,Y,Z],-1)).astype(F4); jk,zr=luar('jk'),luar('zr'); jk=np.where(Y>-.108,np.maximum(jk,Y+.108),jk)
    th=np.arctan2(X,Z+.012); alur=.0012*np.sin(th*40+3*np.sin(Y*34))+.0008*np.sin(th*83+2+Y*60)
    garis=np.interp(np.abs(th),[0,.55,.95,1.25,1.50,1.75,2.10,3.15],[.064,.060,.040,-.012,.010,-.030,-.095,-.108])
    rb=np.minimum(g.S(g.tutup(np.minimum(d,np.where(Z<-.01,jk+.004,.2)),.030,.004,1,True),.004),d+.001)-.0050-alur-.0045*bump(Y,-.13,-.02,.05,.05)*(Z<.0); rb=g.S(rb.astype(F4),.0025); jala(g,'janggut__rambut_kepala',mx(rb,-(rb+.0085),garis-Y,np.where(Z<0,-(jk-.0010),-1.)),5200)
j=json.load(open('/home/claude/zirah/page/data/beard.json')); b=lambda a,t:np.frombuffer(base64.b64decode(a),t); V=b(j['p'],'<i2').reshape(-1,3)/1e5+j['o']; F=b(j['i'],'<u2').reshape(-1,3).astype(int); c_=b(j['c'],'u1')/255.; c0=cKDTree(V); V,F=fs.simplify(V.astype(np.float32),F.astype(np.int32),target_reduction=.35); c_=c_.ravel()[c0.query(V)[1]]; jn=trimesh.Trimesh(V,F,process=False); K.tambah('janggut__rambut',(V,np.array(jn.vertex_normals),F,None,np.repeat(c_[:,None],3,1)))
# ================= ukuran helm: lingkar pita dahi 65 cm, tinggi pita 6 cm =================
AX,AZ,CZ=.0945,.1125,.0035; YB,YR=.005,.065; HD=.090; T1,T2=.0012,.0010          # tebal pita dahi 1,2 mm, lempeng kubah 1 mm
print('lingkar helm cm',round(2*np.pi*np.sqrt((AX**2+AZ**2)/2)*100,1))
rujuk=lambda Q:Q-[0,.02,CZ]; datar=lambda Q:(Q-[0,0,CZ])*[1,0,1]
def ring(t,y,o=0.): t,y=np.broadcast_arrays(np.asarray(t,float),np.asarray(y,float)); n=u_(np.stack([np.sin(t)/AX,0*t,np.cos(t)/AZ],-1)); return np.stack([AX*np.sin(t),y,CZ+AZ*np.cos(t)],-1)+n*(np.asarray(o)[...,None] if np.ndim(o) else o)
def kubah(t,ph,o=0.): t,ph=np.broadcast_arrays(np.asarray(t,float),np.asarray(ph,float)); p=np.stack([AX*np.cos(ph)*np.sin(t),HD*np.sin(ph),AZ*np.cos(ph)*np.cos(t)],-1); n=u_(p/np.array([AX,HD,AZ])**2); return p+n*(np.asarray(o)[...,None] if np.ndim(o) else o)+[0,YR,CZ]
# garis pelindung mata dari skema temuan: 150 x 80 mm; satuan mm, titik nol di tengah mata
g_=lambda P_:(np.array(P_,float)-[589,609])/1.48
kn=g_([(589,590),(600,578),(612,563),(628,556),(645,558),(665,567),(685,580),(699,590),(698,601),(688,618),(672,636),(650,652),(625,665),(604,671),(600,677),(595,681),(589,682)]); lb=g_([(605,636),(603,618),(606,600),(613,588),(626,580),(642,580),(660,588),(674,597),(680,603),(672,614),(655,626),(635,634),(615,638)])
halus=lambda p,n,tutup:Cs(np.linspace(0,1,len(p)+tutup),np.vstack([p,p[:1]]) if tutup else p,bc_type='periodic' if tutup else 'not-a-knot')(np.linspace(0,1,n,endpoint=not tutup))
kn,lb=[a*[1,-1] for a in(kn,lb)]; ka=np.vstack([halus(kn[:1+16],140,False)]); lh=halus(lb,120,True); luarp=np.vstack([ka,ka[::-1][1:]*[-1,1]]); print('pelindung mata mm',np.ptp(luarp,axis=0).round(1))
# tepi bawah pita dahi: melengkung di atas kedua lubang mata, seperti pada pecahan aslinya
tt=np.linspace(-np.pi,np.pi,241); xt=AX*np.sin(tt)*1000; hx=np.linspace(lh[:,0].min(),lh[:,0].max(),60); hy=np.array([lh[np.abs(lh[:,0]-x)<2.2][:,1].max() for x in hx]); bw=np.where((np.cos(tt)>0)&(np.abs(xt)<hx[-1]+3),np.maximum(YB,(np.interp(np.abs(xt),np.r_[hx[0]-5,hx[0],hx,hx[-1]+3],np.r_[8.,12.,hy+3.5,7.])/1000)),YB); bw=N.gaussian_filter1d(bw,1.2,mode='wrap'); bwh=lambda t:np.interp(np.mod(np.asarray(t)+np.pi,2*np.pi)-np.pi,tt,bw)
Sp=lambda t,v:ring(t,bwh(t)+(YR+.004-bwh(t))*v); ts=np.r_[np.linspace(-np.pi,-1.1,31)[:-1],np.linspace(-1.1,1.1,89),np.linspace(1.1,np.pi,31)[1:]]; K.lembar('kabuto_dahi__besi',Sp,ts,np.linspace(0,1,9),0.,T1,datar,uv=lambda U,V:np.stack([U*.1,V*.06],-1))
a=np.linspace(0,2*np.pi,121)[:-1]; K.pipa('kabuto_dahi__besi',ring(a,YR-.0035,T1+.0004),.0021,True,ns=7); K.pipa('kabuto_dahi__besi',ring(a,YR+.0040,T1*.5),.0009,True,ns=5)      # garis timbul di tepi atas pita
# empat lempeng kubah
for i in range(4):
    t0=i*np.pi/2; S=lambda u,v,t0=t0:kubah(t0+W(1.5)+u*W(87),W(-3.5)+v*W(91)); K.lembar('kabuto_kubah__besi',S,np.linspace(0,1,15),np.linspace(0,1,13),-T2-.0002,T2,rujuk,uv=lambda U,V,i=i:np.stack([U*.15+i*.3,V*.15],-1))
# pita: dalam dan luar, lebar 17 mm, tebal 1,5 mm; pita luar cembung dan menyempit di ujung
def jalur(depan):
    def S(a,ph,o=0.,lebar=.0085):
        a,ph=np.broadcast_arrays(np.asarray(a,float),np.asarray(ph,float)); w=a*lebar; A,B=(AX,AZ) if depan else (AZ,AX); kk=np.sqrt(np.clip(1-(w/A)**2,0,1)); p=np.stack([w,HD*kk*np.sin(ph),B*kk*np.cos(ph)],-1) if depan else np.stack([B*kk*np.cos(ph),HD*kk*np.sin(ph),w],-1); n=u_(p/np.array([AX,HD,AZ])**2); return p+n*(np.asarray(o)[...,None] if np.ndim(o) else o)+[0,YR,CZ]
    return S
def pitaluar(S,p0,p1,nm='kabuto_pita__besi',teb=.0015,cb=.0024):
    ph=np.linspace(p0,p1,33); us=np.linspace(-1,1,9); U,V_=np.meshgrid(us,ph,indexing='ij'); e=np.clip(np.minimum(V_-p0,p1-V_)/.55,0,1); lb_=.0062+.0023*np.sin(e*np.pi/2)
    A=np.stack([S(us[i],ph,.0004+cb*(1-us[i]**2)+teb,lb_[i]) for i in range(9)]); B=np.stack([S(us[i],ph,.0002+cb*(1-us[i]**2),lb_[i]) for i in range(9)]); T=np.concatenate([A,B[::-1],A[:1]]); m=kisi(T); c=np.concatenate([(A+B)/2,((A+B)/2)[::-1],((A+B)/2)[:1]]).reshape(-1,3); m=m if ((m[0]-c)*m[1]).sum()>0 else (m[0],-m[1],m[2][:,::-1]); K.tambah(nm,m[:3])
SD,SS=jalur(True),jalur(False); e0=W(1.5); pitaluar(SD,e0,np.pi-e0); pitaluar(SS,e0,np.pi/2-W(6)); pitaluar(SS,np.pi/2+W(6),np.pi-e0)
for S in(SD,SS): K.lembar('kabuto_kubah__besi',lambda a,v,S=S:S(a,W(-2)+v*W(184),0.),np.linspace(-1,1,5),np.linspace(0,1,33),-.0027,.0014,rujuk)      # pita datar di sisi dalam
def paku(nm,p,n,r=.0026,sk=.62): n=u_(np.asarray(n,float)); a=u_(np.cross(n,[.3,.9,.2])); R=np.stack([a,np.cross(n,a),n],1); KP=Kaku(); KP.bola('x',np.zeros(3),r,(1,1,sk),1); [K.tambah(nm,(m[0]@R.T+p,m[1]@R.T,m[2])) for m in KP.hasil().values()]
for S,L in((SD,(10,38,64,116,142,170)),(SS,(10,38,64,116,142,170))):
    for f in L: p=S(0.,W(f),.0040); paku('kabuto_pita__besi',p,p-S(0.,W(f),0.))
# lempeng puncak dan duri
SP=lambda a,b_:SD(a*np.interp(np.abs(b_),[0,.35,.6,1],[1,1,.62,.5]),np.pi/2+b_*.17,.0030,.0165); K.lembar('kabuto_pita__besi',SP,np.linspace(-1,1,7),np.linspace(-1,1,11),0.,.0014,lambda Q:Q*0+[0,1,0])
for sx in(1,-1):
    for sz in(1,-1): p=SP(np.array(sx*.62),np.array(sz*.32)); paku('kabuto_pita__besi',p+[0,.0014,0],[sx*.1,1,sz*.1],.0019)
yt=YR+HD+.0040; s4=lambda r,y:np.array([[r,y,CZ],[0,y,CZ+r],[-r,y,CZ],[0,y,CZ-r]]); lv=[s4(.0058,yt-.0004),s4(.0048,yt+.003),s4(.0005,yt+.026)]
for i in range(2):
    for j_ in range(4): Q=np.array([lv[i][j_],lv[i][(j_+1)%4],lv[i+1][(j_+1)%4],lv[i+1][j_]]); n=u_(np.cross(Q[1]-Q[0],Q[3]-Q[0])); n=n*np.sign(n@(Q.mean(0)-[0,Q.mean(0)[1],CZ])); f=np.array([[0,1,2],[0,2,3]]); f=f if np.cross(Q[1]-Q[0],Q[2]-Q[0])@n>0 else f[:,::-1]; K.tambah('kabuto_pita__besi',(Q,np.tile(n,(4,1)),f))
for t in np.r_[W(np.array([24,45,66,114,135,156])),-W(np.array([24,45,66,114,135,156]))]: p=kubah(t,W(5),.0002); paku('kabuto_dahi__besi',p,p-kubah(t,W(5),-.001),.0024)
# ================= pelindung mata: medan halus, lalu garis hias =================
def zm(x,y):      # muka belakang pelindung mata: mengikuti pita dahi, maju di depan hidung
    x=np.asarray(x,float); y=np.asarray(y,float); z=CZ+(AZ+T1)*np.sqrt(np.clip(1-(x/(AX+T1))**2,.05,1)); tr=ss((.016-y)/.05); return z+.0004+.0075*tr*np.exp(-(x/.026)**2)-.0030*tr*ss((np.abs(x)-.030)/.03)
h=.0011; gm=Grid([-.082,-.054,.030],[.082,.042,.136],h); xs,ys=gm.X[:,0,0],gm.Y[0,:,0]; import cv2 as cv
sk=8; ims=np.zeros((gm.n[1]*sk,gm.n[0]*sk),np.uint8); kp=lambda p:np.round(np.stack([(p[:,0]/1000-xs[0])/h*sk+sk/2-.5,(p[:,1]/1000-ys[0])/h*sk+sk/2-.5],1)*16).astype(np.int32); cv.fillPoly(ims,[kp(luarp)],255,cv.LINE_8,4); cv.fillPoly(ims,[kp(lh),kp(lh*[-1,1])],0,cv.LINE_8,4)
dd=(cv.distanceTransform(255-ims,cv.DIST_L2,5)-cv.distanceTransform(ims,cv.DIST_L2,5)); dd=cv.resize(dd,(gm.n[0],gm.n[1]),interpolation=cv.INTER_AREA).T*h/sk; D2=np.repeat(dd[:,:,None],gm.n[2],2)
ZZ=zm(gm.X,gm.Y); tb=.0032+.0014*np.clip(-D2/.006,0,1); gz=np.sqrt(1+(np.gradient(ZZ[:,:,0],h,axis=0)**2+np.gradient(ZZ[:,:,0],h,axis=1)**2))[:,:,None]; sd=np.maximum((gm.Z-ZZ-tb*gz)/gz,-(gm.Z-ZZ)/gz); f=np.maximum(D2,sd)+np.maximum(0,.0010-np.sqrt(np.maximum(D2+.0010,0)**2+np.maximum(sd+.0010,0)**2)*0)*0
r=.0009; f=np.sqrt(np.maximum(D2+r,0)**2+np.maximum(sd+r,0)**2)-r+np.minimum(np.maximum(D2+r,sd+r),0); jala(gm,'kabuto_mata__besi',f.astype(F4),7500)
mk=lambda p,o:np.stack([p[:,0]/1000,p[:,1]/1000,zm(p[:,0]/1000,p[:,1]/1000)+o],1); ng=0
ke_tepi=lambda p:-N.map_coordinates(dd,((np.asarray(p,float)/1000-[xs[0],ys[0]])/h).T,order=1)*1000      # mm ke tepi terdekat, positif di dalam
tebal=lambda p:.0032+.0014*np.clip(ke_tepi(p)/6,0,1)
c0_=lh.mean(0); aa=np.arctan2(lh[:,1]-c0_[1],lh[:,0]-c0_[0]); 
for a_ in np.linspace(-np.pi,np.pi,27)[:-1]:      # garis seperti bulu mata, tegak lurus lubang mata
    i=np.argmin(np.abs(np.angle(np.exp(1j*(aa-a_))))); t_=lh[(i+2)%len(lh)]-lh[i-2]; n_=np.array([t_[1],-t_[0]])/np.linalg.norm(t_); n_=n_*np.sign(n_@(lh[i]-c0_)); s=np.linspace(.8,22,60); L_=lh[i]+n_*s[:,None]; dlm=ke_tepi(L_)>.7; e=len(s) if dlm.all() else np.argmin(dlm); 
    if s[max(e-1,0)]>14 or e<8 or L_[e-1,0]<6: continue
    L_=L_[np.linspace(0,e-1,6).astype(int)]
    for sg in(1,-1): Q=L_*[sg,1]; gz_=1.; K.pipa('kabuto_mata__garis_hias',mk(Q,tebal(Q)*1.0+.0003),.00100,ns=5); ng+=1
print('garis hias',ng)
for x,y in((25,32),(-25,32),(68,10.5),(-68,10.5),(0,9.5)): Q=np.array([[x,y]]); p=mk(Q,tebal(Q)+.0006)[0]; n=np.array([x/1000/AX**2,0,(p[2]-CZ)/AZ**2]); paku('kabuto_mata__besi',p,n,.0032,.6)
# ================= lapisan dalam (perkiraan) =================
Sd=lambda t,v:np.where((v<.35)[...,None],ring(t,(YB+.010)+(YR-YB-.010)*np.clip(v/.35,0,1)),kubah(t,np.clip((v-.35)/.65,0,1)*W(89.5))); u1=np.linspace(-np.pi,np.pi,49); L_=[]
for o,nr in((-.0032,1),(-.0062,-1)):
    U,V_=np.meshgrid(u1,np.linspace(0,1,15),indexing='ij'); Q=Sd(U,V_); n=u_((Q-[0,YR,CZ])*np.where((Q[...,1:2]>YR),1/np.array([AX,HD,AZ])**2,np.array([1/AX**2,0,1/AZ**2]))); m=kisi(Q+n*o); m=m if ((m[1].reshape(Q.shape)*n).sum()*nr)>0 else (m[0],-m[1],m[2][:,::-1]); K.tambah('kabuto_dalam__linen',m[:3])
K.pipa('kabuto_dalam__linen',ring(a,np.maximum(YB+.010,bwh(a)+.004),-.0047),.0024,True,ns=6)
tg=W(np.array([88,92])); 
# ================= cincin di tepi helm dan tirai rantai =================
rc=[]; AW,AK_=W(68),W(292); s_=np.linspace(AW,AK_,600); L=np.r_[0,np.cumsum(np.linalg.norm(np.diff(ring(s_,YB),axis=0),axis=1))]; n17=17; tc=np.interp(np.linspace(.004,L[-1]-.004,n17),L,s_); print('jarak cincin cm',round(L[-1]/(n17-1)*100,2)); th_=np.linspace(0,2*np.pi,13)[:-1]
for t in tc: p=ring(t,YB-.0006,T1/2); n=u_(p-ring(t,YB-.0006,-.01)); K.pipa('kabuto_tirai__besi_gelap',p+np.outer(np.cos(th_),n)*.0048+np.outer(np.sin(th_),[0,1,0])*.0048,.0011,True,ns=5)
with antre():
    t=np.arctan2(X/AX,(Z-CZ)/AZ); at=np.abs(t); y0=YB-.004; dy=np.clip(y0-Y,0,.3); mk_=.0020+.10*dy+.18*np.clip(dy-.05,0,1)*np.where(Z<0,1,.6); rr=np.sqrt((X/(AX+mk_))**2+((Z-CZ)/(AZ+mk_))**2); cone=((rr-1)*(AX+mk_)-.0010*np.sin(t*13+4*no_ if (no_:=0) else t*13)*np.clip(dy/.08,0,1)).astype(F4)
    bj=np.minimum(zr,np.minimum(jk,rb))-.0056; k_=.030; hh=np.clip(.5+.5*(cone-bj)/k_,0,1); un=(cone*(1-hh)+bj*hh-k_*hh*(1-hh)).astype(F4); un=np.minimum(g.S(un,.004),bj-.0006)
    klim=np.sqrt(X**2+((Y+.130)/1.)**2+(Z+.010)**2)-.146; klim=np.where(Y>-.11,-.05,klim); dep=np.where(Z>-.01,W(66)+.55*np.clip(dy,0,.12)-at,-1.)*.09      # terbuka di depan, supaya mulut dan janggut bebas
    jala(g,'kabuto_tirai__rantai',mx(un,-(un+.0052),Y-y0,klim,dep.astype(F4)),12000)
o={n:(m if n=='janggut__rambut' else m[:4]) for n,m in K.hasil().items()}
for n,m in lapis.items(): o[n]=m[:3] if n not in o else tuple(np.concatenate([np.asarray(o[n][i]),m[i]]) for i in(0,1))+(np.concatenate([o[n][2],np.asarray(m[2])+len(o[n][0])]),)
kep=MANEKIN['manekin'][0]; kep=kep[kep[:,1]>.02]; print('jarak kepala ke lapisan dalam mm',round((cKDTree(o['kabuto_dalam__linen'][0]).query(kep)[0].min())*1000,1)); simpan('kepala.npy',o); jumlah(o)
