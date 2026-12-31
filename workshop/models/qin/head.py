# rambut: sanggul tinggi di kanan ubun-ubun, tiga kepang tipis yang bertemu di belakang kepala dengan jepit putih, tali dan pita merah -> kepala.npy
from toolkit import *
K=Kaku(); LO=np.array([-.150,-.140,-.150]); g=Grid(LO,[.150,.262,.150],.003)
q=np.load(SINI+'medan.npz')['dT']; p_=np.stack([g.X,np.minimum(g.Y,.150),g.Z],-1); d=sampel(q,np.array([-.47,yF-.04,-.40]),.004,p_).astype(F4); d=np.where(g.Y>.150,np.maximum(d,g.Y-.150),d).astype(F4); X,Y,Z=g.X,g.Y,g.Z; aX=np.abs(X)
th=np.arctan2(X,Z+.012); smn=lambda a,b,k=.010:np.minimum(a,b)-np.maximum(k-np.abs(a-b),0)**2/(4*k)
# sanggul: gulungan bulat tinggi, sedikit miring ke kanan pemakai (-x)
G0=np.array([-.036,.111,-.026]); up=u_(np.array([-.30,1.,-.10])); e1=u_(np.cross(up,[0,0,1.])); e2=np.cross(e1,up); R_=np.stack([X,Y,Z],-1)-G0; t=R_@up; u=R_@e1; v=R_@e2; rr_=np.hypot(u,v); fi=np.arctan2(u,v)
lil=.0016*np.sin(fi*2+t*2*np.pi/.019); rs=np.interp(t,[-.02,.0,.012,.020,.030,.050,.068,.080,.088],[.040,.034,.0225,.0215,.0290,.0345,.0320,.0215,.004]); sg_=np.maximum(np.maximum(rr_-rs,t-.086),-.02-t)*.85-lil*ss((t-.018)/.012)-.0006*np.sin(fi*30+t*170)
# rambut kepala disisir ke arah sanggul
ar=np.arctan2(X-G0[0],Z-G0[2]); alur=.0010*np.sin(ar*44+5*np.sin(Y*26))+.0006*np.sin(ar*93+2)
garis=np.interp(np.abs(th),[0,.50,.90,1.20,1.45,1.70,2.05,3.15],[.074,.069,.048,-.004,.022,.014,-.052,-.068])
rb=smn(g.S(d,.004)-.0050-alur,sg_,.012); rb=g.S(rb.astype(F4),.0022); sel=np.where(Y>.105,-1.,garis-Y); jala(g,'rambut__rambut_kepala',mx(rb,np.where(Y>.112,-1.,-(rb+.0085)).astype(F4),sel),8200)
KR=Kulit(rb,g.lo,g.h)
# tiga kepang: kiri dan kanan dari pelipis, satu dari tengkuk, bertemu di belakang kepala
PT=np.array([.006,.010,-.140]); PT=KR.tempel(PT,.004)
def kepang(A,r=.0050,mel=.0024):
    q=Cs(np.linspace(0,1,len(A)),np.array(A))(np.linspace(0,1,60)); q=KR.tempel(q,r*.62,6); q=N.gaussian_filter1d(q,1.6,axis=0,mode='nearest'); L=np.concatenate([[0],np.cumsum(np.linalg.norm(np.diff(q,axis=0),axis=1))]); n=int(L[-1]/.0021); s=np.linspace(0,L[-1],n); q=np.stack([np.interp(s,L,q[:,i]) for i in range(3)],1); T=u_(np.gradient(q,axis=0)); n_=KR.n(q); b=u_(np.cross(T,n_)); w=2*np.pi*s/.0150
    for k in range(3): f=w+k*2*np.pi/3; K.pipa('rambut__rambut_kepala',q+b*(mel*np.sin(f))[:,None]*1.15+n_*(.0011*np.sin(2*f))[:,None],r*.52*np.interp(s,[0,.006,L[-1]-.004,L[-1]],[.5,1,1,.8]),ns=5)
    return q
for sg in(1,-1): kepang([[sg*.074,.052,.052],[sg*.082,.040,.008],[sg*.078,.030,-.045],[sg*.052,.018,-.108],PT+[sg*.008,.001,0]])
kepang([[.004,-.066,-.095],[.005,-.045,-.112],[.006,-.018,-.130],PT+[0,-.008,0]])
n_=KR.n(PT); x=u_(np.cross([0,1.,0],n_)); y=np.cross(n_,x); fr=lambda Q:PT+np.asarray(Q)[:,:1]*x+np.asarray(Q)[:,1:2]*y+np.asarray(Q)[:,2:]*n_
keping(K,'rambut__klip',bulatkan(.030,.030,.003,3),.0015,.0062,fr,.0008)
q=kepang([PT+[0,.012,0],[-.004,.070,-.122],[-.022,.112,-.088],[-.034,.134,-.058]]) if 0 else None
# tali merah di pangkal sanggul dan pita yang ujungnya jatuh ke depan
W3=lambda f,t_,r:G0+up*np.asarray(t_)[...,None]+(np.sin(f)*r)[...,None]*e1+(np.cos(f)*r)[...,None]*e2
f=np.linspace(0,2*np.pi,49)[:-1]
for t_,r in((.0095,.0222),(.0140,.0215),(.0185,.0222)): K.pipa('rambut__pita_merah',W3(f,0*f+t_,r+.0*f),.0027,True,ns=7)
f0=W(-14); c=W3(np.array(f0),.0140,np.array(.0250)); K.bola('rambut__pita_merah',c,.0068,(1.15,.9,.8),2)
for sg,pj in((1,.062),(-1,.050)):
    P_=Cs([0,1,2,3],np.array([c,c+[sg*.012,.006,.012],c+[sg*.021,-.004,.030],c+[sg*.026,-.022,.046]]))(np.linspace(0,3,22)); a_=KR.at(P_); P_=P_+KR.n(P_)*np.maximum(.0032-a_,0)[:,None]; T=u_(np.gradient(P_,axis=0)); n2=KR.n(P_); b=u_(np.cross(T,n2)); w=np.interp(np.linspace(0,1,22),[0,.25,1],[.004,.0095,.0120]); U=np.linspace(-1,1,5); S=P_[:,None]+b[:,None]*(w[:,None]*U)[...,None]+n2[:,None]*(.0016*np.cos(U*np.pi)*1)[None,:,None]
    f_=RegularGridInterpolator((np.arange(22.),U),S,bounds_error=False,fill_value=None) if 'RegularGridInterpolator' in globals() else __import__('scipy.interpolate',fromlist=['x']).RegularGridInterpolator((np.arange(22.),U),S,bounds_error=False,fill_value=None); FS=lambda a,b_:f_(np.stack(np.broadcast_arrays(np.asarray(a,float),np.asarray(b_,float)),-1)).reshape(np.broadcast(a,b_).shape+(3,)); K.lembar('rambut__pita_merah',FS,np.arange(22.),U,0.,.0012,lambda Q:Q-G0*[1,0,1])
o={n:m[:3] for n,m in K.hasil().items()}; o['rambut__rambut_kepala']=sambung([lapis['rambut__rambut_kepala'][:3],o['rambut__rambut_kepala']]); simpan('kepala.npy',o); jumlah(o); print('puncak sanggul y',o['rambut__rambut_kepala'][0][:,1].max().round(3))
