"""pelat lengan: tabung atas, siku dengan sayap berbentuk hati, bilah lipatan siku, tabung bawah berengsel. Kiri dan kanan sama"""
from toolkit import *
S0,E0,H0=J['shoulder'],J['elbow'],J['hand']; La,Lb=np.linalg.norm(E0-S0),np.linalg.norm(H0-E0); f1,f2=u_(E0-S0),u_(H0-E0)
Pg=np.array([S0-f1*.05,S0,S0+f1*La*.55,S0+f1*(La-.045),E0,E0+f2*.045,E0+f2*Lb*.5,H0,H0+f2*.05]); Tg=np.array([-.05,0,La*.55,La-.045,La,La+.045,La+Lb*.5,La+Lb,La+Lb+.05]); C,Tn,_=garis(Pg,Tg)
def O(v_): t=Tn(v_); x=np.array([1.,0,0]); return u_(x-t*(t@x)[...,None])
def Q(v_): q=np.cross(Tn(v_),O(v_)); return q*np.where(q[...,2:]>0,1,-1)
vv_=np.linspace(-.05,La+Lb+.05,120); cc_=C(vv_)
def luar(p): q=np.asarray(p).reshape(-1,3); i=((q[:,None]-cc_[None])**2).sum(-1).argmin(1); return (q-cc_[i]).reshape(np.shape(p))
TH=np.linspace(-np.pi,np.pi,61)[:-1]; batas=lambda p:np.where(p[...,0]<.150+.30*np.clip(-.36-p[...,1],0,.3),.2,hD(p))
AL=Ukur(batas,C,O,Q,TH,np.linspace(.02,La+Lb,100),.11,.02,tutup=(9,9),hal=(3,3),keliling=True,jarak=.0045); print('jari lengan',AL.R[:,[20,40,48,60,80,99]].mean(0).round(3),'La,Lb',La.round(3),Lb.round(3))
# lipatan siku ada di arah depan (a=+90 = +Z), siku di a=-90
A,B,Cc=Kaku(),Kaku(),Kaku(); nb_,nk,nt='lengan__besi','lengan__tepi','lengan__tali'
atp=lambda a:.108-.040*np.cos(a)
def Su(a,b): a,b=np.broadcast_arrays(np.asarray(a,float),np.asarray(b,float)); y=atp(a)+(.206-atp(a))*b; return AL(a,y,.0010+.0020*sm((.08-b)/.08))
aa=np.linspace(-np.pi,np.pi,33); pelat(A,nb_,Su,aa,np.linspace(0,1,8),0.,.0016,luar,'cd',.0014,nk)
q=Su(R_(-6)+0*np.linspace(0,1,8),np.linspace(.06,.94,8)); A.pipa(nk,q+u_(luar(q))*.0018,.0009,False,5)   # sambungan pelat yang ditindih
for a,b in((2,.15),(2,.85)): paku(A,nk,Su,R_(a),b,.0016,luar,.0024)
# bilah-bilah siku melingkar penuh: tiga di atas, tiga di bawah; ditindih seperti ekor udang
def cincin(K_,v0,v1,o,tmb,gel):
    S=lambda a,b:AL(a,v0+(v1-v0)*np.asarray(b)+gel*np.sin(np.asarray(a)),tmb+.0012*np.asarray(b)*0); pelat(K_,nb_,S,aa,np.linspace(0,1,4),o,.0014,luar,'cd',.0010,nk); [paku(K_,nk,S,R_(a),.5,o+.0014,luar,.0022) for a in(0,178)]
cincin(A,.196,.222,.0022,.0015,-.004); cincin(B,.214,.240,.0040,.0020,-.007); cincin(B,La+.012,La+.036,.0040,.0020,.007); cincin(Cc,La+.030,La+.054,.0022,.0015,.004)
# kop siku
vs_=La; hb=pch(R_([-180,-150,-90,-30,0,20]),[.016,.036,.050,.036,.018,.008])
def Sk(a,b):
    a,b=np.broadcast_arrays(np.asarray(a,float),np.asarray(b,float)); q=vs_+hb(a)*b; w=np.sqrt(np.clip(1-.92*b*b,0,1)); r=.0085+.021*w*gau(a-R_(-88),.85)+.005*w+.005*gau(a-R_(-88),.14)*(1-b*b); return AL(a,q,r)
pelat(B,nb_,Sk,R_(np.linspace(-180,20,27)),np.sin(np.linspace(-1,1,13)*np.pi/2),0.,.0018,luar,'semua',.0015,nk)
# sayap hati: memutar dari sisi luar ke depan lipatan siku
ta=R_([-48,-30,0,30,60,85,104,116,122]); uu=pch(ta,[.012,.030,.040,.046,.058,.064,.052,.030,.010]); dd=pch(ta,[.012,.030,.040,.044,.052,.056,.046,.028,.010])
def Sj_(a,b):
    a,b=np.broadcast_arrays(np.asarray(a,float),np.asarray(b,float)); h=np.where(b<0,uu(a),dd(a)); lk=.010*np.exp(-((a-R_(122))/.35)**2); q=vs_+h*b; w=np.clip(np.abs(q-vs_)/.06,0,1.5); r=.0165+.0085*sm((a+.7)/1.4)+.006*w**2+.0040*gau(q-vs_,.010)*sm((a+.6)/.5)
    p=AL(a,q,r); e=np.full(np.shape(a),vs_); p2=C(e)+(O(e)*np.cos(a)[...,None]+Q(e)*np.sin(a)[...,None])*(AL.r(a,e)+r+.0030)[...,None]+Tn(e)*(q-vs_)[...,None]; wf=sm((a+R_(10))/R_(50))[...,None]; return p*(1-wf)+p2*wf
pelat(B,nb_,Sj_,np.unique(np.concatenate([np.linspace(ta[0],ta[-1],29),np.linspace(ta[-3],ta[-1],7)])),np.sin(np.linspace(-1,1,17)*np.pi/2),0.,.0019,luar,'semua',.0019,nk)
n0=nrm(Sj_,np.array([R_(-22)]),np.array([0.]),luar)[0]; c0=Sj_(np.array(R_(-22)),np.array(0.)); kepala(B,nk,c0+n0*.0019,n0,.0058,.6,12); B.pipa(nb_,np.stack([Sk(np.array(R_(-22)),np.array(0.)),c0+n0*.0010]),.0035)
# tabung bawah: dua belahan, engsel luar, dua kait-lubang di dalam
v0_=La+.046; vb=La+Lb-.020; tp=lambda a:v0_+.004*np.sin(a)
def Sl(a,b): a,b=np.broadcast_arrays(np.asarray(a,float),np.asarray(b,float)); y=tp(a)+(vb-tp(a))*b; return AL(a,y,.0025*sm((.10-b)/.10)+.0018*sm(1-b)+.0022*sm((b-.92)/.08))
pelat(Cc,nb_,Sl,R_(np.linspace(-92,92,17)),np.linspace(0,1,11),.0018,.0015,luar,'cdab',.0012,nk); pelat(Cc,nb_,Sl,R_(np.linspace(86,274,17)),np.linspace(0,1,11),0.,.0015,luar,'cd',.0012,nk)
for b in(.22,.76):
    for sg in(-1,1): Se=lambda u,v,sg=sg:Sl(R_(-91+sg*(1.5+15*np.asarray(u))),b+.034*np.asarray(v)); pelat(Cc,nk,Se,np.linspace(0,1,4),np.linspace(-1,1,4),.0034,.0010,luar); paku(Cc,nk,Se,.7,0,.0044,luar,.0021)
    e=np.linspace(-1,1,4); q=Sl(R_(-91)+0*e,b+.034*e); Cc.pipa(nk,q+nrm(Sl,R_(-91)+0*e,b+.03*e,luar)*.0046,.0020,False,6)
    Sq=lambda u,v:Sl(R_(80+9*np.asarray(u)),b+.022*np.asarray(v)); pelat(Cc,nk,Sq,np.linspace(-1,1,4),np.linspace(-1,1,4),.0036,.0010,luar); paku(Cc,nk,Sq,0.,0.,.0046,luar,.0030)
o={}
for n,K_ in dict(atas=A,siku=B,bawah=Cc).items():
    Z=K_.hasil(); o[n+'_ki']=Z; o[n+'_ka']={q:cermin([m])[0] for q,m in Z.items()}
np.save(D+'tmp/lengan_b.npy',o,allow_pickle=True); g_=Kaku(); [g_.tambah(q,m) for Z in o.values() for q,m in Z.items()]; simpan('lengan',g_)
