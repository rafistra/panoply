# kain: jubah biru tua berkerah bulat sampai bawah lutut, celana, sepatu bot kain hitam bersol tebal -> kain.npy, luar_*.npz
from toolkit import *
jubah(kelim=-1.330,kerah='bulat',mekar=.030,gelombang=.0120,pita=.026,longgar=.002,kelim_pita=.0,lengan=lambda s,a,no:.0036*bump(s,-.28,.04,.12,.08)+.0016*(1+np.sin(s*74+1.4*no+a*2))*bump(s,-.3,.10,.08,.08))
celana(gembung=.008,bawah=-1.47)
bot(atas=-1.290,ujung_naik=.004,tebal_sol=.0100)
simpan_kain()
# manset tapal kuda yang dilipat ke belakang: lidah membulat di sisi punggung tangan -> ditambahkan ke kain.npy
D=muat('kain.npy'); v=np.concatenate([D[n][0] for n in D if n.startswith('jubah')]); v=v[v[:,0]>.2]; ax=u_(P['hand']-P['elbow']); w_=v-P['elbow']; v=v[np.linalg.norm(w_-np.outer(w_@ax,ax),axis=1)<.078]; s_=(v-P['elbow'])@ax; LU=s_.max(); e1=u_(np.array([1.,0,0])-ax*ax[0]); e2=np.cross(ax,e1); K=Kaku(); c0=P['elbow']+ax*(LU-.01); k=np.abs(s_-LU+.01)<.012; c0=c0+(v[k].mean(0)-c0)-ax*((v[k].mean(0)-c0)@ax)
q=np.load(SINI+'luar_atas.npz'); lo,h=q['lo'],float(q['h']); ln=q['ln'] if 'ln' in q else q['bdn']; u=np.linspace(-np.pi,np.pi,61); t=np.linspace(0,1,12); pj=.042+.050*np.exp(-(u/.85)**4)      # u=0 di punggung tangan
dr=np.cos(u)[:,None]*e1+np.sin(u)[:,None]*e2; G=np.zeros((61,12,3)); rb=(v-c0); sb=rb@ax; rd=rb-sb[:,None]*ax; an=np.arctan2(rd@e2,rd@e1); rr=np.linalg.norm(rd,axis=1)
for i in range(61):
    for j in range(12):
        s=.011-t[j]*(pj[i]+.011); m=(np.abs(sb-s)<.014)&(np.abs((an-u[i]+np.pi)%(2*np.pi)-np.pi)<.30); r=np.percentile(rr[m],92) if m.sum()>3 else np.nan; G[i,j]=c0+ax*s+dr[i]*(0 if np.isnan(r) else r)
R_=np.linalg.norm(G-(c0+((G-c0)@ax)[...,None]*ax),axis=-1); R_[R_<.01]=np.nan
for j in range(12): w=np.isnan(R_[:,j]); R_[w,j]=np.interp(u[w],u[~w],R_[~w,j],period=2*np.pi) if (~w).sum()>4 else np.nan
ok=~np.isnan(R_[0]); R_=np.stack([np.interp(t,t[ok],R_[i][ok]) for i in range(61)]); R_[-1]=R_[0]; R_=N.gaussian_filter(R_,(1.5,1),mode=('wrap','nearest'))+.0036+.0030*t; G=c0+((G-c0)@ax)[...,None]*ax+dr[:,None]*R_[...,None]
m=kisi(G); m=m if (m[1]*(m[0]-c0-((m[0]-c0)@ax)[:,None]*ax)).sum()>0 else (m[0],-m[1],m[2][:,::-1]); K.tambah('jubahmanset__kain_biru',m[:3]); K.pipa('jubahmanset__tali_hitam',G[:-1,-1],.0026,True,ns=6); K.pipa('jubahmanset__kain_biru',G[:-1,0]-dr[:-1]*.0016,.0034,True,ns=6); K.pipa('jubahmanset__tali_hitam',G[6:55,-3]+dr[6:55]*.0008,.0013,ns=5)
for n,m in K.hasil().items(): D[n]=sambung([m[:3],tuple(cermin([m[:3]])[0])])
simpan('kain.npy',D); print('manset jari-jari cm',(R_.min(0)*100).round(1)[[0,5,11]],(R_.max(0)*100).round(1)[[0,5,11]])
