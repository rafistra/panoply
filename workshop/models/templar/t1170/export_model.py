# pose tombak dan perisai panjang (cara mencari letak sama dengan paket norman), lalu model.json.  python3 export_model.py [gerak]
import sys; sys.path[:0]=['/home/claude/zirah/bengkel/templar','/home/claude/zirah/bengkel/templar/t1170']; from common import *; import modelkit as bengkel, io, contextlib; import shield11 as P1; Ps=P1.Ps
D_=D0+'t1170/'; J,ht=np.load(D_+'kaku.npy',allow_pickle=True); P_,B=pinjam({n:k for n,k in NAMA.items() if not n.startswith('perisai')}); D={**P_,**J}; a_,b_=lengan_ke_tangan(); D.update(a_); B.update(b_)
for n in('gambeson__lapis','topi__lapis','celana__rantai'): D[n]=licin(D[n][:3],60,.6); B.pop(n,None)
BB={n:bobot_untuk(n,m,B[n]) for n,m in D.items() if n in B}; BB['gambeson__lapis']=bobot_untuk('gambeson__lapis',D['gambeson__lapis'],'lengan')
for n in('jubahlengan__wol','jubahlengan__lipit'): 
    ms=[D['baju__rantai'],D['mitten__rantai']]; Bs=np.concatenate([BB['baju__rantai'],BB['mitten__rantai']]); ps_=np.concatenate([m[0] for m in ms]); d_,i_=cKDTree(ps_).query(D[n][0],k=12); w_=1/(d_+.004)**2; w_/=w_.sum(1,keepdims=True); BB[n]=(Bs[i_]*w_[...,None]).sum(1); A_=sp.coo_matrix((np.ones(len(D[n][2])*3),(D[n][2].ravel(),np.roll(D[n][2],-1,1).ravel())),shape=(len(D[n][0]),)*2).tocsr(); A_=((A_+A_.T)>0).astype(float); g_=np.maximum(np.asarray(A_.sum(1)).ravel(),1)[:,None]
    for _ in range(6): BB[n]=.5*BB[n]+.5*(A_@BB[n])/g_
GS_=rancang(.0205,'tombak'); GT_=rancang(.0150,'tali'); ik_=lambda *a:bengkel.ik(*a); u3=lambda v:np.asarray(v,float)
bengkel.setg(GS_); bengkel.at=lambda p:np.full(np.asarray(p).reshape(-1,3).shape[0],.2)
ALAS=float(info['lantai'])-.007; XT=np.array([-.345,ALAS,.215]); yg=-.400; KTT=[[-.35,-1,-.45],[-1,-.6,-.4],[-.6,-1,0]]
kS=ik_('ka',[XT[0],yg,XT[2]],[0,1,0],KTT)[0]; tS={**kS,**GS_['ka']}; rv=lambda R:Ro.from_matrix(np.asarray(R)).as_rotvec(); kL=ik_('ka',[XT[0]-.030,yg+.01,XT[2]-.035],[0,1,0],KTT)[0]; tL={**kL,**{n:Ro.from_rotvec(rv(R)*.45).as_matrix() for n,R in GS_['ka'].items()}}
sr=lama()[3]['sarung']; Rs=Ro.from_quat(sr['q']); MJ={**D,**MANEKIN,**a_}; 
def pos_(n,ps): return posekan(n,MJ[n],ps,BB[n])[0]
brg=np.concatenate([Rs.apply(np.asarray(D[n][0]))+np.array(sr['p']) for n in D if n.startswith(('pedang__','sarung__'))])
K=lama()[3]['pose']; samping={n:Ro.from_quat(q).as_matrix() for n,q in K['samping'].items()}
bengkel.setg(GT_); best=None; GX=-.130; SC=['manekin','tangan','baju__rantai','mitten__rantai','jubahlengan__wol','jubah__wol','jubah__sabuk','celana__rantai','kabuto_pita__baja','kabuto_hidung__baja']
def calon(gp,kt):
    with contextlib.redirect_stdout(io.StringIO()): pk,El,wr=ik_('ki',gp,[0,1,.05],kt)
    KI={**pk,**GT_['ki']}; R,T=dunia(KI); h=ix['tangan_ki']; gw=R[h]@(GT_['CG']-pos[h])+T[h]; pts=np.concatenate([pos_(n,KI) if n in BB else MJ[n][0] for n in SC]+[brg]); return KI,El,wr,gw,pts[pts[:,1]>-1.50]
sumbu=globals()['sumbu']
for gp in([.085,-.450,.360],[.045,-.450,.355],[.005,-.450,.345],[.045,-.450,.320]):
    for kt in([.9,-1,-.1],[1,-.45,-.3],[1,-.3,.1]):
        KI,El,wr,gw,pts=calon(gp,kt); fd=u_(wr-El)
        for al in(-24,-16,-8,0,8,16,24):
            for ti in(-4,0,4):
                Xs=u_(-fd*[1,0,1]); Xs=sumbu([0,1,0],al)@Xs; Ys=np.array([0,1.,0]); Zs=np.cross(Xs,Ys); Rm=sumbu(Xs,ti); R_=np.stack([Xs,Rm@Ys,Rm@Zs],1); L=(pts-gw)@R_+[GX,0,0]; m=(np.abs(L[:,0])<np.nan_to_num(Ps.leb(L[:,1]))+.008)&(L[:,1]<Ps.YT+.01)&(L[:,1]>Ps.YT-Ps.H_-.01); dg=(L[m,2]-Ps.lk(L[m,0])).max()+Ps.TK+.0065
                b=abs(dg-.080)*10+abs(np.degrees(np.arctan2(Zs[0],Zs[2]))-28)*.03+abs(ti)*.01+max(0,dg-.13)*30
                if best is None or b<best[0]: best=(b,gp,kt,al,ti,dg,R_,KI,El,wr,gw)
b,gp,kt,al,ti,dg,RSh,KI,El,wr,gw=best; TSh=gw-RSh@np.array([GX,0,float(Ps.lk(GX))-dg]); print('perisai',gp,kt,'putar',al,'miring',ti,'genggam di belakang muka mm',round(dg*1000),'hadap',RSh[:,2].round(2),'atas',round(float((RSh@[0,Ps.YT,0]+TSh)[1]),3),'bawah',round(float((RSh@[0,Ps.YT-Ps.H_,0]+TSh)[1]),3))
lw,le=RSh.T@(wr-TSh),RSh.T@(El-TSh); am=lw+(le-lw)*.42; ar=np.concatenate([(pos_(n,KI)-TSh)@RSh for n in('jubahlengan__wol','baju__rantai')]); sel=(np.abs(ar[:,0]-am[0])<.014)&(np.linalg.norm(ar[:,1:]-am[1:],axis=1)<.095); d_=ar[sel]-am; ra=float(max(np.percentile(np.abs(d_[:,1]),99),-np.percentile(d_[:,2],1))); am[1]+=float((d_[:,1].max()+d_[:,1].min())/2); print('tali lengan',am.round(3),'jari-jari',round(ra,3),sel.sum())
k=Kaku(); P1.buat(k,float(am[0]),float(am[1]),float(Ps.lk(am[0])-am[2]),ra,GX,0.,dg); Ps.tombak(k,2.55); H=k.hasil(); D.update(H)
D['pedang__bilah']=D['pedang__bilah']
tr=lambda R,T:{'q':quat(R),'p':np.round(np.asarray(T,float),5).tolist()}; nol={n:np.eye(3) for n in {**tS,**KI}}
Rj=[{'t':0,'pose':{}},{'t':9,'pose':{}},{'t':9.42,'pose':tL},{'t':9.66,'pose':tS},{'t':11,'pose':tS}]; Lj=[{'t':0,'pose':{}},{'t':7,'pose':{}},{'t':7.62,'pose':samping},{'t':10,'pose':samping},{'t':10.62,'pose':KI}]; G=[Rj,Lj]; np.save(D_+'gerak.npy',np.array([G,0],dtype=object),allow_pickle=True)
st={'q':sr['q'],'p':sr['p']}; Bn={'pedang':[{'t':0,**st}],'sarung':[{'t':0,**st}],'tombak':[{'t':0,**tr(np.eye(3),XT)}],'perisai':[{'t':0,**tr(RSh,TSh)}]}
# rantai lengan dan tepi tudung yang tertutup jubah dipisah, supaya tidak mengintip di sambungan lengan
def pecah(n,baru,pilih):
    m=D[n]; k=pilih(m[0][m[2]].mean(1)); 
    for nm,kk in((n,~k),(baru,k)): u=np.unique(m[2][kk]); D[nm]=(m[0][u],m[1][u],np.searchsorted(u,m[2][kk])); BB[nm]=B0[n][u] if n in B0 else None
    [BB.pop(q) for q in(n,baru) if BB[q] is None]
B0=dict(BB); pecah('baju__rantai','bajulengan__rantai',lambda c:(np.abs(c[:,0])>np.where(c[:,1]<-.27,.100,.125))&(c[:,1]>-.66)&~((c[:,1]<-.45)&(np.abs(c[:,0])<.195))); pecah('tudung__rantai','tudungbahu__rantai',lambda c:(np.abs(c[:,0])>.118)&(c[:,1]<-.12))
q_=[D['bajulengan__rantai'],D['tudungbahu__rantai']]; bw_=[BB['bajulengan__rantai'],BB.get('tudungbahu__rantai',None)]; bw_=[b if b is not None else np.eye(nb)[np.zeros(len(m[0]),int)] for b,m in zip(bw_,q_)]
D['jubahisi__wol']=(np.concatenate([m[0]-m[1]*.0012 for m in q_]),np.concatenate([m[1] for m in q_]),np.concatenate([q_[0][2],q_[1][2]+len(q_[0][0])]),None,np.full((sum(len(m[0]) for m in q_),3),.90)); BB['jubahisi__wol']=np.concatenate(bw_)   # lapisan kain di dalam lengan, terlihat hanya lewat celah ketiak
ekspor('templar1170',D,BB,ht,G,Bn)
