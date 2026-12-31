# satu lempeng zirah dengan tali kulitnya; dijalankan lewat exec di armour.py dan head.py (memakai TB, A_, kisi, u_ dari sana)
def lembar_(kk,nm,P_,N_,o,teb,warna=None,luar_=-1):      # lembar dari kisi titik, arah luar, dan jarak o per titik; hanya muka, tepi atas, dan satu tepi samping (luar_) yang dibuat, karena sisanya tertutup lempeng lain atau kulit
    A=P_+N_*(o+teb)[...,None]; B=P_+N_*o[...,None]; m0=len(kk.Z.get(nm,[])); na,nb_=o.shape
    def pas(G,nr): m=kisi(G); return m if (m[1].reshape(G.shape)*nr).sum()>0 else (m[0],-m[1],m[2][:,::-1])
    kk.tambah(nm,pas(A,N_)); ct=A.mean((0,1))
    for G in(np.stack([A[:,0],B[:,0]],1),np.stack([A[luar_],B[luar_]],1)): kk.tambah(nm,pas(G,(G-ct)-((G-ct)*N_.mean((0,1))).sum(-1,keepdims=True)*N_.mean((0,1))))
    if warna is not None:
        for j in range(m0,len(kk.Z[nm])): z=kk.Z[nm][j]; kk.Z[nm][j]=z[:4]+(np.full((len(z[0]),3),warna),)
def lempeng_(kk,nm,Fk,Nk,cc_,lw,s0,s1,naik,jr=None,bb=1,tali_=True,ol=.34,warna=1.):
    """satu lempeng: tengah cc_, lebar terlihat lw (satuan kolom), dari s0 (puncak bulat, luar) ke s1 (bawah, terselip). naik: jarak dasar. arah: kiri pemakai di atas (bb=+1 bila kolom naik ke kiri)"""
    U=np.array([0,.14,.38,.62,.86,1.]); V=np.array([0,.07,.5,1.]); w=lw*(1+ol); e0=cc_-lw/2-(lw*ol if bb>0 else 0); C=e0+w*U[:,None]+0*V[None]; r_=.42*(2*np.abs(U-.5))**3*abs(s0-s1)*.16; ujung=np.array([1.,.45,0,0]); S_=s0+(s1-s0)*V[None]-r_[:,None]*ujung[None]*np.sign(s0-s1); t=U[:,None] if bb>0 else 1-U[:,None]
    o=naik(S_)+A_*t+A_*(1-V[None])+.0008*(1-(2*U[:,None]-1)**2); P_=Fk(C,S_); N_=Nk(C,S_); lembar_(kk,nm,P_,N_,o,TB,warna,-1 if bb>0 else 0)
    if not tali_: return
    vis=cc_; d=np.sign(s0-s1); L=abs(s0-s1)
    def jahit(c_,s_,dc,ds,lb,tg=.0013):      # potongan tali kulit di atas lempeng
        n=4; k=np.linspace(-1,1,n); l=np.array([-1.,0,1.]); 
        if ds: C2=c_+l[:,None]*lb+0*k[None]; S2=s_+k[None]*ds+0*C2; h2=np.array([0,1,1,0.])[None]*np.array([.35,1,.35])[:,None]
        else: C2=c_+k[:,None]*dc+0*l[None]; S2=s_+l[None]*lb+0*C2; h2=np.array([0,1,1,0.])[:,None]*np.array([.35,1,.35])[None]
        u_n=np.clip((C2-e0)/w,0,1) if bb>0 else 1-np.clip((C2-e0)/w,0,1); v_n=np.clip((s0-S2)/(s0-s1),0,1); o2=naik(S2)+A_*u_n+A_*(1-v_n)+.0008*(1-(2*u_n-1)**2)+TB+np.where(h2>0,tg*h2,-.0006)+(A_*.9*(u_n>.97) if dc else 0); m=kisi(Fk(C2,S2)+Nk(C2,S2)*o2[...,None]); nr=Nk(C2,S2); kk.tambah(nm.split('__')[0]+'__tali_rusa',m[:3] if (m[1].reshape(nr.shape)*nr).sum()>0 else (m[0],-m[1],m[2][:,::-1]))
    return jahit
