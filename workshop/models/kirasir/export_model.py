"""gabung semua bagian, bobot tulang, pose akhir, ekspor"""
from toolkit import *
import modelkit as bengkel
TM=D+'tmp/'; J_={}; B_={}
hal=lambda m:(np.asarray(m[0]),np.asarray(m[1]),np.asarray(m[2]))
for f in('kain_a','kain_b'): J_.update({n:hal(m) for n,m in np.load(D+f+'.npy',allow_pickle=True).item().items()})
def cer(Z): return {n:tuple(np.concatenate([a,b]) if i!=2 else np.concatenate([a,b+len(m[0])]) for i,(a,b) in enumerate(zip(m[:3],cermin([m])[0][:3]))) for n,m in Z.items()}
def tambah(n,m,B=None):
    m=hal(m)
    if B is not None: B_[n]=np.concatenate([B_[n],B]) if n in B_ else B
    J_[n]=m if n not in J_ else (np.concatenate([J_[n][0],m[0]]),np.concatenate([J_[n][1],m[1]]),np.concatenate([J_[n][2],m[2]+len(J_[n][0])]))
for f in('kaki','taji'):
    for n,m in cer(muat(f)[0]).items(): tambah(n,m)
for q in('gorget','badan','punggung','helm','bayang','pedang','sarung','gantungan','pistol'):
    for n,m in muat(q)[0].items(): tambah(n,m)
for n in[n for n in J_ if n.startswith('pistol__')]: J_['pistolkiri__'+n[8:]]=J_[n]
def tetap(m,**w): B=np.zeros((len(m[0]),nb)); [B.__setitem__((slice(None),ix[a]),x) for a,x in w.items()]; return B
for q,Z in np.load(TM+'lengan_b.npy',allow_pickle=True).item().items():
    bg,sd=q.split('_'); w={'atas':{f'lengan_{sd}':1.},'siku':{f'lengan_{sd}':.5,f'siku_{sd}':.5},'bawah':{f'siku_{sd}':1.}}[bg]
    for n,m in Z.items(): tambah(n,m,tetap(m,**w))
for q,Z in np.load(TM+'bahu_b.npy',allow_pickle=True).item().items():
    bg,sd=q.split('_')
    for n,m in Z.items():
        a=.10+.50*sm((np.abs(m[0][:,0])-.085)/.13) if bg=='utama' else np.full(len(m[0]),{'b1':.70,'b2':.84,'b3':.96}[bg]); a=np.where((np.abs(m[0][:,0])<.085)&(bg=='utama'),0.0+.10*sm((np.abs(m[0][:,0])-.07)/.015),a); tambah(n,m,tetap(m,badan=1-a,**{f'lengan_{sd}':a}))
o,bbt,GL=np.load(TM+'tangan_b.npy',allow_pickle=True)
for q,Z in o.items():
    for n,m in Z.items(): tambah(n,m,bbt[q][n])
g2=cermin([GL])[0]; J_['gauntlet__kulit']=(np.concatenate([GL[0],g2[0]]),np.concatenate([GL[1],g2[1]]),np.concatenate([GL[2],g2[2]+len(GL[0])]))
B_['kemeja__linen']=bobot_untuk('kemeja__linen',J_['kemeja__linen'],'lengan'); B_['jaket__kulit']=bobot_untuk('jaket__kulit',J_['jaket__kulit'],'lengan'); B_['gauntlet__kulit']=bobot_untuk('gauntlet__kulit',J_['gauntlet__kulit'],'tangan')
# ---- pose akhir: pistol kanan tegak, pistol kiri menunjuk ke bawah depan ----
_h=benda([m[:3] for n,m in J_.items() if n.split('__')[0] in('dada','punggung','paha','sarung','jaket') and n not in B_] ,(-.45,-1.25,-.40),(.45,-.15,.32),.005)
let=json.load(open(D+'placement.json')); bengkel.at=lambda p:_h(p)-.014
G=rancang(.0150+.0032,'gagang pistol'); setg(G); gk=G['ka']; gi=G['ki']
def pegangan(sd,titik,laras,atas,kutub):   # laras: arah laras; atas: sisi atas pistol
    b=u_(np.array(laras,float)); t=np.array(atas,float); t=u_(t-b*(t@b)); ph=R_(30); Y=np.cos(ph)*b+np.sin(ph)*t; Zb=np.sin(ph)*b-np.cos(ph)*t; pk,El,wr=ik(sd,np.array(titik,float),Y,kutub,Zb); return {**pk,**G[sd]}
def dunia_benda(sd,pose):
    R,T=pegang(sd,G); Rw,Tw=dunia(pose); h=ix['tangan_'+sd]; Ra=Rw[h]@R; return Ra,Rw[h]@T+Tw[h]
if __name__=='__main__':
    KA=pegangan('ka',[-.318,-.424,.299],[-.035,.977,.209],[.028,.144,-.989],[[-.473,-.81,-.347]])
    KI=pegangan('ki',[.367,-.730,.143],[.131,-.55,.825],[.187,.865,.466],[[.836,.051,-.546]])
    Ra,Ta=dunia_benda('ka',KA); Ri,Ti=dunia_benda('ki',KI); print('laras kanan',(Ra@[0,np.cos(R_(30)),np.sin(R_(30))]).round(2),'kiri',(Ri@[0,np.cos(R_(30)),np.sin(R_(30))]).round(2),Ta.round(3),Ti.round(3))
    def buka(K,g): return {**{n:K[n] for n in K if not n.startswith('jari')},**{n:Ro.from_rotvec(Ro.from_matrix(R).as_rotvec()*.40).as_matrix() for n,R in g.items()}}
    diam=lambda p:{n:np.eye(3) for n in p}; LI={'lengan_ki':sumbu([0,0,1],17)@sumbu([1,0,0],-6),'siku_ki':sumbu([1,0,0],-10)}
    LI0={**diam(KI),**LI}
    gerak=[[{'t':12,'pose':diam(KA)},{'t':12.56,'pose':buka(KA,gk)},{'t':12.86,'pose':buka(KA,gk)},{'t':13,'pose':KA}],[{'t':10.9,'pose':diam(KI)},{'t':11.4,'pose':LI0},{'t':12,'pose':LI0},{'t':12.56,'pose':buka(KI,gi)},{'t':12.86,'pose':buka(KI,gi)},{'t':13,'pose':KI}]]
    qz=lambda R:[round(float(x),5) for x in Ro.from_matrix(R).as_quat()]; pz=lambda p:[round(float(x),5) for x in p]
    benda_={'pistol':[{'t':0,'q':qz(Ra),'p':pz(Ta)}],'pistolkiri':[{'t':0,'q':qz(Ri),'p':pz(Ti)}],'pedang':[{'t':0,'q':pz(let['q']),'p':pz(let['p'])}],'sarung':[{'t':0,'q':pz(let['q']),'p':pz(let['p'])}]}
    TAHAP={'kabuto_kait':(1,[-.10,-.02,.05],0,1),'kabuto_alis':(2,[0,.045,.17],0,1),'kabuto_muka':(3,[0,-.01,.17],0,1),'kabuto_dagu':(4,[0,-.10,.10],0,1),'kabuto_poros':(4,[0,0,0],0,1),'kabuto_batok':(5,[0,.13,-.02],0,1),'kabuto_lapik':(5,[0,0,0],0,1)}
    np.save(TM+'akhir.npy',np.array([J_,B_,KA,KI,G,benda_],dtype=object),allow_pickle=True)
    ekspor('kirasir',J_,B_,TAHAP,gerak,benda_,batas=330000)
    tot={}; [tot.__setitem__(n.split('__')[0],tot.get(n.split('__')[0],0)+len(m[2])) for n,m in J_.items()]; print(tot)
