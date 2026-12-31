# menyatukan semua bagian, menaruh perisai di tangan kiri dan macuahuitl di tangan kanan, menyusun gerak, menulis model.json
from toolkit import *
from materials import B as BH
import modelkit as _bk
from scipy.sparse.csgraph import connected_components as cc
JL={}
for f in('kain.npy','bulu.npy','sayap.npy','cakar.npy','bawaan.npy','kepala.npy'): JL|=muat(f)
PRS,PDG=muat('perisai.npy'),muat('pedang.npy'); BB={}
def potong(m):      # nomor potongan tiap titik
    _,g=np.unique(np.round(m[0],5),axis=0,return_inverse=True); g=g.ravel(); f=g[np.asarray(m[2])]; e=np.concatenate([f[:,[0,1]],f[:,[1,2]]]); k,l=cc(sp_.coo_matrix((np.ones(len(e)),e.T),(g.max()+1,)*2),False); return k,l[g]
D_=JL['baju__kain_dasar']; BB['baju__kain_dasar']=bagi_badan(D_,seperti_kulit(D_)); tb=cKDTree(np.asarray(D_[0])); BD=BB['baju__kain_dasar']
def bobot_di(p): d,k=tb.query(p,k=6); h=1/(d+.003); h/=h.sum(1,keepdims=True); return np.einsum('nk,nkb->nb',h,BD[k])
m=JL['baju__bulu']; k,l=potong(m); d,_=tb.query(np.asarray(m[0])); pk=np.zeros((k,3)); w=np.exp(-d/.0012)      # tiap bulu kaku, mengikuti kain di pangkalnya
np.add.at(pk,l,np.asarray(m[0])*w[:,None]); pk/=np.bincount(l,w)[:,None]; BB['baju__bulu']=bobot_di(pk)[l]
def buang(n,bk_,l):      # membuang potongan bernomor bk_
    m=JL[n]; f=np.asarray(m[2]); f=f[~bk_[l[f[:,0]]]]; u_i,f=np.unique(f,return_inverse=True); JL[n]=(np.asarray(m[0])[u_i],np.asarray(m[1])[u_i],f.reshape(-1,3))+tuple(np.asarray(x)[u_i] for x in m[3:])
    if n in BB: BB[n]=BB[n][u_i]
PSI={**siaga(20,8)[0],**siaga(20,8)[1]}; g_=np.full(k,1.)      # bulu di ketiak yang lepas dari kain waktu lengan dibuka
kn=cKDTree(titik_permukaan(posekan('baju__kain_dasar',D_,PSI,BD)[0],np.asarray(D_[2]),.003)); np.minimum.at(g_,l,kn.query(posekan('baju__bulu',m,PSI,BB['baju__bulu'])[0])[0]); print('  bulu lepas dari kain dibuang',int((g_>.0036).sum())); buang('baju__bulu',g_>.0036,l)
n='kabuto_kepala__bulu'; k,l=potong(JL[n]); v=np.asarray(JL[n][0]); q_=(np.abs(v[:,0]/.078)**2.5+np.abs((v[:,1]+.040)/.093)**2.5<1)&(v[:,2]>.0); bk_=np.bincount(l,q_,k)>0; print('  bulu helm di lubang wajah dibuang',int(bk_.sum())); buang(n,bk_,l)
PK=np.load(SINI+'sayap_pangkal.npy'); BP=bobot_di(PK); tp=cKDTree(PK)
for n in('sayap__bulu','sayap__tulang_bulu'):
    m=JL[n]; k,l=potong(m); d,i=tp.query(np.asarray(m[0])); o=np.lexsort((d,l)); a=i[o[np.unique(l[o],return_index=True)[1]]]; BB[n]=BP[a][l]
sk,sa=siaga(20,8); NZ,NS,NL=3.,8.,9.
JX,BX=badan_terpisah(lambda c,l:(c[:,1]<-.20)&(c[:,1]>-.66)&np.where(l,c[:,1]>-.700,np.abs(c[:,0])<.26)|l&(c[:,1]<-.20)&(c[:,1]>-.700))
HT=dict(kabuto_bulu=(1,[0,.03,-.16],0,1),kabuto_kepala=(1,[0,.06,-.10],0,1),kabuto_paruh=(2,[0,.06,.16],0,1),kabuto_paruhbawah=(3,[0,-.06,.14],0,1),kabuto_mulut=(4,[0,0,.10],0,1),kabuto_mata=(5,[0,.04,.06],0,1),kabuto_dalam=(6,[0,0,0],0,1)); HT.pop('kabuto_bulu')
q=np.load(SINI+'luar_atas.npz'); lo_,h_=q['lo'],float(q['h']); Fb=np.minimum(q['bdn'],.2)-.010; _bk.at=lambda p:sampel(Fb,lo_,h_,p)
# macuahuitl digenggam di tangan kanan, tegak condong ke luar, satu sisi berbilah ke depan
GP=rancang(.0124,'macuahuitl'); GT=np.array([-.385,-.500,.270]); AR=u_(np.array([-.26,.92,.28])); MT=np.array([-.25,0,1.]); MT=u_(MT-AR*(MT@AR)); JKA,PKA=pegang_kanan(GT,AR,GP,NZ,NL,sa,mata=MT); RT_=np.stack([MT,AR,np.cross(MT,AR)],1)
for n,m in PDG.items(): v=np.asarray(m[0])-[0,-.128,0]; JL[n]=(v@RT_.T+GT,m[1]@RT_.T,m[2])+tuple(m[3:])
MJ={**JL,**MANEKIN}; BJ={**BB,**BOBOT_M}
pt=cKDTree(np.concatenate([titik_permukaan(JL[n][0],JL[n][2],.003) for n in PDG if 'kulit' not in n]))
for n in('baju__bulu','sayap__bulu','baju__kain_dasar'): p=posekan(n,JL[n],PKA,BB[n])[0]; print('  macuahuitl ke',n,round(pt.query(p[p[:,0]<0])[0].min()*1000,1),'mm')
# sayap terhadap paha dan badan sesudah lengan bergerak
Lk=Kulit(np.minimum(q['jk'],.2),lo_,h_)
for nm,PS,s in(('siaga',{**sk,**sa},0),('kanan akhir',{**sk,**PKA},-1)):
    p=posekan('sayap__bulu',JL['sayap__bulu'],PS,BB['sayap__bulu'])[0]; b=np.minimum(sampel(np.minimum(q['bdn'],.2),lo_,h_,p),np.where((p[:,1]<-.72),sampel(np.minimum(q['jk'],.2),lo_,h_,p),.2)); k=(p[:,0]*s>=0) if s else np.ones(len(p),bool); print('  sayap ke badan',nm,'mm',round(b[k].min()*1000,1))
GS=rancang(.0128,'pegangan perisai'); RP,CB,TB=.335,.018,.0055
def masuk(L):
    x,y,z=L[:,0],L[:,1],L[:,2]; r=np.hypot(x,y); b=CB*(1-(np.minimum(r,RP)/RP)**2)-CB-TB-np.where(np.abs(x)<.050,.001,.0125); k=r<RP+.022; rum=(~k)&(y<-.18)&(np.abs(x)<.275)&(y>-.565); return np.where(k&(z<.14),z-b,np.where(rum&(z<.10),z+CB+TB+.009,-1))
brg=np.concatenate([titik_permukaan(m[0],m[2],.012) for n,m in JL.items() if n.startswith(('maxtlatl','cakar','kabuto','baju__kain'))]+[titik_permukaan(JX['manekin'][0],JX['manekin'][2],.02)]); d=sampel(np.minimum(q['bdn'],.2),lo_,h_,brg); brg=brg[(brg[:,1]>-1.5)&((np.abs(brg[:,0])<.19)|(brg[:,1]<-.80)|(brg[:,1]>-.2))]
def titik(KI): return np.concatenate([posekan(n,JL[n],KI,BB[n])[0][::7] for n in('baju__bulu',)]+[posekan('sayap__bulu',JL['sayap__bulu'],KI,BB['sayap__bulu'])[0][::3],brg])
gps=[[x,y,z] for x in(.35,.39,.43) for y in(-.44,-.50,-.56) for z in(.20,.26,.32)]
KI,Rm,Tm,El,gp,po=cari_pegangan(PRS,masuk,GS,titik,gps,[[0,1,0],[.10,1,0],[0,1,.12],[-.1,1,0]],[[.6,-1,-.6],[.4,-1,-.9],[1,-1,-.5]],[0,0,-TB-.0455],(0,1,0),hadap=48,tegak=7.)
for n,m in PRS.items(): JL[n]=(m[0]@Rm.T+Tm,m[1]@Rm.T)+tuple(m[2:])
JKI=pegang_kiri(KI,El,gp,po,Rm[:,2],GS,NZ,NS,sk)
for n,p_ in [(n,posekan(n,MJ[n],KI,BJ[n])[0]) for n in MJ if n in BJ]+[(n,titik_permukaan(m[0],m[2],.009)) for n,m in JL.items() if n not in BJ and n not in PRS and n not in PDG]:
    d_=masuk((p_-Tm)@Rm); (d_>0).any() and print('  tembus',n,int((d_>0).sum()),'mm',round(d_.max()*1000,1),((p_-Tm)@Rm)[d_.argmax()].round(3))
al=np.concatenate([JL[n][0] for n in PRS]); print('perisai y',al[:,1].min().round(3),al[:,1].max().round(3),'lantai',info['lantai'])
print({g_:sum(len(m[2]) for n,m in JL.items() if n.startswith(g_)) for g_ in sorted({n.split('__')[0].split('_')[0] for n in JL})},sum(len(m[2]) for m in JL.values()))
for n in list(JL):
    b=BH[n.split('__')[-1]]
    if b['jenis']!='ubin' and not b.get('warnaTitik'): JL[n]=tuple(JL[n][:3])
    elif b['jenis']=='ubin' and not b.get('warnaTitik'): JL[n]=tuple(JL[n][:4])
if 'cepat' in sys.argv: sys.exit()
ekspor('aztek',JL|JX,BB|BX,HT,[JKA,JKI],{},batas=290000)
