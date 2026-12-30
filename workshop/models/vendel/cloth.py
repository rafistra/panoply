# kain: kemeja linen, mantel bersilang (kaftan) bertepi pita, celana wol, sepatu kulit semata kaki -> kain.npy, luar_*.npz
from toolkit import *
import gc
F4=np.float32; o={}
def ambil(nm,n2,fu=None,putar_=None):      # pindahkan jala terakhir ke o[nm]; fu(v) -> uv; putar_ = panjang satu keliling u, supaya segitiga di sambungan tidak terpuntir
    v,n,f=[np.asarray(a) for a in lapis.pop(n2)[:3]]; uv=None
    if fu is not None:
        uv=fu(v); f=f.copy()
        if putar_: u=uv[f][...,0]; bd=(u.max(1)-u.min(1))>putar_/2; k=np.unique(f[bd][u[bd]<u[bd].max(1,keepdims=True)-putar_/2]); pt=np.arange(len(v)); pt[k]=len(v)+np.arange(len(k)); g=f[bd]; f[bd]=np.where(u[bd]<u[bd].max(1,keepdims=True)-putar_/2,pt[g],g); v=np.concatenate([v,v[k]]); n=np.concatenate([n,n[k]]); uv=np.concatenate([uv,uv[k]+[putar_,0]])
    if nm in o: a=o[nm]; o[nm]=(np.concatenate([a[0],v]),np.concatenate([a[1],n]),np.concatenate([a[2],f+len(a[0])]))+((np.concatenate([a[3],uv]),) if uv is not None else ())
    else: o[nm]=(v,n,f)+((uv,) if uv is not None else ())
with antre():
    m=irisan(-1.16,.16); g=m.g; X,Y,Z,dT,dA,eA,no=m.X,m.Y,m.Z,m.dT,m.dA,m.eA,m.no; del m; aX=np.abs(X); ang=np.arctan2(X,Z+.01); YS=-.590
    d1=np.maximum(dT,Y+.106); bas=g.S(g.tutup(d1,.060,.004,2,True),.010); f1=u_(P['elbow']-P['shoulder']); f2=u_(P['hand']-P['elbow']); s2=(aX-P['elbow'][0])*f2[0]+(Y-P['elbow'][1])*f2[1]+(Z-P['elbow'][2])*f2[2]
    hj=mx(*[((sg*X-J['hand'][0])*fdir[0]+(Y-J['hand'][1])*fdir[1]+(Z-J['hand'][2])*fdir[2]+.018) for sg in(1,-1)]); sa=g.S(dA,.005)
    # ================= kemeja linen: hanya terlihat di leher dan ujung lengan =================
    lk=np.where(aX>.12,np.maximum(sa-.0058-.0008*np.sin(s2*2*np.pi/.02+no),hj+.014),.2); kj=np.minimum(np.where((Y<-.36)&(aX>.10),np.maximum(bas-.0050,.004-lk),bas-.0050),lk).astype(F4); kj=np.minimum(g.S(kj,.004),kj+.002)
    blk0=Y-(-.100-.10*np.clip(Z,-.08,.05)); km=kj-np.maximum(kj-dT+.0048,0)*ss((.150-aX)/.05)-np.where((aX<.13)|(dT<dA-.012),.0095*ss((-.52-Y)/.08),0); jala(g,'k',mx(km,-(km+.0064),blk0,-.80-Y).astype(F4),4400); ambil('kemeja__linen','k'); del lk,blk0,km      # di luar celana dan tidak menyentuh kulit
    # ================= mantel: badan, rok, lengan =================
    bdn=bas-.0112-.0014*np.sin(ang*11+1.5*no)*bump(Y,-.54,-.30,.05,.08); rk=g.S(g.tutup(d1,.150,.012,2,True),.012); w=ss((-.56-Y)/.14); bw=np.clip((-.62-Y)/.40,0,1); lp=np.sin(ang*8+.9*no+.7*np.sin(ang*3))*.5+.5
    rk=jatuh_kain(g,rk.copy(),-.70)-.0112-.034*bw-(.0170*lp-.004)*bw**.8; bdn=bdn*(1-w)+rk*w-.0045*ss((-.50-Y)/.08); bdn=(bdn-.0075*np.exp(-((Y-YS-.050)/.028)**2)*(1+.25*np.sin(ang*14+no))+.0045*np.exp(-((Y-YS)/.018)**2)).astype(F4); del rk,w,lp,d1,bas
    lg=sa-.0122-.0030*bump(s2,-.20,.10,.10,.10)-.0014*(1+np.sin(Y*74+1.4*no+ang*2))-.0012*np.sin(s2*2*np.pi/.022+no)*ss((s2-.10)/.06)*ss((.175-s2)/.03); hm=hj+.010; lg=np.where(aX>.12,np.maximum(lg,hm),.2).astype(F4)
    bd2=np.where((Y<-.36)&(aX>.10),np.maximum(bdn,.006-lg),bdn); ba=np.minimum(bd2,lg); jk=np.minimum(g.S(ba,.004),ba+.002).astype(F4); jk=np.minimum(jk,kj-.0042).astype(F4); del ba,bd2,sa; gc.collect()
    # sisi kanan pemakai menutup sisi kirinya: tepi luar turun dari kanan leher ke pinggang kiri
    e1=np.minimum(-.056+(-.115-Y)/3.,.106)+.0025*np.sin(Y*19)*ss((-.62-Y)/.1); e2=.056-(-.115-Y)/3.; dp=ss((Z-.0)/.03); tl=ss((e1-X)/.0045)*dp*ss((X+.17)/.09)*ss((-.085-Y)/.03); fm=(jk-.0056*tl).astype(F4)
    blk=Y-(-.112-.10*np.clip(Z,-.08,.05)); V=np.where(Z>.010,np.minimum(X-e1,e2-X),-.05); buang=np.maximum(blk,V); KB=-1.005; LP=.036; LK=.050
    jala(g,'m',mx(fm,-(jk+.0062),buang,KB-Y),11000); ambil('mantel__wol_mantel','m')
    ds=-.0024; dep=np.where(Z>0,-1.,1.)
    jala(g,'p',mx(fm+ds,-(jk+.0040),X-e1,e1-LP*1.05-X,dep,blk+.0008,(KB+LK-.002)-Y),3000); ambil('mantel__pita_tenun','p',lambda v:np.stack([v[:,1]/.036,((np.minimum(-.056+(-.115-v[:,1])/3.,.106)-v[:,0])/(LP*1.05))*.92+.04],1))
    jala(g,'p',mx(jk+ds,-(jk+.0040),e2-X,X-e2-LP*1.05,dep,blk+.0008,-.345-Y),1400); ambil('mantel__pita_tenun','p',lambda v:np.stack([v[:,1]/.036,((v[:,0]-(.056-(-.115-v[:,1])/3.))/(LP*1.05))*.92+.04],1))
    jala(g,'p',mx(jk+ds-.0010,-(jk+.0040),blk+.0008,-(blk+.030),V,Z-.022),1000); ambil('mantel__pita_tenun','p',lambda v:np.stack([np.arctan2(v[:,0],v[:,2]+.02)*2.0,np.clip(-(v[:,1]-(-.112-.10*np.clip(v[:,2],-.08,.05)))/.030,0,1)*.92+.04],1),4*np.pi)
    jala(g,'p',mx(fm+ds,-(jk+.0040),Y-(KB+LK),(KB-.0012)-Y),4000); nk=36; ambil('mantel__pita_tenun','p',lambda v:np.stack([np.arctan2(v[:,0],v[:,2]+.01)/(2*np.pi)*nk,np.clip((v[:,1]-KB)/LK,0,1)*.92+.04],1),nk)
    jala(g,'p',mx(lg-.0022,-(lg+.0040),mx(-(hm+.036),hm-.0010,.10-aX)),1500); ax_=u_(np.cross(fdir,[0,0,1.])); ay_=np.cross(fdir,ax_)
    def uvm(v): q=v*np.stack([np.sign(v[:,0]),1+0*v[:,0],1+0*v[:,0]],1)-J['hand']; return np.stack([np.arctan2(q@ax_,q@ay_)/(2*np.pi)*8,np.clip((q@fdir+.028+.036)/.036,0,1)*.92+.04],1)
    ambil('mantel__pita_tenun','p',uvm,8)
    np.savez(SINI+'luar_atas.npz',jk=fm,bdn=fm,lg=lg,zr=fm,bz=np.where(Y<-.42,bdn-.0060*tl-.0006,fm).astype(F4),lo=g.lo,h=g.h); JB=(jk.copy(),g.lo.copy()); del X,Y,Z,eA,aX,dA,dT,buang,hj,hm,lg,bdn,jk,fm,kj,blk,g,no,tl,V,e1,e2; gc.collect()
    # ================= celana: longgar di paha, sempit di betis =================
    m=irisan(yF-.04,-.50); g=m.g; X,Y,Z,dT,no=m.X,m.Y,m.Z,m.dT,m.no; del m; aX=np.abs(X)
    kk=np.minimum(g.S(g.tutup(dT,.030,.006,2,True),.006),dT+.004); pj=g.tutup(np.maximum(dT,Y-(yH+.06)),.085,.010,2,True); wq=bump(Y,yC-.14,yH+.02,.08,.05); kc=np.minimum(kk,pj*wq+kk*(1-wq)); del pj,wq,kk; kc=g.S(kc,.004).astype(F4)
    sis=np.arctan2(aX-J['knee'][0],Z-J['knee'][2]); gem=.007*bump(Y,yK-.045,yH+.02,.045,.22)
    kaki=kc-.0062-gem*(1+.10*no)-bump(Y,yK-.045,yH,.045,.10)*(.0030*np.sin(sis*8+.8*no)+.0012*np.sin(sis*17+no))-.0010*np.sin((Y-yA)*2*np.pi/.030+1.2*no)*bump(Y,yA+.06,yK-.06,.03,.03); del gem; kaki=np.maximum(g.S(kaki,.004),.0035-aX-.10*ss((Y-(yC-.130))/.03)).astype(F4)
    jr=np.full(g.n,-.2,F4); a0=int(round((g.lo[1]-JB[1][1])/.004)); b0=max(-a0,0); nn=min(g.n[1]-b0,JB[0].shape[1]-(a0+b0)); jr[:,b0:b0+nn]=JB[0][:,a0+b0:a0+b0+nn]; jr[Y<-1.003]=-.2; kaki=np.maximum(kaki,jr+.0092); kaki=np.where(Y>-.72,np.minimum(kaki,dT-.0024),np.where(Y>yA+.03,np.minimum(kaki,dT-.0050),kaki)).astype(F4); del jr,JB
    jala(g,'c',mx(kaki,-(kaki+.0062),Y-(yW-.045),(yA+.012)-Y),5400); ambil('celana__wol_celana','c')
    np.savez(SINI+'luar_bawah.npz',kaki=kaki,lo=g.lo,h=g.h); del kc,kaki,X,Y,Z,aX,dT,no,sis,g; gc.collect()
    # ================= sepatu balik (turnshoe) setinggi mata kaki =================
    m=irisan(yF-.04,yA+.14,('dT',)); g=m.g; X,Y,Z,dT=m.X,m.Y,m.Z,m.dT
    q=np.load(SINI+'luar_bawah.npz'); i0=int(round((g.lo[1]-q['lo'][1])/.004)); ky=q['kaki'][:,i0:i0+g.n[1]]; dl=np.minimum(dT,np.where(Y>yA-.006,ky,.2)); fk=g.S(g.tutup(dl-.0050,.064,.006,2,True),.009); sp=np.minimum(fk-.0030,dl-.0040); mul=(yA+.052)-.020*ss((Z+.02)/.05)
    jala(g,'s',mx(sp,-(sp+.0062),Y-mul,(yF-.004)-Y),3800); ambil('sepatu__kulit_sepatu','s'); jala(g,'s',mx(sp-.0014,-(sp+.0050),np.abs(Y-mul+.004)-.0036),1700); ambil('sepatu__tepi_sepatu','s')
    j0=int((yF-g.lo[1])/g.h); al=fk[:,j0:j0+9].min(1); al=N.gaussian_filter(al,1.5)-.0040; al3=np.repeat(al[:,None,:],g.n[1],1); h_=np.abs(Y-(yF-.0005))-.0048; jala(g,'s',np.sqrt(np.maximum(al3+.003,0)**2+np.maximum(h_+.003,0)**2)-.003+np.minimum(np.maximum(al3+.003,h_+.003),0),2000); ambil('sepatu__sol','s')
    np.savez(SINI+'luar_kaki.npz',sp=sp.astype(F4),lo=g.lo,h=g.h)
simpan('kain.npy',o); jumlah(o)
