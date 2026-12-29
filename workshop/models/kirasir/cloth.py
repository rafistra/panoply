"""Kavaleri berat sekitar 1620, lapisan lunak: stoking, celana, bot (a); kemeja, jaket kulit (b) -> kain_a/b.npy dan medan jarak"""
import sys; sys.path.insert(0,'/home/claude/zirah/bengkel'); from modelkit import *
import time; T0=time.time(); TM='/home/claude/zirah/bengkel/kirasir/tmp/'; FM=TM+'medan.npz'; TH_=sys.argv[1]
G0=Grid([-.47,yF-.04,-.40],[.47,.16,.40],.004); n0=G0.n.copy(); lo0=G0.lo.copy(); del G0
lo_=[-.40,yF-.04,-.27] if TH_=='a' else [-.47,-1.02,-.27]; hi_=[.40,-.50,.27] if TH_=='a' else [.47,.0,.26]
i0=np.maximum(np.round((np.array(lo_)-lo0)/.004).astype(int),0); i1=np.minimum(np.round((np.array(hi_)-lo0)/.004).astype(int),n0); g=Grid(lo0+i0*.004,lo0+i0*.004+(i1-i0-.5)*.004,.004); assert (g.n==i1-i0).all()
ptg=tuple(slice(p_,q_) for p_,q_ in zip(i0,i1)); Q_=np.load(FM); dA,dT,eA,no,ang=[Q_[n][ptg].astype(np.float32).copy() for n in('dA','dT','eA','no','ang')]; X,Y,Z=g.X,g.Y,g.Z; AX=np.abs(X)
fd=u_(J['hand']-J['elbow']); S0,E0,H0=J['shoulder'],J['elbow'],J['hand']; f1=u_(E0-S0); L1=np.linalg.norm(E0-S0)
kel=lambda off:np.maximum(*[(sg*X-H0[0])*fd[0]+(Y-H0[1])*fd[1]+(Z-H0[2])*fd[2]-off for sg in(1,-1)])
_br=MANEKIN['braies']; _bp=titik_permukaan(np.asarray(_br[0]),np.asarray(_br[2]),.003); dB=np.full(dT.shape,.2,np.float32); _k=(np.abs(dT)<.035)&(Y<_bp[:,1].max()+.03)&(Y>_bp[:,1].min()-.03); dB[_k]=cKDTree(_bp).query(np.stack([X[_k],Y[_k],Z[_k]],1),distance_upper_bound=.05)[0].clip(0,.2)
def garis(ys,vs): return np.interp(Y[0,:,0] if Y.ndim==3 else Y,ys,vs)[None,:,None].astype(np.float32)
pk=lambda ys,vs:__import__('scipy.interpolate',fromlist=['x']).PchipInterpolator(ys,vs)(np.clip(Y[0,:,0],ys[0],ys[-1]))[None,:,None].astype(np.float32)
cxk=pk([-1.62,-1.50,-1.30,-1.139,-1.05,-.95,-.85,-.80],[.203,.197,.180,.149,.135,.122,.104,.100]); czk=pk([-1.62,-1.50,-1.30,-1.139,-1.05,-.95,-.85,-.80],[-.030,-.044,-.054,-.032,-.021,-.020,-.024,-.026]); angk=np.arctan2(AX-cxk,Z-czk)
with antre():
    if TH_=='a':
        kk=np.minimum(g.S(g.tutup(dT,.012,.004,2,True),.004),dT+.0015); fk=np.minimum(g.S(g.tutup(dT,.045,.005,2,True),.006),dT+.001); wf=ss((yA+.05-Y)/.05)
        ho=(kk-.0036-.0004*no)*(1-wf)+(fk-.0030)*wf; ho=np.minimum(ho,dT-.0026)
        jala(g,'stoking__wol',mx(ho,-(ho+.007),Y-(yK+.13),yF-.001-Y),3000)
        # celana longgar sampai bawah lutut, penuh di paha, berkerut di pinggang dan lutut
        of=pk([-1.215,-1.185,-1.13,-1.03,-.90,-.78,-.68,-.60,-.54],[.0065,.009,.018,.031,.039,.035,.026,.0140,.0110])
        lipat_=(.5+.5*np.sin(angk*11+1.7*no+.9*np.sin(Y*21)))*pk([-1.215,-1.18,-1.10,-.95,-.80,-.60],[.0058,.0070,.0075,.0068,.0052,.0024])
        ce=g.S(np.minimum(kk,dB-.001),.006)-of+lipat_-.0006*no; ce=np.minimum(ce,np.minimum(kk-.0055,dB-.0060)); ce=g.S(ce,.0028)
        jala(g,'celana__wol',mx(ce,-(ce+.0085),Y-(yW+.022),-1.212-Y),7500)
        # bot kulit tinggi sampai atas lutut, berkerut di mata kaki
        zz_=np.array([-.125,-.112,-.100,-.06,-.02,.03,.08,.12,.15,.175,.195,.210,.217]); _P=__import__('scipy.interpolate',fromlist=['x']).PchipInterpolator; _z1=np.clip(Z[0,0,:],zz_[0],zz_[-1]); it=lambda q:np.broadcast_to(N.gaussian_filter1d(_P(zz_,q)(_z1),1.2).astype(np.float32),Z.shape)
        cx=it([.200,.200,.199,.201,.204,.206,.205,.204,.203,.202,.201,.200,.200]); wd=it([.004,.022,.030,.038,.042,.047,.0535,.0535,.049,.042,.034,.024,.008]); hg=it([.006,.05,.075,.088,.092,.074,.058,.048,.042,.038,.034,.028,.010])
        es=((np.abs((AX-cx)/wd))**2.5+(np.clip((Y-yF-.001)/hg,0,9))**2.3)**(1/2.4)-1; es=es*np.maximum(np.minimum(np.minimum(wd,hg),.03),.012); es=np.maximum(es,np.maximum(Z-.217,-.113-Z))
        ob=pk([-1.62,-1.57,-1.50,-1.40,-1.30,-1.21,-1.14,-1.06],[.0040,.0062,.0085,.0080,.0085,.0105,.0060,.0085]); ker=.0040*np.sin(Y*175+2.4*no+1.5*np.sin(angk))*np.exp(-((Y+1.515)/.050)**2)+.0022*np.sin(Y*120+2.*no+2*np.cos(angk))*np.exp(-((Y+1.33)/.12)**2)
        bs=np.minimum(kk,np.where(Y>-1.24,ce+.0035,1.)); bs=g.S(g.tutup(bs,.03,.004,2,True),.005); bt=bs-ob+ker; bt=np.minimum(bt,np.minimum(kk-.0062,np.where(Y>-1.212,ce-.0030,1.)))
        bt=np.minimum(bt,np.minimum(fk-.0036,es)); bt=np.maximum(bt,yF-.006-Y); bt=g.S(bt,.0036); atas=-1.050+.012*np.cos(angk)
        jala(g,'bot__kulit',mx(bt,-(bt+.0080),Y-atas,yF-.004-Y),7500)
        jala(g,'bot__sol',mx(bt-.0034,-(bt+.012),Y-(yF+.0050),yF-.0075-Y),1500)
        H=np.minimum(np.maximum(bt,Y-atas),np.maximum(ce,-1.212-Y)); np.savez(TM+'hit_a.npz',H=H.astype(np.float32),S=np.maximum(bt,Y-atas).astype(np.float32),lo=g.lo); np.savez(TM+'celana.npz',ce=ce.astype(np.float32),lo=g.lo)
    else:
        _h=np.load(TM+'celana.npz'); ce=np.full(dT.shape,.2,np.float32); _o=np.round((_h['lo']-g.lo)/.004).astype(int); _n=_h['ce'].shape; _s0=np.maximum(_o,0); _s1=np.minimum(_o+_n,g.n); ce[tuple(slice(p_,q_) for p_,q_ in zip(_s0,_s1))]=_h['ce'][tuple(slice(p_,q_) for p_,q_ in zip(_s0-_o,_s1-_o))]; ce=np.where(Y>yW+.022,.2,ce)
        ceA=lambda w:w*ss((-.335-Y)/.08)-eA
        su=(AX-S0[0])*f1[0]+(Y-S0[1])*f1[1]+(Z-S0[2])*f1[2]
        # kemeja linen longgar, hanya terlihat sebelum jaket dipakai
        bT=np.minimum(g.S(g.tutup(np.maximum(dT,Y+.095),.050,.004,2,True),.010),dT+.004); kb=bT-.0085-.0028*np.sin(ang*15+2.2*no)*ss((-.24-Y)/.10); kb=np.where(Y<yW+.05,kb+(.0085+.0028*np.sin(ang*15+2.2*no)-.0035)*ss((yW+.05-Y)/.025),kb); kb=np.maximum(kb,ceA(.018)); kl=g.S(dA,.005)-.0125+.0030*np.sin(np.arctan2(Z-S0[2],AX-.25)*4+3*no)-.0016*np.sin(su*120+2*no); kl=np.maximum(kl,kel(-.004)*1.)
        km=g.S(np.minimum(kb,kl),.005); km=np.minimum(km,np.minimum(dT-.0032,np.where(kel(-.006)<0,dA-.0045,1))); mgk=np.where((eA<.08)&(AX>.16),kel(-.006),-1.).astype(np.float32)
        kr=Y-(-.118+.16*np.clip(Z,-.06,.10)); belah=np.where((Z>0)&(Y>-.27),.004-AX+.030*(-.10-Y)*-1*0,-1.)
        jala(g,'kemeja__linen',mx(km,-(km+.0070),kr,np.where((AX>.17)&(eA<.06),-1.,(yW-.030)-Y),mgk,belah),6000)
        # jaket kulit tebal: pas badan, kerah tegak, ujung bawah melebar di atas celana
        tT=np.minimum(g.S(g.tutup(np.maximum(dT,Y+.085),.050,.004,2,True),.008),g.S(dT,.005)+.006); bd=np.maximum(np.minimum(tT-.0085-.0006*no,g.S(dB-.0068,.003)),ceA(.020))
        hem=yH-.075; r=g.S(np.where(Y<yW+.03,np.minimum(ce,.2),.2),.004); bw=jatuh_kain(g,np.minimum(g.S(g.tutup(np.minimum(np.where(Y<yW+.03,ce,.2),bd+.004),.05,.004,2,True),.007),np.minimum(ce,bd+.004))-.0062,yW-.01); lp=.0045*np.sin(ang*9+.8*no)*ss((yW-.03-Y)/.10); bw=np.minimum(bw+lp-.004*ss((yW-.03-Y)/.10),ce-.0045); wb=ss((yW+.018-Y)/.05); bd=np.minimum(bd*(1-wb)+bw*wb,np.where(Y<yW+.022,ce-.0045,1.)); bd=np.maximum(bd,ceA(.026))
        ln=g.S(dA,.0035)-.0072-.0006*no; ln=ln-.0015*np.sin(su*165+1.8*no)*np.exp(-((su-L1)/.055)**2)-.0009*np.sin(su*120+2.*no)
        db=g.S(np.minimum(bd,ln),.004); db=np.minimum(db,np.minimum(bd,ln)+.002); db=np.where((Y>-.62)&(Y<-.20),np.minimum(db,dT-.0040),db); mg=np.where((eA<.08)&(AX>.16)&(dA-.0068<bd),kel(-.014),-1.).astype(np.float32); kr=Y-(-.146+.06*np.clip(Z,-.06,.10)); sl=np.where(Z>0,.0012-AX,-1.)
        jala(g,'jaket__kulit',mx(db,-(db+.0090),kr,hem-Y,mg,sl),9500)
        lh=g.S(dT,.004)-.0040; jala(g,'bayang__gelap',mx(lh,-(lh+.0095),Y+.092,-.180-Y,AX-.100),900)
        D_=np.maximum(np.maximum(db,kr),hem-Y).astype(np.float32); np.savez(TM+'hit_b.npz',D=D_,C=np.minimum(D_,ce).astype(np.float32),lo=g.lo)
np.save(f'/home/claude/zirah/bengkel/kirasir/kain_{TH_}.npy',np.array(lapis,dtype=object),allow_pickle=True); print({n:len(q[2]) for n,q in lapis.items()},'detik',round(time.time()-T0))
