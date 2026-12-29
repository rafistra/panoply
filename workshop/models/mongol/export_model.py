# menyusun model.json paket mongol: jala + bobot + gerak + benda; data teks ada di data.py
from movement import *
from materials import BAHAN
Kk=np.load(D_+'kain.npy',allow_pickle=True).item(); Tp=np.load(D_+'topi.npy',allow_pickle=True).item(); Tr=np.load(D_+'tirai.npy',allow_pickle=True).item()
J_={**Kk,**K,**Tp,**Tr,**Zb}
for i,b in enumerate(BK): J_.update(b)
S0,E0=J['shoulder'],J['elbow']; L1=np.linalg.norm(E0-S0); a1=(E0-S0)/L1; BO={'baju':'lengan','deel':'lengan'}
for n in list(J_):      # pelindung bahu: tepi atas ditahan tali di zirah, ujung bawah ikut lengan
    if n.startswith('bahu_'):
        sg=1 if '_ki__' in n else -1; V=J_[n][0]*[sg,1,1]; vv=((V-S0)@a1)/L1; w=hl((vv+.32)/.62); 
        if n.endswith('sabuk_kulit'): w=np.where(vv<-.32,0,w)
        W0=np.zeros((len(V),nb)); W0[:,ix['lengan_'+('ki' if sg>0 else 'ka')]]=w; W0[:,0]=1-w; BO[n]=W0
trf=lambda R,T,**k:{'q':quat(R),'p':[round(float(x),5) for x in T]}|k
HT={'kabuto_jambul':(1,[0,.20,0],0,.8),'kabuto_pet':(2,[0,.02,.16],0,.9),'kabuto_tirai':(3,[0,-.20,-.02],0,1),'kabuto_pita':(4,[0,-.07,0],0,1),'kabuto_kubah':(5,[0,.05,0],0,1)}
def jalankan(gerak_,benda_):
    for n,m in list(J_.items()):      # peta UV hanya untuk bahan 'ubin'
        if len(m)>3 and BAHAN.get(n.split('__')[1] if '__' in n else '',{}).get('jenis')!='ubin': J_[n]=tuple(m[:3])
    ekspor('mongol',J_,BO,HT,gerak_,benda_)

def ambil(m,kk): u_i,f2=np.unique(m[2][kk],return_inverse=True); return (m[0][u_i],m[1][u_i],f2.reshape(-1,3))+tuple(None if q is None else q[u_i] for q in m[3:]),u_i
M0=MANEKIN['manekin']; V=M0[0].copy(); ax_=np.abs(V[:,0]); s_=((np.stack([ax_,V[:,1],V[:,2]],1)-S0)@a1)/L1; w=hl((ax_-.09)/.06)*hl((-.20-V[:,1])/.04)*hl((V[:,1]+.60)/.08); V-=M0[1]*(.009*w)[:,None]; J_['manekin']=(V,)+tuple(M0[1:]); BO['manekin']=BOBOT_M['manekin']
_m=J_['deel__brokat']; _c=_m[0][_m[2]].mean(1); _k=(_c[:,0]<-.118)&(_c[:,1]<-.27)&(_c[:,1]>-.56)&(np.abs(_c[:,0])<.215)     # lis di ketiak: tertutup zirah, disembunyikan sesudahnya
for _n,_kk in(('deel__brokat',~_k),('deelketiak__brokat',_k)): J_[_n]=ambil(_m,_kk)[0]; BO[_n]='lengan'
print('lis ketiak',int(_k.sum()))
import fast_simplification as fs
_b=J_['baju__sutra']; _,_i=cKDTree(M0[0]).query(_b[0]); _s=(_b[1]*M0[1][_i]).sum(1); _b=(_b[0]+_b[1]*(.0045+.0095*hl((yH+.15-_b[0][:,1])/.07)*(np.abs(_b[0][:,0])<.19))[:,None],)+tuple(_b[1:]); J_['baju__sutra']=ambil(_b,_s[_b[2]].min(1)>-.2)[0]; _v,_n,_f=J_['baju__sutra'][:3]; _g=trimesh.graph.connected_components(np.concatenate([_f[:,[0,1]],_f[:,[1,2]]]),nodes=np.arange(len(_v))); _ok=np.zeros(len(_v),bool); [_ok.__setitem__(c,True) for c in _g if len(c)>200]; J_['baju__sutra']=ambil(J_['baju__sutra'],_ok[_f].all(1))[0]; _v,_n,_f=J_['baju__sutra'][:3]; _e=np.sort(np.concatenate([_f[:,[0,1]],_f[:,[1,2]],_f[:,[2,0]]]),1); _u,_c=np.unique(_e,axis=0,return_counts=True); _q=np.unique(_u[_c==1]); _q=_q[(np.abs(_v[_q,0])<.19)&(_v[_q,1]<yH+.10)]; _v[_q,1]=yH+.042; print('baju lapis luar',len(J_['baju__sutra'][2]))      # hanya lembar luar: lembar dalam menyembul di ujung lengan
for n,t in dict(deel__brokat=9000,deelketiak__brokat=700,deel__sutra_biru=12000,deel__sutra_panel=9000,baju__sutra=5500).items():
    m=J_[n]
    if len(m[2])<=t: continue
    c_=m[0].mean(0); a,f=fs.simplify(np.asarray(m[0]-c_,np.float32)*1000,np.asarray(m[2],np.int32),target_reduction=1-t/len(m[2])); a=a/1000.+c_; fn=np.cross(a[f[:,1]]-a[f[:,0]],a[f[:,2]]-a[f[:,0]]); vn=np.zeros_like(a,float); [np.add.at(vn,f[:,i],fn) for i in range(3)]; vn=u_(vn)
    fo=np.cross(m[0][m[2][:,1]]-m[0][m[2][:,0]],m[0][m[2][:,2]]-m[0][m[2][:,0]]); s_=np.sign((fo*m[1][m[2][:,0]]).sum()); vn=vn*s_; d_,i_=cKDTree(m[0]).query(a,k=12); no_=m[1][i_]; co=np.einsum('ijk,ik->ij',no_,vn); w_=np.clip(co-.4,0,1)/(d_+2e-3)**2; nn=(no_*w_[...,None]).sum(1); J_[n]=(a,u_(np.where(w_.sum(1,keepdims=True)>0,u_(nn),vn)),f)
def jarang(n,f=2):      # buang titik kembar
    m=J_[n]; q=np.concatenate([np.round(m[0],5),np.round(np.asarray(m[1])*20)],1); _,i,j=np.unique(q,axis=0,return_index=True,return_inverse=True); J_[n]=(m[0][i],m[1][i],j.ravel()[m[2]])
for n in list(J_):
    if BAHAN.get(n.split('__')[-1],{}).get('jenis')!='ubin' and n!='manekin': a=len(J_[n][0]); jarang(n) if n not in BO or isinstance(BO.get(n),str) else 0
if __name__=='__main__':
    t_=sorted(((len(m[0])*(16+(8 if n.split('__')[-1] in('lamelar','pita') else 0)+(8 if n in BO or n.split('__')[0] in BO else 0))+len(m[2])*6)//1024,n) for n,m in J_.items())[::-1][:14]; print(t_)
    GG,BD=np.load(D_+'gerak.npy',allow_pickle=True); J_.pop('tarik00__tanduk',0); [J_.pop(n) for n in list(J_) if n.startswith('tarik00')]; jalankan(GG,BD)
