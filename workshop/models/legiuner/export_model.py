# menyatukan semua bagian, mencari letak perisai, menyusun gerak, menulis model.json
from toolkit import *
from materials import B as BH
import re,modelkit as _bk
JL={}
for f in('kain.npy','kaki.npy','zirah.npy','bawaan.npy','kepala.npy'): JL|=muat(f)
PRS=muat('perisai.npy'); BB={}
for n in JL:
    if n.startswith('tunik'): BB[n]=bagi_badan(JL[n],seperti_kulit(JL[n]))
    elif n.startswith('bahu') and '#' in n:      # pelindung bahu ikut terangkat sebagian; makin ke luar makin ikut lengan
        sd='ki' if '#ki' in n else 'ka'; w={'bahu':.0,'bahu1':.22,'bahu2':.45,'bahu3':.68,'bahu4':.88}[n.split('#')[0]]; BB[n]=kaku(JL[n],**{'lengan_'+sd:w})
NM=lambda n:re.sub(r'^bahu\d?#k[ia]','bahu',n); o,ob={},{}      # semua bilah bahu yang bahannya sama menjadi satu jala
for n in JL: o.setdefault(NM(n),[]).append(JL[n][:5]); n in BB and ob.setdefault(NM(n),[]).append(BB[n])
JL,BB={k:sambung(L) if len(L)>1 else L[0] for k,L in o.items()},{k:np.concatenate(L) for k,L in ob.items()}; sk,sa=siaga(18,8); NZ,NS,NL=2.,6.,7.
JX,BX=badan_terpisah(lambda c,l:(c[:,1]<-.17)&(c[:,1]>yC-.02)&np.where(l,c[:,1]>-.450,np.abs(c[:,0])<.21))
HT=dict(kabuto_pipi=(1,[0,-.13,.02],0,1),kabuto_tengkuk=(2,[0,-.05,-.13],0,1),kabuto_dahi=(3,[0,.0,.14],0,1),kabuto_palang=(4,[0,.12,0],0,1),kabuto_kubah=(5,[0,.05,0],0,1),kabuto_dalam=(6,[0,0,0],0,1))
q=np.load(SINI+'luar_atas.npz'); lo_,h_=q['lo'],float(q['h']); Fb=np.minimum(q['bdn'],.2)-.012; _bk.at=lambda p:sampel(Fb,lo_,h_,p)
# pilum berdiri tegak di kanan pemakai
XT_,ZT_=-.365,.190; Tt=np.array([XT_,info['lantai']+.0005,ZT_]); GP=rancang(.0126,'pilum'); JKA,PKA=pegang_kanan([XT_,-.520,ZT_],[0,1,0],GP,NZ,NL,sa)
for n in[n for n in JL if n.startswith('pilum')]: m=JL[n]; JL[n]=(m[0]+Tt,)+tuple(m[1:])
# scutum: digenggam pada pegangan mendatar di balik umbo, lengan kiri turun
GS=rancang(.0130,'pegangan perisai'); RS,TE,HW,HH=.360,.0060,.325,.500; zt=float(np.sqrt((RS-TE)**2-.0555**2)-RS)-.0125
MJ={**JL,**MANEKIN}; BJ={**BB,**BOBOT_M}; brg=np.concatenate([titik_permukaan(m[0],m[2],.009) for n,m in JL.items() if n.startswith(('pugio','gladius','sabuk','lingkar','dada','apron','pilum','celana','caligae','kabuto'))])
def masuk(L):
    zi=np.sqrt(np.maximum((RS-TE)**2-L[:,0]**2,0))-RS; rd=np.hypot(L[:,0],L[:,1]); k=(np.abs(L[:,0])<HW+.004)&(np.abs(L[:,1])<HH+.004); d=np.where(k&(L[:,2]<zi+.10),L[:,2]-zi+.0035,-1); hb=.057*np.sqrt(np.clip(1-(rd/.057)**2.4,0,1)); return np.where(rd<.055,np.where(k,L[:,2]-hb,-1),d)
def titik(KI): return np.concatenate([posekan(n,MJ[n],KI,BJ[n])[0] for n in('manekin','tangan','tunik__wol_tunik')]+[m for m in(posekan(n,MJ[n],KI,BJ[n])[0] for n in JL if n.startswith('bahu') and n in BJ)]+[brg])
gps=[[x,y,z] for x in(.34,.37) for y in(-.70,-.73) for z in(.14,.17)]
KI,Rm,Tm,El,gp,po=cari_pegangan(PRS,masuk,GS,titik,gps,[[-.6,0,1.],[-.6,.1,1.]],[[.5,-1,-.5],[.3,-1,-.8],[.8,-1,-.3]],[.0035,0,zt-.002],(-1,0,0),hadap=64,tegak=8.)
for n,m in PRS.items(): JL[n]=(m[0]@Rm.T+Tm,m[1]@Rm.T)+tuple(m[2:])
JKI=pegang_kiri(KI,El,gp,po,Rm[:,2],GS,NZ,NS,sk)
for n,p_ in [(n,posekan(n,MJ[n],KI,BJ[n])[0]) for n in MJ if n in BJ]+[(n,titik_permukaan(m[0],m[2],.009)) for n,m in JL.items() if n not in BJ and n not in PRS]:
    d_=masuk((p_-Tm)@Rm); (d_>0).any() and print('  tembus',n,int((d_>0).sum()),'mm',round(d_.max()*1000,1),((p_-Tm)@Rm)[d_.argmax()].round(3))
print({g_:sum(len(m[2]) for n,m in JL.items() if n.startswith(g_)) for g_ in sorted({n.split('__')[0].split('_')[0] for n in JL})})
for n in list(JL):
    if BH[n.split('__')[1]]['jenis']!='ubin': JL[n]=tuple(JL[n][:3])
if 'cepat' in sys.argv: sys.exit()
ekspor('legiuner',JL|JX,BB|BX,HT,[JKA,JKI],{},batas=290000)
