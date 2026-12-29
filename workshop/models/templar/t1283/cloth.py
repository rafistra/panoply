# pakaian biara: jubah wol gelap sampai mata kaki, topi wol.  python3 cloth.py
import sys; sys.path[:0]=['/home/claude/zirah/bengkel/norman']; from helpers import *
F='/tmp/norman_%s.npy'; mu=lambda n:np.load(F%n,mmap_mode='r')
with antre():
    m=medan(); g=m.g; X,Y,Z=m.X,m.Y,m.Z; dT,dA,eA,d0,no,ang=m.dT,m.dA,m.eA,m.d0,m.no,m.ang; dekat=np.asarray(eA)<.11; celah=lambda w:w*ss((-.335-Y)/.08)-eA; kr=lambda a:Y-(a-.16*np.clip(Z,-.06,.10))
    bw,q_,hsS,lb=mu('bw'),mu('q_'),mu('hsS'),mu('lb'); sL,aL=lengan_koor(m); hemT=yA+.035; no2=g.S(no,.05); no2/=no2.std(); pj=np.clip((yW-Y)/(yW-hemT),0,1)
    bT=mu('kaki'); L=pj**.9; lp=L*(.0150*np.sin(ang*8+.8*no2)+.0060*np.sin(ang*17+1.1*no2)); tl=ss((-.27-Y)/.10)*ss((Y-yW+.06)/.10)
    dasar_=g.tutup(np.minimum(bw,lb+.001).astype(np.float32),.16,.010,3,True); w=ss((yW-.02-Y)/.20); bd=np.minimum(bw,lb+.001)*(1-w)+np.minimum(dasar_,np.minimum(bw,lb+.001))*w-.0118-.0012*no-.062*L-lp-tl*(.0036*np.sin(ang*9+1.5*no2)+.0018*np.sin(ang*19+no2)+.0040)+.0065*np.exp(-((Y-yW)/.030)**2)
    bd=np.minimum(bd,np.where(Y<yW,np.minimum(hsS,bT)-.012,9)).astype(np.float32); bd=jatuh(g,bd,yH-.02); bd=np.where(Y<yH+.05,g.S(bd,.006),bd); bd=np.minimum(np.maximum(bd,celah(.060)-.05*ss((-.62-Y)/.06)),np.maximum(dT,Y+.30)-.0085).astype(np.float32); del lp,no2,tl,dasar_; gc.collect()
    ker=bump(sL,L1_-.02,L1_+L2_-.02,.05,.03)*np.sin(sL*2*np.pi/.034+1.2*no+.9*np.cos(aL)); ln=g.S(dA,.004)-.0120-.0009*no-.0060*ss((sL-.06)/.12)-.0050*ss((sL-L1_)/.14)-.0024*ker; gb=g.S(np.minimum(bd,ln),.005); gb=np.minimum(gb,np.minimum(bd,ln)+.0015); del ker,ln; gc.collect()
    gb=np.minimum(gb,q_-.0040).astype(np.float32); kq=kr(-.122); mg_=np.where(dekat&(np.abs(X)>.16)&(dA-.0125<bd),kel(m,.004),-1.).astype(np.float32)
    jala(g,'jubah__wolgelap',mx(gb,-(gb+.0085),kq,hemT-Y,mg_),26000); pisah('jubah__wolgelap',np.minimum(q_,np.minimum(hsS,bT)).astype(np.float32),.0016,gb,g); np.savez('/tmp/tkh/t/jb.npz',d=mx(gb,kq,hemT-Y,mg_).astype(np.float32),lo=g.lo,h=g.h)
    bi=mx(gb-.0014,-(gb+.0060)); jala(g,'jubah__pinggir',mx(bi,np.abs(kq+.004)-.0060),2500)
    # topi wol bulat, pas di kepala, bibirnya dilipat
    g2,e0,n2=kisi_kepala((-.16,-.16,-.18),(.16,None,.16)); X2,Y2,Z2=g2.X,g2.Y,g2.Z; d=np.where(Y2>-.115,np.maximum(e0,np.abs(X2)-.0795),e0); dh=np.minimum(g2.S(g2.tutup(np.maximum(d,.0-Y2),.05,.004,1),.005),np.maximum(d,.0-Y2)); an=np.arctan2(X2,Z2+.02); bib=.036-.020*ss((-Z2+.02)/.10)-Y2; tp=dh-.0062-.0005*n2-.0060*ss((Y2-.085)/.05); jala(g2,'topi__wolputih',mx(tp,-(tp+.0040),bib),6000)
    lp2=mx(tp-.0036,-(tp+.0010),bib+.0005,-(bib+.021)); jala(g2,'topi__lipat',lp2,5000)
simpan_lapis('kain.npy'); print({n:len(q[2]) for n,q in lapis.items()})
