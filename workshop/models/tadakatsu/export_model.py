# menyatukan semua bagian, menyusun gerak, menulis model.json
from toolkit import *
JL={}
for f in('kain.npy','kaki.npy','kote.npy','badan.npy','bahu.npy','topeng.npy','bawaan.npy'): JL|=muat(f)
_a=sys.argv; sys.argv=['head.py']; sys.path.insert(0,ZB+'tadakatsu'); import head as _h; sys.argv=_a
for n,m in _h.hasil().items(): JL[n]=m[:3]
exec(pinjam('export_model.py',[('kote__kain_hitam','kote__kain_kesemek'),('kote__rantai_hitam','kote__rantai')],dari='_vl=v[BW',sampai='def besar(m,k)'))
exec(pinjam('export_model.py',[('shitagi__kain_kuning','shitagi__kain_baju'),('lengandalam__kain_kuning','lengandalam__kain_baju')],dari='def bagi(m,k)',sampai="JL['kote__kain_hitam']=besar"))
def panjangkan(jarak):      # lengandalam disembunyikan sesudah kote dipakai: pangkal lengannya ikut badan baju supaya kulit di ketiak tetap tertutup
    a,b=JL['shitagi__kain_baju'],JL['lengandalam__kain_baju']; f=np.asarray(b[2]); d=cKDTree(np.asarray(a[0])[np.unique(a[2])]).query(np.asarray(b[0])[f].mean(1))[0]; k=d<jarak
    JL['shitagi__kain_baju']=tuple(np.concatenate([a[i],b[i]]) for i in(0,1))+(np.concatenate([a[2],f[k]+len(a[0])]),); JL['lengandalam__kain_baju']=potong(b[:3],~k); print('pangkal lengan baju',k.sum())
panjangkan(.022)
def satukan(n):      # titik kembar (letak dan arah sama) dicatat sekali
    v,nn,f=JL[n][:3]; _,i,g=np.unique(np.round(np.concatenate([v,np.asarray(nn)*.02],1),5),axis=0,return_index=True,return_inverse=True); i=np.asarray(i); f=g.ravel()[np.asarray(f)]; p,q=np.unique(f,return_inverse=True); print('satukan',n,len(v),'->',len(p)); JL[n]=(v[i[p]],nn[i[p]],q.reshape(-1,3))
for n in('shitagi__kain_baju','lengandalam__kain_baju'): satukan(n)
def tetap(n,cara):      # pelat kecil ikut tulang sebagai benda kaku: bobot dirata-rata per potongan supaya tidak melar
    import scipy.sparse as sp_; from scipy.sparse.csgraph import connected_components as cc
    m=JL[n]; B=bobot_untuk(n,m,cara); _,g_=np.unique(np.round(m[0],5),axis=0,return_inverse=True); g_=g_.ravel(); f=g_[np.asarray(m[2])]; e=np.concatenate([f[:,[0,1]],f[:,[1,2]]]); k_,l=cc(sp_.coo_matrix((np.ones(len(e)),e.T),(g_.max()+1,)*2),False); l=l[g_]; S=np.zeros((k_,nb)); np.add.at(S,l,B); return (S/np.bincount(l)[:,None])[l]
BB={n:'lengan' for n in JL if n.startswith(('shitagi','lengandalam','bahukain'))}|{n:'tangan' for n in JL if n.startswith('kote')}
for n in('kote__lakkrisan',): BB[n]=tetap(n,'tangan')
def seperti_kulit(m,ulang=2):      # bobot kain diambil dari titik kulit manekin yang tepat di bawahnya, supaya kulit tidak menembus saat lengan terangkat
    import scipy.sparse as sp_
    a,_,f=MANEKIN['manekin'][:3]; f=np.asarray(f); L=np.linalg.norm(np.cross(a[f[:,1]]-a[f[:,0]],a[f[:,2]]-a[f[:,0]]),axis=1)/2; i=np.repeat(np.arange(len(f)),np.maximum(3,(L/.0015**2).astype(int))); w=np.random.default_rng(0).dirichlet([1,1,1],len(i)); d,k=cKDTree(np.einsum('kj,kjd->kd',w,a[f[i]])).query(np.asarray(m[0]),k=8); h=1/(d+.001)**2; h/=h.sum(1,keepdims=True); B=np.einsum('nk,nkj,nkjb->nb',h,w[k],BOBOT_M['manekin'][f[i[k]]])
    _,g=np.unique(np.round(m[0],5),axis=0,return_inverse=True); g=g.ravel(); F=g[np.asarray(m[2])]; k=g.max()+1; G=np.zeros((k,nb)); np.add.at(G,g,B); G/=np.bincount(g)[:,None]; e=np.concatenate([F[:,[0,1]],F[:,[1,2]],F[:,[2,0]]]); A=sp_.coo_matrix((np.ones(len(e)),e.T),(k,k)).tocsr(); A=((A+A.T)>0).astype(float); D=sp_.diags(1/np.maximum(np.asarray(A.sum(1)).ravel(),1))
    for _ in range(ulang): G=.5*G+.5*(D@A@G)
    return G[g]
for n in JL:
    if n.startswith('shitagi'): BB[n]=seperti_kulit(JL[n])
siaga={}
for sd,sg in(('ki',1),('ka',-1)): siaga[f'lengan_{sd}']=sumbu([0,0,1],sg*20); siaga[f'siku_{sd}']=sumbu([0,0,1],-sg*8)
diam={n:np.eye(3) for n in siaga}
import modelkit as _bk
def dorong(n,jala,jarak):     # kain yang kalah dalam dari celana dalam manekin didorong ke luar
    v,nn,f=JL[n][:3]; f=np.asarray(f); a,na=np.asarray(jala[0]),u_(np.asarray(jala[1])); t=cKDTree(titik_permukaan(a,jala[2],.004)); k=cKDTree(a); v=np.array(v,float); v0=v.copy(); _,g=np.unique(np.round(v,5),axis=0,return_inverse=True); g=g.ravel()
    for _ in range(12):
        B=np.array([[1,0,0],[0,1,0],[0,0,1],[.5,.5,0],[0,.5,.5],[.5,0,.5],[1/3,1/3,1/3]]); q=np.einsum('kj,fjd->fkd',B,v[f]); d,i=t.query(q); n_=na[k.query(t.data[i])[1]]; s_=((q-t.data[i])*n_).sum(-1); kurang=np.where((d<.007)&(q[...,1]<-.780),jarak-s_,0).clip(0); geser=np.zeros((g.max()+1,3)); w=np.zeros(g.max()+1)
        if kurang.max()<2e-4: break
        for c in range(3):
            m=kurang.argmax(1); e=np.take_along_axis(kurang,m[:,None],1)[:,0]; ar=np.take_along_axis(n_,m[:,None,None].repeat(3,2),1)[:,0]; np.add.at(geser,g[f[:,c]],ar*e[:,None]); np.add.at(w,g[f[:,c]],(e>0)*1.)
        v+=(geser/np.maximum(w,1)[:,None])[g]; u0=v-v0; pj=np.linalg.norm(u0,axis=1,keepdims=True); v=v0+u0*np.minimum(1,.0055/np.maximum(pj,1e-9))
    print('dorong',n,'sisa mm',round(kurang.max()*1000,2)); JL[n]=(v,nn,f)
dorong('hakama__kain_hakama',MANEKIN['braies'],.0015)
q=np.load(SINI+'bawaan_medan.npz'); _bk.at=lambda p:sampel(q['d'],q['lo'],.005,p)
# tombak berdiri tegak di kanan pemakai, pangkalnya di lantai
XT_,ZT_=-.335,.215; Rt=np.eye(3); Tt=np.array([XT_,info['lantai']+.0005,ZT_]); GP=rancang(.0165,'tombak'); setg(GP); YG=-.455
kt=[[-1,-.4,-.4],[-.8,-1,-.4],[-1,0,-.6],[-.5,-1,-.8],[-1,-.8,0]]; AK,El,wr=ik('ka',[XT_,YG,ZT_],[0,1,0],kt)
buka=lambda f:{n:Ro.from_rotvec(Ro.from_matrix(R).as_rotvec()*f).as_matrix() for n,R in GP['ka'].items()}
# mendekat dari belakang gagang dengan jari terbuka
DK,_,_=ik('ka',[XT_+.045,YG-.01,ZT_-.075],[0,1,0],[(El-P['shoulder']*mir).tolist()]+kt)
NL=11.; nol={n:np.eye(3) for n in GP['ka']}|{'hasta_ka':np.eye(3),'tangan_ka':np.eye(3)}
sk={n:R for n,R in siaga.items() if n.endswith('ki')}; sa={n:R for n,R in siaga.items() if n.endswith('ka')}
JKI=[{'t':5.1,'pose':{n:np.eye(3) for n in sk}},{'t':5.7,'pose':sk}]
JKA=[{'t':5.1,'pose':{n:np.eye(3) for n in sa}|nol},{'t':5.7,'pose':sa|nol},{'t':NL,'pose':sa|nol},{'t':NL+.45,'pose':DK|buka(.25)},{'t':NL+.72,'pose':AK|buka(.45)},{'t':NL+.9,'pose':AK|buka(1.)}]
HT=dict(kabuto_tanduk=(1,[0,.24,.03],0,1),kabuto_singa=(2,[0,.05,.16],0,1),kabuto_fukigaeshi=(3,[0,.0,.20],0,1),kabuto_shikoro=(4,[0,-.19,-.02],0,1),kabuto_visor=(5,[0,-.02,.14],0,1),kabuto_batok=(6,[0,.15,0],0,1),kabuto_dalam=(7,[0,0,0],0,1))
for n in[n for n in JL if n.startswith('tombak')]: m=JL[n]; JL[n]=(m[0]@Rt.T+Tt,m[1]@Rt.T)+tuple(m[2:])
print('segitiga per grup',{g_:sum(len(m[2]) for n,m in JL.items() if n.startswith(g_)) for g_ in sorted({n.split('__')[0].split('_')[0] for n in JL})})
for n in list(JL):
    if not n.endswith(('__lak_sane','__lak_kebiki','__lak_raden')): JL[n]=tuple(JL[n][:3])      # koordinat gambar hanya untuk bahan bergambar
ekspor('tadakatsu',JL,BB,HT,[JKA,JKI],{},batas=290000)
