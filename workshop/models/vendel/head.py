# rambut dan janggut, lalu helm Valsgärde 8: rangka besi, lembaran perunggu berhias, pita beralur, jambul, kepala hewan, alis, pelindung mata dan hidung, tirai rantai penuh -> kepala.npy
from toolkit import *
import base64,fast_simplification as fs,cv2 as cv
W=np.radians; K=Kaku(); F4=np.float32; q=np.load(SINI+'luar_atas.npz'); LO,HH=q['lo'],float(q['h'])
# ================= rambut dan janggut (perkiraan) =================
with antre():
    m=irisan(-.32,.16,('dT','no')); g0=m.g; dt=m.dT; k=int(round(.132/.004)); g=Grid(g0.lo+[.132,0,.02],[.47-.128,.16,.40-.16],.004); d=dt[k:k+g.n[0],:g.n[1],5:5+g.n[2]].astype(F4); X,Y,Z=g.X,g.Y,g.Z; aX=np.abs(X)
    luar=lambda n:sampel(q[n],LO,HH,np.stack([X,Y,Z],-1)).astype(F4); jk,zr=luar('jk'),luar('zr'); jk=np.where(Y>-.108,np.maximum(jk,Y+.108),jk)
    th=np.arctan2(X,Z+.012); alur=.0012*np.sin(th*40+3*np.sin(Y*34))+.0008*np.sin(th*83+2+Y*60); garis=np.interp(np.abs(th),[0,.55,.95,1.25,1.50,1.75,2.10,3.15],[.064,.060,.040,-.012,.010,-.030,-.085,-.095])
    rb=np.minimum(g.S(g.tutup(np.minimum(d,np.where(Z<-.01,jk+.004,.2)),.030,.004,1,True),.004),d+.001)-.0046-alur-.0030*bump(Y,-.12,-.02,.05,.05)*(Z<.0); rbs=g.S(rb.astype(F4),.010)-.0020; rb=g.S(rb.astype(F4),.0025); jala(g,'janggut__rambut_kepala',mx(rb,-(rb+.0085),garis-Y,np.where(Z<0,-(jk-.0010),-1.)),3400)
j=json.load(open('/home/claude/zirah/page/data/beard.json')); b=lambda a,t:np.frombuffer(base64.b64decode(a),t); V=b(j['p'],'<i2').reshape(-1,3)/1e5+j['o']; F=b(j['i'],'<u2').reshape(-1,3).astype(int); c_=b(j['c'],'u1')/255.; c0=cKDTree(V); V,F=fs.simplify(V.astype(np.float32),F.astype(np.int32),target_reduction=.62); c_=c_.ravel()[c0.query(V)[1]]; jn=trimesh.Trimesh(V,F,process=False); K.tambah('janggut__rambut',(V,np.array(jn.vertex_normals),F,None,np.repeat(c_[:,None],3,1)))
# ================= bentuk helm: dinding tegak sampai YR, lalu kubah bulat =================
AX,AZ,CZ=.0980,.1155,.0035; YR,HD,RS=.062,.094,.105; YB=.010; T1,TL=.0014,.0007      # besi 1,4 mm, lembaran perunggu 0,7 mm
sat=lambda o:np.asarray(o)[...,None] if np.ndim(o) else o
def ring(t,y,o=0.): t,y=np.broadcast_arrays(np.asarray(t,float),np.asarray(y,float)); n=u_(np.stack([np.sin(t)/AX,0*t,np.cos(t)/AZ],-1)); return np.stack([AX*np.sin(t),y,CZ+AZ*np.cos(t)],-1)+n*sat(o)
def kubah(t,ph,o=0.): t,ph=np.broadcast_arrays(np.asarray(t,float),np.asarray(ph,float)); p=np.stack([AX*np.cos(ph)*np.sin(t),HD*np.sin(ph),AZ*np.cos(ph)*np.cos(t)],-1); n=u_(p/np.array([AX,HD,AZ])**2); return p+n*sat(o)+[0,YR,CZ]
def pu(t,s,o=0.): t,s=np.broadcast_arrays(np.asarray(t,float),np.asarray(s,float)); return np.where((s<0)[...,None],ring(t,YR+s,o),kubah(t,np.maximum(s,0)/RS,o))      # s = jarak naik dari batas dinding dan kubah
rujuk=lambda Q:Q-[0,.02,CZ]; datar=lambda Q:(Q-[0,0,CZ])*[1,0,1]; print('lingkar helm cm',round(2*np.pi*np.sqrt((AX**2+AZ**2)/2)*100,1),'puncak',YR+HD)
wrap=lambda t:np.mod(np.asarray(t)+np.pi,2*np.pi)-np.pi
yE=lambda x:np.interp(np.abs(x),np.array([0,8,20,36,54,72,86,99])/1000,np.array([20,22,27.5,30,28,21.5,14,10])/1000)      # garis tengah alis
bwh=lambda t:np.where(np.cos(t)>.12,np.maximum(yE(AX*np.sin(t))-.004,YB),YB)      # tepi bawah pita dahi
sudut=np.linspace(-np.pi,np.pi,121)
# ================= rangka besi: pita dahi, pita tengah, dan dua belas lempeng =================
Sd=lambda t,v:ring(t,bwh(t)+(YR+.006-bwh(t))*v); K.lembar('kabuto_rangka__besi',Sd,sudut,np.linspace(0,1,5),0.,T1,datar)
def sagital(a,ph,o=0.,lebar=.016): a,ph=np.broadcast_arrays(np.asarray(a,float),np.asarray(ph,float)); w=a*lebar; kk=np.sqrt(np.clip(1-(w/AX)**2,0,1)); p=np.stack([w,HD*kk*np.sin(ph),AZ*kk*np.cos(ph)],-1); n=u_(p/np.array([AX,HD,AZ])**2); return p+n*sat(o)+[0,YR,CZ]
K.lembar('kabuto_rangka__besi',lambda a,v:sagital(a,W(1)+v*W(178)),np.linspace(-1,1,5),np.linspace(0,1,41),0.,T1,rujuk)
B12=[8,38,68,98,128,154,172]
for sg in(1,-1):
    for a,b_ in zip(B12[:-1],B12[1:]): K.lembar('kabuto_rangka__besi',lambda u,v,a=a,b_=b_:kubah(sg*W(a+.4+u*(b_-a-.8)),W(2+v*85)),np.linspace(0,1,6),np.linspace(0,1,11),-.0004,T1-.0002,rujuk)
# ================= lembaran perunggu: tiga tingkat, tiap kotak satu cetakan =================
S1,S2,S3=.004,.060,.146; TT=[9,37,65,93,121,149,171]; TA=[9,51,93,135,171]; OF=T1+.0002
def lembaran(t0,t1,s0,s1,n=9,m=7,balik=False):
    f=(lambda U,V:np.stack([U,1-V],-1)) if not balik else (lambda U,V:np.stack([1-V,U],-1)); K.lembar('kabuto_lembar__lembar',lambda u,v:pu(t0+(t1-t0)*u,(s0(t0+(t1-t0)*u) if callable(s0) else s0)+(s1-(s0(t0+(t1-t0)*u) if callable(s0) else s0))*v),np.linspace(0,1,n),np.linspace(0,1,m),OF,TL,rujuk,uv=f)
bs=lambda t:bwh(t)+.0015-YR
for sg in(1,-1):
    for a,b_ in zip(TT[:-1],TT[1:]): lembaran(sg*W(a),sg*W(b_),S1,S2)
    for a,b_ in zip(TA[:-1],TA[1:]): lembaran(sg*W(a),sg*W(b_),S2,S3,9,9)
    lembaran(sg*W(4),sg*W(9),S1,S3,3,17)
    for a,b_ in((4,37),(37,65),(65,93),(93,121),(121,149),(149,180)): lembaran(sg*W(a),sg*W(b_),bs,S1,10,5,True)
# ================= pita beralur dan paku =================
def paku(nm,p,n,r=.0026,sk=.62,kk=K): n=u_(np.asarray(n,float)); a=u_(np.cross(n,[.3,.9,.2])); R=np.stack([a,np.cross(n,a),n],1); KP=Kaku(); KP.bola('x',np.zeros(3),r,(1,1,sk),1); [kk.tambah(nm,(m[0]@R.T+p,m[1]@R.T,m[2])) for m in KP.hasil().values()]
def alur3(nm,S,L,w=.0040,dasar=OF+TL,h=.0013):      # pita beralur tiga: S(u di -1..1 melintang, l memanjang, jarak)
    u=np.array([-1,-.94,-.66,-.36,-.30,0,.30,.36,.66,.94,1.]); hh=np.array([-.2,.55,1,.30,.30,1,.30,.30,1,.55,-.2])*h; U,V_=np.meshgrid(u,L,indexing='ij'); A=S(U*w,V_,dasar+np.repeat(hh[:,None],len(L),1)); m=kisi(A); c=S(U*w,V_,-.01); m=m if ((m[0]-c.reshape(-1,3))*m[1]).sum()>0 else (m[0],-m[1],m[2][:,::-1]); K.tambah(nm,m[:3])
nmP='kabuto_pita__perunggu'; lintang=lambda s0:(lambda a,t,o:pu(t,s0+a,o)); bujur=lambda t0:(lambda a,s,o:pu(t0+a/np.maximum(AX*np.cos(np.maximum(s,0)/RS),.012),s,o)); OP=OF+TL+.0012
for s0 in(S1,S2):
    for sg in(1,-1): alur3(nmP,lintang(s0),sg*np.linspace(W(4),W(180),36))
alur3(nmP,lambda a,t,o:pu(t,np.where(np.cos(t)>.12,bs(t)+.0040,YB-YR+.0050)+a,o),np.r_[np.linspace(W(62),W(298),46)])
for sg in(1,-1):
    for a in TT[1:-1]: alur3(nmP,bujur(sg*W(a)),np.linspace(S1+.003,S2-.003,8))
    for a in TA[1:-1]: alur3(nmP,bujur(sg*W(a)),np.linspace(S2+.003,S3+.002,11))
    for a in(9,171): alur3(nmP,bujur(sg*W(a)),np.linspace(S1+.003,S3-.004,17))
    for a in(65,121): alur3(nmP,bujur(sg*W(a)),np.linspace(YB+.012-YR,S1-.003,7))
    for s0,L in((S1,TT),(S2,sorted({*TT,*TA}))):
        for a in L: p=pu(sg*W(a),s0,OP+.0003); paku(nmP,p,p-pu(sg*W(a),s0,0.),.0029)
        for a,b_ in zip(TT[:-1],TT[1:]): p=pu(sg*W((a+b_)/2),s0,OP+.0002); paku(nmP,p,p-pu(sg*W((a+b_)/2),s0,0.),.0022)
    for a in(51,93,135): p=pu(sg*W(a),(S2+S3)/2,OP+.0002); paku(nmP,p,p-pu(sg*W(a),(S2+S3)/2,0.),.0024)
    for a in(37,65,93,121,149): p=pu(sg*W(a),(S1+S2)/2,OP+.0002); paku(nmP,p,p-pu(sg*W(a),(S1+S2)/2,0.),.0022)
    for a in(72,93,121,149,168): p=pu(sg*W(a),YB+.005-YR,OP+.0003); paku(nmP,p,p-pu(sg*W(a),YB+.005-YR,0.),.0026)
# ================= jambul: punggung beralur miring dengan rusuk tipis tinggi =================
def bilur(nm,p,n,w,h,jarak=.0062,miring=1.1,dalam=.00075,nj=11,dasar=.0010,satu=False):
    """punggung cembung menyusuri p dengan alur miring; satu=True: alur searah, selain itu cermin di kiri dan kanan"""
    p=np.asarray(p,float); t=u_(np.gradient(p,axis=0)); n=u_(np.asarray(n,float)-t*(np.asarray(n,float)*t).sum(1,keepdims=True)); s=np.cross(t,n); L=np.r_[0,np.cumsum(np.linalg.norm(np.diff(p,axis=0),axis=1))]; w,h=[np.broadcast_to(np.asarray(v,float),(len(p),)) for v in(w,h)]; a=np.linspace(-1,1,nj); al=dalam*np.sin(2*np.pi*(L[:,None]+miring*w[:,None]*(a if satu else np.abs(a)))/jarak)*(1-np.abs(a)**6)*np.clip(w/.004,0,1)[:,None]
    A=p[:,None]+s[:,None]*(w[:,None]*a)[...,None]+n[:,None]*(h[:,None]*np.sqrt(np.clip(1-np.abs(a)**2.4,0,1))+al)[...,None]; B=p[:,None]+s[:,None]*(w[:,None]*a)[...,None]-n[:,None]*dasar
    for G,sg in((A,1),(B[:,[0,-1]],-1)): m=kisi(G); K.tambah(nm,m[:3] if (m[1].reshape(G.shape)*n[:,None]).sum()*sg>0 else (m[0],-m[1],m[2][:,::-1]))
    for e in(0,-1): G=np.stack([A[e],B[e]]); m=kisi(G); d=t[e]*(1 if e else -1); K.tambah(nm,m[:3] if (m[1]@d).sum()>0 else (m[0],-m[1],m[2][:,::-1]))
    for e in(0,-1): G=np.stack([A[:,e],B[:,e]]); m=kisi(G); d=s*(1 if e else -1); K.tambah(nm,m[:3] if (m[1].reshape(G.shape)*d[None]).sum()>0 else (m[0],-m[1],m[2][:,::-1]))
nmJ='kabuto_jambul__perunggu_hias'; f=np.linspace(W(7),W(176),190); gp=.0032+.0040*ss((W(24)-f)/W(16))+.0105*ss((f-W(128))/W(48))**1.5; pj=np.stack([0*f,YR+(HD+gp)*np.sin(f),CZ+(AZ+gp)*np.cos(f)],1); pj[:,1]-=.012*ss((f-W(150))/W(26))*0; nj_=u_(np.stack([0*f,np.sin(f)/HD,np.cos(f)/AZ],1)); lw=.0128*np.interp(f,[f[0],W(20),W(150),f[-1]],[.80,1,1,.72]); lh_=.0125*np.interp(f,[f[0],W(20),W(150),f[-1]],[.72,1,1,.70])
bilur(nmJ,pj,nj_,lw,lh_,.0070)
rt=.0120*np.interp(f,[f[0],W(14),W(150),f[-1]],[.30,1,1,1.05]); fr=np.linspace(0,1,4); nR=np.linspace(0,189,76).astype(int); pr_=pj+nj_*(lh_-.0016)[:,None]; tb=lambda v:.00125*(1-.55*v)
for sg in(1,-1): G=pr_[nR][:,None]+nj_[nR][:,None]*(rt[nR][:,None]*fr)[...,None]+np.array([1.,0,0])*(sg*tb(fr))[None,:,None]; m=kisi(G); K.tambah(nmJ,m[:3] if m[1][:,0].sum()*sg>0 else (m[0],-m[1],m[2][:,::-1]))
K.pipa(nmJ,pr_[nR]+nj_[nR]*rt[nR][:,None],.0010,ns=6)
for e in(nR[0],nR[-1]): K.pipa(nmJ,np.linspace(pr_[e],pr_[e]+nj_[e]*rt[e],4),.0013,ns=6)
e=pj[-1]+nj_[-1]*lh_[-1]*.45; tE=u_(pj[-1]-pj[-3]); K.bola(nmJ,e+tE*.0006,.0078,(1.12,.55,.80),2); 
for y0 in(W(28),W(58),W(90),W(122)): i=np.argmin(np.abs(f-y0)); [K.pipa(nmJ,np.array([pj[i]+[sx*lw[i]*.96,-.0,0]+nj_[i]*.0012,pj[i]+[sx*(lw[i]+.0052),0,0]-nj_[i]*.0010]),.0021,ns=6) for sx in(1,-1)]
# ================= pelindung mata dan hidung: medan halus dari garis luar =================
mm_=lambda L:np.array(L,float); halus=lambda p,n,tutup:Cs(np.linspace(0,1,len(p)+tutup),np.vstack([p,p[:1]]) if tutup else p,bc_type='periodic' if tutup else 'not-a-knot')(np.linspace(0,1,n,endpoint=not tutup))
kn=mm_([(0,24),(20,29),(42,30),(62,25),(78,18),(87,11),(86,2),(78,-11),(64,-24),(46,-34),(26,-41.5),(12,-45),(0,-46.5)]); lb=mm_([(11.5,13),(13,18.5),(28,22),(46,21.5),(60,15.5),(68,7),(63,-4),(53,-13),(40,-20),(24,-23),(13.5,-21),(11.5,-12),(11,0)])
ka=halus(kn,150,False); lh=halus(lb,150,True); luarp=np.vstack([ka,ka[::-1][1:-1]*[-1,1]]); print('pelindung mata mm',np.ptp(luarp,axis=0).round(1))
def zm(x,y): x=np.asarray(x,float); y=np.asarray(y,float); A=AX+T1+TL; z=CZ+(AZ+T1+TL)*np.sqrt(np.clip(1-(x/A)**2,.03,1)); tr=ss((.018-y)/.05); return z+.0006+.0085*tr*np.exp(-(x/.028)**2)-.0020*tr*ss((np.abs(x)-.030)/.03)
h=.0011; gm=Grid([-.093,-.052,.018],[.093,.036,.140],h); xs,ys=gm.X[:,0,0],gm.Y[0,:,0]; sk=8; ims=np.zeros((gm.n[1]*sk,gm.n[0]*sk),np.uint8); kp=lambda p:np.round(np.stack([(p[:,0]/1000-xs[0])/h*sk+sk/2-.5,(p[:,1]/1000-ys[0])/h*sk+sk/2-.5],1)*16).astype(np.int32); cv.fillPoly(ims,[kp(luarp)],255,cv.LINE_8,4); cv.fillPoly(ims,[kp(lh),kp(lh*[-1,1])],0,cv.LINE_8,4)
dd=cv.distanceTransform(255-ims,cv.DIST_L2,5)-cv.distanceTransform(ims,cv.DIST_L2,5); dd=cv.resize(dd,(gm.n[0],gm.n[1]),interpolation=cv.INTER_AREA).T*h/sk; D2=np.repeat(dd[:,:,None],gm.n[2],2)
ZZ=zm(gm.X,gm.Y); tb_=.0024; gz=np.sqrt(1+(np.gradient(ZZ[:,:,0],h,axis=0)**2+np.gradient(ZZ[:,:,0],h,axis=1)**2))[:,:,None]; sd=np.maximum((gm.Z-ZZ-tb_*gz)/gz,-(gm.Z-ZZ)/gz); r=.0008; f_=np.sqrt(np.maximum(D2+r,0)**2+np.maximum(sd+r,0)**2)-r+np.minimum(np.maximum(D2+r,sd+r),0); jala(gm,'kabuto_mata__lembar',f_.astype(F4),6800)
gzz=lambda x,y:np.sqrt(1+((zm(x+1e-4,y)-zm(x-1e-4,y))/2e-4)**2+((zm(x,y+1e-4)-zm(x,y-1e-4))/2e-4)**2)
mk=lambda p,o:np.stack([p[:,0]/1000,p[:,1]/1000,zm(p[:,0]/1000,p[:,1]/1000)+(tb_+o)*gzz(p[:,0]/1000,p[:,1]/1000)],1); dalam_=lambda p,j,tutup:(lambda t:p+j*(lambda a:a/np.linalg.norm(a,axis=1,keepdims=True))(np.stack([t[:,1],-t[:,0]],1)))(np.gradient(np.vstack([p[-1:],p,p[:1]]),axis=0)[1:-1] if tutup else np.gradient(p,axis=0))
nmM='kabuto_mata__perunggu'; li=dalam_(ka,2.2,False); li=li if np.linalg.norm(li[75]-[40,0])<np.linalg.norm(ka[75]-[40,0]) else dalam_(ka,-2.2,False); li=li[(li[:,1]<12)|(li[:,0]>70)]; li=li[li[:,1]<17]
lo_=dalam_(lh,2.0,True); lo_=lo_ if np.linalg.norm(lo_-lh.mean(0),axis=1).mean()>np.linalg.norm(lh-lh.mean(0),axis=1).mean() else dalam_(lh,-2.0,True)
for sg in(1,-1):
    K.pipa(nmM,mk(li*[sg,1],.0002),.0014,ns=6); K.pipa(nmM,mk(lo_[::2]*[sg,1],.0002),.0014,True,ns=6)
    for a in np.linspace(.06,.94,9): p=li[int(a*(len(li)-1))]*[sg,1]; q2=p+(np.array([sg*40.,-5])-p)*.10; P_=mk(np.array([q2]),.0004)[0]; n=np.array([P_[0]/AX**2,0,(P_[2]-CZ)/AZ**2]); paku(nmM,P_,n,.0021)
NS=mm_([(0,16),(0,-42)]); y=np.linspace(15,-42,30); 
for sx in(1,-1): K.pipa(nmM,mk(np.stack([0*y+sx*8.6,y],1),.0002),.0013,ns=6)
for y0 in(-14,-27,-40): P_=mk(np.array([[0,y0]]),.0006)[0]; paku(nmM,P_,[0,0,1],.0024)
# ================= alis beralur, ujung luarnya kepala burung =================
nmA='kabuto_alis__perunggu_hias'
for sg in(1,-1):
    x=np.r_[np.linspace(.0055,.0700,58),np.linspace(.0715,.0905,22)]; y=yE(x); a=np.arcsin(np.clip(x/(AX+.0058),0,1)); p=ring(sg*a,y,.0070); n=u_(ring(sg*a,y,.0080)-p+np.array([0,-.00022,0])); w=np.interp(x,[.0055,.016,.060,.0905],[.0052,.0082,.0088,.0062]); hh=np.interp(x,[.0055,.02,.07,.0905],[.0030,.0042,.0042,.0036]); bilur(nmA,p,n,w,hh,.0056,.55*sg,.00060,11,.0052,True)
    c=p[-1]; tn=u_(p[-1]-p[-4]); nn=n[-1]; bw_=np.cross(nn,tn); bw_=bw_*(-1 if bw_[1]>0 else 1)      # kepala burung: kepala bulat, mata, paruh melengkung ke bawah
    K.bola(nmA,c+tn*.003,.0072,(1.,1.,.8),2); paku(nmA,c+tn*.0035+nn*.0052,nn,.0026,.8); K.pipa(nmA,Cs(range(4),np.array([c+tn*.006+nn*.001,c+tn*.0115+nn*.0008+bw_*.003,c+tn*.0125+bw_*.0085,c+tn*.0085+bw_*.0120]))(np.linspace(0,3,12)),np.linspace(.0042,.0011,12),ns=8)
# ================= kepala hewan di dahi, dari jambul ke pangkal hidung =================
nmK='kabuto_jambul__perunggu_hias'; y=np.linspace(pj[0,1]+.004,.0085,40); v=np.linspace(0,1,40); zf=np.maximum(CZ+AZ+.0042+0*y,0)+.0034*ss((v-.55)/.4); p=np.stack([0*y,y,zf],1); w=np.interp(v,[0,.10,.22,.45,.75,.90,1],[.0085,.0100,.0088,.0062,.0060,.0074,.0050]); hh=np.interp(v,[0,.10,.25,.6,.88,1],[.0070,.0080,.0062,.0048,.0060,.0032]); bilur(nmK,p,np.repeat([[0,0,1.]],40,0),w,hh,.05,.0,.0,13,.0040)
K.pipa(nmK,p[8:36]+[0,0,1]*hh[8:36,None]+[0,0,-.0002],.0012,ns=6)
for sx in(1,-1):
    c=np.array([sx*.0082,p[4,1],p[4,2]+.0052]); K.bola(nmK,c,.0050,(1,1,.9),2); paku(nmK,c+[0,0,.0040],[0,0,1],.0022,.8); K.pipa(nmK,np.stack([sx*(w[8:38]+.0010),p[8:38,1],p[8:38,2]+.0008],1),.0013,ns=6)
    K.pipa(nmK,Cs(range(4),np.array([[sx*.0070,p[34,1],p[34,2]+.001],[sx*.0092,p[37,1],p[37,2]+.0015],[sx*.0078,p[39,1]-.001,p[39,2]+.0015],[sx*.0040,p[39,1]-.0015,p[39,2]+.002]]))(np.linspace(0,3,10)),.0016,ns=6)
# ================= lapisan dalam (perkiraan) =================
Sl=lambda t,v:np.where((v<.35)[...,None],ring(t,(YB+.022)+(YR-YB-.022)*np.clip(v/.35,0,1)),kubah(t,np.clip((v-.35)/.65,0,1)*W(89.5))); u1=np.linspace(-np.pi,np.pi,49)
for o_,nr in((-.0030,1),(-.0060,-1)):
    U,V_=np.meshgrid(u1,np.linspace(0,1,15),indexing='ij'); Q=Sl(U,V_); n=u_((Q-[0,YR,CZ])*np.where((Q[...,1:2]>YR),1/np.array([AX,HD,AZ])**2,np.array([1/AX**2,0,1/AZ**2]))); m=kisi(Q+n*o_); m=m if ((m[1].reshape(Q.shape)*n).sum()*nr)>0 else (m[0],-m[1],m[2][:,::-1]); K.tambah('kabuto_dalam__linen',m[:3])
a=np.linspace(0,2*np.pi,121)[:-1]; K.pipa('kabuto_dalam__linen',ring(a,YB+.022,-.0045),.0024,True,ns=6)
# ================= tirai rantai: dari tepi pelindung mata sampai menutup leher, digantung pada pita perunggu yang dilipat =================
tm=np.linspace(-W(62),W(62),50); bk=halus(kn,400,False); bk=bk[(bk[:,1]<9)]; xb,yb=bk[:,0]/1000,bk[:,1]/1000; oo=np.argsort(xb); xb,yb=xb[oo],yb[oo]
tepi=lambda t:np.where((np.cos(t)>0)&(np.abs(AX*np.sin(t))<.0862),np.interp(np.abs(AX*np.sin(t)),xb,yb),YB)      # tinggi tepi bawah helm pada sudut t
tb2=np.linspace(W(64),W(296),70); Sf=lambda t,v:ring(t,YB-.0035+.010*v); K.lembar('kabuto_tirai__perunggu',Sf,tb2,np.linspace(0,1,3),-.0014,.0009,datar)
with antre():
    t=np.arctan2(X/AX,(Z-CZ)/AZ); at=np.abs(t); y0=tepi(t); dy=np.clip(y0-Y,0,.35); sp_=.0004+.055*dy+.16*np.clip(dy-.05,0,1)*np.where(Z<0,1,.35); mj=.0092*np.exp(-(X/.032)**2)*(Z>0)*(1-.4*ss((-.05-Y)/.10)); rr=np.sqrt((X/(AX+sp_))**2+((Z-CZ)/(AZ+sp_+mj))**2); cone=((rr-1)*(AX+sp_)-.0013*np.sin(t*12)*np.clip(dy/.08,0,1)).astype(F4)
    cone=np.minimum(cone,np.where(Y<-.02,d-.0085,.2)); cone=jatuh_kain(g,cone.astype(F4),-.09)
    bj=np.minimum(zr,np.minimum(jk,rbs))-.0060; k_=.026; hh=np.clip(.5+.5*(cone-bj)/k_,0,1); un=(cone*(1-hh)+bj*hh-k_*hh*(1-hh)).astype(F4); un=np.minimum(g.S(un,.004),bj-.0006)
    bola_=np.sqrt(X**2+((Y+.120)/1.)**2+(Z+.010)**2)-.150; bib=np.maximum(-.262+.75*np.sqrt(aX**2+.02**2)-.015-Y,np.where(Z>.02,-1.,1.)); klim=np.where(Y>-.11,-.05,np.minimum(bola_,bib)); jala(g,'kabuto_tirai__rantai',mx(un,-(un+.0052),Y-(y0+.0095),klim.astype(F4)),9000)
o={n:(m if n=='janggut__rambut' or n.endswith('__lembar') else m[:4]) for n,m in K.hasil().items()}
for n,m in lapis.items():
    m=tuple(np.asarray(a) for a in m[:3])
    if n.endswith('__lembar'): m=m+(np.stack([.5+m[0][:,0]/.044,.35-m[0][:,1]/.056],1),)      # cetakan yang sama ditempel datar pada pelindung mata
    o[n]=m if n not in o else tuple(np.concatenate([np.asarray(o[n][i]),m[i]]) for i in(0,1))+(np.concatenate([o[n][2],m[2]+len(o[n][0])]),)
kep=MANEKIN['manekin'][0]; kep=kep[kep[:,1]>.03]; print('jarak kepala ke lapisan dalam mm',round((cKDTree(o['kabuto_dalam__linen'][0]).query(kep)[0].min())*1000,1)); wj=MANEKIN['manekin'][0]; wj=wj[(wj[:,1]>-.05)&(wj[:,1]<.03)&(wj[:,2]>.05)]; print('jarak wajah ke pelindung mata mm',round((cKDTree(o['kabuto_mata__lembar'][0]).query(wj)[0].min())*1000,1)); simpan('kepala.npy',o); jumlah(o)
