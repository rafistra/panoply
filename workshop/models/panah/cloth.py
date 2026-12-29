# lapisan lunak pemanah silang.  python3 cloth.py a|b|c  -> kain_a.npy (hose, sepatu, kemeja), kain_b.npy (aketon), kain_c.npy (kepala)
from helpers import *
T0=time.time(); AR=sys.argv[1]
with antre():
    if AR in'ab':
        m=medan(); g=m.g; F='/tmp/panah_%s.npy'; sp=lambda n,A:np.save(F%n,np.asarray(A,np.float32)); mu=lambda n:np.load(F%n,mmap_mode='r'); X,Y,Z=m.X,m.Y,m.Z; dT,dA,eA,d0,no=m.dT,m.dA,m.eA,m.d0,m.no; ang=np.arctan2(X/.19,(Z+.01)/.135); print('medan',time.time()-T0,flush=True)
        dekat=eA<.09; celah=lambda w:w*ss((-.335-Y)/.08)-eA; kr=lambda a:Y-(a-.16*np.clip(Z,-.06,.10))
        def mg(o,bf): return np.where(dekat&(np.abs(X)>.16)&(dA-.0095<bf),kel(m,o),-1.).astype(np.float32)
    if AR=='a':
        # ---- kaus kaki wol panjang (hose): dua kaki terpisah, bertelapak, diikat ke celana dalam
        kk=np.minimum(g.S(g.tutup(dT,.016,.004,1,True),.004),dT+.002); kp=np.minimum(g.S(g.tutup(dT,.035,.004),.007)-.001,dT+.001); wp=ss((yA+.05-Y)/.05); kk=kk*(1-wp)+kp*wp; del kp,wp
        sis=np.arctan2(np.abs(X)-J['knee'][0],Z-J['knee'][2])
        ker=bump(Y,yA+.015,yA+.13,.03,.07)*np.sin(Y*2*np.pi/.030+1.3*no+np.cos(sis))+.8*bump(Y,yK-.10,yK-.01,.03,.04)*np.sin(Y*2*np.pi/.034+1.6*no+.8*np.sin(sis))
        hs=kk-.0088-.0012*no-.0020*ker; atas=Y-(yC-.055+np.clip(np.abs(X)-.05,0,.12)*.75)
        jala(g,'hose__wol',mx(hs,-(hs+.0085),atas,.0045-np.abs(X)),13000); hsS=mx(hs,atas).astype(np.float32)
        del ker,atas; gc.collect()
        # ---- sepatu kulit setinggi mata kaki
        fk=ujung_sepatu(m,np.minimum(g.S(g.tutup(np.minimum(dT,hs+.004),.055,.006,2,True),.006),hs+.001),.022); tb_=Y-(yA+.058+.020*ss((-(Z-J['ankle'][2]))/.05)-.010*ss((Z-J['ankle'][2]-.03)/.04)); bt=fk-.0050-.0006*no
        sol=yF-.0055; jala(g,'sepatu__kulit',mx(bt,-(bt+.0065),tb_,sol-Y),9000); bT=mx(bt,tb_).astype(np.float32)
        jala(g,'sepatu__sol',mn(mx(bt-.0022,Y-(yF+.0045),sol-.0045-Y),np.sqrt((bt+.0020)**2+(tb_+.0015)**2)-.0038),6000)
        pisah('sepatu__kulit',hsS,.0018,bt.astype(np.float32),g)
        del kk,fk,sis,tb_
        del bt; gc.collect()
        # ---- kemeja linen: longgar, sampai paha
        tT=np.minimum(g.S(g.tutup(np.maximum(dT,Y+.106),.060,.004,2,True),.010),g.S(dT,.006)+.008); rk=g.tutup(np.maximum(dT,Y-(yH+.03)),.14,.012,3,True)
        bw=np.minimum(tT,rk+.002); pj=rok(Y,yC-.13); q_=np.minimum(np.maximum(bw-.0065-.0012*no-pj*(.0085+.0055*np.sin(m.ang*9+.9*no)),celah(.030)),g.S(dA,.004)-.0058-.0012*no); q_=np.minimum(q_,np.where(Y<yC+.02,hsS-.004,9)); q_=g.S(q_,.004); jt=jatuh(g,q_.copy(),yH+.03); wj=ss((yH+.05-Y)/.05); jt=g.S(jt,.009); q_=np.minimum(q_,jt)*wj+q_*(1-wj); q_=g.S(q_,.003); del jt,wj   # di bawah pinggul kain menggantung lurus, tidak mengikuti selangkangan
        hemK=yC-.110
        jala(g,'kemeja__linen',mx(q_,-(q_+.0080),kr(-.122),hemK-Y+.004*np.sin(m.ang*9),mg(-.010,tT)),11000); pisah('kemeja__linen',np.minimum(d0,hsS),.0016,q_.astype(np.float32),g)

        [sp(n,A) for n,A in dict(hsS=hsS,q_=q_,bw=bw).items()]
    if AR=='b':
        hsS,q_,bw=mu('hsS'),mu('q_'),mu('bw')
        # ---- aketon: berisi, dijahit tegak, berkerah tegak
        hemA=yC-.175; pj=rok(Y,hemA); bd=bw-.0165-.024*pj*(1+.06*no); bd=jatuh(g,bd,yH+.02); bd=np.where(Y<yH+.05,g.S(bd,.006),bd); bd=np.maximum(bd,celah(.045)).astype(np.float32); ln=g.S(dA,.004)-.0135
        pin=.0085*np.exp(-((Y-(yW-.012))/.020)**2); bd=np.where(eA<.030,bd,bd+pin); gb=g.S(np.minimum(bd,ln),.005); gb=np.minimum(gb,np.minimum(bd,ln)+.002)
        sL,aL=lengan_koor(m); isL=ss((bd-ln+.004)/.012)*dekat
        alur=lambda a,n:np.sqrt(np.clip(1-(2*((a*n/(2*np.pi))%1)-1)**2,0,1))
        pr=(alur(ang,36)*(1-isL)+alur(aL,12)*isL).astype(np.float32); pr=g.S(pr,.0025); amp=.0105*(1-.55*np.exp(-((Y-(yW-.012))/.022)**2)*(1-isL))
        del ln,pin,isL,sL,aL,pj; kq=kr(-.106); sl=mg(-.004,bd); amp=amp*(.25+.75*ss(-np.where(sl>-.9,sl,-1)/.035))*(.3+.7*ss(-kq/.03))*(.3+.7*ss((Y-hemA)/.035)); ak=(gb+.0030-amp*pr-.0010*no).astype(np.float32); del pr,amp; gc.collect(); del bd; bk=np.where(np.abs(X)<.16,slit(X,Y,yC-.045,.09,.002),-1.)
        ak=ak.astype(np.float32); jala(g,'aketon__lapis',mx(ak,-(gb+.0120),kq,hemA-Y,sl,bk),42000); aK=mx(ak,kq,hemA-Y,sl).astype(np.float32); sp('aK',aK); del aK; sp('ak',ak); gc.collect()
        pisah('aketon__lapis',np.minimum(q_,hsS).astype(np.float32),.0018,ak,g)
        # pinggiran dijahit: bis linen di kerah, ujung lengan, dan kelim
        gs=g.S(ak,.006); tp_=lambda e,d=.0045,r=.0066:np.sqrt((e+.0020)**2+(gs+d)**2)-r
        jala(g,'aketon__bis',mn(tp_(kq),mx(tp_(hemA-Y),bk),np.where(sl>-.9,tp_(np.where(sl>-.9,sl,0)),9),mx(ak-.0016,-(gb+.0125),np.abs(bk+.003)-.0048,hemA-Y,np.where(np.abs(X)<.16,-1.,9))),9000); del gs
        np.save(SIM+'aketon_dalam.npy',ambil(ak,g,lapis['aketon__lapis'][0])<-.0055)
        lapis['kemeja__linen']=muat_lapis('kain_a.npy')['kemeja__linen']; tekan('kemeja__linen',gb.astype(np.float32),-.002,lambda V:(np.abs(V[:,0])>.12)&(np.abs(V[:,0])<.22)&(V[:,1]<-.20)&(V[:,1]>-.46),g)
        print('badan selesai',time.time()-T0,flush=True);
    if AR=='c':
        gg=Grid((-.47,yF-.04,-.40),(.01,yF,.0),.004); gg.lo=np.array([-.47,yF-.04,-.40])
        # ---- kepala: topi linen (coif) dan tudung wol
        g2,e0,n2=kisi_kepala(); X2,Y2,Z2=g2.X,g2.Y,g2.Z; S=g2.S; T=lambda f,r,sm=.004:g2.tutup(f,r,sm,1); d=np.where(Y2>-.115,np.maximum(e0,np.abs(X2)-.0795),e0); an2=np.arctan2(X2,Z2+.02)
        dhi=np.maximum(d,-.150-Y2); dh=np.minimum(S(T(dhi,.040),.004),dhi+.0025); elp=lambda a,b,y0:(np.sqrt((X2/a)**2+((Y2-y0)/b)**2)-1)*a
        hal=lambda a,b,k:np.maximum(a,b)+np.maximum(k-np.abs(a-b),0)**2/(4*k); muka=hal(Y2-(.050+.006*np.exp(-(X2/.03)**2)),(.022+.10*np.clip(Y2+.02,0,.08)+.10*np.clip(-.05-Y2,0,.06))-Z2,.035); bawah=(-.092-.10*np.clip(-Z2-.02,0,.05))-Y2; tp=dh-.0042-.0005*n2
        jl=.0011*np.exp(-(X2/.0022)**2)*(Z2<.09); ko=mx(tp-jl,-(dh-.0004),np.where(Z2>-.03,-muka,-1.),bawah); dk=S(T(np.maximum(d,-.122-Y2),.06),.003); dk=np.minimum(dk,np.maximum(d,-.122-Y2)+.001)
        ko=np.minimum(ko,mx(dk-.0040,-(dk-.0004),np.abs(Z2-.0185+.22*(Y2+.07))-.0085,Y2+.055)); ko=np.minimum(ko,np.where(Z2>-.03,np.sqrt(muka**2+(tp+.0010)**2)-.0030,9)); ko=np.where(bawah>-.004,np.maximum(ko,np.minimum(bawah,np.where(Y2<-.05,mx(dk-.0040,-(dk-.0004),np.abs(Z2-.0185+.22*(Y2+.07))-.0085),9))),ko); jala(g2,'coif__linen',ko,11000)
        aA=Grid.ke(gg,np.load('/tmp/panah_aK.npy',mmap_mode='r'),g2); koS=np.maximum(tp,bawah)
        isi=mn(koS,d,np.where(Y2<-.055,dk-.0040,9),aA); dm=np.minimum(T(isi,.050,.005),isi); w=np.clip((-.10-Y2)/.09,0,1); dm=np.minimum(S(dm,.007),isi+.0012)-.0056-.0007*n2-w*np.clip(.0025+.0014*n2+.0038*np.sin(an2*7+1.1*n2),0,.008)
        # ekor tudung (liripipe) pendek di belakang kepala
        te=np.array([[0,.030,-.100],[0,.005,-.128],[.002,-.045,-.147],[.004,-.10,-.146],[.004,-.155,-.152]]); r_=np.array([.030,.024,.017,.013,.010]); ek=np.full(X2.shape,9.,np.float32)
        for a,b,ra,rb in zip(te[:-1],te[1:],r_[:-1],r_[1:]): ab=b-a; t_=np.clip(((X2-a[0])*ab[0]+(Y2-a[1])*ab[1]+(Z2-a[2])*ab[2])/(ab@ab),0,1); ek=np.minimum(ek,np.sqrt((X2-a[0]-t_*ab[0])**2+(Y2-a[1]-t_*ab[1])**2+(Z2-a[2]-t_*ab[2])**2)-(ra+(rb-ra)*t_))
        h_=np.clip(.5+.5*(dm-ek)/.012,0,1); du=(dm*(1-h_)+ek*h_-.012*h_*(1-h_)); muka2=hal(hal(Y2-.0475,-.1215-Y2,.030),(.034+.10*np.clip(Y2+.02,0,.08)+.16*np.clip(-.06-Y2,0,.07))-Z2,.045); klim=np.sqrt(X2**2+(Y2+.155)**2+(Z2+.015)**2)-.200+.0012*n2; klim=np.where(Y2>-.10,-.05,klim)
        jala(g2,'tudung__wol',mx(du,-(dm+.0040),np.where(Z2>-.02,-muka2,-1.),klim),17000)
        roll=mx(np.sqrt(muka2**2+(du+.0010)**2)-.0036,np.where(Z2>-.02,-1.,1.)); jala(g2,'tudung__bis',mn(roll,np.where(Y2<-.12,np.sqrt((klim+.0015)**2+(du+.0010)**2)-.0040,9)),8000); pisah('tudung__wol',np.minimum(aA,koS+.0015),.0036,du.astype(np.float32),g2); pisah('tudung__bis',aA,.0040,(du-.001).astype(np.float32),g2)
        np.savez(SIM+'panah_kepala.npz',du=np.maximum(du,klim).astype(np.float32),tp=tp.astype(np.float32),d=d.astype(np.float32),lo=g2.lo,h=g2.h)
simpan_lapis(f'kain_{AR}.npy'); print('selesai',time.time()-T0)
