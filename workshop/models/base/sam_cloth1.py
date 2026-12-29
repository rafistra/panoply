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
kk=np.minimum(g.S(g.tutup(dT,.030,.006,2,True),.006),dT+.004); pj=g.tutup(np.maximum(dT,Y-(yH+.06)),.085,.010,2,True); wq=bump(Y,yC-.14,yH+.02,.08,.05); kk=np.minimum(kk,pj*wq+kk*(1-wq)); kk=g.S(kk,.004); del pj,wq
sis=np.arctan2(np.abs(X)-J['knee'][0],Z-J['knee'][2])
gem=.038*bump(Y,yK-.10,yH+.02,.075,.22)            # celana menggembung sampai bawah lutut
kaki=kk-.0095-gem*(1+.10*no)-bump(Y,yK-.10,yH,.05,.10)*(.0060*np.sin(sis*9+.8*no)+.0025*np.sin(sis*19+no)); kaki=np.maximum(g.S(kaki,.004),.0035-np.abs(X)-.10*ss((Y-(yC-.075))/.03))
bdn=g.S(g.tutup(np.maximum(dT,Y+.106*k),.060,.004,2,True),.010)-.0125-.010*bump(Y,yW-.02,-.18,.06,.10)*(1+.3*np.sin(ang*9+no)); bdn=np.maximum(bdn,yC-.030-Y); bdn=np.maximum(bdn,.036*ss((-.355*k-Y)/.08)-eA)
lg=g.S(dA,.004)-.0125-.0012*(1+np.sin(Y*85+1.3*no)); hj=np.maximum(*[(sg*X-J['hand'][0])*fdir[0]+(Y-J['hand'][1])*fdir[1]+(Z-J['hand'][2])*fdir[2]+.010 for sg in(1,-1)]); lg=np.maximum(lg,hj)
hit=g.S(np.minimum(np.minimum(bdn,kaki),lg),.004); hit=np.minimum(hit,np.minimum(np.minimum(bdn,kaki),lg)+.002).astype(np.float32)
# kerah V: kiri menutup kanan
yv=-.305; ve=np.maximum((np.abs(X)-(.004+.40*(Y-yv)))*.93,-Z-.01); ve=np.where(Y<yv,.05,ve); lep=np.maximum(Y+.106,-(ve)*1.)   # daerah dibuang: ve<0
kerah_blk=Y-(-.094*k-.10*np.clip(Z,-.08,.05)); buang=np.maximum(-ve,kerah_blk); bawah=(yA+.030)-Y
sh=mx(hit,-(hit+.0085),buang,bawah); jala(g,'hitatare__kain',sh,15000)
jala(g,'hitatare__kerah',mx(hit-.0022,-(hit+.0060),buang-.0015,np.minimum(ve-.026,-kerah_blk-.020),np.where(Y<yv-.03,.05,-1.)),2600)
jala(g,'hitatare__tali',np.minimum(mx(hit-.0040,-(hit+.0045),np.abs(Y-(yW-.012))-.014,.02-eA),mx(hit-.0034,-(hit+.0045),np.abs(Y-(yK-.092))-.0040)),2400)
import gc
del eT,dl,dA,sis,gem,kaki,bdn,lg,hj,ve,lep,kerah_blk,buang,bawah,sh; gc.collect()
# ---- sepatu bulu ----
fk=np.minimum(g.S(g.tutup(dT,.055,.006,2,True),.008),dT+.001); sp=fk-.0125-.0014*no; ats=Y-(yA+.050+.10*np.clip(-Z-.03,0,.06)); jala(g,'sepatu__bulu',mx(sp,-(sp+.0095),ats,yF-.006-Y),4600)
jala(g,'sepatu__kulit',np.minimum(mx(sp-.0030,-(sp+.0040),np.abs(ats+.006)-.0055),mx(sp-.0022,-(sp+.012),Y-(yF+.004),yF-.008-Y)),3000)
del sp,ats; gc.collect()
# ---- suneate: tiga pelat besi berpernis di depan tulang kering ----
s0=np.where(X>0,1.,-1.); tk=(Y-J['ankle'][1])/(J['knee'][1]-J['ankle'][1]); ax_=lambda i:J['ankle'][i]+(J['knee'][i]-J['ankle'][i])*tk; ph=np.arctan2(np.abs(X)-ax_(0),Z-ax_(2)+.006)
al=g.S(np.minimum(kk,fk)-.0165,.006).astype(np.float32); ph=ph.astype(np.float32); del tk,kk,fk,dT,eA,d0,s0; gc.collect()
btb=(yA+.045)-Y; bta=Y-(yK-.062+.030*np.cos(np.clip(ph,-1.6,1.6))); sam=(np.abs(ph)-1.95)*.05; btb,bta,sam=[q.astype(np.float32) for q in(btb,bta,sam)]; rg=np.minimum(np.abs(ph-.62),np.abs(ph+.62))*.05; tep=mx(btb,bta,sam)
jala(g,'suneate__besi',mx(al-.0048,-(al+.0020),tep,.0016-rg),4600); jala(g,'suneate__emas',mx(al-.0062,-(al+.0010),tep-.0012,-(tep+.0036)),3400)
tl=np.minimum(np.abs(Y-(yA+.095)),np.abs(Y-(yK-.105)))-.0050; jala(g,'suneate__tali',mx(al-.0068,-(al+.0005),tl),3000)
jala(g,'suneate__kain',mx(al-.0012,-(al+.0050),btb-.006,bta-.006,(np.abs(ph)-2.45)*.05),3000)
np.savez_compressed('sam_medan.npz',hit=hit,lo=g.lo,h=g.h)
np.save('sam_a.npy',np.array(lapis,dtype=object),allow_pickle=True)
