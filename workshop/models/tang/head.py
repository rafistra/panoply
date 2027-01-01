# helm patung Zheng Rentai: kubah emas, pita merah lebar bertepi gelap, bilah depan yang turun menjadi pelindung hidung pendek, tirai leher panjang sampai bahu, kerah berhias -> kepala.npy
from toolkit import *
K=Kaku(); M=Mangkuk(np.array([0,.14,.30,.46,.62,.76,.87,.95,1.]),np.array([0,.030,.064,.098,.128,.152,.169,.178,.181]),np.array([1.,1.0,.975,.915,.800,.640,.455,.265,.060]),YR=.030,ZC=.002,AX=.1060,AF=.1235,AB=.1230); print('kepala ke helm mm',M.jarak_kepala()); a=np.linspace(0,2*np.pi,77); pi=np.pi
K.lembar('kabuto_kubah__emas_helm',M,a,np.linspace(.40,1,20),0.,.0016,M.luar); K.lembar('kabuto_pita__kulit_helm',M,a,np.linspace(0,.47,14),.0022,.0018,M.luar)
for s,r in((.47,.0040),(.008,.0046)): K.pipa('kabuto_pita__tepi_gelap',M(a[:-1],s,.0036),r,True,ns=7)
# bilah tegak di depan dan belakang, dengan lis emas
for t0 in(0,pi): 
    K.lembar('kabuto_pita__tepi_gelap',lambda u,s,t0=t0:M(t0+u*.095,s),np.linspace(-1,1,5),np.linspace(.0,.47,9),.0040,.0014,M.luar)
    for e in(1,-1): s=np.linspace(.01,.465,14); K.pipa('kabuto_pita__emas',M(t0+e*.095,s,.0050),.0016,ns=6)
# tepi bawah depan: dua lengkung alis yang bertemu di pangkal hidung
T=np.linspace(-1.25,1.25,61); alis=.0060+.0200*np.exp(-(T/.17)**2)-.0120*np.sin(np.pi*np.clip((np.abs(T)-.12)/1.1,0,1))
def Al(t,v): t,v=np.broadcast_arrays(np.asarray(t,float),np.asarray(v,float)); d=np.interp(t,T,alis)*v; p=M(t,.02*(1-v)+0*t,.0030); return p-np.stack([0*d,d,-.10*d],-1)
K.lembar('kabuto_dahi__emas',Al,T,np.linspace(0,1,7),0.,.0018,M.luar); K.pipa('kabuto_dahi__tepi_gelap',Al(T,1.)+u_(M.luar(Al(T,1.)))*.0010,.0026,ns=6)
for t in np.linspace(.35,pi-.02,7):
    for sg in((1,-1) if t<3 else (1,)): p=M(np.array([sg*t]),np.array([.10]),.0044); paku(K,'kabuto_pita__emas',p,u_(M.luar(p)),.0042,.0024)
# lapisan dalam
K.lembar('kabuto_dalam__kapas',M,np.linspace(0,2*pi,61),np.linspace(.02,1,18),-.0054,.0042,M.luar)
# ================= tirai leher dari kulit: terbuka di wajah, turun sampai bahu =================
q=np.load(SINI+'luar_zirah.npz'); zr=np.minimum(q['zr'],.2); lo,h=q['lo'],float(q['h']); KZ=Kulit(zr,lo,h); dT=np.load(SINI+'medan.npz')['dT']; KT=Kulit(dT,np.array([-.47,yF-.04,-.40]),.004); A0=W(56); LT=.222
def Tr(t,v):      # v 0 tepi helm .. 1 ujung bawah
    t,v=np.broadcast_arrays(np.asarray(t,float),np.asarray(v,float)); d=np.minimum(t-A0,2*pi-A0-t); y=(.006-LT*v+.030*v*np.abs(np.sin(2.5*(t-pi)))**4); k=np.clip(-y/.20,0,1); az=np.where(np.cos(t)>0,M.AF,M.AB)-.0040; fl=-.016*np.sin(pi*np.clip(k/.72,0,1))*(.6+.4*np.abs(np.sin(t)))+.040*np.clip((k-.55)/.45,0,1)**1.6; t2=t+np.where(t<pi,-1,1)*.16*k; P_=np.stack([(M.AX-.0040+fl)*np.sin(t2),M.YR+y,M.ZC+(az+fl)*np.cos(t2)],-1); return P_
us=np.linspace(A0,2*pi-A0,73); vs=np.linspace(0,1,20); G=Tr(us[:,None],vs[None]); nr=u_((G-np.array([0,0,M.ZC]))*[1,0,1])
for _ in range(30):      # dorong keluar dari leher, kerah, dan zirah
    for KK,j in((KZ,.0095),(KT,.0060)): d=KK.at(G); G=G+KK.n(G)*np.maximum(j-d,0)[...,None]*.7
    G[:,2:]=.6*G[:,2:]+.4*N.gaussian_filter(G,(1.5,1.,0),mode='nearest')[:,2:]
F_=dari_tabel(us,vs,G); N_=arah_luar(F_,lambda Q:(Q-[0,0,M.ZC])*[1,0,1]+[0,.02,0],.01,.01); relief_(K,'kabuto_tirai__kulit_tirai',F_,N_,us,vs,0.,.0028)
g=np.concatenate([F_(0*vs+us[0],vs),F_(us,0*us+1)[1:],F_(0*vs+us[-1],vs[::-1])[1:]]); K.pipa('kabuto_tirai__tepi_gelap',N.gaussian_filter1d(g+np.concatenate([N_(0*vs+us[0],vs),N_(us,0*us+1)[1:],N_(0*vs+us[-1],vs[::-1])[1:]])*.0014,.8,axis=0,mode='nearest'),.0036,ns=7)
for v in(.30,.55,.80): K.pipa('kabuto_tirai__emas',di_permukaan(F_,N_,us[2:-2],v,.0030),.0013,ns=5)
# ================= kerah berhias: pita lebar di atas zirah badan, mengikuti garis leher, dengan dua ikal di depan =================
KC=Kaku(); g=np.load(SINI+'leher.npy'); g=Cs(np.arange(len(g)+1),np.concatenate([g,g[:1]]),bc_type='periodic')(np.linspace(0,len(g),97)) if len(g)>8 else g; c0=g[:-1].mean(0); al=np.arctan2(g[:,0]-c0[0],g[:,2]-c0[2]); D=u_((g-c0)*[1,0,1]); LB=.040+.014*np.exp(-(al/.42)**2); vs2=np.linspace(0,1,8); Q=g[:,None]-D[:,None]*.002+D[:,None]*(LB[:,None]*vs2)[...,None]-np.array([0,1.,0])*(.35*LB[:,None]*vs2)[...,None]
Q=KZ.tempel(Q.reshape(-1,3),.0050,4).reshape(Q.shape); Q=.4*Q+.6*N.gaussian_filter(Q,(2,1,0),mode=('wrap','nearest','nearest')); i_=np.arange(97)*1.; FK=dari_tabel(i_,vs2,Q); nK=KZ.n(Q.reshape(-1,3)).reshape(Q.shape); NK=dari_tabel(i_,vs2,nK); relief_(KC,'kerah__kain_kerah',FK,NK,i_,vs2,0.,.0026)
for v,r in((1.,.0030),(0.,.0036)): KC.pipa('kerah__emas',N.gaussian_filter1d(di_permukaan(FK,NK,i_[:-1],v,.0018),1.,axis=0,mode='wrap'),r,True,ns=7)
mid=int(np.argmin(np.abs(al))); w=np.linspace(0,1,34)
for sg in(1,-1):      # dua ikal yang melingkar ke luar di pangkal leher
    q=.0145*(1-.80*w); t=w*3.3*pi; pc=FK(np.array(mid*1.),np.array(.62)); x=pc+[sg*.0185,0,0]; L_=np.stack([x[0]-sg*q*np.cos(t),x[1]+q*np.sin(t)-.004,0*w+x[2]+.03],1); L_=KZ.tempel(L_,.0098,5); KC.pipa('kerah__emas',L_,.0027*(1-.35*w),ns=6)
for k in range(8,90,9):
    if abs(k-mid)<8 or abs(k-mid)>88: continue
    a_=np.linspace(0,2*pi,33)[:-1]; rb=1+.16*np.cos(6*a_); dx=np.linalg.norm(FK(np.array(k+1.),np.array(.5))-FK(np.array(k*1.),np.array(.5))); KC.pipa('kerah__emas',di_permukaan(FK,NK,k+.0095*rb*np.cos(a_)/dx,.5+.0095*rb*np.sin(a_)/LB[k],.0028),.0013,True,ns=5); p=di_permukaan(FK,NK,np.array([k*1.]),np.array([.5]),.0024); paku(KC,'kerah__emas',p,NK(np.array([k*1.]),np.array([.5])),.0036,.0022)
simpan('kerah.npy',{n:m[:3] for n,m in KC.hasil().items()})
o={n:m[:4] if n.endswith(('kulit_helm','kulit_tirai')) else m[:3] for n,m in K.hasil().items()}; simpan('kepala.npy',o); jumlah(o)
