# kain: jama sutra bersilang, celana sempit, sepatu berujung lengkung, baju rantai terbuka di depan -> kain.npy, luar_*.npz
from toolkit import *
import gc
F4=np.float32; o={}
def ambil(nm,n2,fu=None,putar_=None,bagi=None):      # pindahkan jala terakhir ke o[nm]; fu(v) -> uv; putar_ = panjang satu keliling u; bagi(c) memilih segitiga yang dipakai
    v,n,f=[np.asarray(a) for a in (lapis[n2] if bagi else lapis.pop(n2))[:3]]; uv=None
    if bagi: f=f[bagi(v[f].mean(1))]; u_i,f=np.unique(f,return_inverse=True); f=f.reshape(-1,3); v,n=v[u_i],n[u_i]
    if fu is not None:
        uv=fu(v); f=f.copy()
        if putar_: u=uv[f][...,0]; bd=(u.max(1)-u.min(1))>putar_/2; k=np.unique(f[bd][u[bd]<u[bd].max(1,keepdims=True)-putar_/2]); pt=np.arange(len(v)); pt[k]=len(v)+np.arange(len(k)); g=f[bd]; f[bd]=np.where(u[bd]<u[bd].max(1,keepdims=True)-putar_/2,pt[g],g); v=np.concatenate([v,v[k]]); n=np.concatenate([n,n[k]]); uv=np.concatenate([uv,uv[k]+[putar_,0]])
    if nm in o: a=o[nm]; o[nm]=(np.concatenate([a[0],v]),np.concatenate([a[1],n]),np.concatenate([a[2],f+len(a[0])]))+((np.concatenate([a[3],uv]),) if uv is not None else ())
    else: o[nm]=(v,n,f)+((uv,) if uv is not None else ())
with antre():
    m=irisan(-1.26,.16); g=m.g; X,Y,Z,dT,dA,eA,no=m.X,m.Y,m.Z,m.dT,m.dA,m.eA,m.no; del m; aX=np.abs(X); ang=np.arctan2(X,Z+.01); YS=-.628; KB=-1.185
    d1=np.maximum(dT,Y+.106); bas=g.S(g.tutup(d1,.060,.004,2,True),.010); f1=u_(P['elbow']-P['shoulder']); f2=u_(P['hand']-P['elbow']); s2=(aX-P['elbow'][0])*f2[0]+(Y-P['elbow'][1])*f2[1]+(Z-P['elbow'][2])*f2[2]; L1=np.linalg.norm(P['elbow']-P['shoulder'])
    hj=mx(*[((sg*X-J['hand'][0])*fdir[0]+(Y-J['hand'][1])*fdir[1]+(Z-J['hand'][2])*fdir[2]+.016) for sg in(1,-1)]); sa=g.S(dA,.005)
    # ================= jama: badan pas, rok berlipit banyak sampai bawah lutut, lengan sempit panjang =================
    bdn=bas-.0066-.0010*np.sin(ang*11+1.5*no)*bump(Y,-.54,-.30,.05,.08); rk=g.S(g.tutup(d1,.150,.012,2,True),.012); w=ss((-.55-Y)/.14); bw=np.clip((-.60-Y)/.52,0,1); lp=np.sin(ang*15+.8*no+.5*np.sin(ang*3))*.5+.5
    rk=jatuh_kain(g,rk.copy(),-.70)-.0070-.062*bw-(.0165*lp-.004)*bw**.8; rk=g.S(rk.astype(F4),.0055)-.0010; bdn=bdn*(1-w)+rk*w-.0040*ss((-.50-Y)/.08); bdn=bdn.astype(F4); del rk,w,lp,d1,bas
    lg=sa-.0070-.0014*bump(s2,-.20,.10,.10,.10)-.0008*(1+np.sin(Y*74+1.4*no+ang*2))-.0010*np.sin(s2*2*np.pi/.018+no)*ss((s2-.12)/.06); lg=np.where(aX>.12,np.maximum(lg,hj),.2).astype(F4)
    bd2=np.where((Y<-.36)&(aX>.10),np.maximum(bdn,.006-lg),bdn); ba=np.minimum(bd2,lg); jk=np.minimum(g.S(ba,.004),ba+.002).astype(F4); del ba,bd2,sa; gc.collect()
    TB=np.clip(np.sqrt(sum(d*d for d in np.gradient(jk,g.h))),1,1.8).astype(F4)      # di lipatan curam kain ditebalkan supaya tidak sobek di kisi 4 mm
    # sisi kiri pemakai menutup sisi kanannya, diikat di bawah ketiak kanan
    e1=np.interp(Y,[-1.3,-.50,-.30,-.165,-.115],[-.118,-.118,-.075,0.,.044]).astype(F4)+.0025*np.sin(Y*19)*ss((-.62-Y)/.1); dp=ss((Z-.0)/.03); tl=ss((X-e1)/.0045)*dp*ss((.17-X)/.09)*ss((-.085-Y)/.03); fm=(jk-.0036*tl).astype(F4)
    blk=Y-(-.112-.10*np.clip(Z,-.08,.05)); V=np.where(Z>.010,np.minimum(e1-X,X+e1),-.05); buang=np.maximum(blk,V)
    jala(g,'m',mx(fm,-(jk+.0056*TB),buang,KB-Y),15000); NK=15; QL=.092; lgF,bdF=lg.copy(),bdn.copy(); lo0,h0=g.lo.copy(),g.h
    lgn=lambda c:(sampel(lgF,lo0,h0,c)<sampel(bdF,lo0,h0,c))&(np.abs(c[:,0])>.13); a1=u_(np.cross(f2,[0,0,1.])); a2=np.cross(f2,a1)
    def uvl(v): q=v*np.stack([np.sign(v[:,0]),1+0*v[:,0],1+0*v[:,0]],1)-P['elbow']; t=q@u_(f1+f2); sb=np.where(t[:,None]<0,t[:,None]*f1/(f1@u_(f1+f2)),t[:,None]*f2/(f2@u_(f1+f2))); r_=q-sb; return np.stack([np.arctan2(r_@a1,r_@a2)/(2*np.pi)*3,t/QL],1)      # sumbunya menekuk di siku: lengan atas lalu lengan bawah
    ambil('jama__sutra','m',lambda v:np.stack([np.arctan2(v[:,0],v[:,2]+.01)/(2*np.pi)*NK,-v[:,1]/QL],1),NK,lambda c:~lgn(c)); ambil('jama__sutra','m',uvl,3,lgn); lapis.pop('m')
    ds=-.0016; LP=.014; dep=np.where(Z>0,-1.,1.)
    jala(g,'p',mx(fm+ds*TB,-(jk+.0034*TB),e1-X,X-e1-LP,dep,blk+.0008,(KB+.030)-Y),2600); ambil('jama__pelisir','p')
    jala(g,'p',mx(jk+ds,-(jk+.0030),X+e1,-e1-LP-X,dep,blk+.0008,-.235-Y),500); ambil('jama__pelisir','p')
    jala(g,'p',mx(jk+ds-.0022,-(jk+.0030),blk+.0008,-(blk+.013),V,Z-.022),700); ambil('jama__pelisir','p')
    jala(g,'p',mx(fm+ds*TB,-(jk+.0034*TB),Y-(KB+.034),(KB-.0010)-Y),3400); nk=60; ambil('jama__pita_bunga','p',lambda v:np.stack([np.arctan2(v[:,0],v[:,2]+.01)/(2*np.pi)*nk,np.clip((v[:,1]-KB)/.034,0,1)*.92+.04],1),nk)
    jala(g,'p',mx(lg-.0014,-(lg+.0030),mx(-(hj+.012),hj-.0010,.10-aX)),700); ambil('jama__pelisir','p'); del buang,V,dep,tl; gc.collect()
    # ================= baju rantai: longgar, sampai paha, lengan sampai atas siku, terbuka di tengah depan =================
    s1=((aX-P['shoulder'][0])*f1[0]+(Y-P['shoulder'][1])*f1[1]+(Z-P['shoulder'][2])*f1[2])/L1; no2=g.S(no,.05); no2/=no2.std(); bdf=np.minimum(bdn,fm+0*fm+np.where(aX<.15,0.,.2)).astype(F4)
    bz=g.S(g.tutup(bdf,.090,.010,2,True),.008); bz=np.minimum(bz,bdf+.004); bz=g.S(bz,.006)-.0060-.0026*ss((-.24-Y)/.10)
    bz=bz+.0040*np.exp(-((Y-YS)/.018)**2)-.0012*np.sin(ang*10+1.3*no2)*bump(Y,-.93,-.62,.04,.05); w=ss((-.665-Y)/.08); bz=np.where(Y<-.64,jatuh_kain(g,bz.copy(),-.660),bz)-(.0030+.0040*np.sin(ang*8+no2))*w; bz=np.minimum(bz,bdf-.0052)
    lz=g.S(lg,.006)-.0056-.0085*ss((s1-.12)/.45)-.0013*np.sin(s1*2*np.pi/.20+no2+ang); lz=np.where(aX>.10,lz,.2)
    kh=np.clip(.5+.5*(lz-bz)/.022,0,1); zr=lz*(1-kh)+bz*kh-.022*kh*(1-kh); zr=np.where(Y<-.42,np.minimum(bz,lz),zr); zr=np.minimum(zr,fm-.0042); zr=g.S(zr.astype(F4),.0035); zr=np.minimum(zr,fm-.0036).astype(F4); bz=bz.astype(F4); lz=np.minimum(lz,.05).astype(F4)
    YH_=-.935; SU=.90; blr=Y-(-.130-.26*np.clip(Z,-.08,.10))
    pdr=ss((s1-.40)/.20); la=np.where(aX>.10,lz+.0048*ss((s1-.30)/.06)*(lz<bz-.003)+.060*pdr,.2); kh=np.clip(.5+.5*(la-bz)/.022,0,1); zb=la*(1-kh)+bz*kh-.022*kh*(1-kh); zb=np.minimum(zb,fm-.0042+.070*pdr+.0045*ss((s1-.30)/.06)*(aX>.12)); zb=np.minimum(g.S(zb.astype(F4),.0035),bz+.0005)
    badan_=np.where(Y<-.42,bz,zb); bl=.0024+.050*np.clip((-.70-Y)/.235,0,1); bk=.030*np.clip((-.77-Y)/.165,0,1)-.001; sela=np.where(Z>0,bl-aX,np.where(Y<-.76,bk-aX,-.05))      # belahan depan sepanjang baju, belahan pendek di belakang
    jala(g,'baju__rantai',mx(badan_,-(badan_+.0056),blr,YH_-Y,sela),13500); ambil('baju__rantai','baju__rantai')
    jala(g,'lenganr__rantai',(lambda q:mx(q,-(q+.0056),(s1-SU)*L1,(.10-s1)*L1,.12-aX))(lz+.0085*ss((.36-s1)/.10)),5200); ambil('lenganr__rantai','lenganr__rantai')
    np.savez(SINI+'luar_atas.npz',jk=fm,bdn=bdn,lg=lg,zr=zr,bz=bz,lz=lz,lo=g.lo,h=g.h); JB=(jk.copy(),g.lo.copy()); del X,Y,Z,eA,aX,dA,dT,hj,lg,bdn,jk,fm,blk,g,no,no2,zr,bz,lz,zb,la,badan_,sela,bdf,e1,s1,s2; gc.collect()
    # ================= celana sempit (churidar): longgar di paha, rapat dan berkerut di betis =================
    m=irisan(yF-.04,-.50); g=m.g; X,Y,Z,dT,no=m.X,m.Y,m.Z,m.dT,m.no; del m; aX=np.abs(X); YK_=yA-.010
    kk=np.minimum(g.S(g.tutup(dT,.030,.006,2,True),.006),dT+.004); pj=g.tutup(np.maximum(dT,Y-(yH+.06)),.085,.010,2,True); wq=bump(Y,yC-.14,yH+.02,.08,.05); kc=np.minimum(kk,pj*wq+kk*(1-wq)); del pj,wq,kk; kc=g.S(kc,.004).astype(F4)
    sis=np.arctan2(aX-J['knee'][0],Z-J['knee'][2]); kr=bump(Y,yA-.03,yK-.16,.02,.12)
    kaki=kc-.0050-.0050*bump(Y,yK-.02,yH+.02,.08,.22)*(1+.10*no)-kr*(.0016+.0021*np.sin((Y-yA)*2*np.pi/.0235+1.1*np.sin(sis*2+no)+.8*no)); kaki=np.maximum(g.S(kaki,.003),.0035-aX-.10*ss((Y-(yC-.130))/.03)).astype(F4)
    jr=np.full(g.n,-.2,F4); a0=int(round((g.lo[1]-JB[1][1])/.004)); b0=max(-a0,0); nn=min(g.n[1]-b0,JB[0].shape[1]-(a0+b0)); jr[:,b0:b0+nn]=JB[0][:,a0+b0:a0+b0+nn]; jr[Y<KB]=-.2; kaki=np.maximum(kaki,jr+.0080); kaki=np.where(Y>-.72,np.minimum(kaki,dT-.0024),np.minimum(kaki,dT-.0036)).astype(F4); del jr,JB
    jala(g,'c',mx(kaki,-(kaki+.0056),Y-(yW-.045),YK_-Y),7000); ambil('celana__sutra_celana','c')
    np.savez(SINI+'luar_bawah.npz',kaki=kaki,lo=g.lo,h=g.h); del kc,kaki,X,Y,Z,aX,dT,no,sis,g; gc.collect()
    # ================= sepatu rendah berujung lengkung =================
    m=irisan(yF-.04,yA+.14,('dT',)); g=m.g; X,Y,Z,dT=m.X,m.Y,m.Z,m.dT
    q=np.load(SINI+'luar_bawah.npz'); i0=int(round((g.lo[1]-q['lo'][1])/.004)); ky=q['kaki'][:,i0:i0+g.n[1]]; dl=np.minimum(dT,np.where(Y>YK_-.004,ky,.2)); fk=g.S(g.tutup(dl-.0040,.064,.006,2,True),.009); sp=np.minimum(fk-.0024,dl-.0034); mul=(yA+.012)-.026*ss((Z+.03)/.09); by=np.minimum(Y-mul,.088-Z)
    jala(g,'s',mx(sp,-(sp+.0054),by,(yF-.004)-Y),4200); ambil('sepatu__kulit_sepatu','s'); jala(g,'s',mx(sp-.0013,-(sp+.0046),np.abs(by+.0045)-.0036),2000); ambil('sepatu__sulam','s')
    j0=int((yF-g.lo[1])/g.h); al=fk[:,j0:j0+9].min(1); al=N.gaussian_filter(al,1.5)-.0030; al3=np.repeat(al[:,None,:],g.n[1],1); h_=np.abs(Y-(yF-.0005))-.0044; jala(g,'s',np.sqrt(np.maximum(al3+.003,0)**2+np.maximum(h_+.003,0)**2)-.003+np.minimum(np.maximum(al3+.003,h_+.003),0),2000); ambil('sepatu__sol','s')
    np.savez(SINI+'luar_kaki.npz',sp=sp.astype(F4),lo=g.lo,h=g.h)
K=Kaku(); v=o['sepatu__kulit_sepatu'][0]; v=v[v[:,0]>0]; uj=v[v[:,2]>v[:,2].max()-.006].mean(0); tm=v[v[:,2]<v[:,2].min()+.02].mean(0); ar=u_((uj-tm)*[1,0,1]); print('ujung sepatu',uj.round(3),'arah',ar.round(2))
t=np.linspace(0,1,22); th=np.interp(t,[0,.25,1],[0,.35,4.0]); st=np.interp(t,[0,.35,1],[.0068,.0052,.0026]); d=ar*np.cos(th)[:,None]+np.array([0,1.,0])*np.sin(th)[:,None]; p=np.cumsum(d*st[:,None],0); p=p+np.array([uj[0],yF+.0145,uj[2]])-ar*.021; r=np.interp(t,[0,.25,.45,.8,1],[.0120,.0112,.0080,.0044,.0026]); K.pipa('sepatu__kulit_sepatu',p,r,ns=12); K.bola('sepatu__sulam',p[-1],.0036,(1,1,1),1)
for n,m in K.hasil().items():
    for q in(m,cermin([m])[0]): a=o[n]; o[n]=(np.concatenate([a[0],q[0]]),np.concatenate([a[1],q[1]]),np.concatenate([a[2],np.asarray(q[2])+len(a[0])]))
simpan('kain.npy',o); jumlah(o)
