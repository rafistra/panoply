# menyatukan semua bagian, menaruh perisai rotan di tangan kiri dan pedang di tangan kanan, menyusun gerak, menulis model.json
from toolkit import *
pi=np.pi; JL={}
for f in('kain.npy','sabuk.npy','kepala.npy'): JL|=muat(f)
PRS,PD=muat('perisai.npy'),muat('pedang.npy'); BB={}
for n in JL:
    if n.startswith('baju'): BB[n]=bagi_badan(JL[n],seperti_kulit(JL[n]))
sk,sa=siaga(15,8); NZ,NS,NL=3.,5.,6.
JX,BX=badan_terpisah(lambda c,l:(c[:,1]<-.20)&(c[:,1]>-1.45)&(l&(c[:,1]>-.700)|~l&(np.abs(c[:,0])<.30)))
turun=[0,-.15,-.03]; HT=dict(kabuto_tali=(1,[0,-.14,.06],0,1),kabuto_samping=(1,[0,-.14,.06],0,1),kabuto_leher=(2,turun,0,1),kabuto_telinga=(3,[0,.13,0],0,1),kabuto_muka=(4,[0,.01,.13],0,1),kabuto_mangkuk=(5,[0,.085,0],0,1),kabuto_dalam=(6,[0,-.02,0],0,1))
# pedang
GP=rancang(.0136,'pedang'); GT=np.array([-.400,-.520,.265]); AR=u_(np.array([-.22,.90,.36])); MT=np.array([-.45,0,.9]); MT=u_(MT-AR*(MT@AR)); RT_=np.stack([MT,AR,np.cross(MT,AR)],1); JKA,PKA=pegang_kanan(GT,AR,GP,NZ,NL,sa,mata=MT)
for n,m in PD.items(): JL[n]=(np.asarray(m[0])@RT_.T+GT,np.asarray(m[1])@RT_.T,m[2])
# perisai: tangan menggenggam palang, lengan bawah menyeberangi sisi belakang
RP,HP=.440,.250; zf=lambda r:HP*(.5+.5*np.cos(pi*np.clip(np.asarray(r,float)/RP,0,1)**.92)); ZG=.034; GS=rancang(.0122,'palang perisai')
def masuk(L):
    x,y,z=L[:,0],L[:,1],L[:,2]; r=np.hypot(x,y); k=(r<RP+.014)&(z<.45); return np.where(k,z-zf(r)+np.where((np.abs(x)<.014)&(np.abs(y)>.07)&(r<.32),.022+zf(r)-.05,.0150),-1)
brg=np.concatenate([titik_permukaan(m[0],m[2],.012) for n,m in JL.items() if n in('baju__kain_harimau','celana__kain_harimau','sepatu__kain_harimau','sabuk__kain_sabuk','kabuto_samping__kain_harimau')]+[titik_permukaan(JX['manekin'][0],JX['manekin'][2],.02)]); brg=brg[((np.abs(brg[:,0])<.19)|(brg[:,1]<-.70)|(brg[:,1]>-.2))&(brg[:,1]>-1.6)]
def titik(KI): return np.concatenate([posekan(n,JL[n],KI,BB[n])[0][::4] for n in('baju__kain_harimau','baju__kain_putih')]+[brg])
gps=[[x,y,z] for x in(.18,.22,.26,.30,.34) for y in(-.52,-.56,-.60,-.64) for z in(.30,.34,.38,.42)]
def nilai(g_,R_,T_,K_): R,T=dunia(K_); i=ix['siku_ki']; e=(R[i]@(P['elbow']-pos[i])+T[i]-T_)@R_; return 30*max(0,-.10-e[2])+9*max(0,.30-T_[0])+40*max(0,T_[1]+.56)      # lengan bawah sejajar dengan bidang perisai, badan tetap terlihat
KI,Rm,Tm,El,gp,po=cari_pegangan(PRS,masuk,GS,titik,gps,[[0,1,0],[.12,1,0],[.25,1,0],[-.12,1,0],[0,1,.15],[.15,1,.15]],[[.6,-1,-.6],[.4,-1,-.9],[1,-1,-.5],[1.,-.5,-.2],[1.,-.7,.1]],[0,0,ZG],(0,1,0),hadap=40,tegak=2.,nilai=nilai)
for n,m in PRS.items(): JL[n]=(np.asarray(m[0])@Rm.T+Tm,np.asarray(m[1])@Rm.T)+tuple(m[2:])
JKI=pegang_kiri(KI,El,gp,po,Rm[:,2],GS,NZ,NS,sk)
# dua gelang rotan di sekeliling lengan bawah, ujungnya masuk ke dinding dalam perisai
setg(GS); R_,T_=dunia(KI); ih,ie=ix['tangan_ki'],ix['siku_ki']; W0=R_[ih]@(P['hand']-pos[ih])+T_[ih]; E0=R_[ie]@(P['elbow']-pos[ie])+T_[ie]; wl,el=(W0-Tm)@Rm,(E0-Tm)@Rm; print('pergelangan',wl.round(3),'siku',el.round(3)); v=np.concatenate([posekan(n,JL[n],KI,BB[n])[0] for n in('baju__kain_harimau','baju__kain_putih')]); v=(v[v[:,0]>.05]-Tm)@Rm; K=Kaku(); axl=u_(el-wl); Ll=np.linalg.norm(el-wl)
for fr in(.26,.66):
    c=wl+axl*Ll*fr; d=v-c; q=np.abs(d@axl)<.022; rd=d[q]-np.outer(d[q]@axl,axl); rd=rd[np.linalg.norm(rd,axis=1)<.085]; fz=u_(np.array([0,0,1.])-axl*axl[2]); sd=np.cross(axl,fz); c=c+(rd.max(0)+rd.min(0))/2; rs,rz=np.abs(rd@sd).max()+.010,np.abs(rd@fz).max()+.010; an=np.linspace(pi,2*pi,15); G=c+np.outer(np.cos(an)*rs,sd)+np.outer(np.sin(an)*rz,fz); uj=[]
    for s_,g in((0,G[0]),(1,G[-1])):
        t=np.linspace(0,.30,120); w=g+np.outer(t,[0,0,1.]); dl=w[:,2]-(zf(np.hypot(w[:,0],w[:,1]))-.012); i=int(np.argmax(dl>0)) if (dl>0).any() else len(t)-1; uj.append(w[i]+[0,0,.003])
    q=np.vstack([uj[0],(uj[0]+G[0])/2,G,(uj[1]+G[-1])/2,uj[1]]); print('gelang',fr,'ujung r',[round(float(np.hypot(*x[:2])),3) for x in uj])
    for dx in(-.0042,.0042): K.pipa('perisai__rotan_gelang',q+axl*dx,.0046,ns=8)
    for x in uj: w=np.linspace(0,2*pi,13)[:-1]; K.pipa('perisai__rotan_gelang',x-[0,0,.008]+np.outer(np.cos(w),axl)*.0120+np.outer(np.sin(w),sd)*.0080,.0026,True,ns=5)
for n,m in K.hasil().items(): JL[n]=(np.asarray(m[0])@Rm.T+Tm,np.asarray(m[1])@Rm.T,m[2])
al=np.concatenate([JL[n][0] for n in PRS]); print('perisai y',al[:,1].min().round(3),al[:,1].max().round(3))
t=cKDTree(np.concatenate([titik_permukaan(JL[n][0],JL[n][2],.004) for n in JL if n.startswith('perisai')]))
for n in JL:
    if not n.startswith('perisai'): q=posekan(n,JL[n],{**KI,**PKA},BB[n])[0] if n in BB else JL[n][0]; e=t.query(q)[0].min(); e<.014 and print('  perisai dekat',n,round(e*1000,1))
t=cKDTree(np.concatenate([titik_permukaan(JL[n][0],JL[n][2],.004) for n in PD]))
for n in JL:
    if n not in PD: q=posekan(n,JL[n],{**KI,**PKA},BB[n])[0] if n in BB else JL[n][0]; e=t.query(q)[0].min(); e<.014 and print('  pedang dekat',n,round(e*1000,1))
print({g_:sum(len(m[2]) for n,m in JL.items() if n.startswith(g_+'_')) for g_ in sorted({n.split('__')[0].split('_')[0] for n in JL})},sum(len(m[2]) for m in JL.values()))
ekspor('harimau',JL|JX,BB|BX,HT,[JKA,JKI],{},batas=290000)
