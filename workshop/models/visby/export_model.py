# menyatukan semua bagian, menaruh kapak dan perisai, membuat tali perisai, menyusun gerak, menulis model.json
from toolkit import *
from materials import B as BH
import re,modelkit as _bk
JL={}
for f in('kain.npy','zirah.npy','sarung.npy','kepala.npy'): JL|=muat(f)
KPK=muat('bawaan.npy'); PRS=muat('perisai.npy'); BB={}
for n in JL:
    if n.startswith(('tunik','jaket')):      # kain di balik baju berpelat tetap di tempatnya waktu lengan terangkat
        BB[n]=bagi_badan(JL[n],seperti_kulit(JL[n])); v=JL[n][0]; k=((1-ss((np.abs(v[:,0])-.140)/.045))*ss((-.270-v[:,1])/.05))[:,None]; BB[n]=BB[n]*(1-k); BB[n][:,0]+=k[:,0]
    elif n.startswith('bahu'): BB[n]=kaku(JL[n],**{'lengan_'+re.search('#(k[ia])',n)[1]:.55})
    elif n.startswith('sarung'): BB[n]=kaku(JL[n],**{n.split('#')[1]:1.})
JL['sarung__kulit_tangan#x'],BB['sarung__kulit_tangan#x']=sarung_kulit(.0016,lengan=.075)
NM=lambda n:re.sub('#[^_]*(_k[ia])?','',n); o,ob={},{}      # bagian sebahan menjadi satu jala
for n in JL: o.setdefault(NM(n),[]).append(JL[n][:3]); n in BB and ob.setdefault(NM(n),[]).append(BB[n])
JL,BB={k:sambung(L) if len(L)>1 else L[0] for k,L in o.items()},{k:np.concatenate(L) for k,L in ob.items()}; assert all(len(BB[n])==len(JL[n][0]) for n in BB)
sk,sa=siaga(22,8); NZ,NS,NL=2.,6.,7.
JX,BX=badan_terpisah(lambda c,l:(c[:,1]<-.17)&(c[:,1]>yC-.02)&np.where(l,c[:,1]>-.700,np.abs(c[:,0])<.21))
HT=dict(kabuto_tali=(1,[0,-.14,.02],0,1),kabuto_pinggir=(2,[0,-.045,0],0,1),kabuto_pita=(3,[0,.13,0],0,1),kabuto_kubah=(4,[0,.06,0],0,1),kabuto_dalam=(5,[0,0,0],0,1))
q=np.load(SINI+'luar_atas.npz'); lo_,h_=q['lo'],float(q['h']); Fb=np.minimum(q['bdn'],.2)-.026; _bk.at=lambda p:sampel(Fb,lo_,h_,p)
# kapak di tangan kanan, tegak agak condong ke luar, mata menghadap ke depan
GP=rancang(.0150,'kapak'); GT=np.array([-.430,-.610,.215]); AR=u_(np.array([-.20,.93,.30])); MT=np.array([-.45,0,.9]); MT=u_(MT-AR*(MT@AR)); RT_=np.stack([MT,AR,np.cross(MT,AR)],1); JKA,PKA=pegang_kanan(GT,AR,GP,NZ,NL,sa,mata=MT)
for n,m in KPK.items(): JL[n]=(m[0]@RT_.T+GT,m[1]@RT_.T,m[2])
pt=cKDTree(np.concatenate([titik_permukaan(JL[n][0],JL[n][2],.003) for n in KPK]))
for n in('jaket__linen_jaket','sarung__besi','sarung__kulit_tangan'): p=posekan(n,JL[n],PKA,BB[n])[0]; print('  kapak ke',n,'mm',round(pt.query(p[p[:,0]<0])[0].min()*1000,1))
# perisai: lengan bawah terbaring di balik papan, punggung tangan menghadap papan
GS=rancang(.0110,'pegangan perisai'); RL,TB=.62,.0095; MJ={**JL,**MANEKIN}; BJ={**BB,**BOBOT_M}
lebar=lambda v:.240*np.clip(1-np.clip((v-.22)/.78,0,1)**2.05,0,1)**.92
def masuk(L): v=(.270-L[:,1])/.600; k=(v>-.01)&(v<1.)&(np.abs(L[:,0])<lebar(np.clip(v,0,1))+.006); z=np.sqrt(np.maximum(RL**2-L[:,0]**2,0))-RL-TB; return np.where(k&(L[:,2]<z+.13),L[:,2]-z+.0015,-1)
brg=np.concatenate([titik_permukaan(m[0],m[2],.010) for n,m in JL.items() if n.startswith(('zirah','kaus','kapak'))])
def titik(KI): return np.concatenate([posekan(n,MJ[n],KI,BJ[n])[0][::2] for n in('jaket__linen_jaket','tunik__wol_tunik','sarung__besi','bahu__kulit_zirah')]+[brg])
def sejajar(gp,Rm,Tm,KI): T=dunia(KI)[1]; f=u_(T[ix['tangan_ki']]-T[ix['siku_ki']]); return 25*max(0,abs(f@Rm[:,2])-.12)+3*max(0,float(f@Rm[:,0]))      # lengan bawah harus sejajar papan, siku di sisi +x
HX,HZ_=-.095,-.0785; gps=[[x,y,z] for x in(.24,.28,.32) for y in(-.50,-.55) for z in(.25,.30)]
KI,Rm,Tm,El,gp,po=cari_pegangan(PRS,masuk,GS,titik,gps,[[0,1,0],[.12,1,0],[0,1,.15]],[[.6,-1,-.6],[.4,-1,-.9],[1,-1,-.5]],[HX,.02,HZ_],(0,1,0),hadap=66,tegak=6.,nilai=sejajar)
# tali: pegangan tegak untuk tangan dan gelang kulit untuk lengan bawah, dibuat di ruang perisai
KT=Kaku(); zb=lambda x:np.sqrt(RL**2-x**2)-RL-TB
y=np.r_[-.092,-.090,-.078,np.linspace(-.05,.05,7),.078,.090,.092]; z=np.r_[zb(HX)-.0010,zb(HX)-.0025,HZ_*.72,np.full(7,HZ_),HZ_*.72,zb(HX)-.0025,zb(HX)-.0010]; p=np.stack([np.full(13,HX),y+.02,z],1); p=Cs(np.arange(13),p)(np.linspace(0,12,49)); KT.isi('perisai__tali_kulit',[Sj.pita(p,np.repeat([[1.,0,0]],49,0),.0042,.0118)])
P_=(posekan('sarung__besi',JL['sarung__besi'],KI,BB['sarung__besi'])[0]-Tm)@Rm; Q=(posekan('jaket__linen_jaket',JL['jaket__linen_jaket'],KI,BB['jaket__linen_jaket'])[0]-Tm)@Rm; R_,T_=dunia(KI); i,j=ix['siku_ki'],ix['tangan_ki']; e0,e1=T_[i],T_[j]; e0,e1=(e0-Tm)@Rm,(e1-Tm)@Rm; print('siku dan pergelangan di ruang perisai',e0.round(3),e1.round(3))
ax=u_(e1-e0); xs=.62; c=e0+(e1-e0)*.42; S_=np.concatenate([P_,Q]); s=(S_-c)@ax; Z=S_[np.abs(s)<.016]-c; Z=Z[np.linalg.norm(Z,axis=1)<.12]; up=u_(np.array([0,1.,0])-ax*ax[1]); bl=np.cross(ax,up); bl=bl*np.sign(-bl[2]); a=np.linspace(W(-100),W(100),25); r=[]
for t in a: d=np.cos(t)*bl+np.sin(t)*up; w=Z@d; tg=np.abs(Z@np.cross(ax,d))<.012; r.append(w[tg].max() if tg.any() else .045)
r=N.gaussian_filter1d(N.maximum_filter1d(np.array(r),5),2.,mode='nearest')+.0030; L=c+(r*np.cos(a))[:,None]*bl+(r*np.sin(a))[:,None]*up; ya_,yb_=L[-1,1]+.020,L[0,1]-.020; A=np.array([[L[0,0],yb_-.024,zb(L[0,0])-.0012],[L[0,0],yb_,zb(L[0,0])-.0030]]); B_=np.array([[L[-1,0],ya_,zb(L[-1,0])-.0030],[L[-1,0],ya_+.024,zb(L[-1,0])-.0012]]); p=np.vstack([A,L[::2],B_]); l=np.r_[0,np.cumsum(np.linalg.norm(np.diff(p,axis=0),axis=1))]; p=np.stack([np.interp(np.linspace(0,l[-1],60),l,p[:,k]) for k in range(3)],1); p=N.gaussian_filter1d(p,1.2,axis=0,mode='nearest'); p[:,2]=np.minimum(p[:,2],zb(p[:,0])-.0012); KT.isi('perisai__tali_kulit',[Sj.pita(p,np.repeat(ax[None],60,0),.0030,.0125)]); print('gelang lengan jarak ke papan',(zb(L[:,0])-L[:,2]).round(3)[::6])
for x,y_ in[(HX,.02-.086),(HX,.02+.086),(A[0,0],A[0,1]+.010),(B_[1,0],B_[1,1]-.010)]: paku(KT,'perisai__paku',np.array([[x,y_,zb(x)+TB+.0002]]),[0,0,1.],.0058,.0024); paku(KT,'perisai__paku',np.array([[x,y_,zb(x)-.0040]]),[0,0,-1.],.0040,.0018)
for n,m in KT.hasil().items(): PRS[n]=sambung([PRS[n][:3],m[:3]]) if n in PRS else m[:3]
for n,m in PRS.items(): JL[n]=(m[0]@Rm.T+Tm,m[1]@Rm.T)+tuple(m[2:])
JKI=pegang_kiri(KI,El,gp,po,Rm[:,2],GS,NZ,NS,sk)
for n,p_ in [(n,posekan(n,MJ[n],KI,BJ[n])[0]) for n in MJ if n in BJ]+[(n,titik_permukaan(m[0],m[2],.009)) for n,m in JL.items() if n not in BJ and n not in PRS]:
    d_=masuk((p_-Tm)@Rm); (d_>0).any() and print('  tembus',n,int((d_>0).sum()),'mm',round(d_.max()*1000,1),((p_-Tm)@Rm)[d_.argmax()].round(3))
print({g_:sum(len(m[2]) for n,m in JL.items() if n.startswith(g_)) for g_ in sorted({n.split('__')[0].split('_')[0] for n in JL})})
for n in list(JL):
    if not n.endswith('__kayu'): JL[n]=tuple(JL[n][:3])
if 'cepat' in sys.argv: sys.exit()
ekspor('visby',JL|JX,BB|BX,HT,[JKA,JKI],{},batas=290000)
