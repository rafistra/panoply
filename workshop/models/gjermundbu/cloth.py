# kain: tunik wol berlengan panjang, celana wol, lilitan betis, sepatu kulit semata kaki, baju rantai -> kain.npy, luar_*.npz
from toolkit import *
import gc
F4=np.float32
with antre():
    m=irisan(-1.16,.16); g=m.g; X,Y,Z,dT,dA,eA,no=m.X,m.Y,m.Z,m.dT,m.dA,m.eA,m.no; del m; aX=np.abs(X); ang=np.arctan2(X,Z+.01)
    # ================= tunik: badan, rok dari pinggul, lengan panjang yang menyempit =================
    d1=np.maximum(dT,Y+.106); bdn=g.S(g.tutup(d1,.060,.004,2,True),.010)-.0070-.0012*np.sin(ang*13+1.5*no)*bump(Y,-.56,-.30,.05,.08)
    rk=g.S(g.tutup(d1,.150,.012,2,True),.012); w=ss((-.56-Y)/.14); bw=np.clip((-.62-Y)/.42,0,1); lp=np.sin(ang*9+.9*no+.7*np.sin(ang*3))*.5+.5
    rk=jatuh_kain(g,rk.copy(),-.70)-.0070-.040*bw-(.0190*lp-.004)*bw**.8
    bdn=(bdn*(1-w)+rk*w-.0055*ss((-.50-Y)/.08)).astype(F4); del rk,w,lp,d1
    f1=u_(P['elbow']-P['shoulder']); f2=u_(P['hand']-P['elbow']); s2=(aX-P['elbow'][0])*f2[0]+(Y-P['elbow'][1])*f2[1]+(Z-P['elbow'][2])*f2[2]; L1=np.linalg.norm(P['elbow']-P['shoulder'])
    lg=g.S(dA,.005)-.0084-.0030*bump(s2,-.20,.10,.10,.10)-.0014*(1+np.sin(Y*74+1.4*no+ang*2))-.0012*np.sin(s2*2*np.pi/.022+no)*ss((s2-.10)/.06)
    hj=mx(*[((sg*X-J['hand'][0])*fdir[0]+(Y-J['hand'][1])*fdir[1]+(Z-J['hand'][2])*fdir[2]+.018) for sg in(1,-1)]); lg=np.where(aX>.12,np.maximum(lg,hj),.2).astype(F4)
    bd2=np.where((Y<-.36)&(aX>.10),np.maximum(bdn,.006-lg*1.),bdn); ba=np.minimum(bd2,lg); jk=np.minimum(g.S(ba,.004),ba+.002).astype(F4); del ba,bd2; gc.collect()
    # leher bulat dengan belahan pendek di depan
    blk=Y-(-.104-.10*np.clip(Z,-.08,.05)); bel=np.where((Z>.0)&(Y>-.215),.0075*np.clip((Y+.215)/.06,0,1)-aX,-.05); buang=np.maximum(blk,bel); kb=-1.020
    jala(g,'tunik__wol_tunik',mx(jk,-(jk+.0068),buang,kb-Y),9000)
    pt=np.maximum(np.abs(blk+.0105)-.0105,bel); pb=np.where((Z>0)&(Y<-.115),np.maximum(np.abs(aX-.0165)-.0095,-.222-Y),.05); pq=np.where((Z>0),np.maximum(aX-.026,np.abs(Y+.226)-.0085),.05); jala(g,'tunik__pita_tenun',mx(jk-.0026,-(jk+.0066),mn(pt,pb,pq),buang-.0010),3600)
    jala(g,'tunik__pita_tenun2',mx(lg-.0022,-(lg+.0072),mx(-(hj+.022),hj-.0010,.10-aX)),1400)
    jala(g,'tunik__pita_tenun3',mx(jk-.0022,-(jk+.0076),Y-(kb+.026),(kb-.0012)-Y),2000)
    # ================= baju rantai: longgar, sampai pinggul, lengan sampai atas siku, terikat sabuk =================
    s1=((aX-P['shoulder'][0])*f1[0]+(Y-P['shoulder'][1])*f1[1]+(Z-P['shoulder'][2])*f1[2])/L1; YS=-.590; no2=g.S(no,.05); no2/=no2.std()
    bz=g.S(g.tutup(bdn,.090,.010,2,True),.008); bz=np.minimum(bz,bdn+.004); bz=g.S(bz,.006)-.0062-.0030*ss((-.24-Y)/.10)
    bz=bz-.0095*np.exp(-((Y-YS-.046)/.026)**2)+.0050*np.exp(-((Y-YS)/.016)**2)-.0014*np.sin(ang*10+1.3*no2)*bump(Y,-.86,-.30,.05,.12); w=ss((-.63-Y)/.08); bz=np.where(Y<-.60,jatuh_kain(g,bz.copy(),-.625),bz)-(.0040+.0045*np.sin(ang*8+no2))*w
    lz=g.S(lg,.006)-.0060-.0100*ss((s1-.12)/.45)-.0013*np.sin(s1*2*np.pi/.20+no2+ang); lz=np.where(aX>.10,lz,.2)
    kh=np.clip(.5+.5*(lz-bz)/.022,0,1); zr=lz*(1-kh)+bz*kh-.022*kh*(1-kh); zr=np.where(Y<-.42,np.minimum(bz,lz),zr); zr=np.minimum(zr,jk-.0042); zr=g.S(zr.astype(F4),.0035); zr=np.minimum(zr,jk-.0036).astype(F4); bz=bz.astype(F4); lz=np.minimum(lz,.05).astype(F4)
    YH_=-.835; SU=.86; blr=Y-(-.128-.22*Z)      # leher rantai sedikit lebih lebar dari leher tunik
    pdr=ss((s1-.40)/.20); la=np.where(aX>.10,lz+.0048*ss((s1-.30)/.06)*(lz<bz-.003)+.060*pdr,.2); kh=np.clip(.5+.5*(la-bz)/.022,0,1); zb=la*(1-kh)+bz*kh-.022*kh*(1-kh); zb=np.minimum(zb,jk-.0042+.070*pdr+.0045*ss((s1-.30)/.06)*(aX>.12)); zb=np.minimum(g.S(zb.astype(F4),.0035),bz+.0005)      # lengan memudar di bawah ketiak, jadi badan rantai tertutup rapat
    badan_=np.where(Y<-.42,bz,zb); jala(g,'baju__rantai',mx(badan_,-(badan_+.0062),blr,YH_-Y),13000)
    jala(g,'lenganr__rantai',(lambda q:mx(q,-(q+.0062),(s1-SU)*L1,(.10-s1)*L1,.12-aX))(lz+.0085*ss((.36-s1)/.10)),5200)
    np.savez(SINI+'luar_atas.npz',jk=jk,bdn=bdn,lg=lg,zr=zr,bz=bz,lz=lz,lo=g.lo,h=g.h); JB=(jk.copy(),g.lo.copy()); del X,Y,Z,eA,aX,dA,dT,buang,pt,pb,pq,hj,lg,bdn,jk,blk,g,zr,bz,lz,badan_,no,no2; gc.collect()
    # ================= celana dan lilitan betis =================
    m=irisan(yF-.04,-.50); g=m.g; X,Y,Z,dT,no=m.X,m.Y,m.Z,m.dT,m.no; del m; aX=np.abs(X)
    kk=np.minimum(g.S(g.tutup(dT,.030,.006,2,True),.006),dT+.004); pj=g.tutup(np.maximum(dT,Y-(yH+.06)),.085,.010,2,True); wq=bump(Y,yC-.14,yH+.02,.08,.05); kc=np.minimum(kk,pj*wq+kk*(1-wq)); del pj,wq,kk; kc=g.S(kc,.004).astype(F4)
    sis=np.arctan2(aX-J['knee'][0],Z-J['knee'][2]); gem=.009*bump(Y,yK-.085,yH+.02,.045,.22)
    kaki=kc-.0078-gem*(1+.10*no)-bump(Y,yK-.085,yH,.045,.10)*(.0030*np.sin(sis*8+.8*no)+.0012*np.sin(sis*17+no)); del gem; kaki=np.maximum(g.S(kaki,.004),.0035-aX-.10*ss((Y-(yC-.130))/.03)).astype(F4)
    jr=np.full(g.n,-.2,F4); a0=int(round((g.lo[1]-JB[1][1])/.004)); b0=max(-a0,0); nn=min(g.n[1]-b0,JB[0].shape[1]-(a0+b0)); jr[:,b0:b0+nn]=JB[0][:,a0+b0:a0+b0+nn]; jr[Y<-1.018]=-.2; kaki=np.maximum(kaki,jr+.0092); kaki=np.where(Y>-.72,np.minimum(kaki,dT-.0024),kaki).astype(F4); del jr,JB
    jala(g,'celana__wol_celana',mx(kaki,-(kaki+.0078),Y-(yW-.045),(yA+.085)-Y),5600)
    at_=Y-(yK-.080); pw=.066; f_=((Y-yA)/pw+sis/(2*np.pi)+.004*no)%1; ky=np.minimum(kc-.0072,g.S(kaki,.004)-.0022)-.0030*(1-f_)*ss(f_/.10); jala(g,'lilitan__wol_lilitan',mx(ky,-(ky+.0085),at_,(yA-.004)-Y),6400)
    kt_=kc-.0118; jala(g,'lilitan__tali_wol',mx(kt_-.0010,-(kt_+.0060),np.abs(at_+.014)-.0052),1500)
    np.savez(SINI+'luar_bawah.npz',kaki=kaki,ky=np.where(at_<0,ky,.2).astype(F4),lo=g.lo,h=g.h); del kc,kaki,ky,X,Y,Z,aX,dT,no,sis,g; gc.collect()
    # ================= sepatu balik (turnshoe) setinggi mata kaki =================
    m=irisan(yF-.04,yA+.14,('dT',)); g=m.g; X,Y,Z,dT=m.X,m.Y,m.Z,m.dT
    q=np.load(SINI+'luar_bawah.npz'); i0=int(round((g.lo[1]-q['lo'][1])/.004)); ky=q['ky'][:,i0:i0+g.n[1]]; dl=np.minimum(dT,np.where(Y>yA-.006,ky,.2)); fk=g.S(g.tutup(dl-.0055,.064,.006,2,True),.009); sp=np.minimum(fk-.0030,dl-.0040); mul=(yA+.058)-.020*ss((Z+.02)/.05)      # mulut sepatu setinggi mata kaki
    jala(g,'sepatu__kulit_sepatu',mx(sp,-(sp+.0062),Y-mul,(yF-.004)-Y),4600); jala(g,'sepatu__tepi_sepatu',mx(sp-.0014,-(sp+.0050),np.abs(Y-mul+.004)-.0036),1700)
    j0=int((yF-g.lo[1])/g.h); al=fk[:,j0:j0+9].min(1); al=N.gaussian_filter(al,1.5)-.0040; al3=np.repeat(al[:,None,:],g.n[1],1); h_=np.abs(Y-(yF-.0005))-.0048; jala(g,'sepatu__sol',np.sqrt(np.maximum(al3+.003,0)**2+np.maximum(h_+.003,0)**2)-.003+np.minimum(np.maximum(al3+.003,h_+.003),0),2000)
    np.savez(SINI+'luar_kaki.npz',sp=sp.astype(F4),lo=g.lo,h=g.h)
o={}
for n,q in lapis.items(): o[n.rstrip('23')]=q[:3] if n.rstrip('23') not in o else tuple(np.concatenate([o[n.rstrip('23')][i],q[i]]) for i in(0,1))+(np.concatenate([o[n.rstrip('23')][2],np.asarray(q[2])+len(o[n.rstrip('23')][0])]),)
simpan('kain.npy',o); jumlah(o)
