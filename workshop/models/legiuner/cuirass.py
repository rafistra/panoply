# lorica segmentata tipe Corbridge: lingkar perut, pelat dada dan punggung, pelindung bahu, engsel dan gesper kuningan -> zirah.npy
from toolkit import *
K=Kaku(); q=np.load(SINI+'luar_atas.npz'); lo,h=q['lo'],float(q['h']); CZ=-.015; TB=.0011; luar=lambda Q:(Q-[0,0,CZ])*[1,0,1]
bd=np.minimum(q['bdn'],.2); r_=tabel_(bd,lo,h,CZ,-.70,-.13,3.,3.)
# badan zirah hampir lurus: cekungan pinggang ditutup, supaya lingkarnya tidak mengikuti lekuk badan
YS_=np.linspace(-.70,-.13,96); AL=np.linspace(0,2*np.pi,145); RT=r_(AL[None],YS_[:,None]); k_=YS_<-.30; C_=N.minimum_filter1d(N.maximum_filter1d(np.concatenate([RT[:1]]*30+[RT]),45,axis=0),45,axis=0)[30:]; RT=np.where(YS_[:,None]<-.34,np.maximum(RT,.35*RT+.65*C_),RT); RT=N.gaussian_filter(np.concatenate([RT[:,:-1]]*3,1),(2.5,2.5),mode='nearest')[:,144:289]
from scipy.interpolate import RegularGridInterpolator as RG
_f=RG((YS_,AL),RT,bounds_error=False,fill_value=None); rr=lambda t,y:_f(np.stack(np.broadcast_arrays(np.clip(y,YS_[0],YS_[-1]),np.mod(np.asarray(t,float),2*np.pi)),-1)).reshape(np.broadcast(t,y).shape)
def S(t,y): t,y=np.broadcast_arrays(np.asarray(t,float),np.asarray(y,float)); r=rr(t,y); return np.stack([r*np.sin(t),y,CZ+r*np.cos(t)],-1)
# ================= tujuh pasang lingkar badan; yang atas menindih yang bawah =================
NL,YA,YB,LP=7,-.352,-.612,.0145; Hh=(YA-YB-LP)/NL+LP; ST=.0025; OFF0=.0022
def oh(i,V): y0=YA-i*(Hh-LP); return OFF0+ST*1.25*np.clip((y0-V)/Hh,0,1)+.0004      # tepi bawah tiap lingkar lebih menonjol, menindih lingkar di bawahnya
GAP=.0035
for i in range(NL):
    y0=YA-i*(Hh-LP); y1=y0-Hh
    for sg in(1,-1):
        ujung=lambda V,y=(y0+y1)/2:.0; rd=.011
        def bentuk(a,b,y0=y0,y1=y1,sg=sg):      # sudut bulat di ujung depan dan belakang
            d=np.minimum(np.abs(b-y0),np.abs(b-y1)); mundur=np.where(d<rd,rd-np.sqrt(np.clip(rd**2-(rd-d)**2,0,None)),0.); r=rr(a*np.pi*sg,b); e0=(GAP+mundur)/r; return sg*(e0+a*(np.pi-2*e0)),b
        us=np.r_[0,.006,np.linspace(.02,.98,33),.994,1.]; vs=np.r_[y1,y1+.0012,y1+.0035,y1+.0075,(y0+y1)/2,y0-.006,y0]; bilah_tepi(K,'lingkar__besi',S,us,vs,lambda V,i=i:oh(i,V),TB,luar,bentuk)
        # kait pengikat kuningan di depan dan belakang, dan paku kulit penahan di sisi dalam
        for t0 in(0,np.pi):
            c=y0-Hh*.56; r=float(rr(t0,c)); s2=sg if t0==0 else -sg; ke=di_atas(S,t0+s2*.031/r,c,lambda a,b,i=i:oh(i,b)+TB,luar); s3=s2*(1 if t0==0 else 1)
            keping(K,'lingkar__kuningan',bulatkan(.024,.0135,.005,4)+[s3*.004,0],0.,.0011,ke,.0004); K.pipa('lingkar__kuningan',ke(np.array([[-s3*.004,.0045,.0008],[-s3*.0095,.0040,.0040],[-s3*.0125,.0,.0052],[-s3*.0095,-.0040,.0040],[-s3*.004,-.0045,.0008]])),.0013,ns=6)
            P_=ke(np.array([[s3*.0115,0,.0011],[s3*.0035,.0,.0011]])); paku(K,'lingkar__kuningan',P_,luar(P_),.0024,.0014)
        if i>0:
            for t in(.62,1.62,2.58): P_=S(sg*t,y0-LP-.0065)[None]; n_=u_(luar(P_)); paku(K,'lingkar__kuningan',P_+n_*(float(oh(i,y0-LP-.0065))+TB),n_,.0030,.0013)
# tali kulit yang menarik kedua sisi: silang di depan dan belakang
for t0 in(0,np.pi):
    L=[]
    for i in range(NL):
        c=YA-i*(Hh-LP)-Hh*.56; r=float(rr(t0,c)); of=float(oh(i,c))+TB+.0046; s=1 if i%2 else -1
        for x in(s*.0175,-s*.0175): L.append(S(t0+x/r,c)+u_(luar(S(t0+x/r,c)))*of)
    p=Cs(np.arange(len(L)),np.array(L))(np.linspace(0,len(L)-1,len(L)*7)); K.pipa('lingkar__tali_kulit',p,.0016,ns=6)
    simpul(K,'lingkar__tali_kulit',L[-1]*[0,1,1]+u_(luar(L[-1]))*.001+[0,-.004,0],u_(luar(L[-1])),[0,1,0],.022,.0015)
# ================= bagian bahu: pelat dada, pelat punggung, pelat leher, lalu pelindung bahu =================
KL=K
def pelat(nm,t0,t1,y0,y1,off,sg,rd=.010,nu=13,nv=9,naik=lambda a:0*a):      # pelat bersudut bulat di permukaan badan; naik(a) mengubah tinggi tepi atas
    def bentuk(a,b):
        yt=y1+naik(a); y=y0+(yt-y0)*b; r=rr(t0+(t1-t0)*a,y); L=r*abs(t1-t0); Hx=yt-y0; dy_=np.minimum(b,1-b)*Hx; m=np.where(dy_<rd,rd-np.sqrt(np.clip(rd**2-(rd-dy_)**2,0,None)),0)/np.maximum(L,1e-6); return sg*(t0+(t1-t0)*(m+a*(1-2*m))),y
    us=np.r_[0,.03,np.linspace(.08,.92,nu),.97,1]; vs=np.r_[0,.02,.05,np.linspace(.12,.88,nv),.95,.98,1]; KL.lembar(nm,lambda a,b:S(*bentuk(a,b)),us,vs,off,TB,luar); return bentuk
OD=OFF0+ST*1.25+TB+.0016
for sg in(1,-1):
    f=pelat('dada__besi',.030,.86,-.374,-.205,OD,sg,naik=lambda a:.034*np.abs(a)**1.5)      # pelat dada
    for j,(y0,y1) in enumerate(((-.374,-.300),(-.312,-.232),(-.244,-.160))): pelat('dada__besi',np.pi-.030,np.pi-.80,y0,y1,OD+.0018*j,sg,naik=(lambda a:.018*a) if j==2 else (lambda a:0*a))      # tiga pelat punggung
# permukaan bahu: kipas bidang yang berputar pada sumbu depan-belakang lewat Q; th dari sisi leher ke lengan, ph dari depan ke belakang
Q=np.array([.112,-.395,-.022]); J_=np.minimum(q['jk'],.2); TH=np.radians(np.linspace(-32,116,75)); PH=np.radians(np.linspace(-86,86,87)); T,F=np.meshgrid(TH,PH,indexing='ij'); D=np.stack([np.sin(T)*np.cos(F),np.cos(T)*np.cos(F),np.sin(F)],-1); R0=radius(J_,lo,h,np.broadcast_to(Q,D.shape),D,.34)
RB=N.gaussian_filter(N.maximum_filter(R0,(5,5)),(4,4),mode='nearest'); RB=np.maximum(RB,N.gaussian_filter(R0,(2,2),mode='nearest')+.001); _g=RG((TH,PH),RB,bounds_error=False,fill_value=None); rb=lambda t,p:_g(np.stack(np.broadcast_arrays(np.clip(t,TH[0],TH[-1]),np.clip(p,PH[0],PH[-1])),-1)).reshape(np.broadcast(t,p).shape)
def Sb(t,p): t,p=np.broadcast_arrays(np.asarray(t,float),np.asarray(p,float)); r=rb(t,p); return Q+np.stack([r*np.sin(t)*np.cos(p),r*np.cos(t)*np.cos(p),r*np.sin(p)],-1)
rjk=lambda P_:P_-Q
def bilah_bahu(nm,tc,w,p0,p1,atas,bawah,rd=.012,nu=9,nv=31,sg=1,ujung=1.):      # bilah selebar w sepanjang depan-belakang; atas/bawah = tinggi di sisi leher dan sisi lengan
    def bentuk(a,b):
        p=p0+(p1-p0)*b; r=rb(np.full(np.shape(p),tc),p); L=.23*(p1-p0); d=np.minimum(b,1-b)*L; m=np.where(d<rd,rd-np.sqrt(np.clip(rd**2-(rd-d)**2,0,None)),0); return tc+a*(w/2-m*ujung)/(r*np.maximum(np.cos(p),.55)),p
    us=np.linspace(-1,1,nu); vs=np.r_[0,.008,.02,.04,np.linspace(.07,.93,nv),.96,.98,.992,1]; U,V=np.meshgrid(us,vs,indexing='ij'); o=(atas+(bawah-atas)*(U+1)/2); KL.isi(nm,lembar(lambda a,b:Sb(*bentuk(a,b)),us,vs,o,TB,rjk)); return bentuk
LB=[]
_t=np.radians(np.linspace(-30,115,400)); _s=np.concatenate([[0],np.cumsum(np.linalg.norm(np.diff(Sb(_t,0*_t),axis=0),axis=1))]); th_=lambda x:float(np.interp(x,_s,_t)); s0=float(np.interp(np.radians(-3),_t,_s))      # letak bilah dihitung menurut panjang permukaan di puncak bahu
def bahu():
    W_=np.radians; H0=.0118; wd,wk,lp=.080,.066,.013      # tinggi di atas tunik: di bawahnya ada pelat dada dan pelat leher
    bilah_bahu('dada__besi',th_(s0-.012),.060,W_(-40),W_(40),.0040,.0060)      # pelat leher yang menyambung dada dan punggung
    for j,p in enumerate((70,68,64,60)): c=s0+wd-lp+(wk-lp)*j+wk/2; LB.append(bilah_bahu(f'bahu{j+1}__besi',th_(c),wk,-W_(p),W_(p),.0034+.0012*(3-j)*.6,.0072+.0012*(3-j)*.6))      # empat pelindung bahu kecil
    tc=th_(s0+wd/2); print('sudut bilah',np.degrees([tc]+[th_(s0+wd-lp+(wk-lp)*j+wk/2) for j in range(4)]).round())
    for a,b_ in((-74,-31),(-33,33),(31,74)): LB.append(bilah_bahu('bahu__besi',tc,wd,W_(a),W_(b_),H0+(.0014 if a==-33 else 0),H0+.001+(.0014 if a==-33 else 0),nv=13))
bahu(); kiri=[n for n in K.Z if n.startswith(('bahu','dada'))]
for n in kiri:
    L=[m for m in K.Z[n] if n.startswith('bahu')]
    if n.startswith('bahu'): K.Z[n.replace('__','#ki__')]=L; K.Z[n.replace('__','#ka__')]=cermin(L); del K.Z[n]
K.Z['dada__besi']+=cermin(K.Z['dada__besi'][-6:])

np.savez(SINI+'permukaan.npz',YS=YS_,AL=AL,RT=RT)
simpan('zirah.npy',K.hasil()); jumlah(K.hasil())
