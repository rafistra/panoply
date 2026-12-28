from rangka import *
import senjata as Sj
at=lambda p:N.map_coordinates(sab,((np.asarray(p)-g.lo)/g.h).reshape(-1,3).T,order=1,mode='constant',cval=.2)
CG=PX=PM=None
def setg(G): global CG,PX,PM; CG,PX,PM=G['CG'],G['PX'],G['PM']   # genggaman yang sedang dipakai (tangan kiri, pose diam)
def ik(sd,grip,poros,kutub,mata=None):
    c=[ik1(sd,grip,poros,q,mata) for q in(kutub if isinstance(kutub[0],(list,tuple)) else [kutub])]; b_=min(c,key=lambda x:x[0]); print('  ik',sd,b_[1]); return b_[2:]
def ik1(sd,grip,poros,kutub,mata=None):   # grip: titik genggam; poros: arah kelingking->telunjuk
    m=np.diag([1. if sd=='ki' else -1.,1,1]); S=P['shoulder']@m; a0=(P['elbow']-P['shoulder'])@m; b0=(P['hand']-P['elbow'])@m; L1,L2=np.linalg.norm(a0),np.linalg.norm(b0); lb,mj=m@PX,m@PM; ml=m@maju; off=(CG-P['hand'])@m; poros=u(np.array(poros,float)); grip=np.array(grip,float); best=None
    q0=u(np.cross(poros,[.3,.2,1])); q1=np.cross(poros,q0)
    for fi in np.radians(np.arange(0,360,6)):
        mw=q0*np.cos(fi)+q1*np.sin(fi)
        if mata is not None and abs(mw@u(mata))<.9: continue
        if mata is not None: mw=u(mata)*np.sign(mw@u(mata))
        A=np.stack([lb,mj,np.cross(lb,mj)],1); B=np.stack([poros,mw,np.cross(poros,mw)],1); Rh=B@A.T; wp=grip-Rh@off; dd=wp-S; D=np.linalg.norm(dd); kur=max(0,D-(L1+L2)*.995); D_=min(D,(L1+L2)*.995); x=(L1**2-L2**2+D_**2)/(2*D_); h_=np.sqrt(max(L1**2-x*x,0)); e=u(dd); k=np.array(kutub,float); k=u(k-e*(k@e)); El=S+e*x+k*h_; wr=S+e*D_
        fa=u(wr-El); c=np.degrees(np.arccos(np.clip(fa@(Rh@ml),-1,1))); R1=putarke(a0,El-S); R2=putarke(R1@b0,wr-El)@R1; pr=lambda y:u(y-fa*(y@fa)); l,t=pr(R2@lb),pr(poros); tw=np.degrees(np.arctan2(np.cross(l,t)@fa,l@t)); sm=np.concatenate([S+(El-S)*np.array([.6,.8,1.])[:,None],El+(wr-El)*np.array([.3,.6,.9])[:,None]]); tb_=np.maximum(0,.058-at(sm)).sum(); bi=c+max(0,abs(tw)-50)*.7+kur*1500+tb_*900
        if best is None or bi<best[0]: best=(bi,c,tw,kur,El,wr,R1,R2,Rh)
    bi,c,tw,kur,El,wr,R1,R2,Rh=best; s3=sumbu(b0,tw/3); loc=R1.T@R2@s3; return bi,f'tekuk {c:.0f} puntir {tw:.0f} kurang {kur*1000:.0f}mm masuk {tb_*1000:.0f} siku {El.round(2)}',{f'lengan_{sd}':R1,f'siku_{sd}':loc,f'hasta_{sd}':s3,f'tangan_{sd}':(R1@loc@s3).T@Rh},El,wr
# ---- pedang di sarungnya ----
Q=json.load(open('sarung.json')); A0,dr,Zv=[np.array(Q[q]) for q in('mulut','arah','luar')]; RS=np.stack([np.cross(dr,Zv),dr,Zv],1); TS=A0-dr*(Sj.YB+.004)
# sabuk pedang: dari lilitan atas, memutari pinggul, turun ke lilitan bawah di belakang
def sabuk():
    w=.0315; tepi=RS[:,0]*np.sign(RS[2,0]); a,b_=A0+dr*Sj.LIL[0]+tepi*w,A0+dr*Sj.LIL[1]-tepi*w; az=lambda p:np.arctan2(p[0],p[2]+.01); t0,t1=az(a),az(b_)-2*np.pi; q=np.linspace(0,1,150); th=t0+(t1-t0)*q
    pk=-.604; e=lambda x:x*x*(3-2*x); y=np.where(q<.42,a[1]+(pk-a[1])*e(np.clip(q/.42,0,1)),pk+(b_[1]-pk)*e(np.clip((q-.42)/.58,0,1))); r=np.arange(.44,.05,-.0008); o=[]
    for h_,y_ in zip(th,y): d=np.array([np.sin(h_),0,np.cos(h_)]); f=at(np.array([0,y_,-.01])+r[:,None]*d); x_=r[np.where(f<-.0040)[0][0]]; o.append(x_+.0052+(.0042 if abs(x_*np.sin(h_)-.024)<.022 and np.cos(h_)>0 else 0))
    o=np.maximum(N.gaussian_filter1d(np.array(o),2.5),np.array(o)-.0015); p=np.stack([o*np.sin(th),y,-.01+o*np.cos(th)],1); k=np.clip(1-np.arange(150)/9,0,1)[:,None]; k=k*k*(3-2*k); p=p*(1-k)+(a+(p-p[0]))*k; k=k[::-1]; p=p*(1-k)+(b_+(p-p[-1]))*k; print('  sabuk ke sarung mm',np.linalg.norm(p[0]-a)*1000,np.linalg.norm(p[-1]-b_)*1000)
    mi=[]
    for dy in(-.012,.012):
        m_=[]
        for h_,y_ in zip(th,p[:,1]): d=np.array([np.sin(h_),0,np.cos(h_)]); f=at(np.array([0,y_+dy,-.01])+r[:,None]*d); m_.append(r[np.where(f<-.0040)[0][0]])
        mi.append(N.gaussian_filter1d(np.array(m_),3))
    k=np.clip((mi[1]-mi[0])/.024,-.9,.9); lb=np.stack([k*np.sin(th),np.ones(150),k*np.cos(th)],1); return Sj.pita(p,lb,.0030,.0130)
lapis_['sabuk_pedang']=sabuk()
hilt=lambda s_:TS-dr*s_
exec(open('genggaman.py').read()); GP_=rancang(.0195,'pedang'); GT_=rancang(.0130,'tali'); gk=GP_['ka']; gi=GT_['ki']; setg(GP_)
LK=15
def lk_samping():
    m=sumbu([0,0,1],LK)@sumbu([0,1,0],0); return {'lengan_ki':m,'siku_ki':sumbu([0,0,1],-3)}
for LK in range(11,32,2):   # renggangkan lengan sampai bebas dari sarung
    samping=lk_samping(); a_=np.concatenate([kulitkan(n,samping)[0][(bobot[n][:,0]<.5)&(lapis_[n][0][:,0]>0)] for n in('sarung_tangan','baju_rantai')]); q_=(a_-A0)@RS; k_=(np.abs(q_[:,0])<.036)&(q_[:,1]>-.02)&(q_[:,1]<.76)
    if not k_.any() or q_[k_][:,2].min()>.017: break
print('renggang lengan kiri',LK)
# tangan kanan: poros genggaman = arah bilah
K=[]
KT=[[-.2,0,1],[-.4,.5,1],[.2,.5,1],[-.3,1,.6],[-1,0,.3],[-1,.4,.3],[-1,-.4,.3],[-.5,-1,.2],[-.5,-.4,.8],[-1,-.6,-.3],[-.3,-1,-.5],[-.6,.8,.4]]
K.append((ik('ka',hilt(0)-dr*.007,dr,KT)[0],RS))
K.append((ik('ka',hilt(.11)-dr*.007,dr,KT)[0],None))
K.append((ik('ka',hilt(.22)-dr*.007,dr,KT)[0],None))
K.append((ik('ka',[-.10,-.325,.47],[.35,-.20,.75],KT)[0],None))
K.append((ik('ka',[-.335,-.440,.255],[-.10,.93,.36],[-.35,-1,-.45])[0],None))
KA=[{**k,**gk} for k,_ in K]
# pedang relatif terhadap tulang tangan kanan: sumbu Y = bilah, X = arah maju tangan (mata pedang ke depan)
mk=np.diag(mir); lb,mj=mk@PX,mk@PM; Zr=np.cross(mj,lb); RP_=np.stack([mj,lb,Zr],1); TP=mir*(CG+PX*.007)-pos[ix['tangan_ka']]
# ---- perisai ----
setg(GT_); pk,El,wr=ik('ki',[.045,-.450,.325],[0,1,.05],[.75,-1,-.1]); KI={**pk,**gi}; R,T=dunia(KI); h_=ix['tangan_ki']; gw=R[h_]@(CG-pos[h_])+T[h_]; fd_=u(wr-El); Xs=-fd_; Ys=np.array([0,1.,0]); Ys=u(Ys-Xs*(Ys@Xs)); Zs=np.cross(Xs,Ys); print('  hadap perisai',Zs.round(2),'telapak',(R[h_]@telap).round(2))
mid=(wr+El)/2; RSh=np.stack([Xs,Ys,Zs],1); lok=RSh.T@(gw-wr); print('  genggam thd pergelangan di ruang perisai',lok.round(3))
# pusat lengan bawah berada 82 mm di belakang muka perisai; genggaman di x=-0.135
TSh=gw-RSh@np.array([-.165,0,0]); d_=RSh.T@(wr-TSh); TSh=TSh+RSh@np.array([0,d_[1]*.5,d_[2]+.112]); lg=RSh.T@(gw-TSh); print('  genggam lokal',lg.round(3),'siku lokal',(RSh.T@(El-TSh)).round(3)); Sj.TG=float(-lg[2]+Sj.lengP(-.165)-.012)
hs=ix['hasta_ki']; Rrel=R[hs].T@RSh; Trel=R[hs].T@(TSh-T[hs])
AKHIR={**KI,**KA[-1]}
a_=np.concatenate([kulitkan(n,samping)[0][(bobot[n][:,0]<.5)&(lapis_[n][0][:,0]>0)] for n in('sarung_tangan','baju_rantai')]); q_=(a_-A0)@RS; w_=np.abs(q_)-[.034,0,.012]; w_[:,1]=np.maximum(-q_[:,1]-.02,q_[:,1]-.76); k_=(np.abs(q_[:,0])<.036)&(q_[:,1]>-.02)&(q_[:,1]<.76); print('sisi dalam tangan dari poros sarung mm',q_[k_][:,2].min()*1000); print('jarak lengan kiri ke sarung mm',np.sqrt((np.maximum(w_,0)**2).sum(1)).min()*1000)
