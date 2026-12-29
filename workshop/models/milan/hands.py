"""sarung tangan kulit dan gauntlet mitten"""
from toolkit import *
H0=P['hand']; fdr=u_(P['hand']-P['elbow']); bk=-telap; mir3=np.array([-1,1,1.])
hw=BW[:,[i for i,n in enumerate(nama) if n.endswith('_ki') and n[:4] in('tang','jari','hast')]].sum(1); hv=v[b][hw[b]>.5]; lo_,hi_=hv.min(0)-.03,hv.max(0)+.03
FG='/tmp/milan/glove.npz'
gt=Grid(lo_,hi_,.002)
with antre():
    fc=v[Fb]; sel=((fc.max(1)>lo_-.02)&(fc.min(1)<hi_+.02)).all(1)&(hw[Fb].max(1)>.02); dh=bertanda(gt,trimesh.Trimesh(v,Fb[sel],process=False)); X,Y,Z=gt.X,gt.Y,gt.Z
    sj=(X-H0[0])*fdr[0]+(Y-H0[1])*fdr[1]+(Z-H0[2])*fdr[2]; r=np.random.default_rng(5); nz=gt.S(r.standard_normal(gt.n).astype(np.float32),.010); nz/=nz.std()
    c1=np.minimum(gt.S(dh,.002),dh+.0008)-.0026-.0003*nz; lapis.clear(); jala(gt,'gauntlet__kulit',mx(c1,-(c1+.0040),-.052-sj),5000)
hG=Hit(np.maximum(c1,-.052-sj).astype(np.float32),gt.lo,.002); GL=lapis['gauntlet__kulit']
Lb_=np.load('/tmp/milan/lengan_b.npy',allow_pickle=True).item(); Bb_=benda([m[:3] for n,m in Lb_['bawah_ki'].items() if n.endswith('baja')],H0-[.16,.10,.16],H0+[.12,.14,.12],.0025); at=gabung(hG,Bb_)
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
    ki=sd=='ki'; T,JR,J1,J2=Kaku(),Kaku(),Kaku(),Kaku(); nm='gauntlet__baja'; nk='gauntlet__kuningan'
    # manset + punggung tangan, satu pelat
    top_=(lambda a:-.108+.030*(1-np.cos(a))/2) if ki else (lambda a:-.092+.026*(1-np.cos(a))/2)
    lim=lambda v_:R_(np.interp(v_,[-.11,-.045,-.012,.020,vK-.01,vK+.02],[180,180,156,113,100,96])); potong=lambda a,v_:1-.24*sm((np.asarray(a)-.2)/.7)*sm((np.asarray(v_)+.006)/.022)*sm((vK+.002-np.asarray(v_))/.055); buj=vK+.004
    def Sm(a,b):
        a,b=np.broadcast_arrays(np.asarray(a,float),np.asarray(b,float)); v_=-.09+(buj+.09)*b; g=a*lim(v_); v0=top_(g); v1=buj+.010*np.cos(g*.9)**2; v_=v0+(v1-v0)*b; g=a*lim(v_)*potong(a,v_); f=np.clip((-.020-v_)/(.085),0,1.1)
        r=(.0215 if ki else .0165)*f**1.35+.0045*gau(v_-vK,.012)*np.clip(np.cos(g),0,1)+.0025*gau(g,.16)*sm((v_+.02)/.03)+.0012*np.cos(g*5)**2*sm((v_-.03)/.03)*0; return HD(g,v_,r)
    pelat(T,nm,Sm,np.linspace(-1,1,37),np.linspace(0,1,24),.0050,.0017,luar,'c',.0027); 
    for s in(-1,1): bq=np.linspace(0,1,44); p=Sm(s+0*bq,bq)+nrm(Sm,s*.999+0*bq,bq,luar)*.0058; T.pipa(nm,renggang(p),.0014,False,6)
    ua=np.linspace(-1,1,60); p=Sm(ua,1+0*ua)+nrm(Sm,ua,.999+0*ua,luar)*.0058; T.pipa(nm,renggang(p),.0014,False,6); paku(T,nk,Sm,[-.80,.80,-.45,.45],[.93,.93,.94,.94],.0067,luar,.0026); paku(T,nk,Sm,np.linspace(-.8,.8,9),np.full(9,.055),.0067,luar,.0022)
    # bilah jari: menyambung mulus mengikuti jari
    bt=[(vK-.012,vK+.030),(vK+.020,v2+.012),(v2+.002,vT+.0155)] if ki else [(vK-.012,vK+.022),(vK+.013,v2-.004),(v2-.012,v2+.018),(v2+.009,vT+.0155)]
    for i,(v0,v1) in enumerate(bt):
        akhir=i==len(bt)-1
        def Sf(a,b,v0=v0,v1=v1,akhir=akhir):
            a,b=np.broadcast_arrays(np.asarray(a,float),np.asarray(b,float)); v_=v0+(v1-v0)*b; g=a*R_(98+14*akhir)*(1-.04*b*akhir); v_=v_+.005*np.cos(g*.9)**2*(b-.3)*(0 if akhir else 1); r=.0022*gau(g,.16)+.0028*gau(v_-v2,.009)*np.clip(np.cos(g),0,1); p=HD(g,v_,r); 
            if akhir: q=np.clip((b-.76)/.24,0,1); f=np.sqrt(np.clip(1-q*q*.94,0,1)); c=C(v_); p=c+(p-c)*f[...,None]
            return p
        o=(.0034-.0016*i) if ki else (.0036-.0013*i); pelat(JR,nm,Sf,np.linspace(-1,1,27),np.linspace(0,1,6 if not akhir else 12),o,.0013,luar,'d' if not akhir else 'dab',.0012)
        if not akhir: paku(JR,nk,Sf,[-.90,.90],[.55,.55],o+.0013,luar,.0023)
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
        pelat(K_,nm,Sj_,R_(np.linspace(-92,92,15)),np.linspace(0,1,9),o,.0013,lt,'cd' if not akhir else 'dab',.0012)
        if not akhir: paku(K_,nk,Sj_,R_([-70,70]),[.86,.86],o+.0013,lt,.0020)
    return dict(tgn=T,jari=JR,ibu1=J1,ibu2=J2)
o={}; bbt={}
for sd in('ki','ka'):
    for n,K_ in buat(sd).items():
        Z=K_.hasil(); q=f'{n}_{sd}'; bbt[q]={}
        for a,m in Z.items():
            if n=='jari': B=bobot_tgn(m[0])
            else:
                B=np.zeros((len(m[0]),nb)); B[:,ix[{'tgn':'tangan_ki','ibu1':'jari12_ki','ibu2':'jari13_ki'}[n]]]=1
                if n=='ibu1': s_=sm(((m[0]-P['finger-1-2'])@ax1+.012)/.024)[:,None]; B=B*s_; B[:,ix['jari11_ki']]=1-s_[:,0]
            if sd=='ka': cb=np.zeros_like(B); [cb.__setitem__((slice(None),ix[x[:-2]+'ka']),B[:,ix[x]]) for x in nama if x.endswith('_ki')]; B=cb
            bbt[q][a]=B
        o[q]=Z if sd=='ki' else {a:cermin([m])[0] for a,m in Z.items()}
np.save('/tmp/milan/tangan_b.npy',np.array([o,bbt,GL],dtype=object),allow_pickle=True); g_=Kaku(); [g_.tambah(q,m) for Z in o.values() for q,m in Z.items()]; [g_.tambah('gauntlet__kulit',m) for m in(GL,cermin([GL])[0])]; simpan('tangan',g_)
