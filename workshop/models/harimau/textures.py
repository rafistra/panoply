# corak garis harimau untuk kain, muka harimau untuk dahi tudung, dan muka perisai rotan (semuanya digambar sendiri)
import sys; sys.path.insert(0,'/home/claude/zirah/bengkel/harimau'); import numpy as np,os,cv2
exec(compile(open('/home/claude/zirah/bengkel/ornament.py').read(),'ornament.py','exec')); DEST='/home/claude/zirah/page/armours/harimau'; os.makedirs(DEST,exist_ok=True); import run; DEST=run.alih(DEST); pi=np.pi; rng=np.random.default_rng(17)
KN,CK,HT,PT,MR,HJ,BR=(214,166,58),(62,38,22),(28,22,19),(226,217,196),(158,40,27),(58,112,92),(48,76,120)
def belang(t0,t1,y,w,lengkung,n=28):      # satu belang runcing di kedua ujung, tepinya bergelombang: garis luar dalam uv
    t=np.linspace(0,1,n); u=t0+(t1-t0)*t; lb=w*np.sin(pi*np.clip(t,0,1)**.55)**.8*(1+.22*np.sin(t*17+rng.uniform(0,6))); v=y+lengkung*np.sin(pi*t)+.006*np.sin(t*9+rng.uniform(0,6)); return np.concatenate([np.stack([u,v-lb],1),np.stack([u,v+lb],1)[::-1]])
# ---- kain: u 0 depan .. 1 belakang, v sepanjang badan, bersambung atas-bawah
W_,H_=768,896; b=Bidang(W_,H_,KN); nL=10
for j in range(nL):
    y=(j+.5)/nL
    for d in(-1,0,1):
        g=rng.bit_generator.state; rng.bit_generator.state=np.random.default_rng(100+j).bit_generator.state
        L=[belang(1.02,rng.uniform(.16,.34),y,rng.uniform(.0125,.0175),rng.uniform(.010,.022)),belang(-.02,rng.uniform(.30,.50),y+.047,rng.uniform(.0085,.012),rng.uniform(.006,.014)),belang(1.02,rng.uniform(.60,.74),y+.050,rng.uniform(.007,.010),.010),belang(rng.uniform(.52,.58),rng.uniform(.70,.78),y+.020+.030*(j%2),.0045,.004)]
        rng.bit_generator.state=g; b.isi([q+[0,d] for q in L],CK,.94)
n=nz(H_,W_,1.0,5); b.im*=(1+.05*nz(H_,W_,26,6)+.030*n)[...,None]; x=np.arange(W_)[None,:]; y=np.arange(H_)[:,None]; b.rel=.16*n+.30*np.sin(x*2*pi/6)*np.sin(y*2*pi/6); b.rel=b.rel.astype(F4); b.simpan('stripes',86,.35)
# ---- dahi tudung: u kiri..kanan, v 0 puncak .. 1 tepi bawah
W_,H_=768,512; b=Bidang(W_,H_,KN); A=np.array([1,W_/H_]); c_=lambda cx,cy,rx,ry,a=0.,n=40:np.array([cx,cy])+putar2(np.stack([rx*np.cos(np.linspace(0,2*pi,n)),ry*np.sin(np.linspace(0,2*pi,n))],1),a)*A
for i,(y,l) in enumerate(((.14,.10),(.27,.14),(.40,.11))): b.isi(np.concatenate([np.stack([np.linspace(.5-l,.5+l,30),y-.030*np.sin(np.linspace(0,pi,30))**.7],1),np.stack([np.linspace(.5+l,.5-l,30),y+.022*np.sin(np.linspace(0,pi,30))**.7],1)]),CK,.95)
b.garis(np.array([[.5,.12],[.5,.42]]),.016,CK)
for sg in(1,-1):
    f=lambda P_:np.stack([.5+sg*(np.asarray(P_)[:,0]-.5),np.asarray(P_)[:,1]],1)
    for (u0,v0,u1,v1,w) in((.99,.16,.74,.24,.028),(.99,.36,.84,.40,.026),(.99,.58,.89,.60,.024),(.99,.82,.84,.80,.026),(.70,.04,.62,.16,.020)): t=np.linspace(0,1,20); q=np.stack([u0+(u1-u0)*t,v0+(v1-v0)*t],1); lb=w*np.sin(pi*(.5+.5*t))[:,None]*[0,1]; b.isi(f(np.concatenate([q-lb,(q+lb)[::-1]])),CK,.94)
    b.isi(f(c_(.705,.455,.088,.040,-.30)),PT,1.,.3); b.garis(f(c_(.705,.455,.088,.040,-.30)),.006,HT,True); b.bintik(f(np.array([[.660,.475],[.690,.445],[.720,.440],[.750,.400],[.700,.480],[.735,.450]])),.007,HT)      # alis putih bertutul
    b.isi(f(c_(.700,.655,.078,.066)),HT); b.isi(f(c_(.700,.655,.068,.056)),PT,1.,.2); b.isi(f(c_(.697,.655,.046,.046)),HJ); b.isi(f(c_(.695,.655,.026,.030)),HT); b.bintik(f(np.array([[.685,.625]])),.008,PT)
    b.isi(f(c_(.575,.930,.072,.056)),PT,1.,.2); b.bintik(f(np.array([[.560,.915],[.585,.905],[.610,.925],[.575,.950],[.600,.955]])),.0055,HT)
b.isi(np.array([[.440,.780],[.5,.755],[.560,.780],[.545,.845],[.5,.880],[.455,.845]]),MR,1.,.3); b.garis(np.array([[.440,.780],[.5,.755],[.560,.780],[.545,.845],[.5,.880],[.455,.845]]),.007,HT,True); b.garis(np.array([[.5,.88],[.5,.985]]),.007,HT); b.derau(.045,8); b.simpan('face',86,.6)
# ---- perisai: bidang datar, pusat di (.5,.5), jari-jari .49
W_=H_=1024; b=Bidang(W_,H_,(206,158,58)); k=.49; u_x,u_y=(b.u-.5)/k,(b.v-.5)/k; rr=np.hypot(u_x,u_y); aa=np.arctan2(u_x,-u_y); p=lambda P_:.5+np.asarray(P_,float)*k; ce=lambda cx,cy,rx,ry,a=0.,n=48:np.array([cx,cy])+putar2(np.stack([rx*np.cos(np.linspace(0,2*pi,n)),ry*np.sin(np.linspace(0,2*pi,n))],1),a)
for r in np.arange(.30,.90,.055):      # bulu pendek
    m=int(r*46); t=np.arange(m)*2*pi/m+rng.uniform(0,1); b.garis([p(np.stack([(r+np.array([0,.022]))*np.sin(x),-(r+np.array([0,.022]))*np.cos(x)],1)) for x in t],.0024,(120,78,34),a=.55)
def dobel(G,isi_,w=.007,naik=.0): L=[p(g) for g in G]; b.isi(L,isi_,1.,naik); b.garis(L,w,HT,True)
sm=lambda P_:[np.asarray(P_,float),np.asarray(P_,float)*[-1,1]]; C=lambda P_,n=70:(lambda q:np.stack([np.interp(np.linspace(0,len(q)-1,n),np.arange(len(q)),q[:,i]) for i in(0,1)],1))(np.asarray(P_,float))
from scipy.interpolate import splprep,splev
def licin(P_,n=90): P_=np.asarray(P_,float); P_=np.vstack([P_,P_[:1]]); t,_=splprep(P_.T,s=0,per=True); return np.stack(splev(np.linspace(0,1,n),t),1)
dobel(sm(licin([[.10,.30],[.34,.34],[.60,.18],[.80,-.02],[.90,-.10],[.86,.10],[.92,.16],[.80,.28],[.84,.40],[.68,.46],[.68,.60],[.52,.62],[.48,.76],[.34,.70],[.24,.82],[.10,.74],[.0,.80],[.0,.5]])),(104,72,38))      # pipi berumbai
dobel([licin([[-.20,.55],[.20,.55],[.19,.70],[.10,.815],[0,.845],[-.10,.815],[-.19,.70]])],(104,72,38))
dobel([licin([[-.66,.18],[-.40,.36],[0,.42],[.40,.36],[.66,.18],[.60,.36],[.40,.56],[0,.66],[-.40,.56],[-.60,.36]],120)],MR)      # mulut
gigi=[]
for i in range(-5,6): x=i*.082; y=.425-.22*x*x; gigi.append(np.array([[x-.032,y-.008],[x+.032,y-.008],[x+.026,y+.066],[x-.026,y+.066]]))
for i in range(-3,4): x=i*.086; y=.632-.30*x*x; gigi.append(np.array([[x-.030,y+.004],[x+.030,y+.004],[x+.024,y-.056],[x-.024,y-.056]]))
dobel(gigi,PT,.0045,.2); dobel(sm(licin([[.455,.335],[.535,.290],[.530,.430],[.470,.520],[.475,.42]])),PT,.006,.3); dobel(sm(licin([[.340,.610],[.405,.575],[.420,.450],[.372,.395],[.352,.50]])),PT,.006,.3)
dobel(sm(licin([[.16,-.20],[.26,-.38],[.40,-.52],[.58,-.58],[.74,-.50],[.80,-.36],[.70,-.40],[.66,-.30],[.56,-.40],[.50,-.30],[.42,-.36],[.34,-.22],[.26,-.14]])),HJ,.007,.2)      # alis bergulung
dobel(sm(licin([[.20,-.10],[.36,-.24],[.54,-.27],[.70,-.20],[.76,-.10],[.62,-.02],[.44,.02],[.30,.0]])),PT,.008,.2); dobel(sm(ce(.50,-.125,.098,.100)),(196,92,34),.006); dobel(sm(ce(.495,-.125,.055,.058)),HT,.004); b.bintik([p([.475,-.150])[()],p([-.515,-.150])[()]],.008,PT)
dobel([licin([[0,-.30],[.12,-.20],[.13,.0],[.24,.10],[.22,.24],[.10,.27],[0,.24],[-.10,.27],[-.22,.24],[-.24,.10],[-.13,.0],[-.12,-.20]],120)],PT,.008,.2); dobel(sm(ce(.115,.185,.040,.026,.3)),HT,.003)
for y,l in((-.80,.155),(-.62,.115),(-.44,.155)): dobel([np.array([[-l,y-.034],[l,y-.040],[l+.012,y+.032],[-l-.008,y+.036]])],MR,.005,.15)
dobel([np.array([[-.030,-.80],[.030,-.80],[.030,-.44],[-.030,-.44]])],MR,.0045,.15); b.isi([p(np.array([[-.027,-.81],[.027,-.81],[.027,-.43],[-.027,-.43]]))],MR)
for r,w,c in((.945,.060,HJ),(.905,.007,HT),(.985,.012,HT)): t=np.linspace(0,2*pi,200); b.garis(p(np.stack([r*np.sin(t),-r*np.cos(t)],1)),w*.5*(2 if w>.02 else 1),c,True)
rotan=.5+.5*np.cos(rr*2*pi*44/1.); silang=.5+.5*np.cos(aa*np.round(np.maximum(rr*44,1))*6); b.im*=(.80+.17*rotan+.06*silang)[...,None]; b.derau(.05,12); au=np.clip(nz(H_,W_,26,31)*.7+nz(H_,W_,5,32)*.5-1.1,0,1)*.45; b.tutup(au,(120,78,40)); b.rel=(b.rel*.3+1.3*rotan+.5*silang*rotan).astype(F4); b.simpan('shield',86,.55)
h=Bidang(512,512,(112,34,22)); sm_=cv2.resize((.80+.17*rotan+.06*silang).astype(np.float32),(512,512),interpolation=cv2.INTER_AREA); h.im*=(sm_*1.02)[...,None]; h.derau(.10,15); h.simpan('shield_back',82)
