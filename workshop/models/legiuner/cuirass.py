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
NL,YA,YB,LP=7,-.352,-.638,.0145; Hh=(YA-YB-LP)/NL+LP; ST=.0025; OFF0=.0022
def oh(i,V): y0=YA-i*(Hh-LP); return OFF0+ST*1.25*np.clip((y0-V)/Hh,0,1)+.0004      # tepi bawah tiap lingkar lebih menonjol, menindih lingkar di bawahnya
GAP=.0035
for i in range(NL):
    y0=YA-i*(Hh-LP); y1=y0-Hh
    for sg in(1,-1):
        ujung=lambda V,y=(y0+y1)/2:.0; rd=.011
        def bentuk(a,b,y0=y0,y1=y1,sg=sg):      # sudut bulat di ujung depan dan belakang
            d=np.minimum(np.abs(b-y0),np.abs(b-y1)); mundur=np.where(d<rd,rd-np.sqrt(np.clip(rd**2-(rd-d)**2,0,None)),0.); r=rr(a*np.pi*sg,b); e0=(GAP+mundur)/r; return sg*(e0+a*(np.pi-2*e0)),b
        us=np.r_[0,.006,np.linspace(.02,.98,33),.994,1.]; vs=np.r_[y1,y1+.0012,y1+.0035,y1+.0075,(y0+y1)/2,y0-.006,y0]; bilah_tepi(K,'lingkar__besi',S,us,vs,lambda V,i=i:oh(i,V),TB,luar,bentuk)
        if i<5:      # tipe B: hanya lima lingkar teratas yang diikat; kait kuningan di dekat tepi bawah, dua paku keling
            for t0 in(0,np.pi):
                c=y0-Hh*.70; r=float(rr(t0,c)); s2=sg if t0==0 else -sg; ke=di_atas(S,t0+s2*.036/r,c,lambda a,b,i=i:oh(i,b)+TB,luar); keping(K,'lingkar__kuningan',bulatkan(.028,.0135,.005,4)+[s2*.004,0],0.,.0011,ke,.0004); K.pipa('lingkar__kuningan',ke(np.array([[-s2*.007,.0045,.0008],[-s2*.0125,.0040,.0040],[-s2*.0155,.0,.0052],[-s2*.0125,-.0040,.0040],[-s2*.007,-.0045,.0008]])),.0013,ns=6)
                P_=ke(np.array([[s2*.0135,0,.0011],[s2*.0035,.0,.0011]])); paku(K,'lingkar__kuningan',P_,luar(P_),.0024,.0014)
        if i>0:
            for t in(.62,1.62,2.58): P_=S(sg*(t+.008*((i*7)%3-1)),y0-LP-.0065-.0012*((i*5)%3-1))[None]; n_=u_(luar(P_)); paku(K,'lingkar__kuningan',P_+n_*(float(oh(i,P_[0,1]))+TB),n_,.0030,.0013)
# tiap pasang kait diikat sendiri dengan tali kulit
for t0 in(0,np.pi):
    for i in range(5):
        c=YA-i*(Hh-LP)-Hh*.70; r=float(rr(t0,c)); of=float(oh(i,c))+TB; n0=u_(luar(S(t0,c))); T_=lambda x,y,z:S(t0+x/r,c+y)+n0*(of+z); q_=np.array([T_(-.0215,.001,.0052),T_(-.012,.0024,.0066),T_(0,.0026,.0064),T_(.012,.0024,.0066),T_(.0215,.001,.0052),T_(.0205,-.0012,.0020),T_(.012,-.0020,.0050),T_(0,-.0020,.0050),T_(-.012,-.0020,.0050),T_(-.0205,-.0012,.0020)]); K.pipa('lingkar__tali_kulit',Cs(np.arange(11),np.vstack([q_,q_[:1]]),bc_type='periodic')(np.linspace(0,10,37)[:-1]),.0013,True,ns=6)
        simpul(K,'lingkar__tali_kulit',T_(.0015*(-1)**i,.0004,.0070),n0,[0,1,0],.012,.0012,ekor=.9)
# ================= bagian bahu: pelat dada, pelat punggung, pelat leher, lalu pelindung bahu =================
KL=K
def pelat(nm,t0,t1,y0,y1,off,sg,rd=.010,nu=13,nv=9,naik=lambda a:0*a):      # pelat bersudut bulat di permukaan badan; naik(a) mengubah tinggi tepi atas
    def bentuk(a,b):
        yt=y1+naik(a); y=y0+(yt-y0)*b; r=rr(t0+(t1-t0)*a,y); L=r*abs(t1-t0); Hx=yt-y0; dy_=np.minimum(b,1-b)*Hx; m=np.where(dy_<rd,rd-np.sqrt(np.clip(rd**2-(rd-dy_)**2,0,None)),0)/np.maximum(L,1e-6); return sg*(t0+(t1-t0)*(m+a*(1-2*m))),y
    us=np.r_[0,.03,np.linspace(.08,.92,nu),.97,1]; vs=np.r_[0,.02,.05,np.linspace(.12,.88,nv),.95,.98,1]; KL.lembar(nm,lambda a,b:S(*bentuk(a,b)),us,vs,off,TB,luar); return bentuk
OD=OFF0+ST*1.25+TB+.0016
LD=[]
for sg in(1,-1):
    f=pelat('dada__besi',.030,.86,-.374,-.198,OD,sg,rd=.004,nu=19,naik=lambda a:-.013*(1+np.cos(np.pi*np.clip(a/.70,0,1)))); LD.append(f)      # pelat dada
    for j,(y0,y1) in enumerate(((-.374,-.300),(-.312,-.232),(-.244,-.160))): pelat('dada__besi',np.pi-.030,np.pi-.80,y0,y1,OD+.0018*j,sg,rd=.004,naik=(lambda a:.018*a) if j==2 else (lambda a:0*a))      # tiga pelat punggung
# permukaan bahu: kipas bidang yang berputar pada sumbu depan-belakang lewat Q; th dari sisi leher ke lengan, ph dari depan ke belakang
Q=np.array([.112,-.395,-.022]); J_=np.minimum(q['jk'],.2); TH=np.radians(np.linspace(-32,116,75)); PH=np.radians(np.linspace(-86,86,87)); T,F=np.meshgrid(TH,PH,indexing='ij'); D=np.stack([np.sin(T)*np.cos(F),np.cos(T)*np.cos(F),np.sin(F)],-1); R0=radius(J_,lo,h,np.broadcast_to(Q,D.shape),D,.34)
RB=N.gaussian_filter(N.maximum_filter(R0,(5,5)),(4,4),mode='nearest'); RB=np.maximum(RB,N.gaussian_filter(R0,(2,2),mode='nearest')+.001); _g=RG((TH,PH),RB,bounds_error=False,fill_value=None); rb=lambda t,p:_g(np.stack(np.broadcast_arrays(np.clip(t,TH[0],TH[-1]),np.clip(p,PH[0],PH[-1])),-1)).reshape(np.broadcast(t,p).shape)
def Sb(t,p): t,p=np.broadcast_arrays(np.asarray(t,float),np.asarray(p,float)); r=rb(t,p); return Q+np.stack([r*np.sin(t)*np.cos(p),r*np.cos(t)*np.cos(p),r*np.sin(p)],-1)
rjk=lambda P_:P_-Q
def bilah_bahu(nm,tc,w,p0,p1,atas,bawah,rd=.012,nu=9,nv=31,sg=1,ujung=1.,lancip=0.):      # bilah selebar w sepanjang depan-belakang; atas/bawah = tinggi di sisi leher dan sisi lengan
    def bentuk(a,b):
        p=p0+(p1-p0)*b; r=rb(np.full(np.shape(p),tc),p); L=.23*(p1-p0); d=np.minimum(b,1-b)*L; m=np.where(d<rd,rd-np.sqrt(np.clip(rd**2-(rd-d)**2,0,None)),0); return tc+(a*(w/2-m*ujung)-lancip*np.clip(-a,0,1)*(1-np.abs(2*b-1)))/(r*np.maximum(np.cos(p),.55)),p
    us=np.linspace(-1,1,nu); vs=np.r_[0,.008,.02,.04,np.linspace(.07,.93,nv),.96,.98,.992,1]; U,V=np.meshgrid(us,vs,indexing='ij'); o=(atas+(bawah-atas)*(U+1)/2); KL.isi(nm,lembar(lambda a,b:Sb(*bentuk(a,b)),us,vs,o,TB,rjk)); return bentuk
LB=[]
_t=np.radians(np.linspace(-30,115,400)); _s=np.concatenate([[0],np.cumsum(np.linalg.norm(np.diff(Sb(_t,0*_t),axis=0),axis=1))]); th_=lambda x:float(np.interp(x,_s,_t)); s0=float(np.interp(np.radians(-3),_t,_s))      # letak bilah dihitung menurut panjang permukaan di puncak bahu
def bahu():
    W_=np.radians; H0=.0118; wd,wk,lp=.078,.064,.013      # tinggi di atas tunik: di bawahnya ada pelat dada dan pelat leher
    bilah_bahu('dada__besi',th_(s0-.012),.060,W_(-47),W_(47),.0036,.0052)      # pelat leher yang menyambung dada dan punggung
    for j,p in enumerate((60,56,52,48)): c=s0+wd-lp+(wk-lp)*j+wk/2; LB.append(bilah_bahu(f'bahu{j+1}__besi',th_(c),wk,-W_(p),W_(p),.0034+.0012*(3-j)*.6,.0072+.0012*(3-j)*.6))      # empat pelindung bahu kecil
    tc=th_(s0+wd/2); print('sudut bilah',np.degrees([tc]+[th_(s0+wd-lp+(wk-lp)*j+wk/2) for j in range(4)]).round())
    for a,b_ in((-74,-31),(-33,33),(31,74)): LB.append(bilah_bahu('bahu__besi',tc,wd,W_(a),W_(b_),H0+(.0014 if a==-33 else 0),H0+.001+(.0014 if a==-33 else 0),nv=13,lancip=.011 if a==-33 else 0.))
    # engsel berlobus: dua daun kuningan dengan lima paku, di antara pelat pelindung bahu
    atas=lambda t,p:H0+.0025+TB
    for ph in(-32,32):
        ke=di_atas(Sb,tc,W_(ph),lambda a,b:H0+.0024+TB,rjk); g_=1 if ph>0 else -1
        for s_ in(1,-1):
            q=np.linspace(0,np.pi,9); lob=lambda cx,cy,r:np.stack([cx+r*np.cos(q),cy+r*np.sin(q)],1); o=np.concatenate([[[.0145,.0022]],[[.0145,.012]],lob(.0085,.0165,.0066)[1:-1],lob(0,.0215,.0066)[1:-1],lob(-.0085,.0165,.0066)[1:-1],[[-.0145,.012],[-.0145,.0022]]]); keping(K,'bahu__kuningan',o*[1,s_],0.,.0012,ke,.0004)
            P_=ke(np.array([[-.0100,s_*.0065,.0012],[.0100,s_*.0065,.0012],[-.0085,s_*.0175,.0012],[0,s_*.0225,.0012],[.0085,s_*.0175,.0012]])); paku(K,'bahu__kuningan',P_,rjk(P_),.0021,.0014)
        K.pipa('bahu__kuningan',ke(np.array([[x,0,.0012] for x in np.linspace(-.0150,.0150,7)])),.0021,ns=7)
    # hiasan mawar di pelat bahu
    for ph,of in((-60,H0+.0005),(0,H0+.0022),(60,H0+.0005)): mawar('bahu__kuningan',di_atas(Sb,tc,W_(ph),of+TB,rjk),rjk)
def mawar(nm,ke,ruj,r=.0145,n=6):      # cakram kuningan berkelopak timbul
    a=np.linspace(0,2*np.pi,49); q=np.array([1.,.97,.74,.66,.50,.34,.26,.12,0]); g=np.abs(np.cos(a*n/2)); Z_=np.stack([0*a,0*a+.0011,0*a+.0011]+[.0010+.0014*g**.5*x for x in(.55,1.,.45)]+[0*a+.0016,0*a+.0030,0*a+.0032]); S_=np.stack([r*q[:,None]*np.cos(a),r*q[:,None]*np.sin(a),Z_],-1); m=kisi(ke(S_)); c=ke(np.zeros((1,3)))[0]; n_=ruj(c); K.tambah(nm,m if (m[1]@n_).sum()>0 else (m[0],-m[1],m[2][:,::-1]))
def gesper(nm,ke,ruj,s_=1):      # gesper berengsel di satu sisi, tali kulit berlidah dari sisi lain
    keping(K,nm+'__kuningan',bulatkan(.022,.017,.004,4)+[s_*.027,0],0.,.0012,ke,.0004); K.pipa(nm+'__kuningan',ke(np.array([[s_*.0155,y,.0018] for y in np.linspace(-.0095,.0095,5)])),.0019,ns=7); b=np.linspace(-1.9,1.9,17); K.pipa(nm+'__kuningan',ke(np.stack([s_*(.0135-.0165*np.cos(b)*np.where(np.cos(b)>0,1,.25)),.0098*np.sin(b),0*b+.0024],1)),.0016,ns=7); K.pipa(nm+'__kuningan',ke(np.array([[s_*.0150,0,.0030],[s_*.006,0,.0040],[-s_*.0025,0,.0036]])),.0011,ns=6)
    keping(K,nm+'__tali_kulit',bulatkan(.046,.0125,.003,3)+[-s_*.008,0],.0008,.0026,ke,.0003); keping(K,nm+'__kuningan',bulatkan(.022,.017,.004,4)+[-s_*.036,0],0.,.0012,ke,.0004); P_=ke(np.array([[s_*x,y,.0012] for x in(.021,.034,-.030,-.043) for y in(-.0055,.0055)])); paku(K,nm+'__kuningan',P_,ruj(P_),.0020,.0013)
def kait(nm,ke,ruj):      # kait dan mata dari pelat dada ke lingkar teratas
    keping(K,nm+'__kuningan',bulatkan(.0135,.026,.005,4)+[0,.016],0.,.0012,ke,.0004); K.pipa(nm+'__kuningan',ke(np.array([[0,.004,.0014],[0,-.004,.0022],[0,-.0095,.0044],[0,-.0125,.0070],[0,-.0100,.0092],[0,-.0060,.0084]])),.0016,ns=7); P_=ke(np.array([[0,.0105,.0012],[0,.0225,.0012]])); paku(K,nm+'__kuningan',P_,ruj(P_),.0022,.0014)
gesper('dada',di_atas(S,0,-.252,OD+TB,luar),luar); gesper('dada',di_atas(S,np.pi,-.188,OD+.0036+TB,luar),luar)
for sg in(1,-1):
    for t in(.53,np.pi-.47,np.pi-.68): kait('dada',di_atas(S,sg*t,-.374,OD+TB,luar),luar)
    y_=-.374; u=np.linspace(0,1,25); L=np.array([S(*f_(u,0*u+1.)) for f_ in(LD[0 if sg>0 else 1],)][0]); K.pipa('dada__besi',L+u_(luar(L))*(OD+TB*.5),.0019,ns=6)      # tepi leher digulung
    mawar('dada__kuningan',di_atas(S,sg*.50,-.318,OD+TB,luar),luar)
n0=len(K.Z['dada__besi']); bahu(); LEHER=K.Z['dada__besi'][n0:]; kiri=[n for n in K.Z if n.startswith('bahu')]
for n in kiri:
    L=K.Z[n]; K.Z[n.replace('__','#ki__')]=L; K.Z[n.replace('__','#ka__')]=cermin(L); del K.Z[n]
K.Z['dada__besi']+=cermin(LEHER)

np.savez(SINI+'permukaan.npz',YS=YS_,AL=AL,RT=RT)
simpan('zirah.npy',K.hasil()); jumlah(K.hasil())
