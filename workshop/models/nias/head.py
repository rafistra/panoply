# helm mangkuk besi dengan hiasan pohon hayat dari lembaran logam (takula töfaö), dan kumis logam -> kepala.npy
from toolkit import *
from scipy.interpolate import PchipInterpolator as PC, RegularGridInterpolator as RG
K=Kaku(); W=np.radians; CZ=-.004; YE,YT=.040,.152; AX,AZ=.0885,.1095; TB=.0014; rj=lambda Q:Q-[0,.02,CZ]
rim=lambda t:np.interp(np.abs(np.mod(np.asarray(t,float)+np.pi,2*np.pi)-np.pi),W([0,60,100,140,180]),[.052,.044,.022,.006,.000])
def Hh(t,v,o=0.):      # v 0 di puncak .. 1 di tepi
    t,v=np.broadcast_arrays(np.asarray(t,float),np.asarray(v,float)); r0=rim(t); vb=1-.18*np.clip((YE-r0)/.04,0,1); pm=np.where(r0>YE,np.arccos(np.clip((r0-YE)/(YT-YE),0,1)),np.pi/2); ph=np.clip(v/vb,0,1)*pm; k=np.sin(ph)**.90; d=np.clip((v-vb)/np.maximum(1-vb,1e-9),0,1); y=YE+(YT-YE)*np.cos(ph)-np.maximum(YE-r0,0)*d; p=np.stack([AX*k*np.sin(t),y,CZ+AZ*k*np.cos(t)],-1)
    n=u_(np.stack([p[...,0]/AX**2,np.maximum(p[...,1]-YE,0)/(YT-YE)**2,(p[...,2]-CZ)/AZ**2],-1)+1e-12); return p+n*(np.asarray(o)[...,None] if np.ndim(o) else o)
ts=np.linspace(-np.pi,np.pi,81); vs=np.r_[.004,np.linspace(.04,1,24)]; K.lembar('kabuto_mangkuk__besi',Hh,ts,vs,0.,TB,rj); K.lembar('kabuto_dalam__rotan',Hh,ts[::2],np.linspace(.01,.985,16),-.0046,.0030,rj)
def Sb(t,w): t,w=np.broadcast_arrays(np.asarray(t,float),np.asarray(w,float)); p=Hh(t,1.); d=np.stack([np.sin(t)/AX,0*t,np.cos(t)/AZ],-1); return p+u_(d)*(.0150*w)[...,None]-np.stack([0*w,.0050*w,0*w],-1)
K.lembar('kabuto_mangkuk__besi',Sb,ts,np.linspace(0,1,4),0.,TB,lambda q:0*q+[0,1,0]); a=ts[:-1]; K.pipa('kabuto_mangkuk__besi',Sb(a,1.)+[0,TB*.5,0],.0019,True,ns=7)
v=np.linspace(0,.985,20)      # empat lajur baja yang dipaku melintang di atas mangkuk
for az in(0,np.pi/2):
    p=np.concatenate([Hh(np.full(20,az+np.pi),v,TB)[::-1],Hh(np.full(20,az),v,TB)[1:]]); n=u_(rj(p)); tg=u_(np.gradient(p,axis=0)); K.isi('kabuto_mangkuk__besi',[Sj.pita(p+n*.0004,np.cross(tg,n),.0011,.0085)]); q_=p[[2,10,-11,-3]]; paku(K,'kabuto_mangkuk__kuningan',q_+n[[2,10,-11,-3]]*.0009,n[[2,10,-11,-3]],.0030,.0018)
# ================= hiasan depan: tiap keping digambar datar (x ke samping, y ke atas) lalu ditegakkan dan dilengkungkan =================
def bidang(o,ka,at_,lekuk=0.,puntir=0.):      # letak bidang: titik asal, arah kanan, arah atas, lengkung ke belakang (1/m)
    ka=u_(np.asarray(ka,float)); at_=np.asarray(at_,float); at_=u_(at_-ka*(at_@ka)); n=np.cross(ka,at_); o=np.asarray(o,float)
    def ke(q): q=np.asarray(q,float); return o+q[...,:1]*ka+q[...,1:2]*at_+(q[...,2:]-lekuk*q[...,1:2]**2-puntir*q[...,:1]**2)*n
    return ke
FR=lambda x:Hh(np.arctan2(x/AX,1.)if 0 else np.arcsin(np.clip(x/AX,-1,1)),.93,TB+.0004)      # titik di muka mangkuk pada x
TK=.0011
# pelat dasar bergerigi di dahi, seperti mahkota rendah
t=np.linspace(W(-58),W(58),61); hh=.020+.016*np.abs(np.cos(t*9))**.6*(.55+.45*np.cos(t*1.2)); up=lambda a,b:(lambda p,d,hb:p+d*(.0012+.010*b)[...,None]+np.stack([0*b,hb*b,0*b],-1))(Hh(a,.955,TB),u_(np.stack([np.sin(a)/AX,0*a,np.cos(a)/AZ],-1)),np.interp(a,t,hh)); K.lembar('kabuto_mahkota__seng_kuning',lambda a,b:up(*np.broadcast_arrays(np.asarray(a,float),np.asarray(b,float))),t,np.linspace(0,1,5),0.,TK,rj)
# pohon hayat: tulang daun 33 cm dengan anak daun runcing seperti gergaji
B0=FR(0.)+[0,0,.0035]; TL=.335; atas=np.array([0,1.,-.16]); kp=bidang(B0,[1,0,0],atas,.55); y=np.linspace(-.012,TL-.03,30); K.pipa('kabuto_pohon__seng_kuning',kp(np.stack([0*y,y,0*y],1)),np.interp(y,[-.012,TL],[.0036,.0016]),ns=8)
for i in range(10):
    yb=.052+i*.0255; L=np.interp(i,[0,2,9],[.052,.062,.026]); b=.0165*np.interp(i,[0,9],[1.,.62])
    for s in(1,-1):
        g=np.array([[0,-b*.42],[L*.45,-b*.05],[L,b*.55],[L*.62,b*.62],[L*.30,b*.60],[0,b*.42]])*[s,1]; keping(K,'kabuto_pohon__seng_kuning',g,-TK/2,TK/2,lambda q,yb=yb,s=s:kp(np.stack([q[...,0],yb+q[...,1],q[...,2]-1.4*q[...,0]**2],-1)),.0002)
g=np.array([[-.004,0],[-.018,.016],[-.008,.018],[-.014,.042],[-.004,.034],[0,.062]]); g=np.vstack([g,(g[:-1]*[-1,1])[::-1]]); keping(K,'kabuto_pohon__seng_kuning',g,-TK/2,TK/2,lambda q:kp(q+[0,TL-.052,0]),.0002)
# pohon kecil di kiri-kanan batang
for s in(1,-1):
    k2=bidang(FR(s*.022)+[0,0,.0035],[1,-s*.28,0],[s*.28,1.,-.14],.9); y=np.linspace(-.010,.125,14); K.pipa('kabuto_pohon__seng_kuning',k2(np.stack([0*y,y,0*y],1)),np.interp(y,[0,.125],[.0024,.0010]),ns=6)
    for i in range(5):
        for z in(1,-1): L=.026-.003*i; g=np.array([[0,-.004],[L*.5,.001],[L,.012],[L*.4,.010],[0,.005]])*[z,1]; keping(K,'kabuto_pohon__seng_kuning',g,-TK/2,TK/2,lambda q,yb=.030+.022*i:k2(q+[0,yb,0]),.0002)
    # pelat tegak bergerigi di kedua sisi
    k3=bidang(FR(s*.060)+[s*.002,.0,.006],[1,-s*.15,-s*.42],[s*.16,1.,-.10],.35,1.2); yl=np.linspace(0,.178,13); lw=np.interp(yl,[0,.05,.15,.178],[.0125,.0185,.0190,.0120]); dalam=np.stack([-s*lw,yl],1); luar=[]
    for j in range(12): y0,y1=yl[j],yl[j+1]; w=lw[j]; luar+=[[s*(w-.0045),y0+.0008],[s*(w+.0050),y0*.25+y1*.75]]
    luar.append([s*lw[-1]*.4,yl[-1]+.006]); keping(K,'kabuto_sisi__seng',np.vstack([dalam,np.array(luar)[::-1]]),-TK/2,TK/2,k3,.0002); yy=np.linspace(.004,.165,12); K.pipa('kabuto_sisi__seng_hitam',k3(np.stack([0*yy,yy,0*yy+TK],1)),.0012,ns=5)
    # bilah panjang yang melengkung ke samping seperti tanduk
    c=Cs(np.arange(5),np.array([[s*.030,.0,.0],[s*.075,.048,.014],[s*.125,.070,.012],[s*.175,.066,.0],[s*.222,.036,-.018]])); u=np.linspace(0,4,33); p=c(u)+FR(s*.030)*[0,1,1]+[0,.006,.008]; tg=u_(np.gradient(p,axis=0)); nb_=u_(np.cross(tg,np.array([0,.15,1.]))); lb=.0105*np.interp(u,[0,.4,2,3.4,4],[.7,1.,.95,.55,.03]); S=np.stack([p-nb_*lb[:,None],p+nb_*lb[:,None]],1); fz=RG((u,[-1.,1.]),S,bounds_error=False,fill_value=None) if 'RG' in globals() else None
    K.lembar('kabuto_tanduk__seng_kuning',lambda a,b:fz(np.stack(np.broadcast_arrays(np.asarray(a,float),np.asarray(b,float)),-1)).reshape(np.broadcast(a,b).shape+(3,)),u,np.linspace(-1,1,3),0.,TK,lambda q:0*q+[0,0,1.])
    # batang berlilit yang melengkung ke luar dengan rumbai di ujungnya
    b0=Hh(s*W(112),.90,TB+.0016); R=Cs(np.arange(5),np.array([b0,b0+[s*.030,.075,-.022],b0+[s*.068,.145,-.052],b0+[s*.112,.185,-.086],b0+[s*.152,.180,-.112]]))(np.linspace(0,4,49)); K.pipa('kabuto_batang__rotan',R,np.linspace(.0036,.0026,49),ns=8)
    tg=u_(np.gradient(R,axis=0)); e1=u_(np.cross(tg,[.31,.87,.38])); e2=np.cross(tg,e1); a=np.linspace(0,2*np.pi*17,49*4); f_=lambda V:np.stack([np.interp(np.linspace(0,48,len(a)),np.arange(49),V[:,i]) for i in range(3)],1); rr=np.interp(np.linspace(0,48,len(a)),[0,48],[.0037,.0027]); K.pipa('kabuto_batang__rambut',f_(R)+(np.cos(a)*rr)[:,None]*u_(f_(e1))+(np.sin(a)*rr)[:,None]*u_(f_(e2)),.0011,ns=4)
    rng=np.random.default_rng(3); ku=R[-1]; K.bola('kabuto_batang__kain_merah',ku+[0,-.004,0],.0062,(1,1.1,1),1)
    for i in range(46): a=rng.uniform(0,2*np.pi); r_=.0055*np.sqrt(rng.random()); w=np.linspace(0,1,5); L=rng.uniform(.115,.145); K.pipa('kabuto_batang__rambut',ku+np.stack([np.cos(a)*(r_*.6+.009*w**.7*rng.uniform(.4,1.)),-.006-L*w,np.sin(a)*(r_*.6+.009*w**.7)],1),np.interp(w,[0,.3,1],[.0014,.0016,.0005]),ns=3)
# ================= kumis logam: melintang di atas bibir, kedua ujungnya naik seperti taring =================
m=irisan(-.20,.12,('dT',)); KM=Kulit(m.dT.astype(F4),m.g.lo,m.g.h); half=np.array([[0,-.0535,.125],[.026,-.0540,.110],[.052,-.0560,.093],[.082,-.0470,.104],[.108,-.0180,.118],[.120,.0200,.122]]); p=np.concatenate([(half*[-1,1,1])[::-1],half[1:]]); u=np.linspace(-5,5,61); c=Cs(np.arange(-5,6),p)(u)
c2=KM.tempel(c,.0058); wt=np.clip((3.0-np.abs(u))/1.0,0,1)[:,None]; c=N.gaussian_filter1d(c2*wt+c*(1-wt),1.5,axis=0,mode='nearest'); tg=u_(np.gradient(c,axis=0)); n=u_(np.stack([c[:,0]*2.2,0*u,0*u+.10],1)); nb_=u_(np.cross(n,tg)); lb=np.interp(np.abs(u),[0,1.,2.4,3.6,4.6,5],[.0092,.0105,.0110,.0088,.0042,.0004]); S=np.stack([c-nb_*lb[:,None],c+nb_*lb[:,None]],1)
from scipy.interpolate import RegularGridInterpolator as RG2
fk=RG2((u,[-1.,1.]),S,bounds_error=False,fill_value=None); Sk=lambda a,b:fk(np.stack(np.broadcast_arrays(np.asarray(a,float),np.asarray(b,float)),-1)).reshape(np.broadcast(a,b).shape+(3,)); K.lembar('kumis__seng',Sk,u,np.linspace(-1,1,5),0.,.0010,lambda q:np.stack([q[...,0]*2,0*q[...,0],0*q[...,0]+.1],-1))
print('kumis ke kulit mm',round(KM.at(Sk(u[:,None],np.linspace(-1,1,5)[None])).min()*1000,1))
for s in(1,-1):      # tali dari kumis ke belakang kepala, di bawah telinga
    i=int(30+s*19); q0=Sk(u[i],0.); L=Cs(np.arange(6),np.array([q0,[s*.074,-.050,.050],[s*.080,-.052,.010],[s*.072,-.045,-.040],[s*.046,-.040,-.082],[0,-.038,-.100]]))(np.linspace(0,5,50)); L2=KM.tempel(L,.0020); w=np.clip(np.arange(50)/5,0,1)[:,None]; L=L*(1-w)+L2*w; K.pipa('kumis__tali',L,.0016,ns=6); paku(K,'kumis__kuningan',(q0+u_(np.array([s*.12,0,.10]))*.0012)[None],[s*.12,0,.10],.0030,.0016)
o={n:m[:3] for n,m in K.hasil().items()}; hm=np.concatenate([m[0] for n,m in o.items() if n.startswith('kabuto')]); print('helm dengan hiasan: lebar tinggi dalam cm',(np.ptp(hm,axis=0)*100).round(1)); kep=MANEKIN['manekin'][0]; kep=kep[kep[:,1]>.06]; print('kepala ke lapisan mm',round(cKDTree(titik_permukaan(*[o['kabuto_dalam__rotan'][i] for i in(0,2)],.003)).query(kep)[0].min()*1000,1)); simpan('kepala.npy',o); jumlah(o)
