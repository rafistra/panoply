# gelung, hiasan kepala daun, simpul ikat kepala, perhiasan, tombak, perisai -> /tmp/maja_k3.npy
import sys; sys.path.insert(0,'/home/claude/zirah/bengkel'); from modelkit import *
k=Kaku(); PI=np.pi
q=np.load('/tmp/maja_kepala.npz'); KF=q['k']; klo=q['lo']; kh=float(q['h']); kd=lambda p:N.map_coordinates(KF,((np.asarray(p,float)-klo)/kh).reshape(-1,3).T,order=1,mode='nearest').reshape(np.asarray(p).shape[:-1])
CZ=-.004; TK=np.linspace(0,2*PI,145)[:-1]; YK=np.linspace(-.03,.11,57); r=np.arange(.02,.115,.0008)
from scipy.interpolate import RectBivariateSpline as Rb
def radius(kd):
    RT=np.zeros((144,57))
    for j,y in enumerate(YK): p=np.stack([r[None]*np.sin(TK)[:,None],np.full((144,len(r)),y),CZ+r[None]*np.cos(TK)[:,None]],-1); f=kd(p); RT[:,j]=r[np.minimum((f<0).cumsum(1).argmax(1)+1,len(r)-1)]
    RT=N.gaussian_filter(np.maximum(RT,N.grey_closing(RT,(9,5),mode=('wrap','nearest'))),(1.5,1.0),mode=('wrap','nearest')); fr=Rb(np.concatenate([TK[-9:]-2*PI,TK,TK[:9]+2*PI]),YK,np.concatenate([RT[-9:],RT,RT[:9]]),kx=3,ky=3); return lambda t,y:fr.ev(np.asarray(t)%(2*PI),np.clip(y,YK[0],YK[-1]))
RH=radius(kd); RI=lambda t,y:RH(t,y)+.0072      # RH rambut, RI luar ikat kepala
PH=lambda rr,t,y:np.stack([rr*np.sin(t),y+0*rr,CZ+rr*np.cos(t)],-1); lu=lambda Q:(Q-[0,0,CZ])*[1,0,1]
def ybw(a): z=CZ+float(RH(np.array(a),np.array(.03)))*np.cos(a); return .036-.052*float(ss(np.array((-z-.005)/.085)))      # tepi bawah ikat kepala
# ---- ikat kepala: pita kain berlipat, rapat di dahi dan turun ke tengkuk ----
ta=np.linspace(0,2*PI,181); tb_=np.array([ybw(a) for a in ta]); tb_=N.gaussian_filter1d(tb_[:-1],3,mode='wrap'); tb_=np.append(tb_,tb_[0]); YB_=lambda a:np.interp(np.asarray(a)%(2*PI),ta,tb_)
def Sik(U,V): y=YB_(U)+.036*V+.0010*np.sin(3*U+1); lp=.0021*np.abs(np.sin(PI*(V*2.6+.18*np.sin(2*U+.6))))**.8*np.sin(np.clip(V,0,1)*PI)**.5; return PH(RH(U,y)+.0030+lp,U,y)
k.lembar('ikat__nila',Sik,np.linspace(0,2*PI,121),np.linspace(0,1,15),0.,.0030,lu)
# ---- gelung rambut di belakang atas ----
q0=np.array([0,.045,-.005]); sb=u_([0,.62,-.78]); L_=np.linspace(.05,.14,300); f=kd(q0+L_[:,None]*sb); s0=L_[np.argmax(f>0)]; pg=q0+sb*(s0+.0195); e1=np.array([1.,0,0]); e2=np.cross(sb,e1); print('gelung',pg.round(3))
ph=np.linspace(0,PI,30); az=np.linspace(0,2*PI,73); PP,AA=np.meshgrid(ph,az,indexing='ij'); pilin=np.abs(np.sin(2.5*AA+3.6*PP)); hel=np.sin(26*AA+20*PP); rr=1+.10*(pilin**.7-.6)*np.sin(PP)**.8+.010*hel*np.sin(PP); S=pg+(np.sin(PP)**.9*.0335*rr)[...,None]*(np.cos(AA)[...,None]*e1+np.sin(AA)[...,None]*e2)+(np.cos(PP)*.0250*(1+.05*(pilin-.5)))[...,None]*sb
k.tambah('rambut__rambut',luarkan(kisi(S),pg))
a=np.linspace(0,2*PI,41)[:-1]
for d_,rc in((-.0165,.0285),(-.0128,.0295)):
    c=pg+sb*d_; k.pipa('rambut__tali',c+rc*(np.cos(a)[:,None]*e1+np.sin(a)[:,None]*e2),.0024,True,ns=8)
# ---- hiasan kepala daun: bilah pipih berbuku, diselipkan di balik ikat kepala, ujungnya melengkung ke luar ----
def daun(a,panjang,lebar,lengkung):
    y0=ybw(a)+.029; yt=ybw(a)+.036+.004; ya=np.linspace(y0,yt,9); ra=np.array([float(RH(np.array(a),np.array(y))) for y in ya])+.0010; ra=np.maximum(ra,np.minimum(ra[-1]+.0,ra)); P_=[np.array([x,y]) for x,y in zip(ra,ya)]; h0=np.arctan2(ra[-1]-ra[-3],ya[-1]-ya[-3]); n=34; dl=panjang/n
    for i in range(1,n+1): t=i/n; fi=np.interp(t,[0,.18,.5,.8,1],[h0,h0*.25,np.radians(lengkung*.26),np.radians(lengkung*.70),np.radians(lengkung)]); P_.append(P_[-1]+dl*np.array([np.sin(fi),np.cos(fi)]))
    P_=np.array(P_); s_=np.concatenate([[0],np.cumsum(np.linalg.norm(np.diff(P_,axis=0),axis=1))]); LT=s_[-1]; L0=LT-panjang; C=N.gaussian_filter1d(P_,1.0,axis=0,mode='nearest'); C[0]=P_[0]
    from scipy.interpolate import interp1d
    fr_,fy_=[interp1d(s_/LT,C[:,i],kind='cubic',fill_value='extrapolate') for i in(0,1)]; er=np.array([np.sin(a),0,np.cos(a)]); et=np.array([np.cos(a),0,-np.sin(a)]); m0=L0/LT
    def S(U,V): v_=np.clip((V-m0)/(1-m0),0,1); w=lebar/2*np.interp(v_,[0,.45,.72,.86,.95,1],[.92,1.0,.90,.66,.36,.05]); ruas=(v_*4)%1; tb=.0011*(1-ruas)*(v_>0)*(v_<.98)+.0011*np.clip(1-np.abs(U)*2.2,0,1); x=U*w; lk=x**2/(2*.090); rr=fr_(V)-lk*np.clip(1-v_,.25,1)+tb; return np.stack([0*rr,fy_(V),0*rr+CZ],-1)+rr[...,None]*er+x[...,None]*et
    vs=np.unique(np.concatenate([[0,m0*.5,m0],m0+(1-m0)*np.concatenate([np.array([q+i/4 for i in range(4) for q in(.003,.08,.17,.246)]),[.90,.94,.97,.99,1]])])); k.lembar('jamang__lontar',S,np.linspace(-1,1,9),vs,0.,.0010,lambda Q:er+0*Q)
daun(0.,.064,.0215,50)
for sg in(1,-1):
    for a_,pj,lb,lg in((20,.062,.0215,58),(40,.061,.0215,70),(61,.060,.0215,84),(83,.058,.021,94),(105,.054,.021,98),(127,.049,.020,96)): daun(sg*np.radians(a_),pj,lb,lg)
# simpul ikat kepala di tengkuk, dua ujung kain pendek
c=PH(RI(np.array(PI),np.array(.002))+.0055,np.array(PI),np.array(.002)); a=np.linspace(0,2*PI,25); b=np.linspace(-PI/2,PI/2,13); A,B_=np.meshgrid(a,b,indexing='ij'); rr=1+.09*np.sin(A*4+B_*2); k.tambah('ikat__nila',luarkan(kisi(c+np.stack([np.cos(B_)*np.cos(A)*.0170*rr,np.cos(B_)*np.sin(A)*.0135*rr,np.sin(B_)*.0120],-1)),c))
body_=trimesh.Trimesh(v,Fb,process=False); bt=cKDTree(titik_permukaan(v,Fb,.004)); 
for sg,L_,o in((1,.085,.012),(-1,.066,.010)):
    y=np.linspace(0,1,18)
    def Sp(U,V,sg=sg,L_=L_,o=o): x=sg*(.004+.020*np.clip(V,0,1)**.8)+U*(.007+.013*np.clip(V*1.5,0,1)); yy=c[1]-.006-L_*V; z=np.interp(yy,[-.12,-.09,-.06,-.03,0,.02],[-.092,-.084,-.086,-.100,-.117,-.121])-.004-.0030*np.cos(U*4+sg)-.0045*np.clip(np.sin(V*3.1),0,1); return np.stack([x,yy,z],-1)
    k.lembar('ikat__nila',Sp,np.linspace(-1,1,11),y,0.,.0018,lambda Q:np.array([0,0,-1.])+0*Q)
# anting bundar di cuping
for sg in(1,-1):
    R=Ro.from_euler('zy',[-90*sg,-8*sg],degrees=True).as_matrix(); r_=np.array([0,.0075,.0085,.0125,.0138,.0132,.0105,.0100,.0060,.0040,0]); yy=np.array([-.0040,-.0040,-.0030,-.0030,-.0005,.0020,.0030,.0012,.0016,.0040,.0050]); m=putar_bubut(r_,yy,nj=32)
    c_=np.array([0,0,0.]); v0,n0,f0=m[0]; n0=np.where(((v0)*n0).sum(1).sum()>0,1,-1)*n0; k.tambah('perhiasan__emas',(v0@R.T+[sg*.0835,-.0415,-.001],n0@R.T,f0))
# gelang: mengikuti penampang lengan
ray=body_.ray
def keliling(A0,ax,ss_,n=48):
    ax=u_(ax); e1=u_(np.cross(ax,[0,0,1.])); e2=np.cross(ax,e1); a=np.arange(n)*2*PI/n; d=np.cos(a)[:,None]*e1+np.sin(a)[:,None]*e2; T=np.zeros((n,len(ss_)))
    for j,s in enumerate(ss_):
        o=A0+ax*s; loc,ir,_=ray.intersects_location(np.repeat(o[None],n,0),d,multiple_hits=False); T[ir,j]=np.linalg.norm(loc-o,axis=1)
    T=np.where(T==0,np.median(T),T); return N.gaussian_filter1d(T,1.5,axis=0,mode='wrap'),d
E0,H0=P['elbow'],P['hand']; S0=P['shoulder']
def cincin(nm,A0,ax,T,d,ss_,s,of,rp,tutup=True):
    r=np.array([np.interp(s,ss_,t) for t in T])+of; return pipa(A0+u_(ax)*s+r[:,None]*d,rp,True,8)
ax=u_(H0-E0); L=np.linalg.norm(H0-E0); sw=np.linspace(L-.075,L-.012,10); T,d=keliling(E0,ax,sw); print('pergelangan r',T.mean(0).round(4))
def pita_gelang(nm,A0,ax,T,d,ss_,prof,mat):
    s=np.array([p[0] for p in prof]); of=np.array([p[1] for p in prof]); R=np.stack([np.interp(s,ss_,t) for t in T]); R=np.maximum(R,0)+of[None]; Q=A0+ax*s[None,:,None]+R[...,None]*d[:,None]; Q=np.concatenate([Q,Q[:1]]); m=kisi(Q); cc=np.repeat((A0+ax*s[:,None])[None],len(Q),0).reshape(-1,3); return m if ((m[0]-cc)*m[1]).sum()>0 else (m[0],-m[1],m[2][:,::-1])
G={}
prof=[(L-.052,.0004),(L-.052,.0032),(L-.050,.0040),(L-.046,.0030),(L-.034,.0028),(L-.030,.0040),(L-.026,.0085),(L-.0235,.0115),(L-.0220,.0118),(L-.0215,.0105),(L-.026,.0040),(L-.030,.0004)]
G['gelang']=[pita_gelang('g',E0,ax,T,d,sw,prof,'emas')]+cincin('g',E0,ax,T,d,sw,L-.040,.0034,.0018)
for nm,b in(('gelang','perhiasangelang'),):
    for sd,sg in(('ki',1),('ka',-1)): k.isi(f'{b}_{sd}__emas',G[nm] if sg==1 else cermin(G[nm]))
# ================= tombak: Y ke atas, titik nol di genggaman =================
YB,YT=-1.205,.300
y=np.linspace(YB+.004,YT+.03,40); k.loft('tombak__kayu',y,0.,.0128-.0014*np.clip((y-YB)/(YT-YB),0,1),.0128-.0014*np.clip((y-YB)/(YT-YB),0,1),18)
yy=YT+np.array([-.030,-.029,-.020,-.012,0,.012,.026,.034,.040,.0405]); k.loft('tombak__emas',yy,0.,[.0128,.0140,.0140,.0128,.0126,.0128,.0165,.0165,.0110,.008],[.0128,.0140,.0140,.0128,.0126,.0128,.0165,.0165,.0110,.008],22)
yl=np.linspace(YT-.100,YT-.034,90); rr=.0119+.0014*np.abs(np.sin((yl-yl[0])*PI/.0044)); k.loft('tombak__tali',yl,0.,rr,rr,14)
yb_=np.concatenate([[0,.012,.024],np.linspace(.04,.20,14),.25-.05*np.linspace(1,0,12)[1:]**1.3]); tb=yb_/.25; w=np.interp(tb,[0,.05,.10,.16,.34,.55,.80,.94,1],[.0075,.0070,.0085,.0155,.0215,.0178,.0100,.0040,.0003]); w=np.maximum(N.gaussian_filter1d(w,.8),.0003); te=np.interp(tb,[0,.1,.2,.8,1],[.0070,.0058,.0044,.0030,.0004]); u=np.linspace(-1,1,13); S=np.stack([w[:,None]*u,np.repeat((YT+.038+yb_)[:,None],13,1),te[:,None]*(1-np.abs(u)[None]**1.3)],-1); uv=np.stack([.5+S[...,0]/.06,S[...,1]/.26],-1).reshape(-1,2)
for sg in(1,-1): m=kisi(S*[1,1,sg]); m=m if m[1][:,2].sum()*sg>0 else (m[0],-m[1],m[2][:,::-1]); k.tambah('tombak__pamor',(*m,uv))
yy=YB+np.array([-.030,-.0295,-.020,.045,.050,.0505]); k.loft('tombak__emas',yy,0.,[.004,.0055,.0095,.0145,.0145,.0125],[.004,.0055,.0095,.0145,.0145,.0125],20)
# ================= perisai bundar rotan: Z ke lawan =================
RP=.240; zp=lambda r:-.040*(np.asarray(r)/RP)**2; pit=.0125; rr=np.concatenate([[.0008],np.linspace(.012,RP-.002,45)]); a=np.linspace(0,2*PI,81)
for z0,sg,nm in((0,1,'perisai__rotan'),(-.0085,-1,'perisai__rotan')):
    rq=rr if sg>0 else rr[::3]; aq=a if sg>0 else a[::2]; bump=(.0011*np.abs(np.sin(rq/pit*PI))) if sg>0 else 0*rq; S=np.stack([rq[:,None]*np.cos(aq),rq[:,None]*np.sin(aq),np.repeat((zp(rq)+z0+bump)[:,None],len(aq),1)],-1); m=kisi(S); m=m if m[1][:,2].sum()*sg>0 else (m[0],-m[1],m[2][:,::-1]); uv=np.stack([np.repeat(aq[None]/(2*PI)*10,len(rq),0),np.repeat((rq/(4*pit))[:,None],len(aq),1)],-1).reshape(-1,2); k.tambah(nm,(*m,uv))
a=a[:-1]; k.pipa('perisai__tali_perisai',np.stack([RP*np.cos(a),RP*np.sin(a),0*a+zp(RP)-.004],1),.0088,True,ns=12)
for i in range(36): t=i*2*PI/36; b=np.arange(10)*2*PI/10; c=np.array([RP*np.cos(t),RP*np.sin(t),zp(RP)-.004]); er=np.array([np.cos(t),np.sin(t),0]); et=np.array([-np.sin(t),np.cos(t),0]); k.pipa('perisai__lilit',c+.0096*(np.cos(b)[:,None]*er+np.sin(b)[:,None]*np.array([0,0,1.]))+et*(.0012*np.sin(b))[:,None],.0014,True,ns=4)
np.save('/tmp/maja_k3.npy',np.array(k.hasil(),dtype=object),allow_pickle=True); print({n:len(m[2]) for n,m in k.hasil().items()})
