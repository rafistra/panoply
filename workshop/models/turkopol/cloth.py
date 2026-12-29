# lapisan lunak turkopol (turunan norman/cloth.py).  python3 cloth.py a|b|c|d
# a: hose, sepatu, kemeja   b: tunik   c: baju empuk dan baju rantai   d: topi linen, tudung rantai, kotak dada
import sys; sys.path.insert(0,'/home/claude/zirah/bengkel/norman'); from helpers import *; os.chdir('/home/claude/zirah/bengkel/turkopol')
T0=time.time(); AR=sys.argv[1]; F='/tmp/turk_%s.npy'; sp_=lambda n,A:np.save(F%n,np.asarray(A,np.float32)); mu=lambda n:np.load(F%n,mmap_mode='r'); tik=lambda s:print('--',s,round(time.time()-T0),flush=True)
with antre():
    m=medan(); g=m.g; X,Y,Z=m.X,m.Y,m.Z; dT,dA,eA,d0,no,ang=m.dT,m.dA,m.eA,m.d0,m.no,m.ang
    dekat=np.asarray(eA)<.11; celah=lambda w:w*ss((-.335-Y)/.08)-eA; kr=lambda a:Y-(a-.16*np.clip(Z,-.06,.10)); tik('medan')
    if AR=='a':
        # ---- hose wol, dua kaki terpisah
        kk=np.minimum(g.S(g.tutup(dT,.016,.004,1,True),.004),dT+.002); kp=np.minimum(g.S(g.tutup(dT,.035,.004),.007)-.001,dT+.001); wp=ss((yA+.05-Y)/.05); kk=kk*(1-wp)+kp*wp; del kp,wp
        sis=np.arctan2(np.abs(X)-J['knee'][0],Z-J['knee'][2]); ker=bump(Y,yK-.06,yK+.05,.03,.04)*np.sin(Y*2*np.pi/.034+1.6*no+.8*np.sin(sis))
        hs=kk-.0080-.0010*no-.0020*ker; atas=Y-(yC-.055+np.clip(np.abs(X)-.05,0,.12)*.75)
        jala(g,'hose__wolhose',mx(hs,-(hs+.0085),atas,.0045-np.abs(X)),9500); hsS=mx(hs,atas).astype(np.float32); del ker,atas,sis; gc.collect()
        # ---- bot tinggi sampai bawah lutut (ikon Sinai)
        fk=ujung_sepatu(m,np.minimum(g.S(g.tutup(np.minimum(dT,hs+.004),.050,.006,2,True),.006),hs+.0005),.020); sis=np.arctan2(np.abs(X)-J['ankle'][0],Z-J['ankle'][2]); tb_=Y-(yK-.052+.016*ss((Z-J['knee'][2]+.02)/.06))
        rp=bump(Y,yA-.005,yA+.10,.03,.05)*np.sin(Y*2*np.pi/.030+1.3*no+.9*np.sin(sis)); lo=ss((Y-yA-.06)/.12); bt=fk-.0058-.0008*no-.0055*lo-.0016*rp
        sol=yF-.0055; jala(g,'bot__kulit_merah',mx(bt,-(bt+.0062),tb_,sol-Y),15000); bT=mx(bt,tb_).astype(np.float32)
        jala(g,'bot__sol',mn(mx(bt-.0022,Y-(yF+.0045),sol-.0045-Y),mx(bt-.0016,-(bt+.004),np.abs(tb_+.004)-.0036)),6000); pisah('bot__kulit_merah',hsS,.0018,bt.astype(np.float32),g); jala(g,'bot__lis',mx(bt-.0018,-(bt+.0045),np.abs(tb_+.013)-.0085),3500); sp_('kaki',np.minimum(hsS,bT)); del kk,fk,tb_,bt,rp,sis,lo; gc.collect(); tik('kaki')
        # ---- kemeja linen
        tT=np.minimum(g.S(g.tutup(np.maximum(dT,Y+.106),.060,.004,2,True),.010),g.S(dT,.006)+.008); rk=g.tutup(np.maximum(dT,Y-(yH+.03)),.14,.012,3,True)
        bw=np.minimum(tT,rk+.002).astype(np.float32); del tT,rk; hemK=yC-.13; pj=rok(Y,hemK)
        q_=np.minimum(np.minimum(np.maximum(jatuh(g,(bw-.0060-.0011*no-pj*(.0110+.0060*np.sin(ang*9+.9*no))).astype(np.float32),yH+.005),celah(.050)),np.maximum(dT,Y+.30)-.0050),g.S(dA,.004)-.0052-.0010*no); q_=np.minimum(q_,np.where(Y<yC+.02,hsS-.004,9)); q_=g.S(q_,.004)
        mgk=np.where(dekat&(np.abs(X)>.16)&(dA-.0095<bw),kel(m,-.018),-1.).astype(np.float32)
        jala(g,'kemeja__linen',mx(q_,-(q_+.0080),kr(-.134),hemK-Y+.004*np.sin(ang*9),mgk),6500); pisah('kemeja__linen',np.minimum(d0,hsS),.0016,q_.astype(np.float32),g)
        lb=np.minimum(g.S(g.tutup(np.maximum(dT,Y+.106),.110,.010,3,True),.014),bw+.001).astype(np.float32); sp_('lb',lb); sp_('hsS',hsS); sp_('bw',bw); sp_('q_',mx(q_,kr(-.134),hemK-Y))
    if AR=='b':
        # ---- tunik wol selutut, lengannya panjang dan sempit di hasta
        bw,q_,hsS,lb=mu('bw'),mu('q_'),mu('hsS'),mu('lb'); sL,aL=lengan_koor(m); hemT=yK-.010; pj=rok(Y,hemT); no2=g.S(no,.05); no2/=no2.std()
        lp=pj**.8*(.0100*np.sin(ang*8+.8*no2)+.0045*np.sin(ang*17+1.1*no2)); tl=ss((-.27-Y)/.10)*ss((Y-yW+.06)/.10); bd=np.minimum(bw,lb+.001)-.0108-.0012*no-.036*pj-lp-tl*(.0030*np.sin(ang*9+1.5*no2)+.0015*np.sin(ang*19+no2)+.0025)+.0060*np.exp(-((Y-yW)/.030)**2); bd=np.minimum(bd,np.where(Y<yW,hsS-.012,9)); bd=jatuh(g,bd,yH-.02); bd=np.where(Y<yH+.05,g.S(bd,.006),bd); bd=np.minimum(np.maximum(bd,celah(.060)-.022*ss((-.64-Y)/.06)),np.maximum(dT,Y+.30)-.0085).astype(np.float32); sp_('tb',bd); del lp,no2,pj,tl; gc.collect()
        ker=bump(sL,L1_+.05,L1_+L2_-.02,.05,.03)*np.sin(sL*2*np.pi/.024+1.2*no+.9*np.cos(aL)); ln=g.S(dA,.004)-.0098-.0009*no-.0030*ss((L1_-.02-sL)/.12)-.0021*ker; gb=g.S(np.minimum(bd,ln),.005); gb=np.minimum(gb,np.minimum(bd,ln)+.0015); del ker,ln; gc.collect()
        gb=np.minimum(gb,q_-.0040).astype(np.float32); kq=kr(-.126); mg_=np.where(dekat&(np.abs(X)>.16)&(dA-.0095<bd),kel(m,-.004),-1.).astype(np.float32)
        jala(g,'tunik__wol',mx(gb,-(gb+.0085),kq,hemT-Y,mg_),17000); pisah('tunik__wol',np.minimum(q_,hsS).astype(np.float32),.0016,gb,g); sp_('gb',mx(gb,kq,hemT-Y,mg_)); sp_('gbp',gb)
        bi=mx(gb-.0016,-(gb+.0065)); jala(g,'tunik__pinggir',mn(mx(bi,np.abs(kq+.005)-.0080),mx(bi,np.abs(hemT+.012-Y)-.0135),mx(bi,np.where(mg_>-.9,np.abs(mg_+.010)-.0120,9))),9000); pisah('tunik__pinggir',gb,.0009,(gb-.0016).astype(np.float32),g)
    if AR=='c':
        # ---- baju rantai lengan pendek sampai paha, belahan depan dan belakang (ikon Sinai)
        bw,gb,gbp,hsS,lb,tb=mu('bw'),mu('gb'),mu('gbp'),mu('hsS'),mu('lb'),mu('tb'); sL,aL=lengan_koor(m); no2=g.S(no,.06); no2/=no2.std()
        hemR=yC-.150; pj=rok(Y,hemR); dada=ss((-.24-Y)/.10)*ss((Y-yW)/.05); tor=.0020*np.sin(ang*11+1.2*no2)*ss((-.30-Y)/.12)+.0009*no
        blus=.0100*np.exp(-((Y-yW-.045)/.032)**2)-.0070*np.exp(-((Y-(yW-.004))/.017)**2); lp=pj**.8*(.0085*np.sin(ang*9+.9*no2)+.0035*np.sin(ang*19+1.2*no2))*(.25+.75*ss((np.abs(X)-.03)/.05))
        bd=lb-.0205-.0030*dada-blus-tor-.034*pj-lp; bd=np.where(Y<yW-.045,jatuh(g,bd.copy(),yW-.075),bd); bd=np.where(Y<yH+.05,g.S(bd,.006),bd); bd=np.minimum(np.maximum(bd,celah(.066)-.20*ss((-.640-Y)/.05)),np.maximum(dT,Y+.30)-.0150)
        bd=np.minimum(bd,np.where((eA>.050)|(Y<-.70),tb-.0068,9)).astype(np.float32); del lp,blus,tor,dada,pj; gc.collect()
        U=.062; t=np.clip((sL-.06)/L1_,0,1.2); lon=.0205+.0085*t**1.6; xc=SH[0]+(SH[1]-Y)/(SH[1]-EL_[1])*(EL_[0]-SH[0]); fi=ss((xc+.005-np.abs(X))/.030)*ss((-.32-Y)/.05); lon=lon*(1-fi)+.0175*fi; del xc,fi
        ln=g.S(dA,.006)-lon-.0020*np.sin(aL*5+1.1*no2)*ss((sL-.10)/.10); ln=np.where(sL>L1_-U+.05,.06,ln).astype(np.float32)
        dl_=ln<bd-.002; h_=g.S(np.minimum(bd,ln),.007); wq=ss((-.35-Y)/.05); h_=np.minimum(h_,np.minimum(bd,ln)+.0025); h_=h_*(1-wq)+np.minimum(g.S(bd,.003),g.S(ln,.003))*wq; del wq,ln,t,lon; gc.collect()
        h_=np.minimum(h_,np.where((sL<L1_-U+.02)&(eA<.026),gbp-.0050,9)).astype(np.float32); h_=np.minimum(h_,np.where(Y>-.36,gbp-.0050,9)).astype(np.float32)
        kR=kr(-.150); sl=np.where((dl_|(eA<.040))&(np.abs(X)>.15)&(sL>.05),sL-(L1_-U),-1.).astype(np.float32); bk=np.where(np.abs(X)<.16,slit(X,Y,yC-.045,.055,.003),-1.).astype(np.float32); bk=np.where(np.abs(Z)<.02,-1.,bk)
        jala(g,'baju__rantai',mx(h_,-(h_+.0085),kR,hemR-Y,sl,bk),22000); pisah('baju__rantai',np.array(gb),.0022,h_,g,maks=.008)
        bi=mx(h_-.0020,-(h_+.0065)); jala(g,'baju__pita',mn(mx(bi,np.abs(kR+.006)-.0075),mx(bi,np.abs(hemR+.006-Y)-.0080,bk),mx(bi,np.where(sl>-.9,np.abs(sl+.005)-.0080,9)),mx(bi,np.abs(bk+.006)-.0062,hemR-Y,np.where(np.abs(X)<.16,-1.,9),Y-(yC-.045))),11000); pisah('baju__pita',h_,.0011,(h_-.002).astype(np.float32),g)
        sp_('hb',np.minimum(bd,tb)); sp_('h_',h_); sp_('hS',mx(h_,kR,hemR-Y,sl)); tik('rantai')
    if AR=='d':
        ko_=lambda n:Grid.ke(g,mu(n),g2)
        g2,e0,n2=kisi_kepala((-.33,-.53,-.24),(.33,None,.26)); X2,Y2,Z2=g2.X,g2.Y,g2.Z; S=g2.S; T=lambda f,r,sm=.004:g2.tutup(f,r,sm,1); d=np.where(Y2>-.115,np.maximum(e0,np.abs(X2)-.0795),e0); an2=np.arctan2(X2,Z2+.02)
        dhi=np.maximum(d,-.150-Y2); dh=np.minimum(S(T(dhi,.040),.004),dhi+.0025); elp=lambda a,b,y0:(np.sqrt((X2/a)**2+((Y2-y0)/b)**2)-1)*a
        # ---- topi linen berisi tipis, bertali dagu
        muka=elp(.0625,.0785,-.038); bawah=(-.092-.10*np.clip(-Z2-.02,0,.05))-Y2; tp=dh-.0046-.0004*n2; jl=.0011*np.exp(-(X2/.0022)**2)*(Z2<.09)
        ko=mx(tp-jl,-(dh-.0004),np.where(Z2>-.005,-muka,-1.),bawah); dk=S(T(np.maximum(d,-.122-Y2),.06),.003); dk=np.minimum(dk,np.maximum(d,-.122-Y2)+.001); ko=np.minimum(ko,mx(dk-.0048,-(dk-.0004),np.abs(Z2-.030+.22*(Y2+.07))-.0105,Y2+.055)); ko=g2.S(ko.astype(np.float32),.0012); rl=np.sqrt((muka-.0006)**2+(tp+.0018)**2)-.0029; ko=np.minimum(ko,mx(rl,bawah,.004-Z2)); jala(g2,'coif__linen',ko,7500)
simpan_lapis(f'kain_{AR}.npy'); tik('selesai')
