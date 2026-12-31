# helm bunga terbalik dengan kenop, tudung leher bergaris tegak, dan pita melingkar di bawah dagu -> kepala.npy
from toolkit import *
K_=Kain(); K=Kaku(); q=np.load(SINI+'luar.npz'); lo,h=q['lo'],float(q['h']); CZ=-.012
with antre():
    m=irisan(-.30,.16,('dT','no')); ml,mh=m.g.lo,m.g.h; g=Grid([-.200,-.225,-.225],[.200,.185,.165],.0025); X,Y,Z=g.X,g.Y,g.Z; G=np.stack([X,Y,Z],-1); dT=sampel(m.dT,ml,mh,G).astype(F4); no=sampel(m.no,ml,mh,G,0.).astype(F4); jk=(sampel(q['jk'],lo,h,G)-.0022).astype(F4); aX=np.abs(X); aa=np.abs(np.arctan2(X,Z-CZ))
    U=np.minimum(dT,jk); hu=np.minimum(g.S(g.tutup(U,.050,.005,2,True),.007),U+.002); kp=np.minimum(g.S(g.tutup(dT,.030,.004,2,True),.005),dT+.002)
    # tepi muka: lengkung dari pelipis, lewat rahang, ke bawah dagu. th = sudut dari arah depan, fi = keliling (0 = atas, pi = bawah)
    C0=np.array([0,-.010,-.012]); TP=np.array([[0,.085,.075],[.045,.078,.062],[.070,.045,.038],[.077,.0,.026],[.073,-.045,.022],[.058,-.085,.026],[.032,-.112,.040],[0,-.121,.050]]); w_=TP-C0; fi_=np.arctan2(w_[:,0],w_[:,1]); th_=np.arctan2(np.hypot(w_[:,0],w_[:,1]),w_[:,2]); Fi=np.arctan2(aX,Y-C0[1]); Th=np.arctan2(np.hypot(X,Y-C0[1]),Z-C0[2]); muka=(np.interp(Fi,fi_,th_)-Th)*.115
    # tingkat bawah: empat pita bertumpuk, dari tengkuk turun melingkar sampai di bawah dagu. Garis awalnya cincin miring mengelilingi leher
    CC=np.array([[0,-.110,.060],[.030,-.105,.048],[.056,-.088,.031],[.073,-.066,.010],[.074,-.052,-.030],[.056,-.046,-.075],[.028,-.044,-.100],[0,-.044,-.108]]); C_=np.stack([np.interp(np.linspace(0,7,220),np.arange(8),CC[:,i]) for i in range(3)],1); C_=N.gaussian_filter1d(C_,7,axis=0,mode='nearest'); s=cKDTree(np.vstack([C_,C_*[-1,1,1]])).query(G.reshape(-1,3))[0].reshape(X.shape).astype(F4)
    az_=np.arctan2(C_[:,0],C_[:,2]+.020); o_=np.argsort(az_); bawah=(np.interp(np.arctan2(aX,Z+.020),az_[o_],C_[o_,1])-Y).astype(F4); s=np.where(bawah>0,s,-s)
    LB=.0215; k=np.clip(np.floor(s/LB),0,3); fr=np.clip(s/LB-k,0,1); hd=np.minimum(hu,g.S(g.tutup(U,.075,.006,2,True),.008)); tb=.0045+.0022*k+.0055*np.sqrt(np.clip(1-(2*fr-1)**2,0,1)); b1=hd-tb; K_.buat(g,'kabuto_pita__pita_tudung',mx(b1,-(hd-.0008),(s-4*LB).astype(F4),(-.002-s).astype(F4),(muka-.004).astype(F4)),18000)
    # tingkat atas: kipas bergaris tegak dari bawah kelopak sampai setinggi mulut, melebar ke belakang
    t=np.clip((.060-Y)/.150,0,1); fl=.0095+.0080*t+.060*t**1.5*ss((aa-1.2)/1.0); hk=np.minimum(kp,.2); ga=.0046*(np.abs(np.sin(aa*13)))**.7-.0046+.0012*(1-np.abs(np.sin(Y*np.pi/.024)))**6*ss((aa-1.3)/.3); b0=g.S(np.minimum(hk-fl,np.where(Y<.0,b1-.0045,.2)).astype(F4),.003)-ga-.0046
    ujung=-.080-.026*ss((aa-1.7)/1.2); dp=np.where(Y<.075,1.16-.10*ss((.03-Y)/.09)+.35*ss((-.055-Y)/.028)-aa,-.5)*.09; K_.buat(g,'kabuto_tudung__kain_tudung',mx(b0,-(b0+ga+.0046+.0052),(ujung-Y).astype(F4),dp.astype(F4),(Y-.090).astype(F4)),17000)
Fk=np.minimum(b0,kp-.0030).astype(F4); O=np.array([0,.020,CZ]); ps=np.linspace(0,W(100),41); az=np.linspace(0,2*np.pi,73); Dr=lambda a,p:np.stack([np.sin(p)*np.sin(a),np.cos(p),np.sin(p)*np.cos(a)],-1); AZ,PS=np.meshgrid(az,ps,indexing='ij'); R=radius(np.minimum(kp-.0030,np.where((Y>.045),b0,.2)).astype(F4),g.lo,g.h,np.broadcast_to(O,AZ.shape+(3,)).reshape(-1,3),Dr(AZ,PS).reshape(-1,3),.22).reshape(AZ.shape); R=np.where(np.isfinite(R),R,.12); R=N.gaussian_filter(N.maximum_filter(R,(5,5),mode=('wrap','nearest')),(3,2),mode=('wrap','nearest'))
from scipy.interpolate import RegularGridInterpolator as RG; rf=RG((az,ps),R,bounds_error=False,fill_value=None); Rf=lambda a,p:rf(np.stack([np.mod(a,2*np.pi),np.clip(p,0,ps[-1])],-1)); print('puncak',round(float(R[:,0].max()+.02),4),'dahi',round(float(R[0,30]),4))
# ================= kelopak: dua baris yang saling menindih, ujungnya terangkat =================
at=lambda Qq:Qq-O
def kelopak(a0,lb,p1,o0,naik,nm='kabuto_kelopak__kelopak'):
    def S(u,v):
        u,v=np.broadcast_arrays(np.asarray(u,float),np.asarray(v,float)); vv=v*(1-.16*u**2*v**3); p=W(9)+(p1-W(9))*vv; lebar=lb*np.interp(v,[0,.25,.55,.8,.93,1],[.52,.80,1.,.96,.74,.40]); a=a0+u*lebar; r=Rf(a,p)+o0+.0055*(1-u**2)+naik*np.clip(v-.35,0,1)**2.2; return O+Dr(a,p)*r[...,None]-np.array([0,1.,0])*(.10*naik*np.clip(v-.4,0,1))[...,None]
    K.lembar(nm,S,np.linspace(-1,1,17),np.linspace(0,1,19),0.,.0030,at)
for i in range(6): kelopak(i*np.pi/3,W(37),W(76),.0030+.0032*(i%2),.034)
for i in range(6): kelopak((i+.5)*np.pi/3,W(33),W(46),.0118+.0030*(i%2),.030)
# ================= kenop: cincin bertingkat lalu kuncup runcing =================
y0=float(R[:,0].max())+O[1]+.004; bubut(K,'kabuto_kenop__kenop',y0+np.array([-.010,.0,.004,.010,.014,.016,.020,.025,.029,.031,.035,.042,.052,.062,.072,.079]),[.0005,.034,.036,.034,.027,.024,.027,.026,.021,.018,.0205,.0215,.0180,.0110,.0045,.0004],28,T=np.array([0,0,CZ]))
o=K_.o; [o.__setitem__(n,m_[:3]) for n,m_ in K.hasil().items()]; o={n:m_[:3] for n,m_ in o.items()}; simpan('kepala.npy',o); jumlah(o)
