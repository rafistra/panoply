# kain bawah, jubah panjang berlengan, dan jaket pendek tanpa lengan -> kain.npy, luar.npz
from toolkit import *
K_=Kain(); buat=K_.buat; an_=lambda c:np.arctan2(c[:,0],c[:,2]+.01); SH,EL,HD=P['shoulder'],P['elbow'],P['hand']; f1=u_(EL-SH); f2=u_(HD-EL); L1=float(np.linalg.norm(EL-SH))
puncak=lambda a,c,w:np.exp(-((a-c)/w)**2)
with antre():
    # ================= pahsoe: kain bawah yang digulung seperti celana longgar sampai bawah lutut =================
    m=irisan(-1.44,-.58,('dT','no')); g=m.g; X,Y,Z,dT,no=m.X,m.Y,m.Z,m.dT,m.no; aX=np.abs(X); kc=g.S(np.minimum(g.S(g.tutup(dT,.040,.005,2,True),.006),dT+.008),.005); cx=np.interp(Y,[-1.573,-1.139,-.725],[.203,.151,.120]); ak=np.arctan2(aX-cx,Z+.033); pf=ss((-.90-Y)/.15)*(1-ss((-1.275-Y)/.075))
    kl=kc-.0060-.030*pf-.0055*pf*np.abs(np.sin(ak*7+.7*no))-.0030*np.abs(np.sin(ak*13+no))*ss((-1.24-Y)/.06); kl=np.minimum(np.maximum(g.S(kl.astype(F4),.003),.0030-aX-.10*ss((Y-(yC-.090))/.03)),dT-.0042).astype(F4); TB=np.clip(np.sqrt(sum(d*d for d in np.gradient(kl,g.h))),1,1.7)
    buat(g,'pahsoe__kain_kotak',mx(kl,-(kl+.0052*TB),Y+.640,-1.355-Y),11000,lambda c:np.stack([np.arctan2(np.abs(c[:,0])-np.interp(c[:,1],[-1.573,-1.139,-.725],[.203,.151,.120]),c[:,2]+.033)/(2*np.pi)*3,-c[:,1]/.17],1),3); klS=np.minimum(kl,.2); gl_=g
    m=irisan(-1.36,.10); g=m.g; X,Y,Z,dT,dA,no=m.X,m.Y,m.Z,m.dT,m.dA,m.no; del m; aX=np.abs(X); an=np.arctan2(X,Z+.01).astype(F4); aa=np.abs(an); kl=sampel(klS,gl_.lo,gl_.h,np.stack([X,Y,Z],-1),.2).astype(F4); del klS
    s1=((aX-SH[0])*f1[0]+(Y-SH[1])*f1[1]+(Z-SH[2])*f1[2]).astype(F4); s2=((aX-EL[0])*f2[0]+(Y-EL[1])*f2[1]+(Z-EL[2])*f2[2]).astype(F4); rho=np.sqrt(np.maximum((aX-SH[0])**2+(Y-SH[1])**2+(Z-SH[2])**2-s1**2,0)).astype(F4)
    # ================= jubah merah =================
    U=np.maximum(np.minimum(dT,np.where(Y<-.60,kl,.2)),Y+.098); bas=g.S(g.tutup(U.astype(F4),.080,.006,2,True),.010); HB=-1.255; bw=np.clip((-.60-Y)/(-.60-HB),0,1); rk=jatuh_kain(g,np.minimum(bas-.0072,U-.0050).astype(F4),-.62)
    lp=.5+.5*np.sin(an*7+.5*no); bdn=rk-.050*bw-.028*bw**2*np.abs(np.sin(an))**3-.016*bw*lp; bdn=np.minimum(g.S(bdn.astype(F4),.005),U-.0044); tg=np.where(Y<-.50,.010-dA,-1.).astype(F4); bdn=np.maximum(bdn,np.minimum(tg,.05)).astype(F4)
    lg=g.S(dA,.005)-.0088-.0026*bump(s2,-.25,.16,.10,.10)-.0012*np.sin(s2*2*np.pi/.034+1.3*np.sin(an*3)+no)*ss((s2+.02)/.06); lg=np.where(aX>.12,lg,.2).astype(F4); b2=np.where((Y<-.36)&(aX>.10),np.maximum(bdn,.005-lg),bdn); kh=np.clip(.5+.5*(lg-b2)/.012,0,1); jb=lg*(1-kh)+b2*kh-.012*kh*(1-kh); jb=np.where(Y<-.45,np.minimum(b2,lg),jb); jb=np.minimum(g.S(jb.astype(F4),.0035),jb+.0015).astype(F4)
    blk=(Y-(-.118+.13*np.clip(-Z,-.05,.06))).astype(F4); TB=np.clip(np.sqrt(sum(d*d for d in np.gradient(jb,g.h))),1,1.8).astype(F4); lgn=(aX>.17)&(lg<b2+.010); lim=np.where(lgn,s2-.228,-.05).astype(F4); YB=(HB+.014*np.cos(an*2)+.030*puncak(aa,np.pi/2,.30)).astype(F4); dp=np.where((Z>0)&(~lgn),1.,0.); bl=np.full_like(jb,-.05)      # belahan depan
    ku=mx(jb,-(jb+.0052*TB),blk,YB-Y,lim,bl); buat(g,'jubah__beludru_merah',ku,15000)
    x0=(.030*ss((-.60-Y)/.4)).astype(F4); sisi=.055+.15*puncak(aa,np.pi/2,.17)+.006*np.abs(np.sin(an*20)); tp=np.minimum(np.where(~lgn,Y-YB-sisi,1.),np.where((dp>0)&(X>x0),X-x0-.050-.004*np.abs(np.sin(Y*70)),1.)); uvp=lambda c:np.stack([an_(c)/(2*np.pi)*8,-c[:,1]/.17],1)
    out=lambda a,b:mx(jb-a,-(jb+b*TB),blk+.0006,YB-Y,bl); buat(g,'jubah__payet',mx(out(.0020,.0030),tp.astype(F4),np.where(lgn,.05,-.05).astype(F4)),10000,uvp,8); buat(g,'jubah__tepi_hijau',mx(out(.0026,.0034),np.where(lgn,.05,np.minimum(Y-YB-.0065,np.where(dp>0,np.abs(X-x0+.002)-.0036,1.))).astype(F4)),5000)
    # manset sulam dengan satu lidah api ke arah siku
    e3=u_(np.array([0,0,1.])-f2*f2[2]); e4=np.cross(f2,e3); w3=(aX-EL[0])*e3[0]+(Y-EL[1])*e3[1]+(Z-EL[2])*e3[2]; w4=(aX-EL[0])*e4[0]+(Y-EL[1])*e4[1]+(Z-EL[2])*e4[2]; sgn=np.sign(e4[0]) or 1.; ph=np.arctan2(w3,w4*sgn).astype(F4); lid=.140-.085*np.exp(-np.abs(ph/.42)**1.3)-.008*np.abs(np.sin(ph*4)); uvc=lambda c:(lambda a:np.stack([np.arctan2((c-EL*[1,1,1])@e3-0*a,((np.abs(c[:,0])-EL[0])*e4[0]+(c[:,1]-EL[1])*e4[1]+(c[:,2]-EL[2])*e4[2])*sgn)/(2*np.pi)*2,-c[:,1]/.17],1))(c[:,0])
    cf=lambda a,b,l,**k:mx(jb-a,-(jb+b*TB),(l-s2).astype(F4),(s2-.2285).astype(F4),np.where(aX>.17,(lg-b2-.010),.05).astype(F4)); buat(g,'jubah__tepi_hijau',cf(.0022,.0034,lid-.006),4500); buat(g,'jubah__payet',cf(.0036,.0034,lid),7000,uvc,2)
    # ================= jaket hijau tanpa lengan, melebar di pinggul =================
    U=np.where(Y<-.37,b2,np.minimum(jb,b2)); HJ=-.775; bw=np.clip((-.585-Y)/(-.585-HJ),0,1); jk=np.minimum(g.S(g.tutup(np.where(lgn&(s1>.05),.2,U).astype(F4),.050,.005,2,True),.007),U+.001)-.0078; jk=jk-.030*bw**1.3-.040*bw**2*np.abs(np.sin(an))**4-.006*bw*np.sin(an*5+.4*no); jk=np.minimum(g.S(jk.astype(F4),.004),U-.0058); jk=np.maximum(jk,np.where(Y<-.45,np.minimum(.010-dA,.05),-1.)).astype(F4)
    YJ=(HJ+.040*puncak(aa,np.pi/2,.32)-.010*np.cos(an)).astype(F4); lub=mx(aX-.205,mn(Y+.400,.084-rho,s1-.010)).astype(F4); TB=np.clip(np.sqrt(sum(d*d for d in np.gradient(jk,g.h))),1,1.8).astype(F4); blj=(blk+.004).astype(F4); bl=np.where((Z>0)&(Y<-.60),.0040-np.abs(X-.020*ss((-.60-Y)/.15)),-.05).astype(F4)
    ou=lambda a,b:mx(jk-a,-(jk+b*TB),blj,YJ-Y,lub,bl); buat(g,'jaket__beludru_hijau',ou(0,.0054),9000); x0=.020*ss((-.60-Y)/.15); sisi=.045+.11*puncak(aa,np.pi/2,.20)+.006*np.abs(np.sin(an*18)); lb=mn(Y+.400,.084-rho,s1-.010)
    tp=np.minimum(np.minimum(Y-YJ-sisi,np.where(Z>0,np.abs(X-x0)-.034-.003*np.abs(np.sin(Y*75)),1.)),np.where(Y<.0,-lb-.026,1.)); buat(g,'jaket__payet',mx(ou(.0020,.0030),tp.astype(F4)),10500,uvp,8); tj=np.minimum(np.minimum(Y-YJ-.0060,np.where(Z>0,np.abs(X-x0)-.0035,1.)),-lb-.0060); buat(g,'jaket__tepi_hijau',mx(ou(.0030,.0030),tj.astype(F4)),4500)
    np.savez(SINI+'luar.npz',jb=np.minimum(jb,.2).astype(F4),bd=np.minimum(b2,.2).astype(F4),jk=np.minimum(np.where(lub>.004,.2,jk),.2).astype(F4),jp=np.minimum(jk,.2).astype(F4),lo=g.lo,h=g.h)
o=K_.o
for n in list(o): o[n]=o[n] if n.endswith(('__payet','__kain_kotak')) else o[n][:3]
simpan('kain.npy',o); jumlah(o)
