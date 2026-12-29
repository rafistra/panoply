"""sarung tangan kulit dengan manset besi lebar, punggung tangan, dan sisik jari terpisah"""
from toolkit import *
H0=P['hand']; fdr=u_(P['hand']-P['elbow']); bk=-telap; mir3=np.array([-1,1,1.])
hw=BW[:,[i for i,n in enumerate(nama) if n.endswith('_ki') and n[:4] in('tang','jari','hast')]].sum(1); hv=v[b][hw[b]>.5]; lo_,hi_=hv.min(0)-.03,hv.max(0)+.03
FG='/home/claude/zirah/bengkel/kirasir/tmp/glove.npz'
gt=Grid(lo_,hi_,.002)
with antre():
    fc=v[Fb]; sel=((fc.max(1)>lo_-.02)&(fc.min(1)<hi_+.02)).all(1)&(hw[Fb].max(1)>.02); dh=bertanda(gt,trimesh.Trimesh(v,Fb[sel],process=False)); X,Y,Z=gt.X,gt.Y,gt.Z
    sj=(X-H0[0])*fdr[0]+(Y-H0[1])*fdr[1]+(Z-H0[2])*fdr[2]; r=np.random.default_rng(5); nz=gt.S(r.standard_normal(gt.n).astype(np.float32),.010); nz/=nz.std()
    c1=np.minimum(gt.S(dh,.002),dh+.0008)-.0026-.0003*nz; lapis.clear(); jala(gt,'gauntlet__kulit',mx(c1,-(c1+.0040),-.052-sj),5000)
hG=Hit(np.maximum(c1,-.052-sj).astype(np.float32),gt.lo,.002); GL=lapis['gauntlet__kulit']
Lb_=np.load('/home/claude/zirah/bengkel/kirasir/tmp/lengan_b.npy',allow_pickle=True).item(); Bb_=benda([m[:3] for n,m in Lb_['bawah_ki'].items() if n.endswith('besi')],H0-[.16,.10,.16],H0+[.12,.14,.12],.0025); at=gabung(hG,Bb_)
kn=lambda q:np.mean([P[f'finger-{i}-{q}'] for i in(2,3,4,5)],0); ft=kn(4)
# ---- garis pusat: lengan bawah -> pergelangan -> buku jari -> ujung jari ----
pt=np.array([H0-fdr*.115,H0-fdr*.075,H0-fdr*.035,H0-fdr*.0,H0*.5+kn(1)*.5+bk*.002,kn(1),kn(1)*.5+kn(2)*.5+bk*.0005,kn(2),kn(2)*.5+kn(3)*.5,kn(3),ft-u_(ft-kn(3))*.004]); 
tt=np.concatenate([[0],np.cumsum(np.linalg.norm(np.diff(pt,axis=0),axis=1))])-.115; C,Tn,_=garis(pt,tt); vW,vK,v2,v3,vT=tt[3],tt[5],tt[7],tt[9],tt[10]; print('v pergelangan, buku, sendi2, sendi3, ujung',np.round([vW,vK,v2,v3,vT],3))
def O(v_): t=Tn(v_); return u_(bk-t*(t@bk)[...,None])
def Q(v_): q=np.cross(Tn(v_),O(v_)); return q*np.sign((q@lebar))[...,None]
vq=np.linspace(tt[0]-.01,vT+.01,140); cq=C(vq)
def dekat(p): q=np.asarray(p).reshape(-1,3); return ((q[:,None]-cq[None])**2).sum(-1).argmin(1)
def luar(p): q=np.asarray(p).reshape(-1,3); return (q-cq[dekat(q)]).reshape(np.shape(p))
AA=np.linspace(-np.pi,np.pi,73)[:-1]
# ibu jari tidak ikut diukur
t1,t4=P['finger-1-1'],P['finger-1-4']; ax1=u_(t4-t1); jt=lambda p:np.linalg.norm((p-t1)-np.clip((p-t1)@ax1,.012,.09)[...,None]*ax1,axis=-1)-.0175
tanpa=lambda p:np.where(jt(p)<0,.2,at(p)); HD=Ukur(tanpa,C,O,Q,AA,np.linspace(tt[0],vT+.012,98),.10,.006,dr=.0007,tutup=(7,7),hal=(2,2.2),keliling=True,jarak=.0030)
_vv=HD.vv; _R=HD.R; _w=sm((-.006-_vv)/.030); _r2=N.gaussian_filter1d(N.maximum_filter1d(_R,5,axis=0,mode='wrap'),7,axis=0,mode='wrap'); _r2=N.gaussian_filter1d(_r2,3,axis=1,mode='nearest'); HD.R=_R*(1-_w)+np.maximum(_r2,_R)*_w; HD.R=N.gaussian_filter(HD.R,(1.,1.2),mode=('wrap','nearest')); HD.sp=Rb(np.concatenate([AA-2*np.pi,AA,AA+2*np.pi]),_vv,np.concatenate([HD.R]*3),s=0)
print('r tangan',HD.R.min().round(4),HD.R.max().round(3))
SG={}
def lateral(p): q=np.asarray(p).reshape(-1,3); i=dekat(q); return ((q-cq[i])*Q(vq)[i]).sum(1),vq[i]
def bobot_tgn(p):   # bobot halus: lintang menentukan jari, bujur menentukan ruas
    s,v_=lateral(p); fx=np.array([((P[f'finger-{i}-1']-kn(1))@lebar) for i in(2,3,4,5)]); w=np.exp(-((s[:,None]-fx[None])/.013)**2); w/=w.sum(1,keepdims=True)+1e-12; B=np.zeros((len(s),nb)); h=.012; a=sm((v_-vK+h)/(2*h)); b_=sm((v_-v2+h)/(2*h)); c=sm((v_-v3+h*.8)/(1.6*h)); B[:,ix['tangan_ki']]=1-a
    for j,i in enumerate((2,3,4,5)): B[:,ix[f'jari{i}1_ki']]=w[:,j]*(a-b_*a); B[:,ix[f'jari{i}2_ki']]=w[:,j]*a*(b_-c*b_); B[:,ix[f'jari{i}3_ki']]=w[:,j]*a*b_*c
    return B
def buat(sd):
    ki=sd=='ki'; T,JR,J1,J2=Kaku(),Kaku(),Kaku(),Kaku(); SJ={}; nm='gauntlet__besi'; nk='gauntlet__tepi'
    # manset lebar + punggung tangan
    top_=lambda a:-.116+.030*(1-np.cos(a))/2
    lim=lambda v_:R_(np.interp(v_,[-.12,-.045,-.012,.020,vK-.01,vK+.02],[180,180,156,108,92,88])); potong=lambda a,v_:1-.24*sm((np.asarray(a)-.2)/.7)*sm((np.asarray(v_)+.006)/.022)*sm((vK+.002-np.asarray(v_))/.055)
    def Sm(a,b,v1_=vK-.030):
        a,b=np.broadcast_arrays(np.asarray(a,float),np.asarray(b,float)); v_=-.10+(v1_+.10)*b; g=a*lim(v_); v0=top_(g); v1=v1_+.006*np.cos(g*.9)**2; v_=v0+(v1-v0)*b; g=a*lim(v_)*potong(a,v_); f=np.clip((-.022-v_)/.092,0,1.1); r=.0270*f**1.25+.0030*gau(g,.16)*sm((v_+.10)/.03); return HD(g,v_,r)
    pelat(T,nm,Sm,np.linspace(-1,1,33),np.linspace(0,1,18),.0054,.0016,luar,'',.0016)
    ua=np.linspace(-1,1,120); p=Sm(ua,0*ua)+nrm(Sm,ua,0*ua+.004,luar)*.0062; pilin(T,nk,p,.0026,False,.0022,.0080)
    for s in(-1,1): bq=np.linspace(0,1,44); p=Sm(s+0*bq,bq)+nrm(Sm,s*.999+0*bq,bq,luar)*.0062; T.pipa(nk,renggang(p),.0012,False,5)
    p=Sm(ua,1+0*ua)+nrm(Sm,ua,.999+0*ua,luar)*.0062; T.pipa(nk,renggang(p),.0011,False,5); paku(T,nk,Sm,np.linspace(-.86,.86,11),np.full(11,.075),.0070,luar,.0024); t=np.linspace(-.97,.97,50); q=Sm(t,.13+0*t)+nrm(Sm,t,.13+0*t,luar)*.0072; T.pipa(nk,renggang(q),.0008,False,5)
    # dua bilah punggung tangan dan satu bilah buku jari
    for i,(v0,v1,o,K_) in enumerate(((vK-.040,vK-.013,.0036,T),(vK-.020,vK+.004,.0020,T),(vK-.004,vK+.017,.0004,JR))):
        def Sf(a,b,v0=v0,v1=v1): a,b=np.broadcast_arrays(np.asarray(a,float),np.asarray(b,float)); v_=v0+(v1-v0)*b; g=a*lim(v_)*potong(a,v_)*.97; v_=v_+.005*np.cos(g*.9)**2*(b-.3); return HD(g,v_,.0012+.0036*gau(v_-vK,.010)*np.clip(np.cos(g),0,1)+.0018*gau(g,.16))
        pelat(K_,nm,Sf,np.linspace(-1,1,21),np.linspace(0,1,5),o,.0013,luar,'dab',.0010,nk); paku(K_,nk,Sf,[-.88,.88],[.55,.55],o+.0013,luar,.0021)
    # sisik jari: dua bilah per ruas, dijahit di kulit
    HB=Kaku(); [HB.tambah('x',m) for m in T.hasil().values()]
    for i in(2,3,4,5):
        p1,p2,p3,p4=[P[f'finger-{i}-{a}'] for a in(1,2,3,4)]; L_=[p1*.45+p2*.55,p2,p3,p4+u_(p4-p3)*.0075]; Tj=np.concatenate([[0],np.cumsum(np.linalg.norm(np.diff(L_,axis=0),axis=1))]); Cj,Tnj,_=garis(np.array(L_),Tj); Oj=lambda v_,Tnj=Tnj:u_(bk-Tnj(v_)*(Tnj(v_)@bk)[...,None]); Qj=lambda v_,Tnj=Tnj,Oj=Oj:np.cross(Tnj(v_),Oj(v_)); cj=Cj(np.linspace(0,Tj[-1],50)); lj=lambda p,cj=cj:(np.asarray(p).reshape(-1,3)-cj[((np.asarray(p).reshape(-1,3)[:,None]-cj[None])**2).sum(-1).argmin(1)]).reshape(np.shape(p))
        rr_=np.linspace(-.004,Tj[-1],26); FJ=Ukur(hG,Cj,Oj,Qj,R_(np.linspace(-84,84,25)),rr_,.0165,.004,dr=.0005,tutup=(3,3),hal=(1.6,1.6),jarak=.0010); wj=.0135 if i<5 else .0120; FJ.R=np.clip(N.gaussian_filter(FJ.R,(1.2,1.5),mode='nearest'),.0085,wj); FJ.sp=Rb(FJ.aa,FJ.vv,FJ.R,s=0)
        for r_,(a,b,n_) in enumerate(((Tj[0],Tj[1],2),(Tj[1],Tj[2],2),(Tj[2],Tj[3],2))):
            e=np.linspace(a,b,n_+1)
            for q in range(n_):
                ujung=r_==2 and q==n_-1; v0,v1=e[q]-.0010,e[q+1]+(.0028 if not ujung else 0)
                def Sx(a,b,v0=v0,v1=v1,ujung=ujung,FJ=FJ,Cj=Cj):
                    a,b=np.broadcast_arrays(np.asarray(a,float),np.asarray(b,float)); v_=v0+(v1-v0)*b; p=FJ(a*R_(72),v_,.0004+.0014*b*(not ujung)+.0010*gau(a,.25)); 
                    if ujung: z=np.clip((b-.55)/.45,0,1); c=Cj(v_); p=c+(p-c)*np.sqrt(np.clip(1-z*z*.90,0,1))[...,None]
                    return p
                key=(i,r_+1); K_=SJ.setdefault(key,Kaku()); pelat(K_,nm,Sx,np.linspace(-1,1,9),np.linspace(0,1,3 if not ujung else 6),.0003,.0010,lj,'d' if not ujung else '',.0007,nk) if q%2==0 or ujung else pelat(K_,nm,Sx,np.linspace(-1,1,9),np.linspace(0,1,3),.0003,.0010,lj,'',.0007,nk)
                if q==0: paku(K_,nk,Sx,0.,.5,.0013,lj,.0014,)
    # pelat ibu jari: dua bilah
    qt=np.array([t1-ax1*.004,t1,P['finger-1-2'],P['finger-1-3'],t4]); T1=np.concatenate([[0],np.cumsum(np.linalg.norm(np.diff(qt,axis=0),axis=1))]); Ct,Tt,_=garis(qt,T1); ob=u_(bk*.55+lebar*.62-maju*.30)
    Ot=lambda v_:u_(ob-Tt(v_)*(Tt(v_)@ob)[...,None]); Qt=lambda v_:np.cross(Tt(v_),Ot(v_)); ct=Ct(np.linspace(0,T1[-1],60)); lt=lambda p:(np.asarray(p).reshape(-1,3)-ct[((np.asarray(p).reshape(-1,3)[:,None]-ct[None])**2).sum(-1).argmin(1)]).reshape(np.shape(p))
    Tb=benda([m[:3] for m in T.hasil().values()],lo_-.01,hi_+.01,.002); vg=np.linspace(T1[1]-.012,T1[-1]+.010,40); TB=Ukur(gabung(hG,Tb),Ct,Ot,Qt,R_(np.linspace(-110,110,45)),vg,.036,.004,dr=.0006,tutup=(7,5),hal=(3,2),jarak=.0026); TB.R=np.minimum(TB.R,np.interp(vg,[T1[1],T1[1]+.03,T1[-1]],[.027,.022,.021])[None]); TB.sp=Rb(TB.aa,TB.vv,N.gaussian_filter(TB.R,1.2),s=0)
    a2,a3,a4=T1[2],T1[3],T1[4]
    for K_,v0,v1,o,akhir in((J1,T1[1]-.002,a3-.004,.0014,0),(J2,a3-.013,a4+.0095,0.,1)):
        def Sj_(a,b,v0=v0,v1=v1,akhir=akhir):
            a,b=np.broadcast_arrays(np.asarray(a,float),np.asarray(b,float)); v_=v0+(v1-v0)*b; p=TB(a,v_,.0016*gau(a,.2)+(0 if akhir else .0020*sm((.12-b)/.12))); 
            if akhir: q=np.clip((b-.66)/.34,0,1); c=Ct(v_); p=c+(p-c)*np.sqrt(np.clip(1-q*q*.90,0,1))[...,None]
            return p
        pelat(K_,nm,Sj_,R_(np.linspace(-92,92,15)),np.linspace(0,1,9),o,.0013,lt,'cd' if not akhir else 'dab',.0010,nk)
        if not akhir: paku(K_,nk,Sj_,R_([-70,70]),[.86,.86],o+.0013,lt,.0020)
    return dict(tgn=T,jari=JR,ibu1=J1,ibu2=J2)|{f's{a}{b}':K_ for (a,b),K_ in SJ.items()}
o={}; bbt={}
for sd in('ki','ka'):
    for n,K_ in buat(sd).items():
        Z=K_.hasil(); q=f'{n}_{sd}'; bbt[q]={}
        for a,m in Z.items():
            if n=='jari': B=bobot_tgn(m[0])
            else:
                B=np.zeros((len(m[0]),nb)); B[:,ix[{'tgn':'tangan_ki','ibu1':'jari12_ki','ibu2':'jari13_ki'}.get(n) or f'jari{n[1:]}_ki']]=1
                if n=='ibu1': s_=sm(((m[0]-P['finger-1-2'])@ax1+.012)/.024)[:,None]; B=B*s_; B[:,ix['jari11_ki']]=1-s_[:,0]
            if sd=='ka': cb=np.zeros_like(B); [cb.__setitem__((slice(None),ix[x[:-2]+'ka']),B[:,ix[x]]) for x in nama if x.endswith('_ki')]; B=cb
            bbt[q][a]=B
        o[q]=Z if sd=='ki' else {a:cermin([m])[0] for a,m in Z.items()}
np.save('/home/claude/zirah/bengkel/kirasir/tmp/tangan_b.npy',np.array([o,bbt,GL],dtype=object),allow_pickle=True); g_=Kaku(); [g_.tambah(q,m) for Z in o.values() for q,m in Z.items()]; [g_.tambah('gauntlet__kulit',m) for m in(GL,cermin([GL])[0])]; simpan('tangan',g_)
