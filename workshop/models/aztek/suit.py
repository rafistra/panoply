# bulu baju elang, sepuluh bulu terbang di tiap lengan, dan kaki elang di bawah lutut -> bulu.npy, sayap.npy, cakar.npy
from toolkit import *
exec(open(SINI+'feathers.py',encoding='utf8').read())
rng=np.random.default_rng(20); q=np.load(SINI+'luar_atas.npz'); lo,h=q['lo'],float(q['h']); KZ=Kulit(np.minimum(q['jk'],.2),lo,h); D=muat('kain.npy')['baju__kain_dasar']; f1=u_(P['elbow']-P['shoulder']); f2=u_(P['hand']-P['elbow']); L2=np.linalg.norm(P['hand']-P['elbow'])
def warna(n,a='#4a3423',b='#2b1d14',emas=0.):      # coklat tua yang berbeda sedikit untuk tiap bulu; emas = bagian tengkuk yang kekuningan
    c=lambda x:(np.array([int(x[i:i+2],16) for i in(1,3,5)])/255)**2.2; t=rng.beta(1.6,1.6,n)[:,None]; o=c(a)*(1-t)+c(b)*t; return o*(1-np.asarray(emas).reshape(-1,1))+c('#96682f')*np.asarray(emas).reshape(-1,1)*(.75+.5*rng.random((n,1)))
S=titik_permukaan(D[0],D[2],.0035); d=sampel(np.minimum(q['jk'],.2),lo,h,S); S=S[np.abs(d)<.0022]; nn=KZ.n(S); sg=np.where(S[:,0]>0,1.,-1.); M_=S*np.stack([sg,1+0*sg,1+0*sg],1); s1=(M_-P['shoulder'])@f1; s2=(M_-P['elbow'])@f2
lgn=(sampel(np.minimum(q['lg'],.2),lo,h,S)<.004)&(np.abs(S[:,0])>.13); mir=np.stack([sg,1+0*sg,1+0*sg],1)
# arah bulu: badan ke bawah dan menjauhi leher, lengan menuju pergelangan, paha ke bawah
ar=np.where(lgn[:,None],np.where((s2>-.03)[:,None],f2,f1)*mir,np.stack([S[:,0]*1.6*np.clip((S[:,1]+.42)/.2,0,1),-np.ones(len(S)),S[:,2]*1.2*np.clip((S[:,1]+.36)/.2,0,1)],1)); ar=u_(ar)
i=sebar(S,.0235,rng); P0,A0=S[i],ar[i]; ln=rng.uniform(.054,.064,len(i)); em=.85*ss((P0[:,1]+.235)/.09)*(~lgn[i]); B_=bulu_(KZ,P0-A0*.012,A0,ln,rng.uniform(.028,.033,len(i)),warna(len(i),emas=em),rng); print('bulu badan',len(i),'segitiga',len(B_[2]))
simpan('bulu.npy',{'baju__bulu':B_}); np.save(SINI+'bulu_pangkal.npy',P0)
# ================= sayap: sepuluh bulu terbang dan satu baris bulu penutup di sisi belakang lengan =================
K=Kaku(); PKS=[]; FS=u_(np.array([.18,-.10,-1.])); LA=np.linalg.norm(P['elbow']-P['shoulder'])
def sumbu_l(s):      # titik pada sumbu lengan, s dari bahu dalam meter, arah setempat
    a=P['shoulder']+f1*min(s,LA)+f2*max(s-LA,0); t=np.clip((s-LA+.05)/.10,0,1); return a,u_(f1*(1-t)+f2*t)
def bulu_besar(nm,b,e,t,L,w,c1,c2,lk,nv=11,nu=5):      # satu bulu panjang: pangkal b, arah e, lebar sejajar t, melengkung lk
    PKS.append(np.array(b)); v=np.linspace(0,1,nv); u=np.linspace(-1,1,nu); n=u_(np.cross(e,t)); e=u_(e); lb=w*.5*np.interp(v,[0,.10,.30,.80,.92,.98,1.],[.22,.55,.92,1.,.86,.50,.16]); c=b+e*(L*v)[:,None]+n*(lk*v**2)[:,None]; G=c[None]+t*(u[:,None]*lb[None])[...,None]-n*(.0045*(u[:,None]**2)*np.minimum(v*4,1)[None])[...,None]; m=kisi(G); w_=np.interp(v,[0,.18,.45,1.],[0,.35,1,1])*(1-.18*(np.sin(v*30+rng.random()*6)>.55)*(v<.7)); C=c1*(1-w_[:,None])+c2*w_[:,None]; C=np.broadcast_to(C[None],G.shape); U=np.stack(np.meshgrid((u+1)/2,v,indexing='ij'),-1); K.tambah(nm,(m[0],m[1],m[2],U.reshape(-1,2),C.reshape(-1,3))); K.pipa(nm.split('__')[0]+'__tulang_bulu',np.concatenate([c[::2]+n*.0006,c[::2][-1:]]),np.append(np.interp(v[::2],[0,1],[.0022,.0008]),.0003),ns=5); return c
hx=lambda x:(np.array([int(x[i:i+2],16) for i in(1,3,5)])/255)**2.2; PK=[]
for k in range(10):
    s=np.interp(k,[0,9],[.035,LA+L2-.045]); a,t=sumbu_l(s); r=.0; e0=u_(FS-t*(FS@t)); pk=KZ.tempel((a+e0*.05)[None],-.0035)[0]; e=u_(e0+t*np.interp(k,[0,5,9],[.95,.42,.10])); L=np.interp(k,[0,3,7,9],[.30,.37,.45,.44])*rng.uniform(.98,1.02); tt=u_(t-e*(t@e)); bulu_besar('sayap__bulu',pk,e,tt,L,.060,hx('#8a7355'),hx('#34241a')*rng.uniform(.85,1.2),-.030+.004*(k%2)); PK.append(pk)
for k in range(17):      # bulu penutup lebih pendek, di sisi luar pangkal bulu terbang
    s=np.interp(k,[0,16],[.020,LA+L2-.035]); a,t=sumbu_l(s); e0=u_(FS-t*(FS@t)); n=np.cross(e0,t); n=n*np.sign(n[0]); pk=KZ.tempel((a+e0*.045+n*.018)[None],-.002)[0]; e=u_(e0+t*.35+n*.05); tt=u_(t-e*(t@e)); bulu_besar('sayap__bulu',pk,e,tt,np.interp(k,[0,16],[.125,.155])*rng.uniform(.95,1.05),.040,hx('#6a4c30'),hx('#4b3423')*rng.uniform(.85,1.15),-.012,nv=7,nu=4)
o={n:sambung([m,cermin([m])[0]]) for n,m in K.hasil().items()}
PKS=np.array(PKS); np.save(SINI+'sayap_pangkal.npy',np.concatenate([PKS,PKS*[-1,1,1]])); simpan('sayap.npy',o); jumlah(o); print('pangkal bulu terbang',np.array(PK)[[0,5,9]].round(3).tolist())
# ================= kaki elang: tiga jari depan dan satu jari belakang, di tepi bawah baju di bawah lutut =================
KC=Kaku(); YL=-1.190; ps=np.array([J['knee'][0]+.006,YL,J['knee'][2]]); TG=[]
def jari(sd,az,L,r,turun):      # satu jari kaki berkuku: keluar dari bawah manset, melengkung turun
    d=np.array([np.sin(az),0,np.cos(az)]); s=np.linspace(0,1,27); p0=KZ.tempel((ps+d*.075)[None],-.016)[0]; p=p0+d*(L*np.sin(s*np.pi*.5)**.95)[:,None]+np.array([0,1.,0])*(-turun*s**2.1+.012*np.sin(s*np.pi))[:,None]; rr=r*np.interp(s,[0,.2,.55,.85,1.],[1.15,1.08,.92,.84,.66])*(1+.055*np.abs(np.sin(s*np.pi*6.5))**.6-.03); KC.pipa('cakar__kulit_kaki',p,rr,ns=12)
    t=u_(p[-1]-p[-2]); up=u_(np.array([0,1.,0])-t*t[1]); up=up*np.sign(up@d); w=np.linspace(0,1,11); Lc=.056*L/.105; c=p[-1]+t*(Lc*np.sin(w*1.35)/np.sin(1.35)*.85)[:,None]-up*(Lc*.55*(1-np.cos(w*1.35)))[:,None]-t*.006; KC.pipa('cakar__cakar',c,r*.76*np.interp(w,[0,.3,.7,1],[1.,.84,.48,.06]),ns=10); TG.append(c[-1])
for az,L,r,tr in((0.10,.120,.0215,.100),(-.56,.098,.0195,.088),(.80,.102,.0195,.092),(np.pi-.12,.072,.0190,.074)): jari(1,az,L,r,tr)
o={n:sambung([m[:3],cermin([m[:3]])[0]]) for n,m in KC.hasil().items()}
KB=Kulit(np.minimum(q['jk'],.2),lo,h); k=(S[:,1]<-1.140)&(S[:,1]>-1.194); i=np.where(k)[0]; j=sebar(S[i],.0155,rng); P0=S[i][j]; r_=P0-ps*np.stack([sg[i][j],1+0*j,1+0*j],1); A0=u_(np.array([0,-1.,0])+.55*u_(r_*[1,0,1])); C_=bulu_(KB,P0-[0,-.012,0],A0,rng.uniform(.045,.056,len(j)),.026,warna(len(j),'#6b4a2c','#3a271a'),rng,naik=(.004,.0125),tegak=.05); o['cakar__bulu']=C_; print('bulu manset',len(j))
simpan('cakar.npy',o); jumlah(o); print('ujung cakar',np.array(TG).round(3).tolist())
