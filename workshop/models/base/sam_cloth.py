# lapisan lunak samurai: hitatare, eboshi, suneate, sepatu, kote  -> sam_kain.npy
R_=open('skeleton.py').read(); A_=R_[:R_.index("# ---- sarung tangan rantai")]
exec(A_)
import time; T1=time.time()
lapis={}; body=trimesh.Trimesh(v,Fb,process=False); aw=wa[Fb].mean(1)>.5
g=Grid([-.47,yF-.04,-.40],[.47,.16,.40],.004); X,Y,Z=g.X,g.Y,g.Z
d0=bertanda(g,body); eA=tapis(g,body,aw,d0); eT=tapis(g,body,~aw,d0); dl=d0<0; dA=np.where(dl&(eA<eT),d0,eA); dT=np.where(dl&(eT<=eA),d0,eT)
rng=np.random.default_rng(3); no=N.zoom(rng.standard_normal(tuple(a//6+2 for a in g.n)).astype(np.float32),6,order=1)[tuple(slice(0,a) for a in g.n)]; no=g.S(no,.03); no/=no.std(); ang=np.arctan2(X,Z+.01)
bump=lambda y,a,b,h1=.05,h2=.05:ss((y-a)/h1)*ss((b-y)/h2)
# ---- hitatare zirah: jaket dan celana, dikumpulkan di bawah lutut ----
kk=np.minimum(g.S(g.tutup(dT,.030,.006),.006),dT+.004)
sis=np.arctan2(np.abs(X)-J['knee'][0],Z-J['knee'][2])
gem=.052*bump(Y,yK-.10,yH+.02,.075,.22)            # celana menggembung sampai bawah lutut
kaki=kk-.0095-gem*(1+.10*no)-bump(Y,yK-.10,yH,.05,.10)*(.0060*np.sin(sis*9+.8*no)+.0025*np.sin(sis*19+no)); kaki=np.maximum(g.S(kaki,.004),.0035-np.abs(X)+.02*ss((Y-(yC-.02))/.05))
bdn=g.S(g.tutup(np.maximum(dT,Y+.126*k),.060,.004,2,True),.010)-.0125-.010*bump(Y,yW-.02,-.20,.06,.10)*(1+.3*np.sin(ang*9+no)); bdn=np.maximum(bdn,yH-.02-Y); bdn=np.maximum(bdn,.036*ss((-.40*k-Y)/.08)-eA)
lg=g.S(dA,.004)-.0125-.0035*(1+np.sin(Y*85+1.3*no)); hj=np.maximum(*[(sg*X-J['hand'][0])*fdir[0]+(Y-J['hand'][1])*fdir[1]+(Z-J['hand'][2])*fdir[2]+.010 for sg in(1,-1)]); lg=np.maximum(lg,hj)
hit=g.S(np.minimum(np.minimum(bdn,kaki),lg),.004); hit=np.minimum(hit,np.minimum(np.minimum(bdn,kaki),lg)+.002).astype(np.float32)
# kerah V: kiri menutup kanan
yv=-.335; ve=np.maximum((np.abs(X)-(.004+.40*(Y-yv)))*.93,-Z-.01); ve=np.where(Y<yv,.05,ve); lep=np.maximum(Y+.128,-(ve)*1.)   # daerah dibuang: ve<0
kerah_blk=Y-(-.112*k-.10*np.clip(Z,-.08,.05)); buang=np.maximum(-ve,kerah_blk); bawah=(yA+.030)-Y
sh=mx(hit,-(hit+.0085),buang,bawah); jala(g,'hitatare__kain',sh,24000)
jala(g,'hitatare__kerah',mx(hit-.0022,-(hit+.0060),buang-.0015,np.minimum(ve-.026,-kerah_blk-.020),np.where(Y<yv-.03,.05,-1.)),4000)
jala(g,'hitatare__tali',np.minimum(mx(hit-.0040,-(hit-.0005),np.abs(Y-(yW-.012))-.014,.02-eA),mx(hit-.0034,-(hit-.0002),np.abs(Y-(yK-.092))-.0040)),3500)
# ---- sepatu bulu ----
fk=np.minimum(g.S(g.tutup(dT,.035,.005),.008),dT+.001); sp=fk-.0125-.0014*no; ats=Y-(yA+.050+.10*np.clip(-Z-.03,0,.06)); jala(g,'sepatu__bulu',mx(sp,-(sp+.0095),ats),7000)
jala(g,'sepatu__kulit',np.minimum(mx(sp-.0030,-(sp+.0010),np.abs(ats+.006)-.0055),mx(sp-.0022,-(sp+.004),Y-(yF+.004))),3000)
# ---- suneate: tiga pelat besi berpernis di depan tulang kering ----
s0=np.where(X>0,1.,-1.); tk=(Y-J['ankle'][1])/(J['knee'][1]-J['ankle'][1]); ax_=lambda i:J['ankle'][i]+(J['knee'][i]-J['ankle'][i])*tk; ph=np.arctan2(np.abs(X)-ax_(0),Z-ax_(2)+.006)
al=np.minimum(kk,fk)-.0165; al=g.S(al,.006)
btb=(yA+.045)-Y; bta=Y-(yK-.062+.030*np.cos(np.clip(ph,-1.6,1.6))); sam=(np.abs(ph)-1.95)*.05; rg=np.minimum(np.abs(ph-.62),np.abs(ph+.62))*.05; tep=mx(btb,bta,sam)
jala(g,'suneate__besi',mx(al-.0048,-(al-.0018),tep,.0016-rg),7000); jala(g,'suneate__emas',mx(al-.0062,-(al-.0010),tep-.0012,-(tep+.0036)),4200)
tl=np.minimum(np.abs(Y-(yA+.095)),np.abs(Y-(yK-.105)))-.0050; jala(g,'suneate__tali',mx(al-.0062,-(al-.0030),tl),3000)
jala(g,'suneate__kain',mx(al-.0016,-(al+.0016),btb-.006,bta-.006,(np.abs(ph)-2.45)*.05),4500)
np.savez_compressed('sam_medan.npz',hit=hit,lo=g.lo,h=g.h)
kepala_hit=hit
# ---- eboshi (topi lunak) dan ikat kepala ----
h=.003; g2=Grid([-.16,-.14,-.20],[.16,.24,.18],h); X2,Y2,Z2=g2.X,g2.Y,g2.Z; e0=bertanda(g2,body); dh=np.minimum(g2.S(g2.tutup(np.maximum(e0,-.02-Y2),.05,.004,1),.004),np.maximum(e0,-.02-Y2)+.002)
gb_=np.sqrt((X2/.070)**2+((Y2-.105)/.050)**2+((Z2+.050)/.085)**2)*.06-.06; n2=g2.S(rng.standard_normal(g2.n).astype(np.float32),.016); n2/=n2.std()
eb=dh-.0070; kk_=.03; hh=np.clip(.5+.5*(gb_-eb)/kk_,0,1); eb=gb_*(1-hh)+eb*hh-kk_*hh*(1-hh)-.0010*n2; bt=(.040-.26*np.clip(.06-Z2,0,.16))-Y2
jala(g2,'eboshi__sutra',mx(eb,-(eb+.0045),bt),6000); jala(g2,'eboshi__putih',mx(eb-.0022,-(eb-.0001),np.abs(bt+.013)-.0095),3000)
# ---- kote kiri, lalu dicerminkan ----
hw=BW[:,[i for i,n in enumerate(nama) if n.endswith('_ki') and n[:4] in('tang','jari','hast','siku','leng')]].sum(1); hv=v[b][hw[b]>.5]; gk=Grid(hv.min(0)-.05,hv.max(0)+.05,.003); fc=v[Fb]; sel=((fc.max(1)>gk.lo-.02)&(fc.min(1)<hv.max(0)+.07)).all(1)&(hw[Fb].max(1)>.02); da=bertanda(gk,trimesh.Trimesh(v,Fb[sel],process=False)); X,Y,Z=gk.X,gk.Y,gk.Z
S0,E0,H0=P['shoulder'],P['elbow'],P['hand']; f1=u(E0-S0); f2=u(H0-E0); L1,L2=np.linalg.norm(E0-S0),np.linalg.norm(H0-E0); pro=lambda c,n:(X-c[0])*n[0]+(Y-c[1])*n[1]+(Z-c[2])*n[2]
sU,sF=pro(S0,f1)/L1,pro(E0,f2)/L2; o1=u(np.array([1,0,0.])-f1*f1[0]); q1=np.cross(f1,o1); o2=u(-telap-f2*(-telap@f2)); q2=np.cross(f2,o2); pU=np.arctan2(pro(S0,q1),pro(S0,o1)); pF=np.arctan2(pro(E0,q2),pro(E0,o2)); rF=np.sqrt(pro(E0,q2)**2+pro(E0,o2)**2); rU=np.sqrt(pro(S0,q1)**2+pro(S0,o1)**2)
ar=np.minimum(gk.S(gk.tutup(da,.016,.004,2),.005),da+.003); n3=gk.S(rng.standard_normal(gk.n).astype(np.float32),.02); n3/=n3.std()
kt=ar-.0220-.0010*n3+.0125*ss((sF-.90)/.14); fing=(X-P['finger-3-1'][0])*maju[0]+(Y-P['finger-3-1'][1])*maju[1]+(Z-P['finger-3-1'][2])*maju[2]
tlp=pro(P['hand']*.45+P['finger-3-1']*.55,telap); mjx=pro(P['hand'],maju)
kn=mx(kt,-(kt+.0040),.10-sU,np.where(sF>.97,np.maximum(tlp-.004,mjx-.075),-1.)); jala(gk,'kote__kain',kn,9000)
rr=lambda a,b_,r:np.sqrt(np.maximum(a+r,0)**2+np.maximum(b_+r,0)**2)+np.minimum(np.maximum(a+r,b_+r),0)-r
pl_f=rr(np.abs(sF-.53)*L2-.40*L2,(np.abs(pF)-1.15)*.045,.012); pl_f=np.maximum(pl_f,.0016-np.minimum(np.abs(pF-.40),np.abs(pF+.40))*.045); pl_f=np.where(rF<.09,pl_f,.05)
pl_u=rr(np.abs(sU-.62)*L1-.21*L1,(np.abs(pU)-.85)*.055,.016); pl_u=np.maximum(pl_u,.0016-np.abs(np.abs(sU-.62)*L1-.07*L1)); pl_u=np.where(rU<.10,pl_u,.05)
ec=E0+o1*.03; de=np.sqrt(pro(E0,f1)**2+(np.where(np.abs(pU)<1.5,pU,3)*.05)**2)-.030; de=np.where(np.abs(sU-1)<.25,de,.05)
pch=P['hand']*.40+P['finger-3-1']*.60; dt=(np.sqrt((pro(pch,maju)/.054)**2+(pro(pch,lebar)/.047)**2)-1)*.047; dt=np.maximum(dt,pro(pch,telap)+.004)
sh_=lambda a,b_:np.maximum(kt-b_,-(kt-a)); puk=.0022*np.exp(-((np.abs(pF)-0)/.12)**2)
jala(gk,'kote__besi',mn(mx(sh_(.0002,.0036),pl_f),mx(sh_(.0002,.0036),pl_u),mx(kt-.0036-.006*np.clip(1-((de+.030)/.030)**2,0,1),-(kt-.0002),de),mx(sh_(.0002,.0038),dt)),9000)
ri=lambda f:np.maximum(f-.0010,-(f+.0026)); luar_f=rr(np.abs(sF-.53)*L2-.40*L2,(np.abs(pF)-1.15)*.045,.012); luar_f=np.where(rF<.09,luar_f,.05); luar_u=rr(np.abs(sU-.62)*L1-.21*L1,(np.abs(pU)-.85)*.055,.016); luar_u=np.where(rU<.10,luar_u,.05)
jala(gk,'kote__emas',mn(mx(sh_(.0002,.0050),ri(luar_f)),mx(sh_(.0002,.0050),ri(luar_u)),mx(sh_(.0002,.0050),ri(dt)),mx(sh_(.0002,.0050),ri(de))),7000)
jala(gk,'kote__tali',mn(mx(sh_(-.001,.0042),np.abs(sF-.97)*L2-.0040),mx(sh_(-.001,.0042),np.abs(sU-.16)*L1-.0045)),2600)
for n in[n for n in lapis if n.startswith('kote')]:
    a,nn,f=lapis[n]; lapis[n]=(np.concatenate([a,a*mir]),np.concatenate([nn,nn*mir]),np.concatenate([f,f[:,::-1]+len(a)]))
np.save('sam_kain.npy',np.array(lapis,dtype=object),allow_pickle=True); print('detik',round(time.time()-T1))
