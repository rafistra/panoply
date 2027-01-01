# mangkuk runcing bertepi, pelindung leher, lambang roda, jambul dan tirai bulu -> helm.npy
from toolkit import *
class Runcing(Helm):      # penampang seperti biji almond: makin ke atas makin tajam di depan dan belakang
    def B(s,t,f,o=0.): t,f=np.broadcast_arrays(np.asarray(t,float),np.asarray(f,float)); H_=np.sin(f); r=(1-np.clip(H_,0,1)**1.95)**(1/1.62); p=np.interp(H_,[0,.25,.6,1],[1.86,1.62,1.45,1.35]); az=np.where(np.cos(t)>0,s.azf,s.azb); q=1/((np.abs(np.sin(t))/s.ax)**p+(np.abs(np.cos(t))/az)**p)**(1/p); c=np.cos(f)**.5; return np.stack([(q*r+o*c)*np.sin(t),s.C[1]+(s.ay+o)*H_,s.C[2]+(q*r+o*c)*np.cos(t)],-1)
H=Runcing(ax=.105,azf=.122,azb=.123,yp=.236,yb=.026); k=H.K; t6=np.linspace(0,2*np.pi,97)[:-1]; fs=np.linspace(0,W(89.3),30); k.tambah('kabuto_batok__besi_coklat',putar_jala(H.B(t6[:,None],fs[None]),H.luar)); k.tambah('kabuto_batok__lak_dalam',putar_jala(H.B(t6[:,None],fs[None],-.0024),lambda Q:-H.luar(Q)))
V=np.asarray(MANEKIN['manekin'][0]); h=V[V[:,1]>H.C[1]]; d=h-H.C; tt=np.arctan2(d[:,0],d[:,2]); ff=np.arcsin(np.clip(d[:,1]/H.ay,0,.999)); g=np.hypot(*(H.B(tt,ff)-H.C)[:,[0,2]].T)-np.hypot(d[:,0],d[:,2]); print('ruang kepala mm',round(g.min()*1000,1))
k.pipa('kabuto_batok__besi_gelap',[H.B(0.,W(89))+[0,-.002,0],H.B(0.,W(89))+[0,.006,-.002],H.B(0.,W(89))+[0,.011,-.007]],[.0036,.0028,.0012],ns=7)
SL=lambda a,v:H.B(a,0*np.asarray(a,float))*[1,0,1]+np.stack(np.broadcast_arrays(0.,H.C[1]-(H.C[1]-H.yb)*np.asarray(v,float),0.*np.asarray(a,float)),-1); rs=lambda Q:(Q-H.C)*[1,0,1]; a=np.linspace(0,2*np.pi,97); k.lembar('kabuto_batok__besi_coklat',SL,a,np.linspace(0,1,4),0.,.0022,rs)
def Sr(a,v): a,v=np.broadcast_arrays(np.asarray(a,float),np.asarray(v,float)); q=SL(a,0*a+1.); w=.014+.024*np.clip(np.cos(a),0,1)**1.5+.004*np.clip(-np.cos(a),0,1); n=np.stack([np.sin(a),0*a,np.cos(a)],-1); return q+n*(w*v)[...,None]+np.stack([0*a,-.004*v-.006*np.abs(np.sin(a))*v,0*a],-1)
up=lambda Q:np.array([0,1.,0])+0*Q; k.lembar('kabuto_batok__besi_coklat',Sr,a,np.linspace(0,1,5),0.,.0022,up); q,_=tata(Sr,a[:-1],1.,.0011,up); k.pipa('kabuto_batok__besi_coklat',q,.0026,True,ns=7)
for x in np.linspace(0,2*np.pi,15)[:-1]: q=SL(np.array(x),np.array(.10)); k.bola('kabuto_batok__besi_gelap',q+u_(rs(q))*.0030,.0052,(1,1,1),1)
H.leher(lambda k_,nm,S,n,r:sisik(k_,nm,S,n,r,'odoshi_biru',nu=49,mimi='tali_biru'),5,lebar=.185,turun=.120,buka_=56,belakang=.014,depan=.140,y=.002,pang=.95)
# lambang roda emas di kedua ujung depan
for sg in(1,-1):
    q,n=tata(H.SS,-sg*.955,.30,.0075,lambda Q:Q-np.array([0,-.3,0])); u=u_(np.cross([0,1,0],n)); w=np.cross(n,u); r=np.linspace(0,2*np.pi,25)[:-1]; o=q+n*.002; k.pipa('kabuto_hias__emas',o+np.outer(np.cos(r)*.0165,u)+np.outer(np.sin(r)*.0165,w),.0020,True,ns=6); k.pipa('kabuto_hias__emas',o+np.outer(np.cos(r)*.0065,u)+np.outer(np.sin(r)*.0065,w),.0018,True,ns=6); k.isi('kabuto_hias__lak',[m for m in lembar(lambda a,v:o+np.asarray(v)[...,None]*.0165*(np.cos(a)[...,None]*u+np.sin(a)[...,None]*w),np.linspace(0,2*np.pi,25),np.linspace(.01,1,3),-.0020,.0012,lambda Q:n+0*Q)])
    for x in np.linspace(0,2*np.pi,9)[:-1]: e=np.cos(x)*u+np.sin(x)*w; k.pipa('kabuto_hias__emas',[o+e*.006,o+e*.0165],.0014,ns=5)
# bulu: tirai di sekeliling sisi dan belakang, jambul dari belakang helm
rn=np.random.default_rng(3); rl=lambda Q:Q-np.array([0,-.3,0]); G=[]
for a_ in np.linspace(-.97,.97,120):
    v=np.linspace(-.02,1.0,7); pj=rn.uniform(.85,1.35); aa=a_+rn.normal(0,.006)+np.linspace(0,rn.normal(0,.03),7); p,n=tata(H.SS,np.clip(aa,-1,1),np.clip(v*pj,0,1),.0120+.006*rn.random(),rl); lb=np.maximum(v*pj-1,0); p=p-np.outer(lb*.115,[0,1,0]); p[0]=H.B(np.pi+a_*(np.pi-W(56)),0.,.006)-[0,.020,0]; G.append(Cs(np.arange(7),p)(np.linspace(0,6,10)))
helai(k,'kabuto_bulu__bulu',G,.0044); G=[]; c0=np.array([0,.085,-.150]); k.pipa('kabuto_bulu__besi_gelap',[c0+[0,-.030,.012],c0+[0,-.010,-.012],c0+[0,.012,-.014]],.0060,ns=8)
for i in range(230):
    th=rn.normal(0,.78); el=rn.uniform(.0,1.); L_=rn.uniform(.34,.50); d=np.array([np.sin(th)*.9,0,-np.cos(th*.75)]); d=u_(d); up_=.050+.055*el; out=.045+.065*el; s=np.linspace(0,1,13); p=c0+np.outer(out*(1-np.exp(-s*4))+.060*s,d)+np.outer(up_*np.sin(np.clip(s*2.6,0,np.pi/2*1.15))*(1-.25*s)-L_*np.clip(s-.16,0,1)**1.25,[0,1,0])+np.outer(np.sin(s*rn.uniform(5,9)+rn.uniform(0,6))*.006*s,[1,0,.4]); G.append(p)
def jauh(p):      # bulu tidak menembus helm dan pelindung leher
    v=(H.C[1]-.004-p[:,1])/.134; t=np.arctan2(p[:,0],p[:,2]-H.C[2]); aa=np.clip(((t%(2*np.pi))-np.pi)/(np.pi-W(56)),-1,1); q=H.SS(aa,np.clip(v,0,1.)); r0=np.hypot(q[:,0],q[:,2]-H.C[2])+.016; q2=H.B(t,np.arcsin(np.clip((p[:,1]-H.C[1])/H.ay,0,.99)),.008); r0=np.where(p[:,1]>H.C[1],np.hypot(q2[:,0],q2[:,2]-H.C[2]),r0); r=np.hypot(p[:,0],p[:,2]-H.C[2]); f=np.maximum(r,np.where(p[:,1]<-.20,np.maximum(r0-.004,0),r0)); f[0]=r[0]; f=np.maximum(f,g1(f,1.)); return np.stack([f*np.sin(t),p[:,1],H.C[2]+f*np.cos(t)],1)
helai(k,'kabuto_bulu__bulu',[jauh(p) for p in G],.0052)
H.dalam('kain_kyahan'); H.dagu(np.concatenate([titik({'m':MANEKIN['manekin']},.003),titik(saring(muat('topeng.npy'),'menpo__topeng'),.003)]),'kain_putih',.0066)
D=H.hasil(); simpan('helm.npy',D); jumlah(D)
