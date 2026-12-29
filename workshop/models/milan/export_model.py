"""gabung semua bagian, bobot tulang, pose akhir, ekspor"""
from toolkit import *
import modelkit as bengkel
from materials import BAHAN
J_={}; 
for f in('kain_a','kain_b'): J_.update(np.load(D+f+'.npy',allow_pickle=True).item())
hal=lambda m:(np.asarray(m[0]),np.asarray(m[1]),np.asarray(m[2]))
J_={n:hal(m) for n,m in J_.items()}; B_={}
def cer(Z): return {n:tuple(np.concatenate([a,b]) if i!=2 else np.concatenate([a,b+len(m[0])]) for i,(a,b) in enumerate(zip(m[:3],cermin([m])[0][:3]))) for n,m in Z.items()}
def tambah(n,m,B=None):
    m=hal(m)
    if B is not None: B_[n]=np.concatenate([B_[n],B]) if n in B_ else B
    J_[n]=m if n not in J_ else (np.concatenate([J_[n][0],m[0]]),np.concatenate([J_[n][1],m[1]]),np.concatenate([J_[n][2],m[2]+len(J_[n][0])]))
for n,m in cer(muat('kaki')[0]).items(): tambah(n,m)
for q in('badan','helm','kapak'):
    for n,m in muat(q)[0].items(): tambah(n,m)
def tetap(m,**w): B=np.zeros((len(m[0]),nb)); [B.__setitem__((slice(None),ix[a]),x) for a,x in w.items()]; return B
for q,Z in np.load('/tmp/milan/lengan_b.npy',allow_pickle=True).item().items():
    bg,sd=q.split('_'); w={'atas':{f'lengan_{sd}':1.},'siku':{f'lengan_{sd}':.5,f'siku_{sd}':.5},'bawah':{f'siku_{sd}':1.}}[bg]
    for n,m in Z.items(): tambah(n,m,tetap(m,**w))
for q,Z in np.load('/tmp/milan/bahu_b.npy',allow_pickle=True).item().items():
    bg,sd=q.split('_')
    for n,m in Z.items():
        a=.10+.50*sm((np.abs(m[0][:,0])-.085)/.13) if bg=='utama' else np.full(len(m[0]),{'b1':.70,'b2':.84,'b3':.96}[bg]); a=np.where((np.abs(m[0][:,0])<.085)&(bg=='utama'),0.0+.10*sm((np.abs(m[0][:,0])-.07)/.015),a); tambah(n,m,tetap(m,badan=1-a,**{f'lengan_{sd}':a}))
o,bbt,GL=np.load('/tmp/milan/tangan_b.npy',allow_pickle=True)
for q,Z in o.items():
    for n,m in Z.items(): tambah(n,m,bbt[q][n])
g2=cermin([GL])[0]; J_['gauntlet__kulit']=(np.concatenate([GL[0],g2[0]]),np.concatenate([GL[1],g2[1]]),np.concatenate([GL[2],g2[2]+len(GL[0])]))
for n in('doblet__fustian','doblet__rantai'): B_[n]=bobot_untuk(n,J_[n],'lengan')
# kerah rantai dan rok tidak bergerak; sarung tangan mengikuti kulit
B_['gauntlet__kulit']=bobot_untuk('gauntlet__kulit',J_['gauntlet__kulit'],'tangan')
# ---- pose ----
Bd=benda([J_['dada__baja']],(-.45,-1.1,-.30),(.45,-.15,.30)); bengkel.at=lambda p:Bd(p)-.012
G=rancang(.0148*1.06+.0032,'gagang kapak'); setg(G); gk=G['ka']
XG=np.array([-.300,-.520,.280]); PZ=u_(np.array([0,1.,.10])); pk,El,wr=ik('ka',XG,PZ,[[-1,-.2,-.6],[-.6,-.6,-.8],[-1,-.6,-.2],[-.3,-1,-.6]]); KA={**pk,**gk}
buka={n:Ro.from_matrix(R).as_rotvec()*.42 for n,R in gk.items()}; KB={**pk,**{n:Ro.from_rotvec(r).as_matrix() for n,r in buka.items()}}
LI={'lengan_ki':sumbu([0,0,1],7)@sumbu([1,0,0],-3),'siku_ki':sumbu([1,0,0],-6)}; ap=np.cross(maju,telap)
for i in range(2,6):
    for q_ in(1,2,3): LI[f'jari{i}{q_}_ki']=sumbu(ap,(8,12,8)[q_-1])
Rw,Tw=dunia(KA); h=ix['tangan_ka']; mr=np.diag(mir); gc=Rw[h]@((CG_:=G['CG'])@mr-pos[h])+Tw[h]; print('pusat genggam',gc.round(4),'sasaran',XG)
sud=np.degrees(np.arctan2(.55,1)); Rk=Ro.from_euler('x',np.degrees(np.arctan2(PZ[2],PZ[1])),degrees=True)*Ro.from_euler('y',-28,degrees=True); qk=[round(float(x),5) for x in Rk.as_quat()]; pk_=[round(float(x),5) for x in XG]
diam=lambda p:{n:np.eye(3) for n in p}
gerak=[[{'t':12,'pose':diam(KA)},{'t':12.56,'pose':KB},{'t':12.88,'pose':KB},{'t':13,'pose':KA}],[{'t':12,'pose':diam(LI)},{'t':12.6,'pose':LI}]]
benda_={'kapak':[{'t':0,'q':qk,'p':pk_}]}
if __name__=='__main__':
    TAHAP={'kabuto_wrapper':(1,[0,-.03,.17],0,1),'kabuto_rondel':(2,[0,-.01,-.12],0,1),'kabuto_visor':(3,[0,.03,.17],0,1),'kabuto_pipiki':(4,[.13,-.02,0],0,1),'kabuto_pipika':(4,[-.13,-.02,0],0,1),'kabuto_batok':(5,[0,.13,0],0,1),'kabuto_lapik':(5,[0,.0,0],0,1)}
    # pelat yang menghadap ke bawah memantulkan lantai biru: warna titiknya dibuat netral supaya tidak tampak seperti kain
    for n in list(J_):
        if n.endswith('__baja'):
            v_,n_,f_=J_[n][:3]; n2=u_(posekan(n,J_[n],{**KA,**LI},B_[n])[1]) if n in B_ else u_(n_)
            if n.startswith('kapak'): n2=Rk.apply(n2)
            w=sm((-n2[:,1]-.10)/.28)[:,None]; J_[n]=(v_,n_,f_,None,np.minimum(1-w*(1-np.array([.80,.63,.45])),.998))
    np.save('/tmp/milan/akhir.npy',np.array([J_,B_,KA,LI],dtype=object),allow_pickle=True)
    ekspor('milan',J_,B_,TAHAP,gerak,benda_,batas=400000)
    tot={}; [tot.__setitem__(n.split('__')[0],tot.get(n.split('__')[0],0)+len(m[2])) for n,m in J_.items()]; print(tot)
