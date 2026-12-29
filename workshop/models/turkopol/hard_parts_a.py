# sabuk, helm, tali dagu, perisai bertali, tombak -> kaku_a.npy
from my_body import *
k=Kaku(); PI2=2*np.pi
B=benda_('badan',lambda:[tanpa_lengan('baju__rantai'),tanpa_lengan('baju__pita'),baju_tanpa_lengan('tunik__wol',-.45),D['hose__wolhose']],.004,(-.40,-1.30,-.38),(.40,-.30,.36))
BT=benda_('dada',lambda:[baju_tanpa_lengan('baju__rantai',-.40,1),baju_tanpa_lengan('baju__pita',-.40,1),potong(D['tunik__pinggir'],D['tunik__pinggir'][0][D['tunik__pinggir'][2]].mean(1)[:,1]>-.2)],.004,(-.34,-.76,-.36),(.34,-.06,.34))
Bk=benda_('kepala',lambda:[D['coif__linen'],D['baju__rantai'],D['tunik__pinggir'],MANEKIN['manekin']],.003,(-.21,-.46,-.24),(.21,.20,.24))
# ---- sabuk merah tipis di pinggang
YS=yW-.004; NS=170; m,ps,ds=lilit(B,lambda t:YS+.003*np.cos(t),.024,.0032,.0006,NS); k.tambah('sabuk__kulit_sabuk',m); np.savez('sabuk.npz',ps=ps,ds=ds)
def di_sabuk(th): i=int(round((th%PI2)/PI2*NS))%NS; t=u_(ps[(i+1)%NS]-ps[i-1]); n=u_(np.cross(t,[0,1.,0])); n=n if n@ds[i]>0 else -n; return ps[i],t,n
c,t,n=di_sabuk(W(8)); gesper(k,'sabuk__kuningan',c+n*.0040,n,t,.0150,.0110,.0020)
uj=[di_sabuk(a)[0]+di_sabuk(a)[2]*.0038 for a in np.linspace(W(5.5),W(-7),8)]; c1,t1,n1=di_sabuk(W(-9)); e=c1+n1*.0050; P0=[*uj,e+[0,-.003,0]]+[e+[-.010-.003*i,-.018-.018*i,.001] for i in range(6)]; p=Cs(range(len(P0)),np.array(P0))(np.linspace(0,len(P0)-1,56))
for _ in range(10): f=B.at(p[30:]); p[30:]+=B.grad(p[30:])*np.clip(.0030-f,-.003,.003)[:,None]; p[28:-1]=(p[28:-1]*2+p[27:-2]+p[29:])/4
w=ss((np.arange(56)-28)/13)[:,None]; k.tambah('sabuk__kulit_sabuk',pita_(p,u_(np.array([0,1.,0])*(1-w)+np.array([1.,.15,0])*w),.0026,.0100))
for a in W(np.r_[np.arange(24,350,13)]): c,t,n=di_sabuk(a); k.bola('sabuk__kuningan',c+n*.0016,.0042,(1,1,1),1)
# ---- helm kerucut polos (perkiraan): kubah, pita bibir berpaku, bantalan, tali dagu
X0,ZH,CZ,Y0,HK,TB=.0968,.1140,-.002,.022,.188,.0018; pp,qq=1.55,.82
def Db(th,v,tb=0.): th,v=np.broadcast_arrays(np.asarray(th,float),np.asarray(v,float)); h=np.clip(v,0,1); r=np.clip(1-h**pp,0,1)**qq; s,c=np.sin(th),np.cos(th); return np.stack([(X0+tb)*r*s,Y0+(HK+tb)*h,CZ+(ZH+tb)*r*c],-1)
lu=lambda q:q-np.array([0,.05,CZ]); th_=np.linspace(0,PI2,81); vs=np.concatenate([np.linspace(0,.9,20),1-.1*np.linspace(1,0,9)[1:]**1.5]); vs[-1]=.9985
k.lembar('kabuto_mangkuk__besi',Db,th_,vs,-TB,TB,lu,tepi=False)
k.lembar('kabuto_bibir__besi_pita',Db,th_,np.linspace(-.002,.135,6),.0004,.0016,lu)
for v_ in(-.002,.135): q=Db(th_[:-1],v_,.0012); k.pipa('kabuto_bibir__besi_pita',q,.0019,True,8)
for a in np.linspace(0,PI2,20,endpoint=False)+.157: p=Db(a,.066,.0018); k.bola('kabuto_bibir__besi_pita',p,.0034,(1,1,1),1)
prof=[(.0165,-.006),(.0150,-.001),(.0095,.004),(.0060,.010),(.0052,.016),(.0070,.0195),(.0066,.0235),(.0035,.0265),(.0004,.0275)]; k.isi('kabuto_mangkuk__besi_pita',putar_bubut([a for a,_ in prof],[b for _,b in prof],28,pusat=(0,Y0+HK-.004,CZ)))
def Dl(U,V): f=np.cos(V*np.pi/2*.985)**.8; gb_=.0022*np.abs(np.sin(U*4))**.5*np.sin(np.pi*np.clip(V*1.15,0,1)); y=Y0+.006+.098*np.sin(V*np.pi/2); return np.stack([(.0888+gb_)*f*np.sin(U),y+gb_,CZ+(.1082+gb_*.5)*f*np.cos(U)],-1)
k.lembar('kabuto_bantal__bantal',Dl,np.linspace(0,PI2,57),np.linspace(0,1,12),-.0012,.0022,lu); q=Dl(np.linspace(0,PI2,81)[:-1],0.); k.pipa('kabuto_bantal__bantal',q,.0021,True,6)
kp=Db(np.array(np.pi/2-.10),np.array(.03),-.0030); Pt=[kp,[.0905,.008,.012],[.0890,-.03,.020],[.086,-.066,.032],[.075,-.112,.055],[.042,-.150,.085],[0,-.162,.095]]; Pt+=[np.array(q)*[-1,1,1] for q in Pt[:-1][::-1]]
p=Cs(np.arange(len(Pt)),np.array(Pt,float))(np.linspace(0,len(Pt)-1,96)); w=np.clip(np.minimum(np.arange(96),np.arange(96)[::-1])/10-.35,0,1)[:,None]
for _ in range(50):
    d=Bk.at(p); p=p+Bk.grad(p)*np.clip(.0020-d,-.006,.006)[:,None]*np.where(d[:,None]<.0020,1,w)*.7; p[1:-1]=.5*p[1:-1]+.25*(p[2:]+p[:-2]); p[0],p[-1]=Pt[0],Pt[-1]
d=Bk.at(p); n=u_(np.where((d<.03)[:,None],Bk.grad(p),p*[1,0,0])); k.tambah('kabuto_dagu__tali_kulit',pita_(p,np.cross(np.gradient(p,axis=0),n),.0026,.0062)); j=26; t=u_(p[j+1]-p[j-1]); gesper(k,'kabuto_dagu__kuningan',p[j]+n[j]*.0026,n[j],t,.0086,.0072,.0014); print('dagu mm',(d[8:-8].min()*1000).round(1),(d[8:-8].max()*1000).round(1))
# ---- perisai bundar: ruang lokal, muka +Z, garis tengah 54 cm
R0,TB_=.250,.0085; zl=lambda r:.058*(1-(np.asarray(r)/R0)**2)**.9*0+.058*np.cos(np.clip(np.asarray(r)/R0,0,1)*np.pi/2)
def S(U,V): r=R0*V; return np.stack([r*np.cos(U),r*np.sin(U),zl(r)],-1)
us=np.linspace(0,PI2,73); vs=np.linspace(.0005,1,16); muka=lambda q:q*0+[0,0,1.]
G=np.stack(np.meshgrid(us,vs,indexing='ij'),-1); A=S(G[...,0],G[...,1]); m=kisi(A); m=m if m[1][:,2].sum()>0 else (m[0],-m[1],m[2][:,::-1]); k.tambah('perisai__muka',(*m,np.stack([.5+m[0][:,0]/R0*.5,.5+m[0][:,1]/R0*.5],1)))
m2=kisi(A-[0,0,TB_]); m2=m2 if m2[1][:,2].sum()<0 else (m2[0],-m2[1],m2[2][:,::-1]); k.tambah('perisai__papan',(*m2,np.stack([m2[0][:,0]/.5,m2[0][:,1]/.5],1)))
a=us[:-1]; k.pipa('perisai__tepi',np.stack([R0*np.cos(a),R0*np.sin(a),0*a-TB_/2],1),.0070,True,10)
for a_ in np.linspace(0,PI2,24,endpoint=False): q=np.array([.2345*np.cos(a_),.2345*np.sin(a_),float(zl(.2345))]); k.bola('perisai__kuningan',q+[0,0,.0008],.0052,(1,1,.75),1)
for sx in(1,-1):     # dua tali pegangan di punggung perisai
    x=.052*sx-.03; y=np.linspace(-.062,.062,16); bul=.040*np.sin((y+.062)/.124*np.pi)**.8; z=zl(np.hypot(x,y))-TB_-.0016-bul; pp_=np.stack([0*y+x,y,z],1); k.tambah('perisai__tali_kulit',pita_(pp_,np.tile([1.,0,0],(16,1)),.0032,.0125))
    for y_ in(-.062,.062): k.bola('perisai__kuningan',[x,y_,float(zl(np.hypot(x,y_)))-TB_-.0030],.0050,(1,1,.6),1)
# letak di punggung kiri: dorong dari belakang sampai rapat
Ha=k.hasil(); Vp=np.concatenate([Ha[n][0][::3] for n in('perisai__papan','perisai__tepi','perisai__tali_kulit')]); best=None
for yaw in(-4,0,4):
    for pit in(-16,-12,-8,-4):
        Rp=Ro.from_euler('YX',[180+yaw,pit],degrees=True).as_matrix()     # muka menghadap belakang
        T=np.array([-.020,-.345,-.45]); dr=-Rp[:,2]
        for h_ in(.01,.001):
            while BT.at(Vp@Rp.T+T+dr*h_).min()>.0035 and T@dr<.2: T=T+dr*h_
        q=BT.at(Vp@Rp.T+T); b=np.sort(q)[:len(q)//4].mean()
        if best is None or b<best[0]: best=(b,yaw,pit,Rp,T)
b,yaw,pit,RP,TP=best; print('perisai',yaw,pit,TP.round(3),'celah',round(b*1000,1))
# tali selempang: ujung di punggung perisai, lewat bahu kanan, dada, sisi kiri
lk=lambda x,y:RP@np.array([x,y,float(zl(np.hypot(x,y)))-TB_-.0020])+TP
atas,bawah=lk(.120,.130),lk(-.095,-.165)      # x lokal terbalik karena perisai menghadap belakang
print('kait atas',atas.round(3),'kait bawah',bawah.round(3))
kl=dict(kanan=atas if atas[0]<bawah[0] else bawah,kiri=bawah if atas[0]<bawah[0] else atas)
Pt=[atas,[-.150,-.200,-.110],[-.146,-.165,-.035],[-.132,-.205,.045],[-.055,-.330,.125],[.050,-.450,.130],[.125,-.530,.095],[.172,-.560,.000],[.135,-.540,-.105],bawah]
q=np.array(Pt,float); p=Cs(np.arange(len(q)),q)(np.linspace(0,len(q)-1,170)); w=np.clip(np.minimum(np.arange(170),np.arange(170)[::-1])/9,0,1)[:,None]
for _ in range(80):
    d=BT.at(p); g_=BT.grad(p); p=p+g_*np.clip(.0030-d,-.010,.010)[:,None]*np.where(d[:,None]<.0030,1,w)*.6*(w>0); p[1:-1]=.5*p[1:-1]+.25*(p[2:]+p[:-2]); p[0],p[-1]=atas,bawah
d=BT.at(p); g_=u_(N.gaussian_filter1d(np.where((d>.009)[:,None]*(np.arange(170)<30)[:,None],[-.10,.35,-.93],np.where((d>.009)[:,None]*(np.arange(170)>140)[:,None],[.2,-.1,-.97],BT.grad(p))),5,0,mode='nearest')); p=p+g_*np.clip(.0022-d,0,.01)[:,None]*(w>0); print('selempang mm min maks',(d[6:-6].min()*1000).round(1),(d[12:-12].max()*1000).round(1)); k.tambah('selempang__tali_kulit',pita_(p,np.cross(np.gradient(p,axis=0),g_),.0028,.0115))
j=62; t=u_(p[j+1]-p[j-1]); gesper(k,'selempang__kuningan',p[j]+g_[j]*.0032,g_[j],t,.0140,.0105,.0019)
for e in(atas,bawah): k.bola('selempang__kuningan',e,.0055,(1,1,1),1)
H=k.hasil(); np.save('kaku_a.npy',np.array([H,dict(RP=RP,TP=TP)],dtype=object),allow_pickle=True); print({n:len(m[2]) for n,m in H.items()})
