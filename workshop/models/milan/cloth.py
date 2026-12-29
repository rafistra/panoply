"""Zirah Milan, lapisan lunak: doblet zirah, tambalan rantai, hose, sepatu, rok dan kerah rantai -> kain.npy"""
import sys; sys.path.insert(0,'/home/claude/zirah/bengkel'); from modelkit import *
import time; T0=time.time(); FM='/tmp/milan/medan.npz'
TH_=sys.argv[1]   # a = kaki, b = badan
if not os.path.exists(FM):
    with antre(): m=medan_badan(.004)
    os.makedirs('/tmp/milan',exist_ok=True); np.savez(FM,dA=m.dA,dT=m.dT,d0=m.d0,eA=m.eA,no=m.no.astype(np.float32),ang=m.ang.astype(np.float32),lo=m.g.lo); del m
G0=Grid([-.47,yF-.04,-.40],[.47,.16,.40],.004); n0=G0.n.copy(); lo0=G0.lo.copy(); del G0
lo_=[-.36,yF-.04,-.24] if TH_=='a' else [-.47,-1.0,-.26]; hi_=[.36,-.60,.24] if TH_=='a' else [.47,.0,.24]
i0=np.maximum(np.round((np.array(lo_)-lo0)/.004).astype(int),0); i1=np.minimum(np.round((np.array(hi_)-lo0)/.004).astype(int),n0); g=Grid(lo0+i0*.004,lo0+i0*.004+(i1-i0-.5)*.004,.004); assert (g.n==i1-i0).all(),(g.n,i1-i0)
ptg=tuple(slice(p_,q_) for p_,q_ in zip(i0,i1)); Q_=np.load(FM); dA,dT,eA,no,ang=[Q_[n][ptg].astype(np.float32).copy() for n in('dA','dT','eA','no','ang')]; X,Y,Z=g.X,g.Y,g.Z
fd=u_(J['hand']-J['elbow'])
kel=lambda off:np.maximum(*[(sg*X-J['hand'][0])*fd[0]+(Y-J['hand'][1])*fd[1]+(Z-J['hand'][2])*fd[2]-off for sg in(1,-1)])
S0,E0,H0=J['shoulder'],J['elbow'],J['hand']; f1=u_(E0-S0); L1=np.linalg.norm(E0-S0); AX=np.abs(X)
# jarak ke celana dalam manekin, supaya tidak menyembul lewat doblet dan hose
_br=MANEKIN['braies']; _bp=titik_permukaan(np.asarray(_br[0]),np.asarray(_br[2]),.003); dB=np.full(dT.shape,.2,np.float32); _k=(np.abs(dT)<.035)&(Y<_bp[:,1].max()+.03)&(Y>_bp[:,1].min()-.03); dB[_k]=cKDTree(_bp).query(np.stack([X[_k],Y[_k],Z[_k]],1),distance_upper_bound=.05)[0].clip(0,.2); print('celana dalam y',_bp[:,1].min().round(3),_bp[:,1].max().round(3))
with antre():
    if TH_=='a':
        # ---- hose: ketat, dari pinggul sampai kaki ----
        kk=np.minimum(g.S(g.tutup(dT,.012,.004,2,True),.004),dT+.0015); fk=np.minimum(g.S(g.tutup(dT,.045,.005,2,True),.006),dT+.001); wf=ss((yA+.05-Y)/.05)
        ho=np.minimum(kk-.0042-.0062*ss((Y-(yC-.21))/.04),dB-.0050)-.0005*no-.0011*np.sin(Y*230+2.2*no)*(ss((yK+.05-Y)/.04)*ss((Y-yK+.06)/.04)+ss((yA+.12-Y)/.06)); ho=ho*(1-wf)+(fk-.0032)*wf
        tT=np.minimum(g.S(g.tutup(np.maximum(dT,Y+.085),.050,.004,2,True),.008),g.S(dT,.005)+.006); bdA=np.minimum(tT-.0068-.0008*no,g.S(dB-.0068,.003)); np.save('/tmp/milan/bdA.npy',bdA); ho=np.minimum(ho,np.where(Y>yH-.034,g.S(bdA,.003)-.0034*ss((Y-(yH-.034))/.012),1)); ho=np.minimum(ho,dT-.0028)
        np.savez('/tmp/milan/hose.npz',ho=ho.astype(np.float32),lo=g.lo)
        jala(g,'hose__wol',mx(ho,-(ho+.008),Y-(yH+.055),yF-.001-Y),6500)
        # ---- sepatu kulit, menutup mata kaki, ujung agak lancip ----
        zz_=np.array([-.12,-.108,-.098,-.06,-.02,.03,.08,.12,.15,.175,.195,.208,.214]); _P=__import__('scipy.interpolate',fromlist=['x']).PchipInterpolator; _z1=np.clip(Z[0,0,:],zz_[0],zz_[-1]); it=lambda q:np.broadcast_to(N.gaussian_filter1d(_P(zz_,q)(_z1),1.2).astype(np.float32),Z.shape)
        cx=it([.200,.200,.199,.201,.204,.206,.205,.204,.203,.201,.199,.197,.196]); wd=it([.002,.018,.026,.036,.041,.045,.0515,.0505,.043,.031,.019,.009,.002]); hg=it([.004,.045,.07,.085,.090,.070,.054,.044,.036,.030,.025,.020,.006])
        es=((np.abs((AX-cx)/wd))**2.3+(np.clip((Y-yF-.001)/hg,0,9))**2.1)**(1/2.2)-1; es=es*np.maximum(np.minimum(np.minimum(wd,hg),.03),.012); es=np.maximum(es,np.maximum(Z-.212,-.108-Z))   # bentuk sepatu berujung lancip
        sp=np.minimum(np.minimum(fk,ho+.0005)-.0036,es); sp=np.maximum(sp,yF-.006-Y)
        sp=g.S(sp,.0045); jala(g,'sepatu__kulit',mx(sp,-(sp+.0085),Y-(yA+.045+.012*np.cos(np.arctan2(AX-J['ankle'][0],Z-J['ankle'][2]))),yF-.004-Y),2600)
        jala(g,'sepatu__sol',mx(sp-.0030,-(sp+.012),Y-(yF+.0045),yF-.0075-Y),1300)
        # rantai sabaton: menutup punggung kaki dan sekeliling mata kaki, bagian depannya dijepit pelat jari
        sb=g.S(np.minimum(sp,ho-.0004),.004); sb=np.minimum(sb,np.minimum(sp,ho-.0004)+.001)-.0040-.0004*no; bts=np.maximum(yF+.0085-Y,Y-(yA+.075)); jala(g,'sabaton__rantai',mx(sb,-(sb+.0065),bts,Z-.075,(-.068-Z)*1.),4200); sp0=sp; sp=np.minimum(np.maximum(sp,Y-(yA+.045)),np.maximum(np.maximum(sb,bts),np.maximum(Z-.075,-.068-Z)))
        np.savez('/tmp/milan/hit_a.npz',H=ho.astype(np.float32),S=sp.astype(np.float32),lo=g.lo)
    else:
        kk=np.minimum(g.S(g.tutup(dT,.012,.004,2,True),.004),dT+.0015); ho=np.minimum(kk-.0042-.0062*ss((Y-(yC-.21))/.04),dB-.0050)-.0005*no; del kk
        _h=np.load('/tmp/milan/hose.npz'); _o=np.round((_h['lo']-g.lo)/.004).astype(int); _n=_h['ho'].shape; _s0=np.maximum(_o,0); _s1=np.minimum(_o+_n,g.n); _t=tuple(slice(p_,q_) for p_,q_ in zip(_s0,_s1)); _u=tuple(slice(p_,q_) for p_,q_ in zip(_s0-_o,_s1-_o)); ho[_t]=np.minimum(ho[_t],_h['ho'][_u])   # hose yang sama dengan bagian a
        # ---- doblet zirah: pas badan, berlapis tipis, kerah tegak, ujung bawah di pinggul ----
        tT=np.minimum(g.S(g.tutup(np.maximum(dT,Y+.085),.050,.004,2,True),.008),g.S(dT,.005)+.006)
        ce=lambda w:w*ss((-.335-Y)/.08)-eA     # jaga jarak antara badan dan lengan di bawah ketiak
        tT_=tT.copy(); bd=np.maximum(np.minimum(tT-.0068-.0008*no,g.S(dB-.0068,.003)),ce(.020)); qk=.0011*(1-np.abs(np.sin(ang*13)))**3; bd=bd+qk*ss((-.21-Y)/.03)
        ln=g.S(dA,.0035)-.0060-.0007*no; su=(AX-S0[0])*f1[0]+(Y-S0[1])*f1[1]+(Z-S0[2])*f1[2]
        ln=ln-.0012*np.sin(su*190+1.8*no)*np.exp(-((su-L1)/.05)**2)
        db=g.S(np.minimum(bd,ln),.004); db=np.minimum(db,np.minimum(bd,ln)+.002)
        dek=eA<.08; mg=np.where(dek&(AX>.16)&(dA-.0068<bd),kel(-.012),-1.).astype(np.float32); hem=yH-.020
        kr=Y-(-.122+.16*np.clip(Z,-.06,.10)); slD=np.where((Z>0)&(Y<-.10),.0014-AX,-1.)
        jala(g,'doblet__fustian',mx(db,-(db+.0085),kr,hem-Y,mg,slD),9500)
        # ---- tambalan rantai di ketiak dan lipatan siku, dijahit pada doblet ----
        pk=np.sqrt(((AX-.158)/.104)**2+((Y+.342)/.122)**2+((Z+.030)/.165)**2)-1; pk=pk*.085; pk=np.maximum(pk,Y+.236+.35*np.clip(AX-.16,0,1))
        crk=u_(np.cross(np.cross(f1,fd),f1)); crk=crk if crk[2]>0 else -crk
        ds=np.sqrt((AX-E0[0])**2+(Y-E0[1])**2+(Z-E0[2])**2); de=(AX-E0[0])*crk[0]+(Y-E0[1])*crk[1]+(Z-E0[2])*crk[2]; sk=np.maximum(np.where(AX>.19,ds,1.)-.086,-.018-de); sk=np.where(eA<.05,sk,.05)
        gr=db-.0030; jala(g,'doblet__rantai',mx(gr,-(gr+.0058),np.minimum(pk,sk)),4000)
        hitD=np.minimum(db,np.where(np.minimum(pk,sk)<.004,gr,1)).astype(np.float32)
        # ---- rok rantai: dari pinggang sampai paha atas, di atas hose dan ujung doblet ----
        rk=g.tutup(np.maximum(np.minimum(dT,np.where((Y>hem)&(AX<.25),bd+.0068,1)),Y-(yH+.12)),.12,.012,3,True)
        rs=np.minimum(np.minimum(g.S(np.minimum(ho,np.where(Y>hem-.004,bd,1)),.005),np.minimum(ho,np.where(Y>hem-.004,bd,1))),rk+.004)
        q=np.minimum(rs,rk+.002)-.0052-.008*ss((yW-Y)/.30); q=jatuh_kain(g,q,yH+.02); q=np.maximum(q,ce(.034)); lp=.0016*np.sin(ang*17+1.6*no)*ss((yH+.03-Y)/.08); q=g.S(q,.003)-lp-.0008*no
        hemR=yC-.055+.004*no; jala(g,'rok__rantai',mx(q,-(q+.0070),Y-(yW+.010),hemR-Y,np.where((AX>.24),.05,-1.)),7500); hitR=np.maximum(np.maximum(q,Y-(yW+.010)),hemR-Y).astype(np.float32)
        # ---- kerah rantai (standar): dari leher ke atas dada ----
        lh=np.minimum(g.S(g.tutup(np.maximum(np.minimum(dT-.0068,db),Y+.090),.045,.004,2,True),.006),db)-.0048-.0005*no
        r_=np.hypot(X/.160,(Z+.010)/.120); bw=(r_-1)*.11; jala(g,'kerah__rantai',mx(lh,-(lh+.0068),Y-(-.118+.18*np.clip(Z,-.06,.10)),bw,-.300-Y),4500)
        hitK=np.maximum(np.maximum(lh,Y-(-.118+.18*np.clip(Z,-.06,.10))),bw).astype(np.float32)
        np.savez('/tmp/milan/hit_b.npz',D=hitD,R=hitR,K=hitK,lo=g.lo)
np.save(f'kain_{TH_}.npy',np.array(lapis,dtype=object),allow_pickle=True); print({n:len(q[2]) for n,q in lapis.items()},'detik',round(time.time()-T0))
