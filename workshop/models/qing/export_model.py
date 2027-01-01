# menyatukan semua bagian, menaruh busur di tangan kiri, menyusun gerak, menulis model.json
from toolkit import *
JL={}
for f in('kain.npy','jaket.npy','rok.npy','lidah.npy','bahu.npy','sabuk.npy','kepala.npy','bawaan.npy'): JL|=muat(f)
BSR=muat('busur.npy'); BB={}
for n in JL:
    if n.startswith('jubah'): BB[n]=bagi_badan(JL[n],seperti_kulit(JL[n]))
    if n.startswith('bahu'): BB[n]=bobot_bahu(JL[n][0]); BB[n]=per_potong(JL[n],BB[n]) if n.endswith(('paku_putih','kuningan')) else BB[n]
sk,sa=siaga(16,8); NZ,NL=4.,10.
JX,BX=badan_terpisah(lambda c,l:(c[:,1]<-.20)&(c[:,1]>-1.18)&(l&(c[:,1]>-.700)|~l&(np.abs(c[:,0])<.26)))
def pisah(n,baru,pilih):      # kain yang tertutup zirah menjadi grup sendiri supaya bisa disembunyikan
    m,b=JL.pop(n),BB.pop(n,None); f=np.asarray(m[2]); c=np.asarray(m[0])[f].mean(1); f1=u_(P['elbow']-P['shoulder']); u=c*np.stack([np.sign(c[:,0]),1+0*c[:,0],1+0*c[:,0]],1)-P['shoulder']; s1=np.linalg.norm(u-np.outer(np.maximum(u@f1,0),f1),axis=1); k=pilih(c,s1)
    for nm,kk in((baru,k),(n,~k)):
        u,g=np.unique(f[kk],return_inverse=True); JL[nm]=(np.asarray(m[0])[u],np.asarray(m[1])[u],g.reshape(-1,3))
        if b is not None: BB[nm]=b[u]
pisah('jubah__kain_jubah','jubahdalam__kain_jubah',lambda c,s1:(c[:,1]>-.76)&((c[:,1]<-.24)&(np.abs(c[:,0])<.170)&(s1>.090)|(c[:,1]<-.190)&(np.abs(c[:,0])<.120)))
turun=[0,-.16,-.05]; HT=dict(kabuto_rambut=(1,[0,.17,0],0,1),kabuto_kumparan=(2,[0,.13,0],0,1),kabuto_tali=(3,[0,-.13,.06],0,1),kabuto_telinga=(3,[0,-.13,.06],0,1),kabuto_leher=(4,turun,0,1),kabuto_dahi=(5,[0,-.02,.12],0,1),kabuto_mangkuk=(6,[0,.085,0],0,1),kabuto_dalam=(7,[0,-.02,0],0,1))
# busur di tangan kiri: gagang tegak condong ke depan, tali ke arah badan
GS=rancang(.0138,'busur'); setg(GS); GPT=[.418,-.590,.222]; AX_=u_(np.array([.08,.95,.22])); best=None
with contextlib.redirect_stdout(io.StringIO()): KI_,El,_=ik('ki',list(GPT),list(AX_),[[.5,-1,-.5],[.3,-1,-.8],[.8,-1,-.3]])
KI={**KI_,**GS['ki']}; R,T=dunia(KI); i=ix['tangan_ki']; gw=R[i]@(GS['CG']-pos[i])+T[i]; ax=u_(R[i]@GS['PX']); ax=ax*np.sign(ax@AX_); print('genggam',gw.round(3),'poros',ax.round(2),'siku',np.round(El,2))
tg=np.concatenate([titik_permukaan(posekan('tangan',MANEKIN['tangan'],KI,BOBOT_M['tangan'])[0],MANEKIN['tangan'][2],.004),titik_permukaan(posekan('jubah__kain_jubah',JL['jubah__kain_jubah'],KI,BB['jubah__kain_jubah'])[0],JL['jubah__kain_jubah'][2],.008)]); tg=tg[tg[:,0]>.0]; pk_=np.concatenate([titik_permukaan(m[0],m[2],.010) for n,m in JL.items() if n.startswith(('jaket','rok','lidah','pedang','tabung','sepatu','sabuk'))]+[titik_permukaan(posekan('bahu__kain_kuning',JL['bahu__kain_kuning'],KI,BB['bahu__kain_kuning'])[0],JL['bahu__kain_kuning'][2],.012)]); TT_=cKDTree(np.concatenate([tg,pk_])); LB=np.concatenate([titik_permukaan(m[0],m[2],.008) for n,m in BSR.items() if not n.endswith('kain_pita')]); LB=LB[(np.abs(LB[:,1])>.060)|(LB[:,2]<-.05)]
for ro in range(-180,180,10):
    z0=u_(np.array([.35,0,1.])-ax*(np.array([.35,0,1.])@ax)); z=sumbu(ax,ro)@z0; Rm=np.stack([np.cross(ax,z),ax,z],1); Tm=gw-Rm@np.array([0,0,-.002]); d=TT_.query(LB@Rm.T+Tm)[0].min(); n_=-min(d,.012)*60+abs(ro)*.012
    if best is None or n_<best[0]: best=(n_,ro,Rm,Tm,d)
_,ro,Rm,Tm,d=best; print('busur putar',ro,'jarak mm',round(d*1000,1),'arah depan',Rm[:,2].round(2))
for n,m in BSR.items(): JL[n]=(np.asarray(m[0])@Rm.T+Tm,np.asarray(m[1])@Rm.T,m[2])
JKI=pegang_kiri(KI,El,GPT,list(AX_),Rm[:,2],GS,NZ,NL,sk)
JKA=[{'t':NZ+.1,'pose':{n:I3 for n in sa}},{'t':NZ+.7,'pose':sa}]
bt=cKDTree(np.concatenate([titik_permukaan(JL[n][0],JL[n][2],.004) for n in BSR]))
for n in sorted({x for x in JL if x not in BSR}): v=posekan(n,JL[n],{**KI,**sa},BB[n])[0] if n in BB else JL[n][0]; e=bt.query(v)[0].min(); e<.012 and print('  busur dekat',n,round(e*1000,1))
z_=cKDTree(np.concatenate([titik_permukaan(m[0],m[2],.005) for n,m in JL.items() if n.startswith(('jaket','ketiak','tabung','pedang','sabuk','lidah','rok'))]))
for nm,ps in(('siaga',{**sk,**sa}),('akhir',{**KI,**sa})):
    for n in('bahu__kain_lis','jubah__kain_jubah','jubahmanset__kain_biru'): p=posekan(n,JL[n],ps,BB[n])[0]; p=p[np.abs(p[:,0])>.19]; p=p if 'manset' in n else p[p[:,1]>-.66]; print('  ',nm,n,'kiri',round(z_.query(p[p[:,0]>0])[0].min()*1000,1),'kanan',round(z_.query(p[p[:,0]<0])[0].min()*1000,1))
print({g_:sum(len(m[2]) for n,m in JL.items() if n.startswith(g_+'_')) for g_ in sorted({n.split('__')[0].split('_')[0] for n in JL})},sum(len(m[2]) for m in JL.values()))
ekspor('qing',JL|JX,BB|BX,HT,[JKA,JKI],{},batas=290000)
