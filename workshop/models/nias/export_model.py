# menyatukan semua bagian, menaruh perisai di tangan kiri dan tombak di tangan kanan, menyusun gerak, menulis model.json
from toolkit import *
from materials import B as BH
import modelkit as _bk
JL={}
for f in('kain.npy','rompi.npy','kepala.npy','bawaan.npy'): JL|=muat(f)
PRS,TBK=muat('perisai.npy'),muat('tombak.npy'); BB={}
for n in JL:
    if n.startswith('jaket'): BB[n]=bagi_badan(JL[n],seperti_kulit(JL[n]))
BB['gelang__kerang']=kaku(JL['gelang__kerang'],tangan_ka=.5,hasta_ka=.5) if 'hasta_ka' in ix else kaku(JL['gelang__kerang'],tangan_ka=1.)
sk,sa=siaga(18,8); NZ,NS,NL=2.,8.,9.
JX,BX=badan_terpisah(lambda c,l:(c[:,1]<-.17)&(c[:,1]>-.655)&np.where(l,c[:,1]>-.700,(np.abs(c[:,0])<.21)&((c[:,2]<-.02)|(np.abs(c[:,0])>.125))))
HT=dict(kabuto_batang=(1,[0,.03,-.16],0,1),kabuto_sisi=(2,[0,.04,.12],0,1),kabuto_tanduk=(3,[0,-.01,.20],0,1),kabuto_pohon=(4,[0,.15,.10],0,1),kabuto_mahkota=(5,[0,0,.08],0,1),kabuto_mangkuk=(6,[0,.08,0],0,1),kabuto_dalam=(7,[0,-.02,0],0,1))
q=np.load(SINI+'luar_atas.npz'); lo_,h_=q['lo'],float(q['h']); Fb=np.minimum(q['bdn'],.2)-.030; _bk.at=lambda p:sampel(Fb,lo_,h_,p)
# tombak berdiri tegak di kanan pemakai, pangkalnya di lantai
XT,ZT=-.400,.215; TT=np.array([XT,info['lantai']+.0005,ZT]); GP=rancang(.0120,'tombak toho'); JKA,PKA=pegang_kanan([XT,-.420,ZT],[0,1,0],GP,NZ,NL,sa)
for n,m in TBK.items(): JL[n]=(m[0]+TT,m[1],m[2])
def cek(nm,PS,s):
    pj={n:posekan(n,JL[n],PS,BB[n])[0] for n in BB}; k=(lambda p:p[p[:,0]*s>0]); r=muat('rompi.npy'); T_=cKDTree(np.concatenate([titik_permukaan(m[0],m[2],.004) for m in r.values()]))
    for n in('jaket__kain_hitam','jaket__pinggir'): p=k(pj[n]); p=p[np.abs(p[:,0])>.20]; print('  ',nm,n,'ke rompi mm',round(T_.query(p)[0].min()*1000,1))
    # lengan yang menembus rompi: titik lengan di sisi dalam lembar bahu
    return pj
cek('kanan akhir',PKA,-1); cek('siaga',{**sk,**sa},1)
# perisai digenggam di balik umbo
GS=rancang(.0108,'pegangan perisai'); MJ={**JL,**MANEKIN}; BJ={**BB,**BOBOT_M}
YA,YB,HW,TB=.385,-.425,.143,.0075; yc=(YA+YB)/2; hl=(YA-YB)/2; lebar=lambda y:np.maximum(HW*np.clip(1-np.abs((y-yc)/hl)**2.5,0,1)**.80,.0125)
def masuk(L): x,y,z=L[:,0],L[:,1],L[:,2]; r=np.hypot(x,y); k=(y<.484)&(y>-.767)&(np.abs(x)<lebar(np.clip(y,YB,YA))+.004); b=-.020*np.clip(np.abs(x)/HW,0,1)**2-TB-.002; b=np.where(r<.050,-.004+.046*np.sqrt(np.clip(1-(r/.050)**2,0,1)),b); return np.where(k&(z<.14),z-b,-1)
brg=np.concatenate([titik_permukaan(m[0],m[2],.010) for n,m in JL.items() if n.startswith(('rompi','cawat','pedang','jimat','gigi','tengkuk','kumis','kabuto_batang','kalabubu'))]+[titik_permukaan(JX['manekin'][0],JX['manekin'][2],.02)])
brg=brg[(brg[:,1]>-1.5)]
def titik(KI): return np.concatenate([posekan(n,MJ[n],KI,BJ[n])[0][::2] for n in('jaket__kain_hitam','jaket__pinggir')]+[brg])
gps=[[x,y,z] for x in(.30,.34,.38) for y in(-.46,-.51,-.56) for z in(.27,.31)]
KI,Rm,Tm,El,gp,po=cari_pegangan(PRS,masuk,GS,titik,gps,[[0,1,0],[.10,1,0],[0,1,.12]],[[.6,-1,-.6],[.4,-1,-.9],[1,-1,-.5]],[0,0,-.050],(0,1,0),hadap=34,tegak=7.)
for n,m in PRS.items(): JL[n]=(m[0]@Rm.T+Tm,m[1]@Rm.T)+tuple(m[2:])
JKI=pegang_kiri(KI,El,gp,po,Rm[:,2],GS,NZ,NS,sk); cek('kiri akhir',KI,1)
for n,p_ in [(n,posekan(n,MJ[n],KI,BJ[n])[0]) for n in MJ if n in BJ]+[(n,titik_permukaan(m[0],m[2],.009)) for n,m in JL.items() if n not in BJ and n not in PRS and n not in TBK]:
    d_=masuk((p_-Tm)@Rm); (d_>0).any() and print('  tembus',n,int((d_>0).sum()),'mm',round(d_.max()*1000,1),((p_-Tm)@Rm)[d_.argmax()].round(3))
al=np.concatenate([JL[n][0] for n in PRS]); print('perisai y',al[:,1].min().round(3),al[:,1].max().round(3),'lantai',info['lantai'])
print({g_:sum(len(m[2]) for n,m in JL.items() if n.startswith(g_)) for g_ in sorted({n.split('__')[0].split('_')[0] for n in JL})},sum(len(m[2]) for m in JL.values()))
for n in list(JL):
    if not n.endswith(('__kayu','__tenun','__pinggir')): JL[n]=tuple(JL[n][:3])
if 'cepat' in sys.argv: sys.exit()
ekspor('nias',JL|JX,BB|BX,HT,[JKA,JKI],{},batas=290000)
