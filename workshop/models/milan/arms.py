"""pelat lengan: pelat lengan atas, kop siku, pelindung siku besar (kiri lebih besar), tabung lengan bawah"""
from toolkit import *
S0,E0,H0=J['shoulder'],J['elbow'],J['hand']; La,Lb=np.linalg.norm(E0-S0),np.linalg.norm(H0-E0); f1,f2=u_(E0-S0),u_(H0-E0)
Pg=np.array([S0-f1*.05,S0,S0+f1*La*.55,S0+f1*(La-.045),E0+u_(f2-f1)*-.0+u_(f1-f2)*.0035*0,E0+f2*.045,E0+f2*Lb*.5,H0,H0+f2*.05]); Tg=np.array([-.05,0,La*.55,La-.045,La,La+.045,La+Lb*.5,La+Lb,La+Lb+.05])
C,Tn,_=garis(Pg,Tg)
def O(v_): t=Tn(v_); x=np.array([1.,0,0]); return u_(x-t*(t@x)[...,None])
def Q(v_): q=np.cross(Tn(v_),O(v_)); return q*np.where(q[...,2:]>0,1,-1)
def luar(p):   # arah keluar dari sumbu lengan
    q=np.asarray(p).reshape(-1,3); vv=np.linspace(-.05,La+Lb+.05,120); c=C(vv); i=((q[:,None]-c[None])**2).sum(-1).argmin(1); return (q-c[i]).reshape(np.shape(p))
TH=np.linspace(-np.pi,np.pi,61)[:-1]
batas=lambda p:np.where(p[...,0]<.150+.30*np.clip(-.36-p[...,1],0,.3),.2,hD(p))
AL=Ukur(batas,C,O,Q,TH,np.linspace(.02,La+Lb+.0,100),.11,.02,tutup=(9,9),hal=(3,3),keliling=True,jarak=.0050); print('jari lengan',AL.R[:,[20,40,48,60,80,99]].mean(0).round(3),'La,Lb',La.round(3),Lb.round(3))
def buat(sd):
    ki=sd=='ki'; A,B,Cc=Kaku(),Kaku(),Kaku(); nb_,nk,nt='lengan__baja','lengan__kuningan','lengan__tali'
    # tabung lengan atas: tinggi di luar, rendah di ketiak
    atp=lambda a:.112-.040*np.cos(a); 
    def Su(a,b): a,b=np.broadcast_arrays(np.asarray(a,float),np.asarray(b,float)); y=atp(a)+(.214-atp(a))*b; return AL(a,y,.0025*sm((.08-b)/.08))
    aa=np.linspace(R_(-172),R_(172),33); pelat(A,nb_,Su,aa,np.linspace(0,1,9),0.,.0016,luar,'cab',.0017)
    for v0,v1,o in((.196,.226,.0018),(.216,.246,.0036)):   # dua bilah sendi di atas siku
        S=lambda a,b,v0=v0,v1=v1:AL(a,v0+(v1-v0)*np.asarray(b)-.006*gau(np.asarray(a)-R_(-70),.7)*(1-np.asarray(b)),.0015); pelat(A if v0<.2 else B,nb_,S,np.linspace(R_(-160),R_(48),22),np.linspace(0,1,4),o,.0015,luar,'c',.0013)
        for a in(-150,40): paku(A if v0<.2 else B,nk,S,R_(a),.6,o+.0015,luar,.0026)
    # kop siku
    vs_=La; hb=pch(R_([-168,-140,-90,-40,0,40,60]),[.016,.030,.046,.044,.040,.032,.018])
    def Sk(a,b):
        a,b=np.broadcast_arrays(np.asarray(a,float),np.asarray(b,float)); q=vs_+hb(a)*b; r=.0085+.020*np.sqrt(np.clip(1-.92*b*b,0,1))*gau(a-R_(-85),.85)+.006*np.sqrt(np.clip(1-.92*b*b,0,1))+.004*gau(a-R_(-88),.16)*(1-b*b); return AL(a,q,r)
    bv=np.sin(np.linspace(-1,1,13)*np.pi/2); pelat(B,nb_,Sk,R_(np.linspace(-168,60,28)),bv,0.,.0018,luar,'semua',.0017); [paku(B,nk,Sk,R_(a),b,.0018,luar,.0030) for a,b in((-155,0),)]
    for v0,v1,o in((.262,.294,.0030),(.284,.316,.0012)):   # dua bilah di bawah siku
        S=lambda a,b,v0=v0,v1=v1:AL(a,v0+(v1-v0)*np.asarray(b)+.006*gau(np.asarray(a)-R_(-70),.7)*np.asarray(b),.0022); pelat(B if v0<.27 else Cc,nb_,S,np.linspace(R_(-160),R_(48),22),np.linspace(0,1,4),o,.0015,luar,'d',.0013)
        for a in(-150,40): paku(B if v0<.27 else Cc,nk,S,R_(a),.4,o+.0015,luar,.0026)
    # pelindung siku besar di luar kop, dikunci satu pasak
    if ki: ta=R_([-118,-95,-50,0,40,66,84,98,106]); u__=pch(ta,[.012,.034,.050,.066,.098,.118,.096,.052,.014]); d__=pch(ta,[.012,.034,.056,.072,.060,.046,.036,.024,.010])
    else: ta=R_([-112,-90,-50,-10,25,50,68,80,86]); u__=pch(ta,[.012,.034,.052,.066,.074,.070,.054,.032,.012]); d__=pch(ta,[.012,.032,.052,.066,.062,.050,.036,.022,.010])
    def Sj_(a,b):
        a,b=np.broadcast_arrays(np.asarray(a,float),np.asarray(b,float)); h=np.where(b<0,u__(a),d__(a)); q=vs_+h*b; w=np.clip(np.abs(q-vs_)/.07,0,1.7)
        r=.0200+.022*gau(a-R_(-85),.75)*np.sqrt(np.clip(1-(q-vs_)**2/.055**2,0,1))+(.012 if ki else .009)*sm((a+.9)/1.2)+.010*w**2*(b<0)+.007*w**2*(b>0)+.0045*gau(q-vs_,.012)*sm((a+1.2)/.8)*sm((ta[-1]-a)/.5); p=AL(a,q,r)
        # sisi depan: sumbu lurus di siku, supaya pelat tidak melipat ke dirinya di lekuk siku
        e=np.full(np.shape(a),vs_); p2=C(e)+(O(e)*np.cos(a)[...,None]+Q(e)*np.sin(a)[...,None])*(AL.r(a,e)+r+.0030)[...,None]+Tn(e)*(q-vs_)[...,None]; wf=sm((a+R_(25))/R_(55))[...,None]; return p*(1-wf)+p2*wf
    av=np.linspace(ta[0],ta[-1],31); av=np.unique(np.concatenate([av,np.linspace(ta[-3],ta[-1],8)])); pelat(B,nb_,Sj_,av,np.sin(np.linspace(-1,1,19)*np.pi/2),0.,.0021,luar,'semua',.0024)
    n0=nrm(Sj_,np.array([R_(-22)]),np.array([0.]),luar)[0]; c0=Sj_(np.array(R_(-22)),np.array(0.)); kepala(B,nk,c0+n0*.0021,n0,.0062,.6,12); B.pipa(nb_,np.stack([Sk(np.array(R_(-22)),np.array(0.)),c0+n0*.0010]),.0035)   # pasak penahan
    # tabung lengan bawah: dua belahan, engsel di luar, dua tali di dalam
    tp=lambda a:.300+.020*np.clip(np.sin(a),0,1)**2-.004*np.clip(-np.sin(a),0,1); vb=La+Lb-.016
    def Sl(a,b): a,b=np.broadcast_arrays(np.asarray(a,float),np.asarray(b,float)); y=tp(a)+(vb-tp(a))*b; return AL(a,y,.0035*sm((.10-b)/.10)+.0025*sm(1-b)+.0010*sm((b-.93)/.07))
    pelat(Cc,nb_,Sl,R_(np.linspace(-92,92,19)),np.linspace(0,1,13),.0018,.0016,luar,'cdab',.0015); pelat(Cc,nb_,Sl,R_(np.linspace(86,274,19)),np.linspace(0,1,13),0.,.0016,luar,'cd',.0015)
    for b in(.16,.50):
        aa=R_(np.linspace(-66,-118,14)) if False else R_(np.linspace(62,120,14)); q=Sl(aa,b+0*aa); n=nrm(Sl,aa,b+0*aa,luar); h=.0050-.0014*sm((aa-R_(92))/.08); tali(Cc,nt,q+n*(h)[:,None],n,.0068,.0022); gesper(Cc,nk,q[8]+n[8]*(h[8]+.0014),n[8],q[9]-q[7],.0090,.0065); [kepala(Cc,nk,q[i]+n[i]*(h[i]+.0008),n[i],.0026) for i in(1,12)]
        for sg in(-1,1): Se=lambda u,v,sg=sg:Sl(R_(-91+sg*(1.5+13*np.asarray(u))),b+.030*np.asarray(v)); pelat(Cc,nb_,Se,np.linspace(0,1,4),np.linspace(-1,1,4),.0034,.0010,luar); paku(Cc,nk,Se,.7,0,.0044,luar,.0022)
        e=np.linspace(-1,1,4); q=Sl(R_(-91)+0*e,b+.030*e); Cc.pipa(nb_,q+nrm(Sl,R_(-91)+0*e,b+.03*e,luar)*.0046,.0020,False,6)
    return dict(atas=A,siku=B,bawah=Cc)
o={}
for sd in('ki','ka'):
    for n,K_ in buat(sd).items():
        Z=K_.hasil(); Z=Z if sd=='ki' else {q:cermin([m])[0] for q,m in Z.items()}; o[f'{n}_{sd}']=Z
np.save('/tmp/milan/lengan_b.npy',o,allow_pickle=True)
g_=Kaku(); [g_.tambah(q,m) for Z in o.values() for q,m in Z.items()]; simpan('lengan',g_)
