# lapisan lunak Mongol: baju sutra, celana, gutul, deel, selempang -> kain.npy, medan.npz
import sys; sys.path.insert(0,'/home/claude/zirah/bengkel'); from modelkit import *
import modelkit as bk, gc
D_='/home/claude/zirah/bengkel/mongol/'
def ringan():   # buang larik besar yang tidak dipakai lagi
    for ns in(vars(bk),globals()):
        for n_ in [n for n,x in ns.items() if isinstance(x,np.ndarray) and x.nbytes>2e7 and n not in PAKAI]: del ns[n_]
    gc.collect()
PAKAI=set()
ringan()
A=np.load(D_+'antara.npz'); globals().update({n:A[n] for n in A.files}); lapis.update(np.load(D_+'kain_a.npy',allow_pickle=True).item()); PAKAI=set(A.files)
g=Grid([-.47,yF-.04,-.40],[.47,.16,.40],.004); X,Y,Z=g.X,g.Y,g.Z; hem=yA+.150; dekat=eA<.09
with antre():
    kel=lambda off:np.maximum(*[(sg*X-J['hand'][0])*fdir[0]+(Y-J['hand'][1])*fdir[1]+(Z-J['hand'][2])*fdir[2]-off for sg in(1,-1)])
    uj=np.where(dekat&(np.abs(X)>.235)&(Y<-.55),kel(.006),-1.).astype(np.float32)
    # tepi silang: panel kiri menindih, dari leher menyerong ke ketiak kanan pemakai lalu turun di sisi kanan
    yy=np.array([-1.7,-.62,-.50,-.42,-.36,-.30,-.24,-.18,-.12,-.05]); tx=np.radians([-82,-82,-80,-76,-66,-46,-25,-8,4,12]); T0=np.interp(Y[0,:,0],yy,tx).astype(np.float32)[None,:,None]; rr=np.hypot(X,Z+.01)
    sil=(T0-ang)*np.maximum(rr,.05)*np.where(Y>-.40,.78,1.)          # >0 di luar panel (sisi kanan pemakai)
    lim=np.where(Y>-.36,np.arctan2(.128,np.maximum(Z,.0)+.01),0); w_=ss((Y+.44)/.08); lim=np.radians(100)*(1-w_)+np.arctan2(.128,np.maximum(Z,0)+.01)*w_; kiri=(ang-lim)*np.maximum(rr,.05); kiri=np.where((Z<0)&(Y>-.40),1.,kiri); tp=ss(-kiri/.035)
    jala(g,'deel__sutra_biru',mx(cb,-(cb+.0085),kq,hem-Y,uj),15500)
    pn=cb-.0036*tp+.0010; bel=np.where((np.abs(X)>.165)&(Y>-.62)&(eA<.035)|(np.abs(X)>.18)&(Y<-.55)&(Y>-1.05)&(eA<.032),1.,-1.); jala(g,'deel__sutra_panel',mx(pn,-(cb+.0070),kq,hem-Y,sil,kiri,bel),11000)
    dl=(sil<0)&(kiri<0)&(bel<0); F2=np.where(dl,np.minimum(pn,cb),cb)
    bis=mn(mx(pn-.0014,-(cb+.0080),np.abs(sil+.010)-.0125,kq,hem-Y,bel),mx(F2-.0016,-(cb+.0070),np.abs(kq+.012)-.0125),mx(cb-.0018,-(cb+.0070),np.abs(uj+.026)-.0260,np.where(dekat&(np.abs(X)>.235)&(Y<-.55),-1.,1.)),mx(F2-.0020,-(cb+.0070),np.abs(hem+.020-Y)-.0200))
    jala(g,'deel__brokat',bis,12000)
    pisah_F=F2.astype(np.float32)
    # ---- selempang sutra melilit pinggang
    ys=yW+.010; sb=pisah_F-.0050-.0014*np.sin((Y-ys)*230+1.4*np.sin(ang*2)+.8*no2)*ss((.045-np.abs(Y-ys))/.01); sb=np.maximum(sb,-9); jala(g,'selempang__sutra_kuning',mx(sb,-(pisah_F+.0020),np.abs(Y-ys-.006*np.sin(ang))-.040+.003*no2,np.where((np.abs(X)>.165)&(eA<.034),1.,-1.)),5000)
def ambang(nm,F,gap,own=None,it=4):
    V=lapis[nm][0].copy(); q=lambda A,p:N.map_coordinates(A,((p-g.lo)/g.h).T,order=1,mode='nearest'); n=0
    for _ in range(it): f=q(F,V); G=np.stack([q(F,V+d)-q(F,V-d) for d in np.eye(3)*g.h],1); G/=np.linalg.norm(G,axis=1)[:,None]+1e-9; b=np.clip(f+gap,0,.006); n=max(n,int((b>0).sum())); V-=G*b[:,None]
    print('  tarik masuk',nm,n); lapis[nm]=(V,)+lapis[nm][1:]
ambang('baju__sutra',cb,.0060); ambang('celana__wol',cb,.0060); K_atas=kaki
# ujung gutul naik sedikit
_b=lapis['gutul__kulit_bot'][0]; _l=_b[:,1]<yA+.02; ZT=_b[_l,2].max(); XT=np.abs(_b[_l&(_b[:,2]>ZT-.03),0]).mean(); print('ujung bot',ZT,XT)
def naik(nm):
    V=lapis[nm][0].copy(); z0=ZT-.085; t=np.clip((V[:,2]-z0)/(ZT-z0),0,1.2)*(V[:,1]<yA+.06); s=np.sign(V[:,0]); V[:,1]+=.046*t**2.2; V[:,2]+=.030*t**2*np.clip(1-(V[:,1]-yF)/.10,0,1); ax_=np.abs(V[:,0]); V[:,0]=s*(XT+(ax_-XT)*(1-.38*np.minimum(t,1)**2.5)); lapis[nm]=(V,)+lapis[nm][1:]
for n_ in('gutul__kulit_bot','gutul__kempa','gutul__lis'): naik(n_)
np.savez(D_+'medan.npz',deel=pisah_F,badan=np.minimum(bT-.0046,9).astype(np.float32),kq=kq.astype(np.float32),lo=g.lo,h=g.h,yW=yW,yH=yH,yK=yK,yA=yA,yF=yF,yC=yC,hem=hem)
np.save(D_+'kain.npy',np.array(dict(lapis),dtype=object),allow_pickle=True); print({n:len(m_[2]) for n,m_ in lapis.items()})
