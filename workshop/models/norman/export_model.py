# pose, gerak, perisai, tombak, dan model.json ksatria Norman.   python3 export_model.py
from helpers import *; import shield as Ps
D={}; [D.update(muat_lapis(f'kain_{x}.npy')) for x in'abcd']; D.update(muat_lapis('kaku.npy')); QL=json.load(open('placement.json')); RS,TS=np.array(QL['R']),np.array(QL['T']); dr=RS[:,1]
g_=Grid((-.47,yF-.04,-.40),(.47,.16,.40),.004); BD=Benda.__new__(Benda); BD.g=g_; BD.d=np.minimum(np.load('/tmp/norman_h_b.npy'),np.load('/tmp/norman_tb.npy')); bengkel.at=lambda p:np.minimum(BD.at(np.asarray(p,float)),.2)
# ---- bobot
BB={}; YB_={'baju__rantai':-.400,'empuk__lapis':-.400}
for n in('kemeja__linen','tunik__wol','empuk__lapis','baju__rantai'): BB[n]=bobot_lengan(n,D[n],YB_.get(n,-.45))
satu=lambda n:np.ones(len(D[n][0]))
BB['tunik__pinggir']=bobot_dari(D['tunik__pinggir'],D['tunik__wol'],BB['tunik__wol'],satu('tunik__pinggir')); BB['baju__pita']=bobot_dari(D['baju__pita'],D['baju__rantai'],BB['baju__rantai'],satu('baju__pita'))
for n in('tudung__rantai','ventail__rantai','ventail__pita','ventail__tali_kulit'): w=np.clip((-.13-D[n][0][:,1])/.05,0,1); Bn=bobot_dari(D[n],D['baju__rantai'],BB['baju__rantai'],w); Bn[:,0]+=1-w; BB[n]=Bn
# ---- genggaman
GP_=rancang(.0128,'pedang'); GS_=rancang(.0146,'tombak'); GT_=rancang(.0085,'tali'); bengkel.setg(GP_); ik_=bengkel.ik
KT=[[-.2,0,1],[-.4,.5,1],[.2,.5,1],[-.3,1,.6],[-1,0,.3],[-1,.4,.3],[-1,-.4,.3],[-.5,-1,.2],[-.5,-.4,.8],[-1,-.6,-.3],[-.3,-1,-.5],[-.6,.8,.4]]
g7=dr*.004; hilt=lambda s:TS-dr*s
K=[ik_('ka',hilt(q)-g7,dr,KT)[0] for q in(0,.11,.22)]+[ik_('ka',[-.12,-.33,.46],[.30,-.10,.80],KT)[0],ik_('ka',[-.345,-.440,.265],[-.14,.92,.36],[-.35,-1,-.45])[0]]; KA=[{**p,**GP_['ka']} for p in K]
RP,TP=pegang('ka',GP_); TP=TP+RP@[0,.004,0]*1.
alf=[]
for i in range(3): RD,TD=dunia(KA[i]); M_=(RD[ix['tangan_ka']]@RP).T@RS; alf.append(float(np.degrees(np.arctan2(M_[0,2],M_[0,0])))); print('putar',round(alf[-1],1),'selisih mm',round(np.linalg.norm(RD[ix['tangan_ka']]@TP+TD[ix['tangan_ka']]-hilt([0,.11,.22][i]))*1000,2),'sumbu',round(float((RD[ix['tangan_ka']]@RP)[:,1]@dr),4))
alf=[(x+360 if x<-90 else x) for x in alf]; alf=alf+[90.,90.]
# ---- tombak: berdiri di alas, digenggam tangan kanan
bengkel.setg(GS_); ALAS=float(info['lantai'])-.007; XT=np.array([-.335,ALAS,.205]); yg=-.400
kS=ik_('ka',[XT[0],yg,XT[2]],[0,1,0],[[-.35,-1,-.45],[-1,-.6,-.4],[-.6,-1,0]])[0]; tS={**kS,**GS_['ka']}; kL=ik_('ka',[XT[0]-.030,yg+.01,XT[2]-.035],[0,1,0],[[-.35,-1,-.45],[-1,-.6,-.4],[-.6,-1,0]])[0]; tL={**kL,**{n:sumbu(Ro.from_matrix(np.asarray(R)).as_rotvec()/max(np.linalg.norm(Ro.from_matrix(np.asarray(R)).as_rotvec()),1e-9),np.degrees(np.linalg.norm(Ro.from_matrix(np.asarray(R)).as_rotvec()))*.45) for n,R in GS_['ka'].items()}}
# ---- lengan kiri merenggang dari gagang pedang
brg=np.concatenate([D[n][0]@RS.T+TS for n in D if n.startswith(('pedang','sarung'))]); kb=cKDTree(brg); LN=('tangan','baju__rantai','baju__pita','tunik__wol','tunik__pinggir'); MJ={**D,**MANEKIN}; BJ={**BB,**BOBOT_M}
def pos_(n,ps): return posekan(n,MJ[n],ps,BJ[n])[0]
samp=lambda L:{'lengan_ki':sumbu([0,0,1],L),'siku_ki':sumbu([0,0,1],-4)}
for LK in range(13,40,2):
    a_=np.concatenate([pos_(n,samp(LK))[(BJ[n][:,0]<.5)&(MJ[n][0][:,0]>0)] for n in LN]); jr=kb.query(a_)[0].min()
    if jr>.016: break
print('renggang kiri',LK,'jarak mm',round(jr*1000)); samping=samp(LK)
# ---- perisai: letak dicari supaya papan lepas dari lengan, dada, dan rok
bengkel.setg(GT_); best=None; GX=-.135
SC=[n for n in('manekin','tangan','baju__rantai','baju__pita','tunik__wol','tunik__pinggir','ventail__pita','hose__wolhose','winingas__lilit','sepatu__kulitsepatu','kabuto_mangkuk__besi','sabuk__tali_kulit','sabuk__besi')]
def calon(gp,kt):
    with contextlib.redirect_stdout(io.StringIO()): pk,El,wr=ik_('ki',gp,[0,1,.05],kt)
    KI={**pk,**GT_['ki']}; R,T=dunia(KI); h=ix['tangan_ki']; gw=R[h]@(GT_['CG']-pos[h])+T[h]; pts=np.concatenate([pos_(n,KI) if n in BJ else MJ[n][0] for n in SC]+[brg]); return KI,El,wr,gw,pts[pts[:,1]>-1.45]
for gp in([.085,-.450,.345],[.045,-.450,.340],[.005,-.450,.330],[.045,-.450,.300]):
    for kt in([.9,-1,-.1],[1,-.45,-.3],[1,-.3,.1]):
        KI,El,wr,gw,pts=calon(gp,kt); fd=u_(wr-El)
        for al in(-24,-16,-8,0,8,16,24):
            for ti in(-4,0,4):
                Xs=-fd*[1,0,1]; Xs=u_(Xs); Xs=sumbu([0,1,0],al)@Xs; Ys=np.array([0,1.,0]); Zs=np.cross(Xs,Ys); Rm=sumbu(Xs,ti); R_=np.stack([Xs,Rm@Ys,Rm@Zs],1); L=(pts-gw)@R_+[GX,0,0]; m=(np.abs(L[:,0])<np.nan_to_num(Ps.leb(L[:,1]))+.008)&(L[:,1]<Ps.YT+.01)&(L[:,1]>Ps.YT-Ps.H_-.01); dg=(L[m,2]-Ps.lk(L[m,0])).max()+Ps.TK+.0065     # jarak titik genggam di belakang muka
                b=abs(dg-.075)*10+abs(np.degrees(np.arctan2(Zs[0],Zs[2]))-28)*.03+abs(ti)*.01+max(0,dg-.12)*30
                if best is None or b<best[0]: best=(b,gp,kt,al,ti,dg,R_,KI,El,wr,gw)
b,gp,kt,al,ti,dg,RSh,KI,El,wr,gw=best; TSh=gw-RSh@np.array([GX,0,float(Ps.lk(GX))-dg]); print('perisai',gp,kt,'putar',al,'miring',ti,'genggam di belakang muka mm',round(dg*1000),'hadap',RSh[:,2].round(2),'atas',round(float((RSh@[0,Ps.YT,0]+TSh)[1]),3),'bawah',round(float((RSh@[0,Ps.YT-Ps.H_,0]+TSh)[1]),3))
lw,le=RSh.T@(wr-TSh),RSh.T@(El-TSh); print('pergelangan',lw.round(3),'siku',le.round(3)); fr=.42; am=lw+(le-lw)*fr; ar=np.concatenate([(pos_(n,KI)-TSh)@RSh for n in('tunik__wol','manekin')]); 
sel=(np.abs(ar[:,0]-am[0])<.014)&(np.linalg.norm(ar[:,1:]-am[1:],axis=1)<.085); d_=ar[sel]-am; ra=float(max(np.percentile(np.abs(d_[:,1]),99),-np.percentile(d_[:,2],1))); am[1]+=float((d_[:,1].max()+d_[:,1].min())/2); print('tali lengan di x',am.round(3),'jari-jari',round(ra,3),'n',sel.sum())
k=Kaku(); Ps.buat(k,float(am[0]),float(am[1]),float(Ps.lk(am[0])-am[2]),ra,GX,0.,dg); Ps.tombak(k); H=k.hasil(); D.update(H); print({n:len(m[2]) for n,m in H.items()})
# ---- gerak
tr=lambda R,T:{'q':quat(R),'p':np.round(np.asarray(T,float),5).tolist()}; a=11
kosong={n:np.eye(3) for n in KA[0]}
RG={'lengan_ka':sumbu([0,0,1],-13),'siku_ka':sumbu([0,0,1],4)}; Rj=[{'t':0,'pose':{}},{'t':4.98,'pose':{}},{'t':5.30,'pose':RG},{'t':10,'pose':RG},{'t':10.25,'pose':tL},{'t':10.42,'pose':tS},{'t':a,'pose':tS},{'t':a+.06,'pose':tL},{'t':a+.30,'pose':KA[0],'lin':1},{'t':a+.42,'pose':KA[1],'lin':1},{'t':a+.54,'pose':KA[2]},{'t':a+.77,'pose':KA[3]},{'t':a+1,'pose':KA[4]}]
Lj=[{'t':0,'pose':{}},{'t':4.98,'pose':{}},{'t':5.30,'pose':samp(13)},{'t':8,'pose':samp(13)},{'t':8.35,'pose':samping},{'t':12,'pose':samping},{'t':12.62,'pose':KI}]
st=lambda d:tr(RS,hilt(d)); pg=lambda i:tr(RP@sumbu([0,1,0],alf[i]),TP)
Bn={'pedang':[{'t':0,**st(0)},{'t':a+.30,**st(0),'lin':1},{'t':a+.42,**st(.11),'lin':1},{'t':a+.54,**st(.22)}]+[{'t':a+x,'tulang':'tangan_ka',**pg(i)} for x,i in((.5401,2),(.77,3),(1,4))],'sarung':[{'t':0,**st(0)}],'perisai':[{'t':0,**tr(RSh,TSh)}],
    'tombak':[{'t':0,**tr(np.eye(3),XT)},{'t':a+.05,**tr(np.eye(3),XT)},{'t':a+.40,**tr(sumbu([0,0,1],10),XT+[-1.5,.10,.25])}]}
# ---- memecah lapisan yang tertutup
def pecah(n,baru,pilih):   # pilih(pusat segitiga, segitiga) -> True untuk bagian yang dipisah
    m=D[n] if n in D else MANEKIN[n]; B=BB[n] if n in BB else BOBOT_M[n]; c=m[0][m[2]].mean(1); kk=pilih(c,m[2]); u1,u2=np.unique(m[2][~kk]),np.unique(m[2][kk]); D[n],D[baru]=potong(m,~kk),potong(m,kk); BB[n],BB[baru]=B[u1],B[u2]; print('pecah',n,(~kk).sum(),kk.sum())
bm=BOBOT_M['manekin']; pecah('manekin','tubuh',lambda c,f:(c[:,1]<-.17)&(c[:,1]>yC-.10)&((np.abs(c[:,0])<.21)|(bm[f].mean(1)[:,1:].sum(1)>.5))&~((np.abs(c[:,0])>.20)&(c[:,1]<-.72)))
br=MANEKIN['braies']; V=br[0]; at_=V[:,1]-(yC-.055+np.clip(np.abs(V[:,0])-.05,0,.12)*.75); D['braies']=potong(br,(at_[br[2]]>-.014).any(1))
s_l=lambda c:np.where(True,(np.stack([np.abs(c[:,0]),c[:,1],c[:,2]],1)-SH)@F1,0)
Bt=BB['tunik__wol']; pecah('tunik__wol','tunikatas__wol',lambda c,f:np.where(Bt[f].mean(1)[:,0]>.5,(c[:,1]>yC-.02)&((c[:,1]<-.215)|(np.abs(c[:,0])>.115)),(s_l(c)<L1_-.03)))
Bt3=BB['baju__rantai']; pecah('baju__rantai','bajuatas__rantai',lambda c,f:np.sqrt(c[:,0]**2+(c[:,1]+.150)**2+(c[:,2]+.015)**2)<.186-.018)
HT={'kabuto_dagu':(1,[0,-.03,.10],0,1),'kabuto_mangkuk':(2,[0,.20,0],0,1),'kabuto_pita':(3,[0,.085,0],0,1),'kabuto_bantal':(4,[0,0,0],0,1)}
np.save('/tmp/norman_gerak.npy',np.array(dict(G=[Rj,Lj],KI=KI,RSh=RSh,TSh=TSh),dtype=object),allow_pickle=True)
ekspor('norman',D,BB,HT,[Rj,Lj],Bn)
