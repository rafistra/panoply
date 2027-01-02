# menyatukan semua bagian, dua pedang, sumbu di pergelangan, dan senapan yang dipegang dua tangan lalu dibidikkan -> model.json
from toolkit import *
import modelkit as bk
exec(open('/home/claude/zirah/bengkel/japan/export.py').read())
JL={}; [JL.update(muat(f+'.npy')) for f in('kain','badan','helm')]; BB=bobot_jepang(JL); dorong(JL,'hakama__kain_hakama')
P_,_,BD=pedang_masamune(2.,5.,99.,tali_nila='tali_hitam',tali_biru='tali_biru',kain_nila='kain_putih',emas='kuningan',emas_tua='kuningan'); JL|=P_; BD={n:[k for k in J if k['t']<90] for n,J in BD.items()}      # pedangnya tetap di sarung
SN={n:(np.asarray(m[0])*[-1,1,1],np.asarray(m[1])*[-1,1,1],np.asarray(m[2])[:,::-1]) for n,m in muat('senapan.npy').items()}      # dicerminkan supaya kancingnya di kanan penembak
GR=rancang(.0160,'popor'); GL=rancang(.0215,'laras'); YR,ZR=-.040,-.029; YL=.210
halang_lengan(JL,'do__','obi','bekal','wakizashi'); lo,hi=(-.36,-.42,-.30),(.30,.25,.30)
with antre(): BH=Benda([MANEKIN['manekin']]+[JL[n][:3] for n in JL if n.startswith(('kabuto_batok','kabuto_dalam'))],.004,lo,hi)
def dudukan(d,atas,T): d=u_(np.array(d,float)); z=np.array(atas,float); z=u_(z-d*(z@d)); return np.stack([np.cross(d,z),d,z],1),np.array(T,float)
def satu(sd,RT,G,yl,zl,kt,a): R,T=RT; setg(G); r=bk.ik1(sd,T+R@[0,yl,zl],R[:,1],kt,R@np.array([np.cos(W(a)),0,np.sin(W(a))])); return r,{**r[2],**G[sd]}
# tangan kiri menyangga dari bawah, laras menyerong di telapak. ph = serong, ti = miring telapak (derajat)
_s=open('/home/claude/zirah/bengkel/base/pose.py').read(); _s=_s[_s.index('def ik1('):_s.index('# ---- pedang di sarungnya')].replace('def ik1(','def ik_arah(').replace('mw=u(mata)*np.sign(mw@u(mata))','mw=u(mata)').replace('if mata is not None and abs(mw@u(mata))<.9: continue','if mata is not None and fi>0: break'); exec(_s,bk.__dict__)
def sangga(RT,ph,ti,yl,zl,kt): R,T=RT; setg(GL); c,s=np.cos(W(ph)),np.sin(W(ph)); po=np.array([-s,c,0]); m0=np.array([c,s,0]); r=bk.ik_arah('ki',T+R@[0,yl,zl],R@po,kt,R@(m0*np.cos(W(ti))+np.cross(po,m0)*np.sin(W(ti)))); return r,{**r[2],**buka(GL['ki'],.74)}
def terbaik(sd,RT,G,yl,zl,kutub,sudut=range(0,360,12)):
    b=None
    for a in sudut:
        for kt in kutub:
            with contextlib.redirect_stdout(io.StringIO()): r,ps=satu(sd,RT,G,yl,zl,kt,a)
            c=r[0]
            if b is None or c<b[0]: b=(c,a,r[1],ps,kt)
    print(' ',sd,round(b[0],1),b[1],b[2]); return b[3],b[1],b[4]
A=dudukan([.50,.84,.10],[-.1,.0,1],[-.085,-.560,.300]); sp=np.concatenate([m[0] for m in SN.values()])[::3]; XB=-.020
while True:
    Bd=dudukan([.20,.01,1],[0,1,0],[XB,-.062,.200]); j_=BH.at(sp@Bd[0].T+Bd[1]).min()
    if j_>.0015: break
    XB-=.001
print('senapan di x',round(XB,3),'sela pipi mm',round(j_*1000,1))
KA=[[-1,-.7,-.3],[-1,-.2,-.4],[-1,.1,-.3],[-.6,-1,-.2]]
pr,ar,kr=terbaik('ka',A,GR,YR,ZR,KA); cb=sorted([(round(sangga(A,ph,ti,YL,-.010,kt)[0][0],1),ph,ti,kt) for ph in(0,15,30,45) for ti in(-30,0,30,55) for kt in([1,-1,-.1],[.6,-1,.1])],key=lambda x:x[0]); print('  sangga siaga',cb[:3]); _,ph,ti,kl=cb[0]; al=(ph,ti); pl=sangga(A,ph,ti,YL,-.010,kl)[1]; qr,br,lr=terbaik('ka',Bd,GR,YR,ZR,[[-.5,-1,-.1],[-.9,-1,-.2],[-1,-.5,-.2]]); bl=(40,-30); ll=[1,-1,-.1]; r_,ql=sangga(Bd,*bl,YL,-.012,ll); print('  sangga bidik',round(r_[0],1),r_[1]); pA={**pr,**pl}; pB={**qr,**ql}
sk,sa=siaga(20,8); S_={**sk,**sa} if isinstance(sa,dict) else sk; NZ,NS,NB=2.,10.,11.; G=[{'t':0,'pose':{}}]+siaga_jalur(S_,NZ)+[{'t':NS,'pose':S_}]; BU=[]; n=8
nol={q:I3 for q in {**pA,**pB} if q not in S_}; G=[{**x,'pose':{**nol,**x['pose']}} if x['t']>0 else x for x in G]
def rel(ps,R,T): RD,TD=dunia(ps); i=ix['tangan_ka']; return {'tulang':'tangan_ka','q':quat(RD[i].T@R),'p':(RD[i].T@(T-TD[i])).round(5).tolist()}
G+=[{'t':NS+.45,'pose':pA},{'t':NB+.05,'pose':pA,'lin':1}]; BU+=[{'t':0,**rel(pA,*A)},{'t':NB+.05,**rel(pA,*A),'lin':1}]; qa,qb=Ro.from_matrix(A[0]),Ro.from_matrix(Bd[0]); rv=(qa.inv()*qb).as_rotvec(); da=(br-ar+180)%360-180; print('geser tangan',da,al,bl)
cm=lambda a,b,e:(np.array(a,float)*(1-e)+np.array(b,float)*e).tolist()
for i in range(1,n+1):
    s=i/n; e=s*s*(3-2*s); R=(qa*Ro.from_rotvec(rv*e)).as_matrix(); T=A[1]*(1-e)+Bd[1]*e+np.array([-.02,-.02,.09])*np.sin(np.pi*e); ps=pB if i==n else {**satu('ka',(R,T),GR,YR,ZR,cm(kr,lr,e),ar+da*e)[1],**sangga((R,T),*cm(al,bl,e),YL,-.011,cm(kl,ll,e))[1]}; t=NB+.05+.75*s; G.append({'t':t,'pose':ps,'lin':1}); BU.append({'t':t,**rel(ps,R,T),'lin':1})
JL|=SN
# gulungan sumbu di pergelangan kiri, ikut tulang lengan bawah
K=Kaku(); wr=P['hand']; f_=u_(P['hand']-P['elbow']); Qk=np.concatenate([titik({n:m for n,m in JL.items() if n.startswith(('kote','lengandalam'))},.003),titik({'t':MANEKIN['tangan'],'m':MANEKIN['manekin']},.003)]); Qk=Qk[(Qk[:,0]>.15)&(np.linalg.norm(np.cross(Qk-wr,f_),axis=1)<.055)]; e1=u_(np.cross(f_,[0,0,1.])); e2=np.cross(f_,e1)
def r_di(s,t): u=(Qk-wr)@f_; d=Qk-wr-np.outer(u,f_); k=np.abs(u-s)<.009; th=np.arctan2(d@e2,d@e1)[k]; rr=np.linalg.norm(d[k],axis=1); return np.array([rr[np.abs((th-x+np.pi)%(2*np.pi)-np.pi)<.30].max() for x in t])
t=np.linspace(0,2*np.pi*4,145); s_=-.040+.0085*t/(2*np.pi); q=[]
for a,b in zip(t,s_): q.append(r_di(b,[a])[0])
q=g1(np.array(q),2.)+.0016; c=wr+np.outer(s_,f_)+np.outer(q*np.cos(t),e1)+np.outer(q*np.sin(t),e2); uj=c[-1]+np.stack([np.linspace(0,.02,14),-np.linspace(0,.11,14),np.linspace(0,.012,14)],1); K.pipa('sumbutangan__sumbu',np.vstack([c,uj[1:]]),.0034,ns=7); m=K.hasil()['sumbutangan__sumbu'][:3]; B_=np.zeros((len(m[0]),nb)); B_[:,ix['hasta_ki']]=1; JL['sumbutangan__sumbu']=m; BB['sumbutangan__sumbu']=B_
tembus(JL,BB,[G],[3,10.45,10.9,11.2,11.4,11.6,12],badan=('do__','obi','bekal','wakizashi','sarung')); simpan_model('ashigaru',JL,BB,tahap(JL,'batok','shikoro','dalam'),[G],BD|{'senapan':BU})
d=cKDTree(titik(saring(JL,'kabuto','bekal'),.003)).query(JL['pelantak__kayu_gagang'][0])[0]; print('pelantak ke topi dan tali bekal mm',round(d.min()*1000,1))
