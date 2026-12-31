# kain: jubah tebal sampai lutut, gulungan kerah, celana pendek lebar, pembebat betis, sepatu berujung persegi -> kain.npy, luar_*.npz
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
    kb=-1.100; jala(g,'jubah__kain_jubah',mx(jk,-(jk+.0095),buang,kb-Y),9000)
    # pita kerah gelap: sepanjang tepi luar sampai pinggang, tepi dalam hanya di atas persilangan, juga tengkuk, ujung lengan, dan kelim
    pt=np.where(dp&(Y<-.10)&(Y>-.56),np.abs(g1_-.013)-.0150,.05); pd=np.where(dp&(Y<-.10)&(Y>-.232),np.abs(g2_-.013)-.0150,.05); tk=np.where(~dp|(Y>-.13),np.abs(blk+.012)-.0145,.05)
    ker=mn(pt,np.maximum(pd,g1_),tk); jala(g,'jubah__kain_ungu',mx(jk-.0036,-(jk+.0070),ker,buang-.0016),4200)
    pm=np.where(dp&(Y<-.10)&(Y>-.56),np.abs(g1_-.0315)-.0040,.05); jala(g,'jubah__kain_merah',mx(jk-.0030,-(jk+.0070),pm,buang-.0016),1500)
    uj=mx(-(hj+.034),hj-.0010,.10-aX); jala(g,'jubah__kain_ungu2',mx(lg-.0022,-(lg+.0075),uj),1500); um=mx(np.abs(hj+.039)-.0050,.10-aX); jala(g,'jubah__kain_merah2',mx(lg-.0018,-(lg+.0075),um),900)
    # gulungan kerah tebal di leher: dua lilitan yang berlapis, terbuka sedikit di depan
    yc=-.127-.34*np.clip(Z,-.07,.09)+.04*np.clip(-Z,0,.07); d0=g.S(g.tutup(dT,.030,.006,2,True),.006); lu=.0011*np.sin(ang*17+Y*150)
    for nm,yo,tb,tg in(('kerah__kain_ungu',.002,.0185,.0210),('kerah__kain_merah',-.0180,.0215,.0120)): q=(np.sqrt((np.maximum(d0+.003,0)/tb)**2+((Y-yc-yo)/tg)**2)-1)*min(tb,tg)-lu; jala(g,nm,mx(q,-(d0+.002),aX-.115),2600 if 'ungu' in nm else 1800)
    np.savez(SINI+'luar_atas.npz',jk=jk,bdn=bdn,lg=lg,lo=g.lo,h=g.h); JB=(jk.copy(),g.lo.copy()); del X,Y,Z,eA,aX,dA,dT,buang,ker,pt,pd,pm,um,tk,uj,hj,q,d0,yc,lu,lg,bdn,jk,g1_,g2_,blk,g; gc.collect()
    # ================= celana dan pembebat betis =================
    m=irisan(yF-.04,-.50); g=m.g; X,Y,Z,dT,no=m.X,m.Y,m.Z,m.dT,m.no; del m; aX=np.abs(X)
    kk=np.minimum(g.S(g.tutup(dT,.030,.006,2,True),.006),dT+.004); pj=g.tutup(np.maximum(dT,Y-(yH+.06)),.085,.010,2,True); wq=bump(Y,yC-.14,yH+.02,.08,.05); kc=np.minimum(kk,pj*wq+kk*(1-wq)); del pj,wq,kk; kc=g.S(kc,.004).astype(F4)
    sis=np.arctan2(aX-J['knee'][0],Z-J['knee'][2]); gem=.0165*bump(Y,-1.45,yH+.02,.05,.22)
    kaki=kc-.0080-gem*(1+.10*no)-bump(Y,-1.45,yH,.05,.12)*(.0040*np.sin(sis*8+.8*no)+.0014*np.sin(sis*17+no)); del gem; kaki=np.maximum(g.S(kaki,.004),.0035-aX-.10*ss((Y-(yC-.075))/.03)).astype(F4)
    jr=np.full(g.n,-.2,F4); a0=int(round((g.lo[1]-JB[1][1])/.004)); b0=max(-a0,0); nn=min(g.n[1]-b0,JB[0].shape[1]-(a0+b0)); jr[:,b0:b0+nn]=JB[0][:,a0+b0:a0+b0+nn]; jr[Y<-1.097]=-.2; kaki=np.maximum(kaki,jr+.0092).astype(F4); del jr,JB
    jala(g,'celana__kain_celana',mx(kaki,-(kaki+.0080),Y-(yW-.045),-1.212-Y),4800)
    # pembebat: pita kain dililit miring, tiap putaran menindih putaran di bawahnya
    at_=Y-(yK-.050); pw=.052; f_=((Y-yA)/pw+sis/(2*np.pi)+.004*no)%1; ky=kc-.0072-.0034*(1-f_)*ss(f_/.10); jala(g,'pembebat__kain_pembebat',mx(ky,-(ky+.0085),at_,(yA-.004)-Y),6200)
    kt_=kc-.0125; jala(g,'pembebat__tali_kain',mx(kt_-.0010,-(kt_+.0060),np.abs(at_+.016)-.0062),1500)
    np.savez(SINI+'luar_bawah.npz',kaki=kaki,ky=np.where(at_<0,ky,.2).astype(F4),lo=g.lo,h=g.h); del kc,kaki,ky,X,Y,Z,aX,dT,no,sis,g; gc.collect()
    # ================= sepatu: ujung persegi, sisi rendah, tumit tinggi, bertali di punggung kaki =================
    m=irisan(yF-.04,yA+.09,('dT',)); g=m.g; X,Y,Z,dT=m.X,m.Y,m.Z,m.dT; aX=np.abs(X)
    fk=g.S(g.tutup(dT,.040,.006,2,True),.007); v=MANEKIN['manekin'][0]; v=v[(v[:,0]>0)&(v[:,1]<yF+.035)]; c=v[:,[0,2]].mean(0); w_=np.linalg.svd(v[:,[0,2]]-c)[2][0]; w_=w_*np.sign(w_[1]); s_=np.array([w_[1],-w_[0]]); q=(v[:,[0,2]]-c)@np.stack([w_,s_],1); dp_=q[:,0]>.03; L0,S0,S1=q[:,0].max(),q[dp_,1].min(),q[dp_,1].max(); print('kaki: panjang',np.ptp(q[:,0]).round(3),'lebar',(S1-S0).round(3),'arah',w_.round(2))
    a_=(aX-c[0])*w_[0]+(Z-c[1])*w_[1]; b_=(aX-c[0])*s_[0]+(Z-c[1])*s_[1]; tg_=np.interp(a_,[L0-.10,L0-.03,L0+.006],[.050,.031,.026])+yF; kt=mx(a_-(L0+.001),(L0-.075)-a_,np.abs(b_-(S0+S1)/2)-(S1-S0)/2+.002,Y-tg_,(yF-.004)-Y); kt=g.S(kt.astype(F4),.005)
    k_=np.maximum(.012-np.abs(np.minimum(fk,dT)-kt),0)/.012; sp=(np.minimum(np.minimum(fk,dT),kt)-k_**2*.012/4)-.0070; mul=(yF+.050)+.030*ss((-.035-(a_-q[:,0].min()-.075))/.05)+.006*ss((a_-.02)/.03)
    jala(g,'sepatu__kaus',mx(np.minimum(fk,dT)-.0045,-(np.minimum(fk,dT)+.0040),Y-(yA+.030),(yF+.012)-Y),1800)
    jala(g,'sepatu__kain_sepatu',mx(sp,-(sp+.0066),Y-mul,(yF-.004)-Y),4200); tp=np.abs(Y-mul+.003)-.0036; jala(g,'sepatu__tepi_sepatu',mx(sp-.0014,-(sp+.0050),tp),1700)
    tl=np.minimum(np.abs(a_-(L0-.125)-.0*Y)-.0040,np.abs(Y-(yA+.004)+.25*(a_-.0)*0)-.0040); jala(g,'sepatu__tali_kain',mx(np.minimum(fk,dT)-.0098,-(np.minimum(fk,dT)+.0040),tl,(yF+.030)-Y),1500)
    j0=int((yF-g.lo[1])/g.h); al=np.minimum(fk,kt)[:,j0:j0+9].min(1); al=N.gaussian_filter(al,1.2)-.0095; al3=np.repeat(al[:,None,:],g.n[1],1); h_=np.abs(Y-(yF-.0005))-.0065; jala(g,'sepatu__sol',np.sqrt(np.maximum(al3+.003,0)**2+np.maximum(h_+.003,0)**2)-.003+np.minimum(np.maximum(al3+.003,h_+.003),0),2200)
    np.savez(SINI+'luar_kaki.npz',sp=sp.astype(F4),lo=g.lo,h=g.h)
o={}
for n,q in lapis.items(): o[n.rstrip('23')]=q[:3] if n.rstrip('23') not in o else tuple(np.concatenate([o[n.rstrip('23')][i],q[i]]) for i in(0,1))+(np.concatenate([o[n.rstrip('23')][2],np.asarray(q[2])+len(o[n.rstrip('23')][0])]),)
simpan('kain.npy',o); jumlah(o)
