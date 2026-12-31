# helm kepala elang dengan paruh terbuka yang membingkai wajah -> kepala.npy
from toolkit import *
exec(open(SINI+'feathers.py',encoding='utf8').read())
K=Kaku(); rng=np.random.default_rng(33); q=np.load(SINI+'luar_atas.npz'); GL=np.array([-.24,-.26,-.24]); g=Grid(GL,np.array([.24,.24,.26]),.004); X,Y,Z=g.X,g.Y,g.Z; aX=np.abs(X); PT_=np.stack([X,Y,Z],-1).reshape(-1,3); med=lambda F,lo,h:sampel(F,lo,h,PT_).reshape(X.shape)
baju=med(np.minimum(np.where(q['bts']<.004,q['jk'],.2),.2),q['lo'],float(q['h'])); z_=np.load(SINI+'medan.npz'); LB=np.array([-.47,yF-.04,-.40]); H_=MANEKIN['manekin']; hp=titik_permukaan(H_[0],H_[2],.003); hp=hp[hp[:,1]>-.30]; hn=cKDTree(hp)
# ================= tempurung kepala dan leher =================
CY,CZ=.045,-.012; el=lambda c,r:(lambda k:(k-1)*min(r)*1.)(np.sqrt(((X-c[0])/r[0])**2+((Y-c[1])/r[1])**2+((Z-c[2])/r[2])**2)); tk=el((0,CY,CZ),(.124,.118,.148)); lh=np.interp(Y,[-.22,-.17,-.10,-.02,.05],[.168,.150,.126,.119,.118]); lz=np.interp(Y,[-.22,-.17,-.10,-.02,.05],[.142,.132,.122,.122,.130]); lr=(np.sqrt((X/lh)**2+((Z-CZ)/lz)**2)-1)*.12; lr=np.maximum(lr,Y-.05)
def smin(a,b,k): t=np.clip(.5+.5*(b-a)/k,0,1); return b*(1-t)+a*t-k*t*(1-t)
al=np.sqrt((np.clip(((aX-.040)*.06+(Y-.118)*-.006+(Z-.112)*-.085)/(.06**2+.006**2+.085**2),0,1)*0)); s_=np.clip(((aX-.036)*.066+(Y-.124)*-.018+(Z-.108)*-.078)/(.066**2+.018**2+.078**2),0,1); alis=np.sqrt((aX-.036-.066*s_)**2+(Y-.124+.018*s_)**2+(Z-.108+.078*s_)**2)-(.0155-.006*s_)
hd=smin(smin(tk,lr,.045),alis,.016); hd=np.maximum(hd,.0125-baju).astype(F4); hd=g.S(hd,.003)
muka=(np.abs(X/.082)**2.5+np.abs((Y+.040)/.097)**2.5)**(1/2.5); buka_=np.where(Z>.0,(1-muka)*.085,-.2)
jala(g,'k_dasar',mx(hd,-(hd+.0085),buka_,(-.182-.10*np.clip(Z,-.05,.05)*0)-Y).astype(F4),8200); m=lapis.pop('k_dasar'); K.tambah('kabuto_kepala__kain_dasar',m[:3]); KH=Kulit(np.minimum(hd,.2),GL,.004)
S=titik_permukaan(m[0],m[2],.0028); d=sampel(np.minimum(hd,.2),GL,.004,S); S=S[np.abs(d)<.0022]
# ================= bingkai mulut: tepi kuning dari paruh atas ke paruh bawah, dan langit-langit yang gelap =================
t=np.linspace(0,2*np.pi,97)[:-1]; pw=lambda v:np.sign(v)*np.abs(v)**(2/2.5); lp=np.stack([.082*pw(np.sin(t)),-.040+.097*pw(np.cos(t)),0*t],1)
def depan(xy,F=hd):      # titik terdepan permukaan pada x,y
    zz=np.linspace(.24,-.02,261); p=np.stack([np.repeat(xy[:,:1],261,1),np.repeat(xy[:,1:2],261,1),np.repeat(zz[None],len(xy),0)],-1); k=sampel(np.minimum(F,.2),GL,.004,p)<0; return zz[np.where(k.any(1),k.argmax(1),260)]
ez=N.gaussian_filter1d(depan(lp*[1.05,1.,1]-[0,0,0]),2.5,mode='wrap'); E_=np.stack([lp[:,0],lp[:,1],ez-.004],1); print('bingkai z atas samping bawah',ez[[0,24,48]].round(3)); gp=lambda n:np.full((n,3),.0)
wk=(np.array([190,138,46])/255)**2.2; wg=(np.array([34,29,27])/255)**2.2; WR=[]
def warnai(nm,fn):      # warna titik menurut letak
    for i,z in enumerate(K.Z[nm]): v=z[0]; K.Z[nm][i]=z[:4]+(np.clip(fn(v),0,1),) if len(z)>4 else z
K.pipa('kabuto_mulut__paruh',E_,.0080,True,ns=9)
# lingkar dalam: tepat di luar wajah
li=np.stack([.079*pw(np.sin(t)),-.036+.088*pw(np.cos(t)),0*t],1); zi=np.interp(np.abs(t-np.pi),[0,.5,1.3,2.3,np.pi],[.045,.040,.010,.010,.045]); I_=np.stack([li[:,0],li[:,1],zi],1); 
for _ in range(20): d,i=hn.query(I_); v=I_-hp[i]; I_=I_+np.where((d<.010)[:,None],u_(v+1e-9)*(.010-d)[:,None],0); I_=N.gaussian_filter1d(I_,1.,axis=0,mode='wrap')
v=np.linspace(0,1,8); G=E_[:,None]*(1-v[None,:,None])+I_[:,None]*v[None,:,None]; G=np.concatenate([G,G[:1]]); m=kisi(G); ct=np.array([0,-.04,.08]); m=m if ((ct-m[0])*m[1]).sum()>0 else (m[0],-m[1],m[2][:,::-1]); K.tambah('kabuto_mulut__mulut',m[:3])
# ================= paruh atas: melengkung dan berkait =================
cl=np.array([[0,.093,.060],[0,.097,.100],[0,.097,.140],[0,.088,.180],[0,.066,.212],[0,.034,.227],[0,.006,.224]]); w=np.array([.064,.056,.044,.032,.021,.012,.0025]); b1=np.array([.040,.036,.030,.026,.020,.012,.003]); b2=np.array([.040,.036,.028,.022,.016,.010,.003]); s0=np.linspace(0,1,7); s=np.linspace(0,1,44); c=Cs(s0,cl)(s); tg=u_(Cs(s0,cl)(s,1)); up=np.stack([0*s,tg[:,2],-tg[:,1]],1); W0,B1,B2=[np.maximum(Cs(s0,x)(s),.0015) for x in(w,b1,b2)]; a=np.linspace(0,2*np.pi,37)[:-1]; ca,sa=np.cos(a),np.sin(a); hg=np.where(ca>0,ca**1.25 if False else np.sign(ca)*np.abs(ca)**1.0,-np.abs(ca)**1.0)
SX=W0[:,None]*(np.sign(sa)*np.abs(sa)**.92); SY=np.where(ca>0,B1[:,None]*np.abs(ca)**1.12,-B2[:,None]*np.abs(ca)**.75); SQ=c[:,None]+SX[...,None]*np.array([1.,0,0])+SY[...,None]*up[:,None]; SQ=np.concatenate([SQ,SQ[-1:]*0+SQ[-1:].mean(1,keepdims=True)]); m=mrk(SQ,np.concatenate([c,c[-1:]])[:,None],kisi(SQ,True)); K.tambah('kabuto_paruh__paruh',m[:3])
warnai('kabuto_paruh__paruh',lambda v:(lambda f:wk*(1-f)[:,None]+wg*f[:,None])(ss((v[:,2]-.118)/.050+(.095-v[:,1])*2.*(v[:,2]>.15)))); warnai('kabuto_mulut__paruh',lambda v:np.tile(wk*.92,(len(v),1)))
for sg in(1,-1): K.bola('kabuto_paruh__pupil',SQ[13].mean(0)+[sg*.0425,.013,.0],.0050,(.45,.7,1.2),1)      # lubang hidung
# paruh bawah: lurus, seperti sendok, di bawah dagu
def PB(u,v):
    u,v=np.broadcast_arrays(np.asarray(u,float),np.asarray(v,float)); vk=np.clip(v,0,1); wd=.074*(1-vk**2.4)**.75+.004; return np.stack([u*wd,-.155+.036*np.abs(u)**2.*(1-.92*vk**2)-.012*np.sin(vk*np.pi*.9)+.014*v**2,.030+.155*v],-1)
K.lembar('kabuto_paruhbawah__paruh',PB,np.linspace(-1,1,25),np.sin(np.linspace(0,np.pi/2,20)),0.,.0125,lambda Q:0*Q+[0,1,0]); warnai('kabuto_paruhbawah__paruh',lambda v:(lambda f:wk*(1-f)[:,None]+wg*f[:,None])(ss((v[:,2]-.115)/.045)))
bw=PB(np.array(0.),np.array(.6)); print('dagu ke paruh bawah mm',round(hn.query(PB(*np.meshgrid(np.linspace(-1,1,21),np.linspace(0,1,21))).reshape(-1,3)+[0,.0085,0])[0].min()*1000,1),'paruh bawah ke baju mm',round(sampel(np.minimum(np.where(q['bts']<.004,q['jk'],.2),.2),q['lo'],float(q['h']),PB(*np.meshgrid(np.linspace(-1,1,21),np.linspace(0,1,21))).reshape(-1,3)).min()*1000,1))
# ================= mata lonjong di bawah alis =================
for sg in(1,-1):
    e0=KH.tempel(np.array([[sg*.100,.080,.062]]),-.0060)[0]; n=KH.n(e0[None])[0]; a1=u_(np.array([0,.25,1.])-n*(np.array([0,.25,1.])@n)); a2=np.cross(n,a1); R=np.stack([a1,a2,n],1); tt=trimesh.creation.icosphere(subdivisions=3); v=np.array(tt.vertices); sk=np.array([.0245,.0185,.0135]); K.tambah('kabuto_mata__mata',((v*sk)@R.T+e0,u_(v/sk)@R.T,np.array(tt.faces))); K.bola('kabuto_mata__pupil',e0+n*.0066+a1*.003,.0098,(1,1,1),2); w=np.linspace(0,2*np.pi,33)[:-1]; K.pipa('kabuto_mata__kulit_kaki',KH.tempel(e0+np.outer(np.cos(w)*.0262,a1)+np.outer(np.sin(w)*.0200,a2),.0022),.0036,True,ns=6)
# ================= bulu kepala: mengalir dari paruh ke belakang lalu turun =================
bw_=ss((.045-S[:,1])/.10); ar=np.stack([S[:,0]*1.2*bw_,-.12-1.1*bw_-.5*ss((-.08-S[:,2])/.05),-1.*(1-bw_*.85)],1); ma=np.stack([np.sign(S[:,0])*.100,0*S[:,0]+.080,0*S[:,0]+.062],1); kos=(np.linalg.norm((S-ma-[0,0,.013])*[1,1.25,.78],axis=1)>.0365)&(cKDTree(E_).query(S)[0]>.0215)&~((np.abs(S[:,0])<.050)&(S[:,2]>.108)&(S[:,1]>.05)); S,ar=S[kos],ar[kos]; i=sebar(S,.0168,rng); em=np.clip(.80*ss((-.02-S[i][:,2])/.09)+.35*ss((-.02-S[i][:,1])/.1),0,.9)
def warna(n,a='#4a3423',b='#2f2016',emas=0.): c=lambda x:(np.array([int(x[i:i+2],16) for i in(1,3,5)])/255)**2.2; t=rng.beta(1.6,1.6,n)[:,None]; o=c(a)*(1-t)+c(b)*t; e=np.asarray(emas).reshape(-1,1); return o*(1-e)+c('#9a6b31')*e*(.7+.6*rng.random((n,1)))
bs=np.interp(S[i][:,1],[-.16,0,.08],[1.35,1.1,.92]); B_=bulu_(KH,S[i]-u_(ar[i])*.006,u_(ar[i]),.041*bs*rng.uniform(.92,1.08,len(i)),.0225*bs,warna(len(i),emas=em),rng,naik=(.0008,.0050),nv=4); K.Z['kabuto_kepala__bulu']=[B_]; print('bulu kepala',len(i))
# ================= lapisan katun di sekeliling kepala =================
kp=med(z_['dT'],LB,.004); kp=np.where(Y>.10,np.minimum(kp,.2),kp); D_,_=hn.query(PT_); D_=D_.reshape(X.shape); dl=sampel(z_['dT'],LB,.004,PT_).reshape(X.shape); inn=np.where(dl<0,-D_,D_); kk=g.S(inn.astype(F4),.004)-.0125; kk=np.maximum(kk,hd+.0100); wj=(np.abs(X/.079)**2.5+np.abs((Y+.036)/.091)**2.5)**(1/2.5); u_=np.clip((Y+.005)/.085,0,1); zf=-.030+.135*u_*u_*(3-2*u_); jala(g,'k_dalam',mx(kk,-(kk+.0085),np.where(Z>-.005,(1-wj)*.075,-.2),-.115-Y,(Z-zf)*.7).astype(F4),5200); m=lapis.pop('k_dalam'); K.tambah('kabuto_dalam__katun_tebal',m[:3])
o={n:(m if n.endswith(('__bulu','__paruh')) else m[:3]) for n,m in K.hasil().items()}; simpan('kepala.npy',o); jumlah(o); V=np.concatenate([m[0] for m in o.values()]); print('ukuran helm cm',(np.ptp(V,axis=0)*100).round(1),V.min(0).round(3),V.max(0).round(3))
