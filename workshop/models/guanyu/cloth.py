# kain: jubah berkerah silang sampai lutut, celana yang diikat di bawah lutut, pembebat betis, sepatu -> kain.npy, luar.npz
from toolkit import *
import gc
F4=np.float32
with antre():
    m=irisan(-1.20,.16); g=m.g; X,Y,Z,dT,dA,eA,no=m.X,m.Y,m.Z,m.dT,m.dA,m.eA,m.no; del m; aX=np.abs(X); ang=np.arctan2(X,Z+.01)
    # ================= jubah: badan, rok yang jatuh dari pinggul, lengan =================
    d1=np.maximum(dT,Y+.106); bdn=g.S(g.tutup(d1,.060,.004,2,True),.010)-.0085-.0013*np.sin(ang*13+1.5*no)*bump(Y,-.56,-.30,.05,.08)
    rk=g.S(g.tutup(d1,.150,.012,2,True),.012); w=ss((-.56-Y)/.14); bw=np.clip((-.62-Y)/.48,0,1); lp=np.sin(ang*11+.9*no+.6*np.sin(ang*3))*.5+.5
    rk=jatuh_kain(g,rk.copy(),-.70)-.0085-.030*bw-(.0165*lp-.004)*bw**.8
    bdn=(bdn*(1-w)+rk*w-.0065*ss((-.50-Y)/.08)).astype(F4); del rk,w,lp,d1
    f1=u_(P['elbow']-P['shoulder']); f2=u_(P['hand']-P['elbow']); s2=(aX-P['elbow'][0])*f2[0]+(Y-P['elbow'][1])*f2[1]+(Z-P['elbow'][2])*f2[2]; L2=np.linalg.norm(P['hand']-P['elbow'])
    lg=g.S(dA,.005)-.0088-.0050*ss((s2+.10)/.18)-.0016*(1+np.sin(Y*74+1.4*no+ang*2))
    hj=mx(*[((sg*X-J['hand'][0])*fdir[0]+(Y-J['hand'][1])*fdir[1]+(Z-J['hand'][2])*fdir[2]+.022) for sg in(1,-1)]); lg=np.where(aX>.12,np.maximum(lg,hj),.2).astype(F4); del no
    bd2=np.where((Y<-.36)&(aX>.10),np.maximum(bdn,.006-lg*1.),bdn)   # celah tipis antara lengan dan badan di bawah ketiak
    ba=np.minimum(bd2,lg); jk=np.minimum(g.S(ba,.004),ba+.002).astype(F4); del ba,bd2; gc.collect()
    # kerah silang: sisi kiri pemakai menutup sisi kanan, turun ke pinggang kanan pemakai
    dp=(Z>-.03); xk=lambda y:.062-.60*(-.135-y)                  # tepi luar (dari leher kiri pemakai turun ke kanan pemakai)
    xd=lambda y:-.062+.60*(-.135-y); g1_=(X-xk(Y))*.857; g2_=(xd(Y)-X)*.857       # positif = kain
    blk=Y-(-.100-.10*np.clip(Z,-.08,.05)); buang=np.maximum(np.where(dp&(Y>-.30),-np.maximum(np.minimum(g1_,.05),np.minimum(g2_,.05)),-.05),blk)
    kb=-1.075; jala(g,'jubah__kain_jubah',mx(jk,-(jk+.0070),buang,kb-Y),9000)
    # pita kerah gelap: sepanjang tepi luar sampai pinggang, tepi dalam hanya di atas persilangan, juga tengkuk, ujung lengan, dan kelim
    pt=np.where(dp&(Y<-.10)&(Y>-.56),np.abs(g1_-.013)-.0150,.05); pd=np.where(dp&(Y<-.10)&(Y>-.232),np.abs(g2_-.013)-.0150,.05); tk=np.where(~dp|(Y>-.13),np.abs(blk+.012)-.0145,.05)
    ker=mn(pt,np.maximum(pd,g1_),tk); jala(g,'jubah__kain_kerah',mx(jk-.0036,-(jk+.0070),ker,buang-.0016),4200)
    uj=mx(-(hj+.030),hj-.0010,.10-aX); jala(g,'jubah__kain_kerah2',mx(lg-.0022,-(lg+.0075),uj),1500)
    jala(g,'jubah__kain_kerah3',mx(jk-.0022,-(jk+.0078),Y-(kb+.030),(kb-.0012)-Y),1900)
    np.savez(SINI+'luar_atas.npz',jk=jk,bdn=bdn,lg=lg,lo=g.lo,h=g.h); JB=(jk.copy(),g.lo.copy()); del X,Y,Z,eA,aX,dA,dT,buang,ker,pt,pd,tk,uj,hj,lg,bdn,jk,g1_,g2_,blk,g; gc.collect()
    # ================= celana dan pembebat betis =================
    m=irisan(yF-.04,-.50); g=m.g; X,Y,Z,dT,no=m.X,m.Y,m.Z,m.dT,m.no; del m; aX=np.abs(X)
    kk=np.minimum(g.S(g.tutup(dT,.030,.006,2,True),.006),dT+.004); pj=g.tutup(np.maximum(dT,Y-(yH+.06)),.085,.010,2,True); wq=bump(Y,yC-.14,yH+.02,.08,.05); kc=np.minimum(kk,pj*wq+kk*(1-wq)); del pj,wq,kk; kc=g.S(kc,.004).astype(F4)
    sis=np.arctan2(aX-J['knee'][0],Z-J['knee'][2]); gem=.013*bump(Y,yK-.085,yH+.02,.045,.22)
    kaki=kc-.0080-gem*(1+.10*no)-bump(Y,yK-.085,yH,.045,.10)*(.0034*np.sin(sis*9+.8*no)+.0014*np.sin(sis*19+no)); del gem; kaki=np.maximum(g.S(kaki,.004),.0035-aX-.10*ss((Y-(yC-.075))/.03)).astype(F4)
    jr=np.full(g.n,-.2,F4); a0=int(round((g.lo[1]-JB[1][1])/.004)); b0=max(-a0,0); nn=min(g.n[1]-b0,JB[0].shape[1]-(a0+b0)); jr[:,b0:b0+nn]=JB[0][:,a0+b0:a0+b0+nn]; jr[Y<-1.072]=-.2; kaki=np.maximum(kaki,jr+.0092).astype(F4); del jr,JB
    jala(g,'celana__kain_celana',mx(kaki,-(kaki+.0080),Y-(yW-.045),(yA+.085)-Y),5600)
    # pembebat: pita kain dililit miring, tiap putaran menindih putaran di bawahnya
    at_=Y-(yK-.080); pw=.052; f_=((Y-yA)/pw+sis/(2*np.pi)+.004*no)%1; ky=np.minimum(kc-.0072,g.S(kaki,.004)-.0022)-.0034*(1-f_)*ss(f_/.10); jala(g,'pembebat__kain_pembebat',mx(ky,-(ky+.0085),at_,(yA-.004)-Y),6200)
    kt_=kc-.0125; jala(g,'pembebat__tali_kain',mx(kt_-.0010,-(kt_+.0060),np.abs(at_+.016)-.0062),1500)
    np.savez(SINI+'luar_bawah.npz',kaki=kaki,ky=np.where(at_<0,ky,.2).astype(F4),lo=g.lo,h=g.h); del kc,kaki,ky,X,Y,Z,aX,dT,no,sis,g; gc.collect()
    # ================= sepatu: kain di atas sol, ujung depan sedikit naik =================
    m=irisan(yF-.04,yA+.09,('dT',)); g=m.g; X,Y,Z,dT=m.X,m.Y,m.Z,m.dT
    fk=g.S(g.tutup(dT,.040,.006,2,True),.007); sp=np.minimum(fk,dT)-.0070; mul=(yA+.012)-.010*ss((Z-.02)/.04)      # mulut sepatu rendah di punggung kaki
    jala(g,'sepatu__kulit_sepatu',mx(sp,-(sp+.0066),Y-mul,(yF-.004)-Y),4200); tp=np.abs(Y-mul+.004)-.0042; jala(g,'sepatu__tepi_sepatu',mx(sp-.0016,-(sp+.0050),tp),1700)
    j0=int((yF-g.lo[1])/g.h); al=fk[:,j0:j0+9].min(1); al=N.gaussian_filter(al,1.5)-.0095; al3=np.repeat(al[:,None,:],g.n[1],1); h_=np.abs(Y-(yF-.0005))-.0065; jala(g,'sepatu__sol',np.sqrt(np.maximum(al3+.003,0)**2+np.maximum(h_+.003,0)**2)-.003+np.minimum(np.maximum(al3+.003,h_+.003),0),2200)
    np.savez(SINI+'luar_kaki.npz',sp=sp.astype(F4),lo=g.lo,h=g.h)
o={}
for n,q in lapis.items(): o[n.rstrip('23')]=q[:3] if n.rstrip('23') not in o else tuple(np.concatenate([o[n.rstrip('23')][i],q[i]]) for i in(0,1))+(np.concatenate([o[n.rstrip('23')][2],np.asarray(q[2])+len(o[n.rstrip('23')][0])]),)
simpan('kain.npy',o); jumlah(o)
