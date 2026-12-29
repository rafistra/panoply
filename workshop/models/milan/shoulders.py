"""pauldron: kiri besar menutup dada dan ketiak, dengan pelat penguat (gardbrace); kanan terpotong di depan untuk tombak"""
from toolkit import *
P0=np.array([[.035,-.262,-.032],[.085,-.270,-.032],[.135,-.289,-.033],[.178,-.327,-.034],[.207,-.378,-.034],[.226,-.435,-.035],[.243,-.490,-.035]]); T0=np.concatenate([[0],np.cumsum(np.linalg.norm(np.diff(P0,axis=0),axis=1))]); C,Tn,_=garis(P0,T0)
def O(v_): t=Tn(v_); return u_(np.stack([-t[...,1],t[...,0],0*t[...,0]],-1))
Q=lambda v_:np.broadcast_to([0,0,1.],np.shape(v_)+(3,))
vq=np.linspace(-.02,.30,140); cq=C(vq)
def luar(p): q=np.asarray(p).reshape(-1,3); i=((q[:,None]-cq[None])**2).sum(-1).argmin(1); return (q-cq[i]).reshape(np.shape(p))
Lb_=np.load('/tmp/milan/lengan_b.npy',allow_pickle=True).item(); Bd=muat('badan')[0]; ps=[]
for n,m in Bd.items():   # hanya bagian atas badan zirah
    k_=(m[0][m[2]][:,:,1].min(1)>-.56); ps.append((m[0],m[1],m[2][k_]))
cer1=lambda m:(m[0]*[-1,1,1],m[1]*[-1,1,1],m[2][:,::-1])
AA=R_(np.linspace(-140,140,85)); VV=np.linspace(.015,.275,66); PS={}
for sd in('ki','ka'):
    q=[m[:3] for n,m in Lb_['atas_'+sd].items()]+ps; q=q if sd=='ki' else [cer1(m) for m in q]; B_=benda(q,(-.02,-.60,-.26),(.36,-.10,.24)); at=gabung(B_,hD,hK); PS[sd]=(Ukur(lambda p,at=at:np.where(p[...,0]<.01,.2,at(p)),C,O,Q,AA,VV,.25,.03,tutup=(17,13),hal=(4,3.5),jarak=.0050),at)
    print(sd,'r',PS[sd][0].R.min().round(3),PS[sd][0].R.max().round(3),'celah mm',(at(PS[sd][0](AA[:,None],VV[None],-.001)).min()*1000).round(1))
def lempeng(k_,U,ta,v0,v1,o,tb=.0018,rol='semua',r=.0022,tamb=lambda a,v:0.,na=49,nb_=16,nm='bahu__baja'):
    ta=R_(ta); f0,f1=pch(ta,v0),pch(ta,v1)
    def S(a,b): a,b=np.broadcast_arrays(np.asarray(a,float),np.asarray(b,float)); v_=f0(a)+(f1(a)-f0(a))*b; return U(a,v_,tamb(a,v_))
    av=np.unique(np.concatenate([np.linspace(ta[0],ta[-1],na),ta[0]+(ta[1]-ta[0])*np.linspace(0,1,7)**1.6,ta[-1]-(ta[-1]-ta[-2])*np.linspace(0,1,7)**1.6])); pelat(k_,nm,S,av,np.linspace(0,1,nb_),o,tb,luar,rol,r); return S
def buat(sd):
    U,at=PS[sd]; ki=sd=='ki'; M,L1,L2,L3=Kaku(),Kaku(),Kaku(),Kaku(); nk='bahu__kuningan'
    pun=lambda a,v:.0095*np.cos(np.clip(a,-1.5,1.5))*sm((np.asarray(v)-.05)/.06)+.0040*gau(np.asarray(v)-.120,.012)*0
    for K_,v0,v1,o,ar in((L1,.150,.206,.0062,96),(L2,.192,.234,.0031,86),(L3,.222,.262,.0,76)):
        a1=ar if ki else min(ar,66); ta=[-ar,-ar+14,0,a1-14,a1]; S=lempeng(K_,U,ta,[v0+.018,v0,v0,v0,v0+.018],[v1-.012,v1,v1+.006,v1,v1-.012],o,.0016,'semua',.0015,na=23,nb_=6)
        for a in(-ar+10,a1-10): paku(K_,nk,S,R_(a),.45,o+.0016,luar,.0030)
    tb=lambda a,v:pun(a,v)+.0045*sm((np.abs(a)-1.5)/.6)
    if ki: ta=[-120,-113,-88,-40,0,40,75,98,108,115]; v0=[.092,.050,.034,.044,.050,.050,.046,.048,.058,.094]; v1=[.118,.165,.176,.168,.166,.168,.182,.196,.188,.148]
    else: ta=[-120,-113,-88,-40,0,25,45,58,68]; v0=[.092,.050,.034,.044,.050,.050,.052,.060,.088]; v1=[.118,.165,.176,.168,.166,.162,.154,.142,.114]
    S=lempeng(M,U,ta,v0,v1,.0094,.0021,'semua',.0030,tb,39,14)
    for a in((-100,-70) if ki else(52,)): paku(M,nk,S,R_(a),.86,.0115,luar,.0032)
    if ki:   # pelat penguat depan, dikunci pasak dan lubang
        ta=[-34,-22,5,40,75,96,106,112]; g0=[.120,.098,.088,.088,.092,.090,.094,.122]; g1_=[.140,.172,.184,.190,.198,.206,.196,.156]; tg=lambda a,v:tb(a,v)+.0050*np.cos(np.clip(a-.9,-1.5,1.5))+.0070*sm((np.asarray(v)-.150)/.045)+.0060*sm((.112-np.asarray(v))/.024); G=lempeng(M,U,ta,g0,g1_,.0130,.0023,'semua',.0030,tg,33,13)
        c=G(np.array(R_(42.)),np.array(.30)); n=nrm(G,np.array([R_(42.)]),np.array([.30]),luar)[0]; kepala(M,nk,c+n*.0153,n,.0075,.35,14); M.pipa('bahu__baja',np.stack([c+n*.007,c+n*.0242]),.0030); e=np.linspace(-1,1,7)[:,None]; d=u_(np.cross(n,[0,1.,0])); M.pipa('bahu__baja',c+n*.0227+d*e*.0095,.0016,False,6)
        paku(M,nk,G,R_([5,98]),[.5,.5],.0153,luar,.0034)
    else:    # pelat penguat kanan yang kecil, di atas dan belakang bahu
        ta=[-104,-92,-60,-20,15,34,44]; g0=[.116,.092,.082,.082,.084,.092,.112]; g1_=[.140,.172,.182,.184,.178,.160,.134]; tg=lambda a,v:tb(a,v)+.0060*sm((np.asarray(v)-.150)/.045)+.0045*sm((.106-np.asarray(v))/.024); G=lempeng(M,U,ta,g0,g1_,.0127,.0021,'semua',.0026,tg,27,11); paku(M,nk,G,R_([-80,24]),[.5,.5],.0148,luar,.0034); c=G(np.array(R_(-25.)),np.array(.34)); n=nrm(G,np.array([R_(-25.)]),np.array([.34]),luar)[0]; kepala(M,nk,c+n*.0148,n,.0070,.4,14)
    # tali bergesper yang menggantung pauldron ke tali baja bahu di dekat leher, dan tali yang mengikat bilah bawah ke lengan
    a0=np.array(R_(6.)); n0=nrm(S,a0[None],np.array([.10]),luar)[0]; p=np.stack([S(a0,np.array(b_))+nrm(S,a0[None],np.array([b_]),luar)[0]*h_ for b_,h_ in((.30,.0132),(.20,.0132),(.10,.0134),(.02,.0146))]); x=p[-1]+[-.012,.001,0]; at2=lambda q:at(q); y=rebah(at,[x,x+[-.006,-.006,0]],.0024,4); q=np.concatenate([p,[p[-1]+[-.007,-.0005,0]],y[1:]]); q=Cs(np.arange(len(q)),q)(np.linspace(0,len(q)-1,30)); q=g1(q,1.4,0); nn=np.cross(np.gradient(q,axis=0),[0,0,1.]); nn=nn*np.sign(nn[:,1:2]+1e-9); tali(M,'bahu__tali',q,u_(nn),.0095,.0028); gesper(M,nk,q[8]+u_(nn[8])*.0020,nn[8],q[9]-q[7],.0125,.0088); kepala(M,nk,q[1]+u_(nn[1])*.0014,nn[1],.0032)
    return dict(utama=M,b1=L1,b2=L2,b3=L3)
o={}
for sd in('ki','ka'):
    for n,K_ in buat(sd).items(): Z=K_.hasil(); o[f'{n}_{sd}']=Z if sd=='ki' else {q:cermin([m])[0] for q,m in Z.items()}
np.save('/tmp/milan/bahu_b.npy',o,allow_pickle=True); g_=Kaku(); [g_.tambah(q,m) for Z in o.values() for q,m in Z.items()]; simpan('bahu',g_)
