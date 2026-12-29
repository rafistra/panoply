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
with antre():
    m=medan_badan(.004); g=m.g;  X,Y,Z=m.X,m.Y,m.Z; d0,dA,dT,eA,no,ang=m.d0,m.dA,m.dT,m.eA,m.no,m.ang; del m.d0,d0; gc.collect()
    bump=lambda y,a,b,h1=.05,h2=.05:ss((y-a)/h1)*ss((b-y)/h2); rok=lambda y1:ss((yW-Y)/(yW-y1))
    kel=lambda off:np.maximum(*[(sg*X-J['hand'][0])*fdir[0]+(Y-J['hand'][1])*fdir[1]+(Z-J['hand'][2])*fdir[2]-off for sg in(1,-1)])
    dekat=eA<.09; mg=lambda o,bf:np.where(dekat&(np.abs(X)>.16)&(dA-.0095<bf),kel(o),-1.).astype(np.float32); celah=lambda w:w*ss((-.335*k-Y)/.08)-eA
    # ---- celana wol, ujungnya masuk ke bot
    kk=np.minimum(g.S(g.tutup(dT,.016,.004,1,True),.004),dT+.002); sis=np.arctan2(np.abs(X)-J['knee'][0],Z-J['knee'][2]); gem=.018*bump(Y,yK-.055,yH+.02,.06,.25)
    kaki=kk-.0055-gem*(1+.12*no)-bump(Y,yK-.06,yH,.05,.12)*(.0038*np.sin(sis*8+.8*no)+.0018*np.sin(sis*17+no))-.0060*ss((Y-(yH-.02))/.05); kaki=np.maximum(g.S(kaki,.004),.0035-np.abs(X)-.10*ss((Y-(yC-.05))/.03)).astype(np.float32)
    jala(g,'celana__wol',mx(kaki,-(kaki+.0090),Y-(yH+.075),(yA+.05)-Y),7000)
    # ---- gutul: bot kulit tinggi bersol kempa tebal, ujungnya dinaikkan sesudah jadi
    fk=np.minimum(g.S(g.tutup(dT,.055,.006,2,True),.008),dT+.001); wf_=ss((yA+.075-Y)/.05); bt=np.minimum(kk,fk)*(1-wf_)+fk*wf_-.0125-.0014*no*ss((Y-yA)/.05)-.0035*ss((yA+.02-Y)/.05); bt=np.minimum(g.S(bt,.004),kk-.0085).astype(np.float32)
    tk=(Y-yA)/(yK-yA); axx=lambda i:J['ankle'][i]+(J['knee'][i]-J['ankle'][i])*tk; ph=np.arctan2(np.abs(X)-axx(0),Z-axx(2)); at_=Y-(yK-.075+.012*np.cos(ph))
    jala(g,'gutul__kulit_bot',mx(bt,-(bt+.0095),at_,yF-.004-Y),7500)
    sol=mx(bt-.0026,-(bt+.030),Y-(yF+.0085),yF-.010-Y); bis=mx(bt-.0030,-(bt+.0065),np.abs(at_+.012)-.0125); lis=mx(bt-.0024,-(bt+.0065),np.abs(np.abs(ph)-1.57)*.05-.0030,at_,(yF+.01)-Y)
    jala(g,'gutul__kempa',mn(sol,bis),4500); jala(g,'gutul__lis',lis,4200)
    del fk,wf_,tk,ph,at_,sis,gem,sol,bis,lis,bt,kk; gc.collect()
    # ---- badan pakaian atas
    tT=np.minimum(g.S(g.tutup(np.maximum(dT,Y+.106*k),.060,.004,2,True),.010),g.S(dT,.006)+.008); tQ=np.minimum(g.S(g.tutup(np.maximum(dT,Y+.106*k),.130,.006,2,True),.016),tT); rk=g.tutup(np.maximum(dT,Y-(yH+.03)),.14,.012,3,True)
    q_=np.minimum(np.maximum(tT-.0045-.0010*no,celah(.030)),g.S(dA,.004)-.0045-.0010*no); kr=lambda a:Y-(a*k-.16*np.clip(Z,-.06,.10)); slit=lambda y0,lb:np.where(Y<y0,(.004+lb*(y0-Y))-np.abs(X),-1.)
    leher=kr(-.104); jala(g,'baju__sutra',mx(q_,-(q_+.0085),leher,(yH+.045)-Y,mg(-.010,tT)),5500); gc.collect()
    # ---- deel: mantel panjang, rok lebar berlipit dari pinggang
    hem=yA+.150; bd=np.minimum(tQ,rk+.002)-.0095-.052*rok(hem)**1.15*(1+.06*no); bd=jatuh_kain(g,bd,yH+.02); del tT,tQ,rk,dT; gc.collect(); ln=g.S(dA,.004)-.0085-.0012*no; no2=g.S(no,.06); no2/=no2.std()
    pj=rok(hem); lip=.0012+.0014*no*ss((Y-yW)/.03); bT=g.S(bd-lip,.005)-.0010-pj**.7*(.0075*np.sin(ang*13+.9*no2)+.0030*np.sin(ang*27+no2)); bT=np.minimum(bT,q_*0+bd+.004)
    bT=np.minimum(bT,np.where(np.abs(X)<.20,q_-.0050,9)).astype(np.float32)                       # badan+rok tanpa lengan
    # lengan: agak longgar di atas, menyempit di pergelangan, berkerut
    S0,E0,H0=J['shoulder'],J['elbow'],J['hand']; f1=(H0-S0)/np.linalg.norm(H0-S0); su=((np.abs(X)-S0[0])*f1[0]+(Y-S0[1])*f1[1]+(Z-S0[2])*f1[2])/np.linalg.norm(H0-S0)
    del lip,pj; gc.collect(); lg=ln-.0055*bump(su,.02,.92,.25,.35)-.0022*np.sin(su*46+1.2*no2)*bump(su,.18,1.05,.2,.05); lg=np.minimum(lg,q_-.0040); del su,ln; gc.collect()
    bT=np.where(Y<yW,np.maximum(bT,.034*ss((-.335*k-Y)/.08)-eA),np.maximum(bT,.045*ss((-.335*k-Y)/.08)-np.where((np.abs(X)<.18)&(dA-.0085>bd),eA,9))).astype(np.float32)
    cb=g.S(np.minimum(bT,lg),.004); cb=np.minimum(cb,np.minimum(bT,lg)+.0015).astype(np.float32)
    kq=kr(-.120); uj=mg(.004,bd)
    np.savez(D_+'antara.npz',**{n:np.asarray(x,np.float32) for n,x in dict(cb=cb,kq=kq,uj=uj,bT=bT,bd=bd,dA=dA,eA=eA,no2=no2,ang=ang,q_=q_,kaki=kaki).items()})
np.save(D_+'kain_a.npy',np.array(dict(lapis),dtype=object),allow_pickle=True)
