# menyatukan semua bagian, menaruh busur di tangan kiri dan cincin di jempol kanan, menyusun gerak, menulis model.json
from toolkit import *
from scipy.sparse.csgraph import connected_components as cc
import modelkit as _bk
JL={}
for f in('kain.npy','zirah.npy','bahu.npy','kepala.npy','bawaan.npy'): JL|=muat(f)
BSR=muat('busur.npy'); CN=muat('cincin.npy'); BB={}
def per_potong(m,B):      # tiap lempeng bergerak sebagai benda kaku
    _,g=np.unique(np.round(m[0],5),axis=0,return_inverse=True); g=g.ravel(); f=g[np.asarray(m[2])]; e=np.concatenate([f[:,[0,1]],f[:,[1,2]]]); k,l=cc(sp_.coo_matrix((np.ones(len(e)),e.T),(g.max()+1,)*2),False); l=l[g]; S=np.zeros((k,nb)); np.add.at(S,l,B); return (S/np.bincount(l)[:,None])[l]
f1=u_(P['elbow']-P['shoulder'])
for n in JL:
    if n.startswith('cheollik'): BB[n]=bagi_badan(JL[n],seperti_kulit(JL[n]))
    if n.startswith('bahu'):      # baris atas ikut badan sebagian, baris bawah ikut lengan atas
        v=np.asarray(JL[n][0]); s=(v*np.where(v[:,:1]>0,1.,-1.)*[1,0,0]+v*[0,1,1]-P['shoulder'])@f1; w=.45+.55*ss((s+.06)/.12); B=np.zeros((len(v),nb)); B[:,0]=1-w; B[v[:,0]>0,ix['lengan_ki']]=w[v[:,0]>0]; B[v[:,0]<=0,ix['lengan_ka']]=w[v[:,0]<=0]; BB[n]=B if n.endswith('tepi_kulit') else per_potong(JL[n],B)
for n in CN: JL[n]=CN[n]; BB[n]=np.zeros((len(CN[n][0]),nb)); BB[n][:,ix['jari12_ka']]=1
sk,sa=siaga(16,8); NZ,NL=3.,9.
JX,BX=badan_terpisah(lambda c,l:(c[:,1]<-.20)&(c[:,1]>-1.18)&(l&(c[:,1]>-.700)|~l&(np.abs(c[:,0])<.26)))
def pisah(n,baru,pilih):      # kain yang tertutup zirah menjadi grup sendiri supaya bisa disembunyikan; s1 = jarak ke sumbu lengan atas
    m,b=JL.pop(n),BB.pop(n); f=np.asarray(m[2]); c=np.asarray(m[0])[f].mean(1); u=c*np.stack([np.sign(c[:,0]),1+0*c[:,0],1+0*c[:,0]],1)-P['shoulder']; s1=np.linalg.norm(u-np.outer(np.maximum(u@f1,0),f1),axis=1); k=pilih(c,s1)
    for nm,kk in((baru,k),(n,~k)): u,g=np.unique(f[kk],return_inverse=True); JL[nm]=(np.asarray(m[0])[u],np.asarray(m[1])[u],g.reshape(-1,3)); BB[nm]=b[u]
pisah('cheollik__kain_biru','cheollikdalam__kain_biru',lambda c,s1:(c[:,1]<-.24)&(c[:,1]>-.755)&(np.abs(c[:,0])<.185)&(s1>.085))
HT=dict(kabuto_rumbai=(1,[0,.21,0],0,1),kabuto_kenop=(2,[0,.15,0],0,1),kabuto_tali=(3,[0,-.14,.04],0,1),kabuto_leher=(4,[0,-.15,-.05],0,1),kabuto_tepi=(5,[0,-.055,0],0,1),kabuto_bilah=(6,[0,.075,0],0,1),kabuto_mangkuk=(7,[0,.030,0],0,1),kabuto_dalam=(8,[0,-.02,0],0,1))
q=np.load(SINI+'luar_zirah.npz'); lo_,h_=q['lo'],float(q['h']); Fb=np.minimum(q['bz'],.2)-.012; _bk.at=lambda p:sampel(Fb,lo_,h_,p)
# busur di tangan kiri: gagang tegak condong ke depan, tali ke arah badan
GS=rancang(.0138,'busur'); setg(GS); GPT=[.405,-.600,.215]; AX_=u_(np.array([.12,.95,.24])); best=None
with contextlib.redirect_stdout(io.StringIO()): KI_,El,_=ik('ki',list(GPT),list(AX_),[[.5,-1,-.5],[.3,-1,-.8],[.8,-1,-.3]])
KI={**KI_,**GS['ki']}; R,T=dunia(KI); i=ix['tangan_ki']; gw=R[i]@(GS['CG']-pos[i])+T[i]; ax=u_(R[i]@GS['PX']); ax=ax*np.sign(ax@AX_); print('genggam',gw.round(3),'poros',ax.round(2),'siku',np.round(El,2))
tg=np.concatenate([titik_permukaan(posekan('tangan',MANEKIN['tangan'],KI,BOBOT_M['tangan'])[0],MANEKIN['tangan'][2],.004),titik_permukaan(posekan('cheollik__kain_biru',JL['cheollik__kain_biru'],KI,BB['cheollik__kain_biru'])[0],JL['cheollik__kain_biru'][2],.008)]); tg=tg[tg[:,0]>.0]; pk_=np.concatenate([titik_permukaan(m[0],m[2],.010) for n,m in JL.items() if n.startswith(('zirah','hwando','sepatu','sabuk'))]+[titik_permukaan(posekan('bahu__pelat',JL['bahu__pelat'],KI,BB['bahu__pelat'])[0],JL['bahu__pelat'][2],.012)]); TT_=cKDTree(np.concatenate([tg,pk_])); LB=np.concatenate([titik_permukaan(m[0],m[2],.008) for n,m in BSR.items() if not n.endswith('kain_pita')]); LB=LB[(np.abs(LB[:,1])>.060)|(LB[:,2]<-.05)]
for ro in range(-180,180,10):
    z0=u_(np.array([.35,0,1.])-ax*(np.array([.35,0,1.])@ax)); z=sumbu(ax,ro)@z0; Rm=np.stack([np.cross(ax,z),ax,z],1); Tm=gw-Rm@np.array([0,0,-.002]); d=TT_.query(LB@Rm.T+Tm)[0].min(); n_=-min(d,.012)*60+abs(ro)*.012
    if best is None or n_<best[0]: best=(n_,ro,Rm,Tm,d)
_,ro,Rm,Tm,d=best; print('busur putar',ro,'jarak mm',round(d*1000,1),'arah depan',Rm[:,2].round(2))
for n,m in BSR.items(): JL[n]=(np.asarray(m[0])@Rm.T+Tm,np.asarray(m[1])@Rm.T,m[2])
JKI=pegang_kiri(KI,El,GPT,list(AX_),Rm[:,2],GS,NZ,NL,sk)
JKA=[{'t':NZ+.1,'pose':{n:I3 for n in sa}},{'t':NZ+.7,'pose':sa}]
print('  busur terendah y',round(min(JL[n][0][:,1].min() for n in BSR),3)); bt=cKDTree(np.concatenate([titik_permukaan(JL[n][0],JL[n][2],.004) for n in BSR if not n.endswith('kain_pita')]))
for n in sorted({x for x in JL if x not in BSR}): v=posekan(n,JL[n],{**KI,**sa},BB[n])[0] if n in BB else JL[n][0]; e=bt.query(v)[0].min(); e<.012 and print('  busur dekat',n,round(e*1000,1))
z_=cKDTree(np.concatenate([titik_permukaan(m[0],m[2],.004) for n,m in JL.items() if n.startswith(('zirah','tabung','hwando','sabuk'))]))
for nm,ps in(('siaga',{**sk,**sa}),('akhir',{**KI,**sa})):
    for n in('bahu__pelat','cheollik__kain_pita'):
        p=posekan(n,JL[n],ps,BB[n])[0]; print('  ',nm,n,'kiri',round(z_.query(p[p[:,0]>.12])[0].min()*1000,1),'kanan',round(z_.query(p[p[:,0]<-.12])[0].min()*1000,1))
print({g_:sum(len(m[2]) for n,m in JL.items() if n.startswith(g_)) for g_ in sorted({n.split('__')[0].split('_')[0] for n in JL})},sum(len(m[2]) for m in JL.values()))
for n in list(JL):
    if not n.endswith('__pelat'): JL[n]=tuple(JL[n][:3])
if 'cepat' in sys.argv: sys.exit()
ekspor('joseon',JL|JX,BB|BX,HT,[JKA,JKI],{},batas=290000)
