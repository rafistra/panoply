# tudung harimau: topi kulit sebentuk tengkorak dengan muka harimau di dahi dan dua telinga, kain penutup tengkuk dan telinga yang diikat di bawah dagu -> kepala.npy
from toolkit import *
K=Kaku(); pi=np.pi; TL=.64; s=np.linspace(0,1,15); H=.112; M=Mangkuk(s,H*np.sin(s*pi/2)**1.02,np.cos(s*pi/2)**.86*1.+.0,YR=.030,ZC=.000,AX=.0930,AF=.1110,AB=.1120); print('kepala ke topi mm',M.jarak_kepala()); KH='kain_harimau'; a=np.linspace(0,2*pi,73); sv=np.linspace(0,.985,26)
def uv_(v): r=np.hypot(v[:,0],v[:,2]); el=np.arctan2(v[:,1]-M.YR,r); t=np.where(v[:,1]>M.YR,M.YR+.125*el,v[:,1]); return np.stack([.02+.96*np.abs(np.arctan2(v[:,0],v[:,2]))/pi,-t/TL+.03],1)
K.lembar('kabuto_mangkuk__'+KH,M,a,sv,0.,.0026,M.luar); K.pipa('kabuto_mangkuk__kain_tepi',M(a[:-1],.004,.0024),.0034,True,ns=7); K.lembar('kabuto_dalam__kain_dalam',M,np.linspace(0,2*pi,41),np.linspace(.01,.97,12),-.0042,.0026,M.luar)
g=np.array([M(t,.985) for t in np.linspace(0,2*pi,13)[:-1]]); K.bola('kabuto_mangkuk__kain_tepi',g.mean(0)+[0,.0022,0],.0085,(1,.55,1),1)
# muka di dahi
BU=W(62); S0,S1=.01,.80; Fm=lambda u,v:M(-BU+2*BU*np.asarray(u,float),S1+(S0-S1)*np.asarray(v,float),.0026); gs=lambda u,v,cu,cv,su,sv_:np.exp(-((u-cu)/su)**2-((v-cv)/sv_)**2)
tg=lambda u,v:.0016+.0150*gs(u,v,.5,.84,.060,.11)+.0045*(gs(u,v,.70,.655,.060,.075)+gs(u,v,.30,.655,.060,.075))+.0060*(gs(u,v,.705,.455,.085,.050)+gs(u,v,.295,.455,.085,.050))+.0085*(gs(u,v,.575,.94,.060,.060)+gs(u,v,.425,.94,.060,.060))
relief_(K,'kabuto_muka__kulit_muka',Fm,arah_luar(Fm,M.luar,.004,.004),np.linspace(0,1,53),np.linspace(0,1,37),tg,.0018)
p=lambda u,v,o=.002:di_permukaan(Fm,arah_luar(Fm,M.luar,.004,.004),u,v,tg(np.asarray(u,float),np.asarray(v,float))+o); t=np.linspace(0,1,40); K.pipa('kabuto_muka__kain_tepi',np.concatenate([p(0*t,t),p(t,0*t+1)[1:],p(0*t+1,1-t)[1:],p(1-t,0*t)[1:-1]])-0,.0026,True,ns=6)
# telinga kecil
for sg in(1,-1):
    c=M(np.array([sg*W(56)]),np.array([.60]))[0]; up=u_(M.luar(c)*[1,1.,.6]+[0,.10,0]); ke_=u_(np.cross(up,[sg*.35,0,1.])); dp=np.cross(ke_,up); dp=dp*np.sign(dp[2]); wd,ht=.0270,.0460
    def E(u,v): u,v=np.broadcast_arrays(np.asarray(u,float),np.asarray(v,float)); w=wd*np.clip(1-np.clip(v,0,1)**2.4,0,1)**.55*(1-.10*v); return c-up*.008+up[None]*(ht*v)[...,None]+ke_*(w*u)[...,None]+dp*(.010*(1-v)**2-.012*(1-u**2)*(1-.55*v)+.004)[...,None]
    Ne=arah_luar(E,lambda Q,dp=dp:0*Q+dp,.03,.01); relief_(K,'kabuto_telinga__'+KH,E,Ne,np.linspace(-1,1,13),np.linspace(0,.985,13),-.0030,.0044,uv=False); Ei=lambda u,v:E(.72*np.asarray(u),.10+.72*np.asarray(v)); relief_(K,'kabuto_telinga__kain_putih',Ei,Ne,np.linspace(-1,1,9),np.linspace(0,1,9),.0012,.0016,uv=False)
    v=np.linspace(0,1,24); v=np.r_[v[:-1]**.7*.985,.985]; q=np.concatenate([E(-1.,v),E(1.,v[::-1])]); K.pipa('kabuto_telinga__kain_tepi',q,.0028,ns=6)
# kain tengkuk dan telinga sampai bahu, menutup rapat ke dagu
q=np.load(SINI+'luar_atas.npz'); KZ=Kulit(np.minimum(q['jk'],.2),q['lo'],float(q['h'])); A0=W(56); LT=.232; F_,N_=tirai_bahu(M,A0,LT,KZ,jarak=.0070,pinggang=.022,mekar=.046,jl=.0055)
def tirai(t0,t1,v1,o,nu,nv,nm): relief_(K,nm+'__'+KH,F_,N_,np.linspace(t0,t1,nu),np.linspace(.0,v1,nv),o,.0034,uv=False); g=np.concatenate([di_permukaan(F_,N_,np.linspace(t0,t1,nu),0*np.ones(nu),o+.0017),di_permukaan(F_,N_,0*np.ones(nv)+t1,np.linspace(0,v1,nv),o+.0017)[1:],di_permukaan(F_,N_,np.linspace(t1,t0,nu),0*np.ones(nu)+v1,o+.0017)[1:],di_permukaan(F_,N_,0*np.ones(nv)+t0,np.linspace(v1,0,nv),o+.0017)[1:-1]]); tepi_pipa(K,nm+'__kain_tepi',g,.0030,halus=.6)
tirai(W(112),W(248),.985,.0,41,20,'kabuto_leher')
for sg in(1,-1): tirai(np.mod(sg*W(57),2*pi),np.mod(sg*W(120),2*pi),.90,.0046,21,20,'kabuto_samping')
KT=Kulit(np.load(SINI+'medan.npz')['dT'],np.array([-.47,yF-.04,-.40]),.004); e1=di_permukaan(F_,N_,np.array([W(59)]),np.array([.60]),.010)[0]; pt=np.array([e1,[.058,-.104,.066],[.030,-.126,.084],[0,-.132,.092]]); pt=np.vstack([pt,(pt*[-1,1,1])[::-1][1:]]); c=Cs(np.arange(7),pt)(np.linspace(0,6,50)); c[5:-5]=KT.tempel(c[5:-5],.0034,4); c=N.gaussian_filter1d(c,1.5,axis=0,mode='nearest'); K.pipa('kabuto_tali__kain_tepi',c,.0032,ns=6); p0=c[25]; K.bola('kabuto_tali__kain_tepi',p0+[0,-.002,.003],.0070,(1.2,1,.9),1)
for sg in(1,-1): K.pipa('kabuto_tali__kain_tepi',np.array([p0+[0,-.002,.004],p0+[sg*.008,-.018,.010],p0+[sg*.011,-.040,.010]]),.0026,ns=5)
o={}
for n,m in K.hasil().items(): v=np.asarray(m[0]); o[n]=(v,m[1],m[2],uv_(v)) if n.endswith(KH) else (m[:4] if n.endswith('kulit_muka') else m[:3])
simpan('kepala.npy',o); jumlah(o)
