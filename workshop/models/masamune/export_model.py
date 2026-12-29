from toolkit import *
JL={}
for f in('kain.npy','kote.npy','badan.npy','bahu.npy','senjata.npy','kepala.npy'): JL|=muat(f)
_vl=v[BW[:,[i for i,n in enumerate(nama) if n[:4] in('leng','siku','hast','tang','jari')]].sum(1)>.6]; _kb=cKDTree(_vl)
def kupas(m,batas=-.55):   # buang sisi dalam kain yang tidak pernah terlihat (bahannya dua muka)
    a,n,f=np.asarray(m[0]),np.asarray(m[1]),np.asarray(m[2]); d,i=_kb.query(a,k=4); k=u_(np.einsum('ij,ij->i',np.ones((len(a),4))/4,np.ones((len(a),4)))[:,None]*a-_vl[i].mean(1)); dalam=(n*k).sum(1)<batas; return potong(m[:3],~dalam[f].all(1))
for n in list(JL):
    if n in('kote__kain_hitam','kote__rantai_hitam'): a=len(JL[n][2]); JL[n]=kupas(JL[n]); print('kupas',n,a,len(JL[n][2]))
# kain kote yang tertutup rantai dibuang
a,nn,f=JL['kote__kain_hitam']; t_=cKDTree(JL['kote__rantai_hitam'][0]); q=a[f].mean(1); d,i=t_.query(q); r=JL['kote__rantai_hitam']; tt=((r[0][i]-q)*np.asarray(r[1])[i]).sum(1); rt_=np.linalg.norm((r[0][i]-q)-tt[:,None]*np.asarray(r[1])[i],axis=1)
d8,_=t_.query(q,k=1); arah8=[]
e_=np.sort(np.concatenate([r[2][:,[0,1]],r[2][:,[1,2]],r[2][:,[2,0]]]),1); eu,ec=np.unique(e_,axis=0,return_counts=True); dt=cKDTree(r[0][np.unique(eu[ec==1])]).query(q)[0]   # jarak ke tepi rantai
JL['kote__kain_hitam']=potong(JL['kote__kain_hitam'],~((dt>.014)&(d<.0075)&(tt>.0005)&(rt_<.006)&(((np.stack([np.abs(q[:,0]),q[:,1],q[:,2]],1)-P['elbow'])@u(P['hand']-P['elbow']))/np.linalg.norm(P['hand']-P['elbow'])<.88))) ; 
def besar(m,k):   # buang serpihan kecil
    import scipy.sparse as sp_; from scipy.sparse.csgraph import connected_components as cc
    _,g_=np.unique(np.round(m[0],5),axis=0,return_inverse=True); f=g_.ravel()[m[2]]; e=np.concatenate([f[:,[0,1]],f[:,[1,2]]]); n_,l=cc(sp_.coo_matrix((np.ones(len(e)),e.T),(g_.max()+1,)*2),False); l=l[f[:,0]]; return potong(m[:3],np.bincount(l,minlength=n_)[l]>=k)
def bagi(m,k):   # serpihan baju di lengan pindah ke lengandalam, supaya ikut disembunyikan
    import scipy.sparse as sp_; from scipy.sparse.csgraph import connected_components as cc
    _,g_=np.unique(np.round(m[0],5),axis=0,return_inverse=True); f=g_.ravel()[m[2]]; e=np.concatenate([f[:,[0,1]],f[:,[1,2]]]); n_,l=cc(sp_.coo_matrix((np.ones(len(e)),e.T),(g_.max()+1,)*2),False); l=l[f[:,0]]; b=np.bincount(l,minlength=n_)[l]>=k; return potong(m[:3],b),potong(m[:3],~b)
_a,_s=bagi(JL['shitagi__kain_kuning'],300); _l=JL['lengandalam__kain_kuning']; JL['shitagi__kain_kuning']=_a; JL['lengandalam__kain_kuning']=tuple(np.concatenate([_l[i],_s[i]]) for i in(0,1))+(np.concatenate([_l[2],_s[2]+len(_l[0])]),); print('serpihan baju',len(_s[2]))
JL['kote__kain_hitam']=besar(JL['kote__kain_hitam'],70); print('kote kain sisa',len(JL['kote__kain_hitam'][2]))
BB={n:'lengan' for n in JL if n.startswith(('shitagi','lengandalam','bahukain'))}|{n:'tangan' for n in JL if n.startswith('kote')}
siaga={}
for sd,sg in(('ki',1),('ka',-1)): siaga[f'lengan_{sd}']=sumbu([0,0,1],sg*20); siaga[f'siku_{sd}']=sumbu([0,0,1],-sg*8)
diam={n:np.eye(3) for n in siaga}
q=json.load(open(SINI+'placement.json')); Rk,Tk,L,LT=np.array(q['R']),np.array(q['T']),q['L'],q['LT']; Rad=L**2/(8*q['sori']); dr=Rk[:,1]
def geser(d):      # bilah meluncur di busurnya sendiri: letak pedang setelah ditarik sejauh d
    a0=-L*.5/Rad; c=np.array([Rad*np.cos(a0),-Rad*np.sin(a0),0]); r=Ro.from_euler('z',d/Rad).as_matrix(); best=None
    for sg in(1,-1):
        r=Ro.from_euler('z',sg*d/Rad).as_matrix(); T=c-r@c; y=(T+0)[1]
        if best is None or y<best[0]: best=(y,r,T)
    return Rk@best[1],Rk@best[2]+Tk
# medan badan tanpa lengan supaya siku menghindar
import modelkit as _bk
if not os.path.exists(SINI+'halang.npz') or 'ulang' in sys.argv:
    with antre(): B_=Benda([JL[n] for n in JL if n.startswith(('do__lak','haidate__k'))],.006,(-.40,-1.0,-.35),(.40,.0,.35)); np.savez(SINI+'halang.npz',d=B_.d.astype(np.float32),lo=B_.g.lo)
H_=np.load(SINI+'halang.npz'); _bk.at=lambda p:N.map_coordinates(H_['d'],((np.asarray(p,float)-H_['lo'])/.006).reshape(-1,3).T,order=1,mode='constant',cval=.2)
GP=rancang(.0165,'gagang'); GS=rancang(.0195,'sarung')
# ik dengan arah buku jari yang dipaksa (tanpa kebalikannya), dari pose.py
NS=dict(vars(_bk)); _p=open(AKAR+'/pose.py').read(); _p=_p[_p.index('def setg('):_p.index('# ---- pedang di sarungnya')]
_p=_p.replace("if mata is not None and abs(mw@u(mata))<.9: continue","if mata is not None and fi>0: continue").replace("mw=u(mata)*np.sign(mw@u(mata))","mw=u(np.asarray(mata,float)-poros*(np.asarray(mata,float)@poros))"); exec(_p,NS)
def tangan(sd,G,titik,poros,mata,kutub):
    NS['setg'](G); c=[NS['ik1'](sd,titik,poros,k,mata) for k in kutub]; return min(c,key=lambda x:x[0])
# sarung: diputar keluar dan ditarik mundur oleh tangan kiri selama bilah ditarik
pv=Rk@[0,.115,0]+Tk; sb=u_(np.cross(dr,[0,1,0])); YW,PT,MD,AL=-3.,26.,.045,75.
def srg(f,al=1.): R=Ro.from_euler('y',YW*f,degrees=True).as_matrix()@Ro.from_rotvec(-np.radians(PT*f)*sb).as_matrix()@Rk@Ro.from_euler('y',AL*al,degrees=True).as_matrix(); return R,pv-R@[0,.115-MD*f,0]
def pdg(d,f,al=1.):  # bilah di dalam sarung yang bergerak
    R1,T1=geser(d); A,b_=Rk.T@R1,Rk.T@(T1-Tk); R,T=srg(f,al); return R@A,R@b_+T
LUR=L+.008; nd=9; sm=lambda x:x*x*(3-2*x); DD=[LUR*x for x in np.linspace(0,1,nd)]; FF=[sm(min(1,x*1.35)) for x in np.linspace(0,1,nd)]
kt_ka=[[-1,-.4,-.2],[-1,-.1,.1],[-1,.2,.1],[-.6,-1,-.3],[-1,-.8,.1],[-1,-.3,-.7]]; kt_ki=[[1,-.3,-.6],[1,.1,-.5],[.8,-1,-.6],[1,-.6,0],[.6,-.4,-1],[.4,-1,-.8]]
SG=-.076
def cobaan(an,rinci=False):
    g_=np.array([-np.cos(an),0,np.sin(an)]); o=[]
    for d,f in zip(DD,FF): R,T=pdg(d,f); o.append(tangan('ka',GP,R@[0,SG,0]+T,R[:,1],R@g_,kt_ka))
    return (sum(x[0] for x in o),o)
an=min(np.radians(np.arange(-45,46,15)),key=lambda a:cobaan(a)[0]+abs(a)*8); bi,K=cobaan(an); print('buku jari dari mata bilah',np.degrees(an).round(),'biaya',round(bi)); [print('  ',x[1]) for x in K]
g_=np.array([-np.cos(an),0,np.sin(an)])
def ayun(titik,ujung,mata,kt): Y=u_(np.array(ujung,float)); X=-u_(np.array(mata,float)-Y*(np.array(mata,float)@Y)); R=np.stack([X,Y,np.cross(X,Y)],1); T=np.array(titik,float)-R@[0,SG,0]; r=tangan('ka',GP,titik,Y,R@g_,kt); print('   ayun',r[1]); return r[2],R,T
K4=ayun([-.300,-.340,.330],[.35,.45,.80],[-.2,-.8,.45],kt_ka); K5=ayun([-.235,-.500,.300],[.12,.80,.58],[.0,-.58,.80],[[-.5,-1,-.35],[-1,-.8,-.3],[-.3,-1,-.6]])
def rel(pose,R,T): A,B=dunia(pose); h_=ix['tangan_ka']; return A[h_].T@R,A[h_].T@(T-B[h_])
RL=[rel(k[2],*pdg(d,f)) for k,d,f in zip(K,DD,FF)]; Rf,Tf=RL[0]; print('geser genggaman mm',[round(float(np.linalg.norm(b_-Tf)*1000),1) for _,b_ in RL])
SK=.053
def kiri(f): R,T=srg(f,0); return R@[0,SK,0]+T,-R[:,1],R
def cobaki(a,fs=(0,.5,1)): o=[]; [o.append(tangan('ki',GS,kiri(f)[0],kiri(f)[1],kiri(f)[2]@np.array([np.cos(a),0,np.sin(a)]),kt_ki)) for f in fs]; return sum(x[0] for x in o),o
ak=min(np.radians(np.arange(0,360,15)),key=lambda a:cobaki(a)[0]); KI=cobaki(ak,FF)[1]; print('kiri',np.degrees(ak)); [print('  ',x[1]) for x in KI[::4]]
kan=lambda p:{**p,**GP['ka']}; kir=lambda p:{**p,**GS['ki']}
buka=lambda G,sd,f:{n:Ro.from_rotvec(Ro.from_matrix(R).as_rotvec()*f).as_matrix() for n,R in G[sd].items()}
sk={n:R for n,R in siaga.items() if n.endswith('ki')}; sa={n:R for n,R in siaga.items() if n.endswith('ka')}; dk,da=[{n:np.eye(3) for n in s} for s in(sk,sa)]
nol=lambda G,sd:{n:np.eye(3) for n in G[sd]}|{f'hasta_{sd}':np.eye(3),f'tangan_{sd}':np.eye(3)}
A=11.; t0,t1=A+.28,A+.66; TT=[round(float(x),4) for x in np.linspace(t0,t1,nd)]
JKA=[{'t':4.0,'pose':{**da,**nol(GP,'ka')}},{'t':4.6,'pose':{**sa,**nol(GP,'ka')}},{'t':A,'pose':{**sa,**nol(GP,'ka')}},{'t':A+.21,'pose':{**K[0][2],**buka(GP,'ka',.35)}}]+[{'t':t,'pose':kan(k[2]),'lin':1} for t,k in zip(TT,K)]+[{'t':A+.82,'pose':kan(K4[0])},{'t':A+1,'pose':kan(K5[0])}]
JKA[-3].pop('lin'); T8=7.
p_,q_,r_=kiri(0); DKT=tangan('ki',GS,p_+np.array([.10,.05,.10]),q_,r_@np.array([np.cos(ak),0,np.sin(ak)]),kt_ki)[2]   # mendekat dari luar atas
JKI=[{'t':4.0,'pose':{**dk,**nol(GS,'ki')}},{'t':4.6,'pose':{**sk,**nol(GS,'ki')}},{'t':T8,'pose':{**sk,**nol(GS,'ki')}},{'t':T8+.35,'pose':{**sk,**buka(GS,'ki',.35)}},{'t':T8+.52,'pose':{**DKT,**buka(GS,'ki',.25)}},{'t':T8+.82,'pose':{**KI[0][2],**buka(GS,'ki',.35)}},{'t':T8+.95,'pose':kir(KI[0][2])}]+[{'t':t,'pose':kir(k[2]),'lin':1} for t,k in zip(TT,KI)]+[{'t':A+.98,'pose':kir(KI[0][2])}]
JKI[-2].pop('lin')
bd=lambda t,R,T,**k:{'t':t,'q':quat(R),'p':[round(float(x),5) for x in T]}|k
kat=[bd(0,Rk,Tk),bd(A+.06,Rk,Tk),bd(A+.24,*pdg(0,0,1))]+[bd(t,*pdg(d,f),lin=1) for t,d,f in zip(TT,DD,FF)]; kat[-1].pop('lin'); kat+=[bd(TT[-1]+.0001,*RL[-1],tulang='tangan_ka'),bd(A+1,Rf,Tf,tulang='tangan_ka')]
sar=[bd(0,Rk,Tk),bd(A+.06,Rk,Tk),bd(A+.24,*srg(0,1))]+[bd(t,*srg(f),lin=1) for t,f in zip(TT,FF)]; sar[-1].pop('lin'); sar+=[bd(A+.98,Rk,Tk)]
# jarak sarung ke badan dan wakizashi selama diputar
_t=cKDTree(np.concatenate([titik_permukaan(JL[n][0],JL[n][2],.003) for n in JL if n.startswith(('do__','haidate','obi','wakizashi'))])); _s=titik_permukaan(JL['sarung__lak'][0],JL['sarung__lak'][2],.004)
for f in(0,.25,.5,.75,1): R,T=srg(f); d,i_=_t.query(_s@R.T+T); print('  sarung f',f,'jarak mm',round(d.min()*1000,1),(_s@R.T+T)[d.argmin()].round(3))
HT={'kabuto_maedate':(1,[0,.06,.16],0,1),'kabuto_shikoro':(2,[0,-.17,-.02],0,1),'kabuto_fukigaeshi':(3,[0,.02,.16],0,1),'kabuto_visor':(4,[0,-.02,.13],0,1),'kabuto_batok':(5,[0,.13,0],0,1),'kabuto_dalam':(6,[0,0,0],0,1)}
ekspor('masamune',JL,BB,HT,[JKA,JKI],{'katana':kat,'sarung':sar},batas=int(os.environ.get('BATAS',260000)))

# titik tangan, katana, sarung selama bergerak, untuk mencari letak wakizashi
o=[]
for t in(8.,A+.24,A+.33,A+.4,A+.47,A+.54,A+.6,A+.66,A+.72,A+.78,A+.85,A+1):
    ps=pose_pada([JKA,JKI],t); 
    for n in('kote__kain_hitam','kote__tali_jingga','kote__lakkecil','kote__tepi_lak','kote__lak'): B0=bobot_untuk(n,JL[n],'tangan'); o.append(posekan(n,JL[n],ps,B0)[0])
    n='tangan'; o.append(posekan(n,MANEKIN[n],ps,BOBOT_M[n])[0])
for f in(0,.25,.5,.75,1):
    R,T=srg(f,0 if f==0 else 1); o.append(titik_permukaan(JL['sarung__lak'][0],JL['sarung__lak'][2],.004)@R.T+T)
for d,f in zip([0]+DD,[0]+FF):
    R,T=pdg(d,f); o+=[JL[n][0]@R.T+T for n in JL if n.startswith('katana')]
np.savez(SINI+'titik_gerak.npz',**{f'k{i:03d}':x.astype(np.float32) for i,x in enumerate(o)})
