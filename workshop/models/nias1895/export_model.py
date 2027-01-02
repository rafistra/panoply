# menyatukan semua bagian, mencari letak perisai, menyusun gerak, menulis model.json
from toolkit import *
import modelkit as _bk
from materials import B as BH
JL={}
for f in('kain.npy','rompi.npy','kepala.npy','kalung.npy','bawaan.npy','gelang.npy'): JL|=muat(f)
TMB,PRS=muat('tombak.npy'),muat('perisai.npy'); BB={}
for n in JL:
    if n.startswith('baju'): BB[n]=bagi_badan(JL[n],seperti_kulit(JL[n]))
    elif n.startswith('gelang'): BB[n]=kaku(JL[n],hasta_ka=1.)
sk,sa=siaga(18,8); NZ,NT,NP=3.,9.,10.      # rompi (langkah 4), tombak (langkah 10), perisai (langkah 11)
q=np.load(SINI+'luar_atas.npz'); lo_,h_=q['lo'],float(q['h']); V=muat('rompi.npy'); vt=cKDTree(np.concatenate([titik_permukaan(m[0],m[2],.008) for m in V.values()])); Fb=np.minimum(q['bd'],.2); _bk.at=lambda p:np.minimum(sampel(Fb,lo_,h_,p),vt.query(np.asarray(p).reshape(-1,3))[0].reshape(np.asarray(p).shape[:-1]))
MB,BM=badan_terpisah(lambda c,lgn:(lgn&(c[:,1]<-.24)&(c[:,1]>-.682))|(~lgn&(np.abs(c[:,0])>.105)&(c[:,1]<-.24)&(c[:,1]>-.60)))
# ================= tombak tegak di tangan kanan =================
G=rancang(.0118,'tombak'); GT=np.array([-.375,-.520,.215]); AR=u_(np.array([-.02,1.,.02])); JKA,PA=pegang_kanan(GT,AR,G,NZ,NT,sa)
X_=u_(np.cross(AR,[0,0,1.])); RT=np.stack([X_,AR,np.cross(X_,AR)],1); geser=(yF+.012-GT[1])-(-1.115); print('geser tombak mm',round(geser*1000)); TT=GT+AR*geser
for n,m in TMB.items(): JL[n]=(m[0]@RT.T+TT,m[1]@RT.T,m[2])
pt=cKDTree(np.concatenate([titik_permukaan(JL[n][0],JL[n][2],.004) for n in TMB])); 
for n in('baju__kain_baju','gelang__kima'): v_=posekan(n,JL[n],PA,BB[n])[0]; print('  tombak ke',n,round(pt.query(v_)[0].min()*1000,1),'mm')
print('  tombak ke rompi, helm',[round(min(pt.query(m[0])[0].min() for n,m in JL.items() if n.startswith(a))*1000,1) for a in('rompi','kabuto')])
vg=posekan('gelang__kima',JL['gelang__kima'],PA,BB['gelang__kima'])[0]; print('  gelang ke rompi',round(vt.query(vg)[0].min()*1000,1))
# ================= baluse di tangan kiri: digenggam di balik tonjolan, dicari supaya bebas dari badan dan zirah =================
GS=rancang(.0092,'pegangan baluse'); setg(GS); HG=-.0165; vb=np.concatenate([m[0] for n,m in PRS.items()]); blk=vb[:,2]; from scipy.interpolate import LinearNDInterpolator as LN
kk=PRS['perisai__kayu_baluse'][0]; yk=np.linspace(-.783,.50,60); wk=np.array([np.abs(kk[np.abs(kk[:,1]-y)<.02][:,0]).max() for y in yk]); zb=lambda x,y:-.030*(x/.15)**2-.055*(y/.64)**2-.0095-.0032
def ZB(x,y): r=np.hypot(x,y); return np.where(r<.065,.058*np.sqrt(np.clip(1-(r/.065)**2.4,0,1))-.0095,zb(x,y))
MJ={**JL,**MANEKIN}; BJ={**BB,**BOBOT_M}; brg=np.concatenate([titik_permukaan(m[0],m[2],.010) for n,m in JL.items() if n.startswith(('rompi','pedang','ujung','kabuto','kalung','pinggang','kumis'))])
titik=lambda KI:np.concatenate([posekan(n,MJ[n],KI,BJ[n])[0] for n in('manekin','tangan','baju__kain_baju','baju__manset')]+[brg]); best=None
for gp in([.34,-.52,.22],[.36,-.55,.20],[.38,-.52,.16],[.32,-.52,.27],[.30,-.50,.31],[.36,-.58,.18],[.40,-.56,.12],[.34,-.56,.26]):
    for po in([0,1,0],[.12,1,.06],[-.12,1,0],[.05,1,-.12]):
        with contextlib.redirect_stdout(io.StringIO()): r_=ik('ki',gp,po,[[.9,-1,-.1],[1,-.45,-.3],[1,-.3,.1],[.6,-1,-.5]])
        KI={**r_[0],**GS['ki']}; R,T=dunia(KI); i=ix['tangan_ki']; Rh=R[i]; gw=Rh@(GS['CG']-pos[i])+T[i]; Y_=u_(Rh@GS['PX']); Y_=Y_*np.sign(Y_[1]); M0=Rh@GS['PM']; M0=u_(M0-Y_*(M0@Y_)); pts=titik(KI)
        for ro in range(-40,81,10):
            Z_=sumbu(Y_,ro)@M0; Rm=np.stack([np.cross(Y_,Z_),Y_,Z_],1); Tm=gw-Rm@[0,0,HG]; L=(pts-Tm)@Rm; dlm=(L[:,1]>-.79)&(L[:,1]<.505)&(np.abs(L[:,0])<np.interp(L[:,1],yk,wk)+.004)&(L[:,2]<.10); ms=np.where(dlm,L[:,2]-ZB(L[:,0],L[:,1]),-1.); masuk=max(ms.max(),0); hd=np.degrees(np.arctan2(Z_[0],Z_[2])); b_=masuk*400+(ms>0).sum()*.03+abs(hd-50)*.02+abs(Z_[1])*4+max(0,.32-gp[0])*4
            if best is None or b_<best[0]: best=(b_,gp,po,ro,masuk,(ms>0).sum(),hd,KI,Rm,Tm,r_)
b_,gp,po,ro,masuk,nl,hd,KI,Rm,Tm,r_=best; print('perisai',gp,po,'putar',ro,'masuk mm',round(masuk*1000,1),'titik',nl,'hadap',round(float(hd)),'bawah',round(float((Rm@[0,-.783,0]+Tm)[1]),3),'atas',round(float((Rm@[0,.5,0]+Tm)[1]),3))
for n,m in PRS.items(): JL[n]=(m[0]@Rm.T+Tm,m[1]@Rm.T,m[2])
KD_=ik('ki',(np.array(gp)-Rm[:,2]*.07).tolist(),po,[(r_[1]-P['shoulder']).tolist()])[0]; nk={n:I3 for n in GS['ki']}|{'hasta_ki':I3,'tangan_ki':I3}
JKI=[{'t':NZ+.1,'pose':{n:I3 for n in sk}|nk},{'t':NZ+.7,'pose':sk|nk},{'t':NP,'pose':sk|nk},{'t':NP+.45,'pose':KD_|buka(GS['ki'],.35)},{'t':NP+.70,'pose':KI|buka(GS['ki'],.55)},{'t':NP+.9,'pose':KI}]
HT=dict(kabuto_tangkai=(1,[0,.10,-.16],0,1),kabuto_cabang=(2,[0,.16,.06],0,1),kabuto_samping=(3,[0,.05,.14],0,1),kabuto_dahan=(4,[0,.24,0],0,1),kabuto_mangkuk=(5,[0,.11,0],0,1),kabuto_lapis=(6,[0,0,0],0,1))
UB=tuple('__'+k for k,b in BH.items() if b['jenis']=='ubin'); JL={n:tuple(m if n.endswith(UB) else m[:3]) for n,m in JL.items()}
if 'cepat' in sys.argv: sys.exit()
ekspor('nias1895',JL|MB,BB|BM,HT,[JKA,JKI],{},batas=290000)
