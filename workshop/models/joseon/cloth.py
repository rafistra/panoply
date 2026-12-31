# kain: cheollik berlipit sampai bawah lutut dengan kerah silang, celana putih, sepatu bot kulit hitam -> kain.npy, luar_*.npz
from toolkit import *
import gc
F4=np.float32
with antre():
    m=irisan(-1.29,.16); g=m.g; X,Y,Z,dT,dA,eA,no=m.X,m.Y,m.Z,m.dT,m.dA,m.eA,m.no; del m; aX=np.abs(X); ang=np.arctan2(X,Z+.01)
    # ================= jubah: badan, rok yang jatuh dari pinggul, lengan =================
    d1=np.maximum(dT,Y+.106); bdn=g.S(g.tutup(d1,.060,.004,2,True),.010)-.0085-.0013*np.sin(ang*13+1.5*no)*bump(Y,-.56,-.30,.05,.08)
    rk=g.S(g.tutup(d1,.150,.012,2,True),.012); NL=38; w=ss((-.56-Y)/.12); bw=np.clip((-.62-Y)/.60,0,1); lp=np.sin(ang*11+.9*no+.6*np.sin(ang*3))*.5+.5
    a2=ang+.02*no; lp=np.abs((a2*NL/(2*np.pi)+.03*np.sin(ang*5+no))%1-.42)*2; lp=np.clip(lp,0,1); rk=jatuh_kain(g,rk.copy(),-.70)-.0085-.050*bw-(.0135*lp-.004)*np.clip((-.60-Y)/.20,0,1)**.7*(1+.5*bw)-.006*np.sin(ang*4+1.2*no)*bw
    bdn=(bdn*(1-w)+rk*w-.0065*ss((-.50-Y)/.08)).astype(F4); del rk,w,lp,d1
    f1=u_(P['elbow']-P['shoulder']); f2=u_(P['hand']-P['elbow']); s2=(aX-P['elbow'][0])*f2[0]+(Y-P['elbow'][1])*f2[1]+(Z-P['elbow'][2])*f2[2]; L2=np.linalg.norm(P['hand']-P['elbow'])
    lg=g.S(dA,.005)-.0092-.0090*bump(s2,-.10,.16,.12,.06)-.0022*(1+np.sin(s2*92+1.4*no+ang*2))*bump(s2,-.25,.18,.05,.04)
    hj=mx(*[((sg*X-J['hand'][0])*fdir[0]+(Y-J['hand'][1])*fdir[1]+(Z-J['hand'][2])*fdir[2]+.022) for sg in(1,-1)]); lg=np.where(aX>.12,np.maximum(lg,hj),.2).astype(F4); del no
    bd2=np.where((Y<-.36)&(aX>.10),np.maximum(bdn,.006-lg*1.),bdn)   # celah tipis antara lengan dan badan di bawah ketiak
    ba=np.minimum(bd2,lg); jk=np.minimum(g.S(ba,.004),ba+.002).astype(F4); del ba,bd2; gc.collect()
    # kerah silang: sisi kiri pemakai menutup sisi kanan, turun ke pinggang kanan pemakai
    dp=(Z>-.03); xk=lambda y:.062-.60*(-.135-y)                  # tepi luar (dari leher kiri pemakai turun ke kanan pemakai)
    xd=lambda y:-.062+.60*(-.135-y); g1_=(X-xk(Y))*.857; g2_=(xd(Y)-X)*.857       # positif = kain
    blk=Y-(-.100-.10*np.clip(Z,-.08,.05)); buang=np.maximum(np.where(dp&(Y>-.30),-np.maximum(np.minimum(g1_,.05),np.minimum(g2_,.05)),-.05),blk)
    kb=-1.232; jala(g,'cheollik__kain_biru',mx(jk,-(jk+.0095),buang,kb-Y),15000)
    # pita kerah gelap: sepanjang tepi luar sampai pinggang, tepi dalam hanya di atas persilangan, juga tengkuk, ujung lengan, dan kelim
    pt=np.where(dp&(Y<-.10)&(Y>-.56),np.abs(g1_-.013)-.0150,.05); pd=np.where(dp&(Y<-.10)&(Y>-.232),np.abs(g2_-.013)-.0150,.05); tk=np.where(~dp|(Y>-.13),np.abs(blk+.012)-.0145,.05)
    ker=mn(np.where(Y>-.30,pt+.0055,pt+.0015),np.maximum(pd+.0055,g1_),tk+.004); jala(g,'cheollik__kain_putih',mx(jk-.0030,-(jk+.0070),ker,buang-.0016),4200)
    # pita kain di pergelangan: tiga lilitan menahan lengan baju
    for k_ in range(3): jala(g,'cheollik__kain_pita'+str(k_+2),mx(lg-.0030-.0022*np.sqrt(np.clip(1-((hj+.026+.0125*k_+.002*np.sin(ang*3+k_))/.0074)**2,0,1)),-(lg+.0040),np.abs(hj+.026+.0125*k_)-.0072,.10-aX),900)
    np.savez(SINI+'luar_atas.npz',jk=jk,bdn=bdn,lg=lg,lo=g.lo,h=g.h); JB=(jk.copy(),g.lo.copy()); del X,Y,Z,eA,aX,dA,dT,buang,ker,pt,pd,tk,hj,lg,bdn,jk,g1_,g2_,blk,g; gc.collect()
    # ================= celana dan pembebat betis =================
    m=irisan(yF-.04,-.50); g=m.g; X,Y,Z,dT,no=m.X,m.Y,m.Z,m.dT,m.no; del m; aX=np.abs(X)
    kk=np.minimum(g.S(g.tutup(dT,.030,.006,2,True),.006),dT+.004); pj=g.tutup(np.maximum(dT,Y-(yH+.06)),.085,.010,2,True); wq=bump(Y,yC-.14,yH+.02,.08,.05); kc=np.minimum(kk,pj*wq+kk*(1-wq)); del pj,wq,kk; kc=g.S(kc,.004).astype(F4)
    sis=np.arctan2(aX-J['knee'][0],Z-J['knee'][2]); gem=.0150*bump(Y,-1.36,yH+.02,.05,.22)
    kaki=kc-.0080-gem*(1+.10*no)-bump(Y,-1.45,yH,.05,.12)*(.0040*np.sin(sis*8+.8*no)+.0014*np.sin(sis*17+no)); del gem; kaki=np.maximum(g.S(kaki,.004),.0035-aX-.10*ss((Y-(yC-.075))/.03)).astype(F4)
    jr=np.full(g.n,-.2,F4); a0=int(round((g.lo[1]-JB[1][1])/.004)); b0=max(-a0,0); nn=min(g.n[1]-b0,JB[0].shape[1]-(a0+b0)); jr[:,b0:b0+nn]=JB[0][:,a0+b0:a0+b0+nn]; jr[Y<-1.229]=-.2; kaki=np.maximum(kaki,jr+.0092).astype(F4); del jr,JB
    jala(g,'celana__kain_putih',mx(kaki,-(kaki+.0080),Y-(yW-.045),-1.420-Y),5200)
    np.savez(SINI+'luar_bawah.npz',kaki=kaki,lo=g.lo,h=g.h); KK=kaki.copy(); del kc,kaki,X,Y,Z,aX,dT,no,sis,g; gc.collect()
    # ================= sepatu bot: laras sampai bawah betis, ujung sedikit terangkat, sol tebal rata =================
    m=irisan(yF-.04,-1.20,('dT','no')); g=m.g; X,Y,Z,dT,no=m.X,m.Y,m.Z,m.dT,m.no; del m; aX=np.abs(X); kc=KK[:,:g.n[1]]; assert kc.shape==tuple(g.n),(kc.shape,g.n)
    dl=np.minimum(dT,np.where(Y>yA+.05,kc,.2)); ft=g.S(g.tutup(dT,.064,.006,2,True),.008); bt=g.S(np.minimum(np.where(Y<yA+.06,ft,.2),dl).astype(F4),.008); kn=np.sin(np.arctan2(aX-J['ankle'][0],Z-J['ankle'][2])+.6)*.8; kerut=.0022*np.sin((Y-yA)*2*np.pi/.038+kn+1.1*no)*bump(Y,yA+.03,yA+.10,.03,.05)
    sp=np.minimum(bt-.0045-.0050*ss((Y-(yA+.02))/.12)-kerut,dl-.0052).astype(F4); sp=g.S(sp,.003); sp=np.maximum(sp,.0030-aX-.1*(Y<yA+.03)); atas=-1.352+.006*np.clip((Z-J['knee'][2])/.05,-1,1)
    jala(g,'sepatu__kulit_bot',mx(sp,-(sp+.0055),Y-atas,(yF-.004)-Y),6800); jala(g,'sepatu__lis_bot',np.maximum(np.hypot(sp+.0026,(Y-atas+.004)*.6)-.0046,-.2),1300)
    j0=int((yF-g.lo[1])/g.h); al=np.minimum(ft,dT)[:,j0:j0+9].min(1); al=N.gaussian_filter(al,1.5)-.0068; al3=np.repeat(al[:,None,:],g.n[1],1); h_=np.abs(Y-(yF+.0005))-.0062; jala(g,'sepatu__sol',np.sqrt(np.maximum(al3+.003,0)**2+np.maximum(h_+.003,0)**2)-.003+np.minimum(np.maximum(al3+.003,h_+.003),0),1700)
    np.savez(SINI+'luar_kaki.npz',sp=sp.astype(F4),lo=g.lo,h=g.h)
o={}
for n,q in lapis.items(): o[n.rstrip('234')]=q[:3] if n.rstrip('234') not in o else tuple(np.concatenate([o[n.rstrip('234')][i],q[i]]) for i in(0,1))+(np.concatenate([o[n.rstrip('234')][2],np.asarray(q[2])+len(o[n.rstrip('234')][0])]),)
simpan('kain.npy',o); jumlah(o)
