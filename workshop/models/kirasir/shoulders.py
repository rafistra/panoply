"""pauldron besar kiri dan kanan yang sama: pelat depan bulat menutup ketiak, bilah kecil ke lengan"""
from toolkit import *
P0=np.array([[.040,-.258,-.032],[.085,-.266,-.032],[.135,-.287,-.033],[.178,-.327,-.034],[.207,-.378,-.034],[.226,-.435,-.035],[.243,-.490,-.035]]); T0=np.concatenate([[0],np.cumsum(np.linalg.norm(np.diff(P0,axis=0),axis=1))]); C,Tn,_=garis(P0,T0)
def O(v_): t=Tn(v_); return u_(np.stack([-t[...,1],t[...,0],0*t[...,0]],-1))
Q=lambda v_:np.broadcast_to([0,0,1.],np.shape(v_)+(3,))
vq=np.linspace(-.02,.30,140); cq=C(vq)
def luar(p): q=np.asarray(p).reshape(-1,3); i=((q[:,None]-cq[None])**2).sum(-1).argmin(1); return (q-cq[i]).reshape(np.shape(p))
Lb_=np.load(D+'tmp/lengan_b.npy',allow_pickle=True).item(); ps=[m[:3] for f in('gorget','badan','punggung') for m in muat(f)[0].values()]; ps=[(m[0],m[1],m[2][m[0][m[2]][:,:,1].min(1)>-.56]) for m in ps]
B_=benda([m[:3] for m in Lb_['atas_ki'].values()]+ps,(-.02,-.60,-.26),(.36,-.10,.26)); at=gabung(B_,hD)
AA=R_(np.linspace(-140,140,85)); VV=np.linspace(.015,.275,66); U=Ukur(lambda p:np.where(p[...,0]<.01,.2,at(p)),C,O,Q,AA,VV,.26,.03,tutup=(17,13),hal=(4,3.5),jarak=.0045); print('r',U.R.min().round(3),U.R.max().round(3),'celah mm',(at(U(AA[:,None],VV[None],-.001)).min()*1000).round(1))
def lempeng(k_,ta,v0,v1,o,tb=.0017,rol='semua',r=.0020,tamb=lambda a,v:0.,na=41,nb=14):
    ta=R_(np.asarray(ta,float)); f0,f1=pch(ta,v0),pch(ta,v1)
    def S(a,b): a,b=np.broadcast_arrays(np.asarray(a,float),np.asarray(b,float)); v_=f0(a)+(f1(a)-f0(a))*b; return U(a,v_,tamb(a,v_))
    av=np.unique(np.concatenate([np.linspace(ta[0],ta[-1],na),ta[0]+(ta[1]-ta[0])*np.linspace(0,1,7)**1.6,ta[-1]-(ta[-1]-ta[-2])*np.linspace(0,1,7)**1.6])); pelat(k_,'bahu__besi',S,av,np.linspace(0,1,nb),o,tb,luar,rol if rol!='pilin' else '',r,'bahu__tepi')
    if rol=='pilin':
        n=60; L=[(np.linspace(av[0],av[-1],160),np.zeros(160)),(np.full(12,av[-1]),np.linspace(0,1,12)),(np.linspace(av[-1],av[0],160),np.ones(160)),(np.full(12,av[0]),np.linspace(1,0,12))]; a=np.concatenate([q[0][:-1] for q in L]); b=np.concatenate([q[1][:-1] for q in L]); p=S(a,b)+nrm(S,a,np.clip(b,.004,.996),luar)*(o+tb*.5); pilin(k_,'bahu__tepi',p,r,True,.0025,.0095)
    return S
M,L1,L2,L3=Kaku(),Kaku(),Kaku(),Kaku(); nk='bahu__tepi'
for K_,v0,v1,o,ar in((L1,.152,.200,.0066,100),(L2,.186,.226,.0034,92),(L3,.214,.254,.0002,86)):
    ta=[-ar,-ar+14,0,ar-14,ar]; S=lempeng(K_,ta,[v0+.018,v0,v0,v0,v0+.018],[v1-.012,v1,v1+.004,v1,v1-.012],o,.0015,'semua',.0012,na=25,nb=5)
    for a in(-ar+10,0,ar-10): paku(K_,nk,S,R_(a),.45,o+.0015,luar,.0026)
pun=lambda a,v:.0100*np.cos(np.clip(a,-1.5,1.5))*sm((np.asarray(v)-.05)/.06); tb=lambda a,v:pun(a,v)+.0045*sm((np.abs(a)-1.5)/.6)
ta=[-122,-114,-88,-40,0,40,72,94,106,114]; v0=[.092,.052,.036,.044,.050,.050,.046,.044,.056,.092]; v1=[.120,.168,.178,.170,.168,.172,.188,.200,.190,.146]
S=lempeng(M,ta,v0,v1,.0098,.0020,'pilin',.0030,tb,39,15)
a=R_(np.linspace(-112,108,21)); paku(M,nk,S,a,np.where(np.abs(a)<2.4,.91,.8),.0118,luar,.0026); paku(M,nk,S,R_([-96,92]),[.12,.12],.0118,luar,.0026)
for b in(.60,.68): t=R_(np.linspace(-100,98,60)); p=S(t,b+0*t)+nrm(S,t,b+0*t,luar)*.0120; M.pipa(nk,renggang(p),.0008,False,5)      # garis hias timbul
# tali dari pauldron ke pasak di kerah besi
a0=np.array(R_(4.)); p=np.stack([S(a0,np.array(b_))+nrm(S,a0[None],np.array([b_]),luar)[0]*h_ for b_,h_ in((.40,.0136),(.28,.0136),(.16,.0136),(.03,.0140))]); x=p[-1]+[-.006,-.006,0]; y=rebah(at,[x,x+[-.004,-.002,0]],.0020,4); q=np.concatenate([p,[p[-1]+[-.003,-.002,0]],y[1:]]); q=Cs(np.arange(len(q)),q)(np.linspace(0,len(q)-1,30)); q=g1(q,1.4,0); nn=np.cross(np.gradient(q,axis=0),[0,0,1.]); nn=nn*np.sign(nn[:,1:2]+1e-9); tali(M,'bahu__tali',q,u_(nn),.0105,.0028); gesper(M,nk,q[8]+u_(nn[8])*.0020,nn[8],q[9]-q[7],.0130,.0088); kepala(M,nk,q[1]+u_(nn[1])*.0014,nn[1],.0030)
o={}
for n,K_ in dict(utama=M,b1=L1,b2=L2,b3=L3).items(): Z=K_.hasil(); o[n+'_ki']=Z; o[n+'_ka']={q:cermin([m])[0] for q,m in Z.items()}
np.save(D+'tmp/bahu_b.npy',o,allow_pickle=True); g_=Kaku(); [g_.tambah(q,m) for Z in o.values() for q,m in Z.items()]; simpan('bahu',g_)
