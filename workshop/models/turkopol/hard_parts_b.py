# senjata: pedang, sarung, wadah + busur (biasa dan 12 bingkai tarikan), tabung + panah -> kaku_b.npy
from my_tools import *
A,X_=np.load(D_+'kaku_a.npy',allow_pickle=True); CZ=-.010; k=Kaku(); KN={}; [KN.update(np.load(D_+f'kain_{x}.npy',allow_pickle=True).item()) for x in'abcd']
YS,OS=yW-.012,.0040
# ================= permukaan terluar pakaian + sabuk (tabel silinder) =================
BD=np.concatenate([titik_permukaan(A[n][0],A[n][2],.006) for n in A if n.startswith('sabuk__')]+[titik_permukaan(KN[n][0],KN[n][2],.006) for n in('baju__rantai','baju__pita','tunik__wol','hose__wolhose','bot__kulit_merah')]); BD=BD[(np.abs(BD[:,0])<.36)&((BD[:,1]<-.72)|(np.abs(BD[:,0])<.215))]; print('BD',BD.min(0).round(3),BD.max(0).round(3))
TY,TS_,Ny=-.38,1.08,108; tg=np.zeros((120,Ny)); it=(np.arctan2(BD[:,0],BD[:,2]-CZ)%(2*np.pi)/(2*np.pi)*120).astype(int)%120; iy=((TY-BD[:,1])/TS_*Ny).astype(int); o=(iy>=0)&(iy<Ny); np.maximum.at(tg,(it[o],iy[o]),np.hypot(BD[o,0],BD[o,2]-CZ)); tg=N.maximum_filter(tg,(3,3),mode=('wrap','nearest')); print('tabel kosong',int((tg==0).sum()))
rs_=lambda p:tg[(np.arctan2(p[:,0],p[:,2]-CZ)%(2*np.pi)/(2*np.pi)*120).astype(int)%120,np.clip(((TY-p[:,1])/TS_*Ny).astype(int),0,Ny-1)]
def Sc(t,y,o=0.): t,y=np.broadcast_arrays(np.asarray(t,float),np.asarray(y,float)); u=np.stack([np.sin(t),y,CZ+np.cos(t)],-1); r=rs_(u.reshape(-1,3)).reshape(t.shape)+o; return np.stack([r*np.sin(t),y,CZ+r*np.cos(t)],-1)
# ================= busur komposit: bilah lentur dan ujung kaku (siyah) =================
SG,SL,ST,SE=.056,.340,.410,.640; ss_=np.concatenate([np.linspace(0,SG,6),np.linspace(SG,SL,22)[1:],np.linspace(SL,ST,8)[1:],np.linspace(ST,SE,10)[1:]]); A0_,PHI=W(17),W(46)
def tengah(tb):   # garis tengah lengan atas: (y,z) dan garis singgung; z ke depan (menjauhi pemanah)
    ang=np.interp(ss_,[0,SG*.6,SG,SL,ST,SE],[0,0,A0_,A0_-tb,A0_-tb+PHI,A0_-tb+PHI+W(6)]); m=(ang[1:]+ang[:-1])/2; ds=np.diff(ss_); y=np.concatenate([[0],np.cumsum(np.cos(m)*ds)]); z=np.concatenate([[0],np.cumsum(np.sin(m)*ds)]); return y,z,ang
def tak(tb): y,z,a=tengah(tb); i=np.argmin(abs(ss_-(SE-.018))); return np.array([y[i],z[i]]),a[i]
from scipy.optimize import brentq
HB_=.170; TB0=brentq(lambda t:tak(t)[0][1]+HB_,.3,2.2); LT=2*tak(TB0)[0][0]; YN=.047      # tinggi titik anak panah di atas tengah genggaman
def bengkok(d): f=lambda t:np.hypot(tak(t)[0][0]-YN,tak(t)[0][1]+d)+np.hypot(tak(t)[0][0]+YN,tak(t)[0][1]+d)-LT; return TB0 if d<=HB_+1e-6 else brentq(f,TB0*.98,3.3)
print('busur: lengkung kendur',np.degrees(TB0).round(),'panjang ujung ke ujung terpasang',round(2*tengah(TB0)[0][-1],3),'panjang menyusuri bilah',2*SE,'tali',round(LT,3))
wb=np.interp(ss_,[0,.05,.075,.12,.30,.38,.43,.60,.64],[.0125,.0128,.0150,.0175,.0170,.0125,.0085,.0075,.0060]); tb_=np.interp(ss_,[0,.05,.075,.12,.30,.38,.43,.60,.64],[.0150,.0140,.0092,.0068,.0062,.0080,.0105,.0085,.0055])
def batang(kk,nm,y,z,ang,w,t,sg,geser=0.,nj=12,p=2.4):   # penampang superelips menyusuri garis tengah
    P=np.stack([0*y,sg*y,z],1); T=np.stack([0*y,sg*np.cos(ang),np.sin(ang)],1); Nn=np.stack([0*y,-sg*np.sin(ang),np.cos(ang)],1); P=P+Nn*np.broadcast_to(geser,y.shape)[:,None]; a=np.arange(nj)*2*np.pi/nj; c,s=np.cos(a),np.sin(a); c=np.sign(c)*abs(c)**(2/p); s=np.sign(s)*abs(s)**(2/p); S=P[:,None]+(w[:,None]*c)[...,None]*np.array([1.,0,0])+(t[:,None]*s)[...,None]*Nn[:,None]
    m=kisi(S,True); cc=np.repeat(P,nj,0); m=m if ((m[0]-cc)*m[1]).sum()>0 else (m[0],-m[1],m[2][:,::-1]); kk.tambah(nm,m)
    for e,q in((0,-1),(-1,1)):
        v_=np.vstack([S[e],S[e].mean(0)]); i=np.arange(nj); f=np.stack([i,(i+1)%nj,np.full(nj,nj)],1); d=T[e]*q; fn=np.cross(v_[f[0,1]]-v_[f[0,0]],v_[f[0,2]]-v_[f[0,0]]); kk.tambah(nm,(v_,np.tile(d,(nj+1,1)),f if fn@d>0 else f[:,::-1]))
def busur(nm,d,kk,lod=1,tali=True):
    tb=bengkok(d); y,z,ang=tengah(tb); j=np.unique(np.r_[np.arange(0,len(ss_),lod),len(ss_)-1]); nj=12 if lod==1 else 8
    for sg in(1,-1):
        f=lambda q:q[j]; batang(kk,nm+'__tanduk',f(y),f(z),f(ang),f(wb),f(tb_)*.55,sg,-f(tb_)*.42,nj); i=ss_[j]<.60; batang(kk,nm+'__punggung',f(y)[i],f(z)[i],f(ang)[i],f(wb)[i]*1.03,f(tb_)[i]*.58,sg,f(tb_)[i]*.42,nj)
        for s0,b_ in((.085,.008),(.215,.005),(.345,.010),(.425,.008),(.585,.006))[::1 if lod==1 else 2]:
            q=np.array([s0-b_,s0-b_+.001,s0+b_-.001,s0+b_]); g=lambda A:np.interp(q,ss_,A); batang(kk,nm+'__urat',g(y),g(z),g(ang),g(wb)+[.0004,.0014,.0014,.0004],g(tb_)+[.0008,.0018,.0018,.0008],sg,0.,nj)
    i=ss_<.054; yy=np.concatenate([-y[i][::-1],y[i][1:]]); aa=np.concatenate([-ang[i][::-1],ang[i][1:]]); zz=np.concatenate([z[i][::-1],z[i][1:]]); q=np.stack([0*yy,yy,zz],1); batang(kk,nm+'__kulit_gagang',yy,zz,0*aa,np.full(len(yy),.0150),np.full(len(yy),.0165),1,0.,14,2.1)
    U,_=tak(tb); Pu,Pl,Nk=np.array([0,U[0],U[1]]),np.array([0,-U[0],U[1]]),np.array([0,YN,-d] if d>HB_+1e-6 else [0,YN,U[1]])
    if tali: kk.pipa(nm+'__tali_busur',np.array([Pu,Nk]),.0016,ns=6); kk.pipa(nm+'__tali_busur',np.array([Nk,Pl]),.0016,ns=6)
    for q in(Pu,Pl): kk.bola(nm+'__tali_busur',q,.0036,(2.0,1,1.6),sub=1)
    return Pu,Pl,Nk
busur('busur',HB_,k)
DM=float(__import__('os').environ.get('TARIK','.55')); DT=[HB_+(DM-HB_)*i/9 for i in range(10)]; BK=[]; TL=[]
for i,d in enumerate(DT): q=Kaku(); TL.append(busur(f'tarik{i:02d}',d,q,1 if i==9 else 4,True)); BK.append(q.hasil())
# ================= wadah busur: menampung lengan bawah busur; ruang lokal x' = z busur, y' = y busur, z' = tebal =================
y,z,ang=tengah(TB0); yb=-y; YM=-.085; kr_=np.interp(np.linspace(-.655,YM,40),yb[::-1],z[::-1]); yc=np.linspace(-.655,YM,40); zs_=tak(TB0)[0][1]
lo_x=np.minimum(kr_,zs_)-.026; hi_x=kr_+.030; lo_x=N.gaussian_filter1d(np.minimum(lo_x,np.interp(yc,[-.655,-.60,YM],[-.215,-.225,-.215])),2.,mode='nearest'); hi_x=N.gaussian_filter1d(np.maximum(hi_x,np.interp(yc,[-.655,-.50,YM],[-.085,-.035,.040])),2.5,mode='nearest'); xc,wc=(lo_x+hi_x)/2,(hi_x-lo_x)/2; tc=np.interp(yc,[-.655,-.62,-.30,YM],[.010,.021,.0300,.0300]); WB=[('wadah__kulit_wadah',loft(yc,xc,wc,tc,34,3.4))]
yh=np.array([YM-.0015,YM+.0012]); WB.append(('wadah__gelap',loft(yh,xc[-1],wc[-1]-.005,tc[-1]-.004,34,3.4)))
for y0,d_ in((YM-.010,.010),(YM-.165,.006),(-.560,.006)): yy=y0+np.array([-d_,-d_+.001,d_-.001,d_]); WB.append(('wadah__bis_emas',loft(yy,np.interp(yy,yc,xc),np.interp(yy,yc,wc)+[.0008,.0024,.0024,.0008],np.interp(yy,yc,tc)+[.0008,.0024,.0024,.0008],34,3.4)))
def hias_w(sg):   # garis emas sejajar tepi di muka wadah
    o=[]
    for f in(-.62,.62):
        yy=np.linspace(-.52,YM-.19,40); x=np.interp(yy,yc,xc)+f*np.interp(yy,yc,wc); z=sg*(np.interp(yy,yc,tc)*(1-abs(f)**3.4)**(1/3.4)+.0002); o.append(pita(np.stack([x,yy,z],1),np.tile([1.,0,0],(40,1)),.0016,.0034))
    return [('wadah__bis_emas',o)]
def lengkung(L,xm,R,sg):
    o=[]
    for n,l in L:
        q=[]
        for m in l: v_,nn=m[0].copy(),m[1].copy(); d=v_[:,0]-xm; v_[:,2]+=sg*d*d/(2*R); nn[:,0]-=sg*d/R*nn[:,2]; q.append((v_,u_(nn),m[2]))
        o.append((n,q))
    return o
def tempel(L,t0s,y0,naiks,geser_y,depan,lain,cos_=(-.30,.21)):
    q=np.concatenate([m[0] for n,l in L if n.startswith(('wadah','tabung')) for m in l]); q=q[::max(1,len(q)//1200)]; bs=None
    for t1,naik in [(W(a),b) for a in t0s for b in naiks]:
        e_r=np.array([np.sin(t1),0,np.cos(t1)]); e_t=np.array([np.cos(t1),0,-np.sin(t1)])
        for co in np.arange(*cos_,.06):
            for pu in W(np.arange(-40,41,8)):
                nr=e_r*np.cos(pu)+e_t*np.sin(pu); nt=np.array([nr[2],0,-nr[0]]); up=u_(np.array([0,1.,0])+nt*naik+nr*co); xx=u_(np.cross(up,nr))*depan; R=np.stack([xx,up,np.cross(xx,up)],1); b0=np.array([0,y0,CZ]); p0=(q-[0,geser_y,0])@R.T+b0+e_r*.33; pl=(lain-[0,geser_y,0])@R.T+b0+e_r*.33
                gp=lambda s:np.hypot(p0[:,0]+e_r[0]*s,p0[:,2]-CZ+e_r[2]*s)-rs_(p0+e_r*s); gl=lambda s:np.hypot(pl[:,0]+e_r[0]*s,pl[:,2]-CZ+e_r[2]*s)-rs_(pl+e_r*s)
                s_=.3
                for h in(.02,.004):   # dorong dari luar ke dalam sampai menyentuh
                    while s_>-.25 and gp(s_-h).min()>.0025 and gl(s_-h).min()>.004: s_-=h
                g_=gp(s_); dl=q[:,2]*np.sign(R[:,2]@nr)<-.004; at_=dl&(p0[:,1]>y0-.12); b_=.6*g_[dl].mean()+1.0*g_[at_].mean()
                if bs is None or b_<bs[0]: bs=(b_,R,b0+e_r*(.33+s_)-R@np.array([0,geser_y,0]),round(np.degrees(t1)),round(co,2),round(np.degrees(pu)),'naik',naik,'celah atas mm',round(g_[at_].mean()*1000),'semua',round(g_[dl].mean()*1000))
    print('tempel',bs[3:]); return bs[1],bs[2]
ly=np.linspace(-.06,.60,30); zU=np.interp(ly,y,z); lainB=np.concatenate([np.stack([zU,ly,0*ly+q],1) for q in(-.02,.02)]+[np.stack([0*ly+zs_,ly,0*ly],1)])
R1,T1=tempel(lengkung(WB,-.09,1.6,1),range(96,116,6),YS-.075,(-.05,.0,.05),YM,-1,lainB); sg1=np.sign(R1[:,2]@np.array([T1[0],0,T1[2]-CZ])); WB=lengkung(WB+hias_w(sg1),-.09,1.6,1)
for n,l in WB: k.isi(n,l)
MB=np.array([[0,0,1.],[0,1,0],[-1,0,0]])     # ruang busur -> ruang wadah (x'=z, y'=y, z'=-x)
RB,TB_=R1@MB,T1.copy(); print('genggaman busur di wadah',TB_.round(3),'poros busur',RB[:,1].round(2),'sisi luar z lokal',sg1)
# ================= tabung panah =================
hq=.66; yq=np.linspace(-hq,0,24); LW=lambda y:np.interp(y,[-hq,-.30,-.10,0,.075],[.093,.074,.060,.066,.076]); LT_=lambda y:np.interp(y,[-hq,-hq+.02,-.10,0,.075],[.034,.038,.031,.033,.034]); TB=[('tabung__kulit_kuning',loft(yq,0*yq,LW(yq),LT_(yq),40,6.)),('tabung__gelap',loft(np.array([-.002,.0012]),0,LW(0)-.0055,LT_(0)-.0050,40,6.))]
# dinding punggung lebih tinggi daripada muka, berlapis kain merah di sisi dalam
yb_=np.linspace(-.010,.075,8); 
for nm,z0,tb in(('tabung__kulit_kuning',-1.,.0024),('tabung__merah',-1.,.0012)):
    S=[]; 
    for y_ in yb_:
        w,t_=LW(y_)-(0 if nm.endswith('kuning') else .0028),LT_(y_); naik=np.clip(y_/.075,0,1); a=np.linspace(0,1,25); px=np.interp(a,[0,.10,.18,.82,.90,1],[-w,-w,-w*.93,w*.93,w,w]); depan_=t_*(.55-1.35*naik); pz=np.interp(a,[0,.10,.18,.82,.90,1],[depan_,-t_*.80,-t_,-t_,-t_*.80,depan_]); pz=np.maximum(pz,-t_); off=.0026 if nm.endswith('merah') else 0; S.append(np.stack([px,0*px+y_,pz+off],1))
    S=np.array(S); m1=kisi(S); nr=m1[1].reshape(S.shape); 
    for sg in(1,-1):
        q=(S.reshape(-1,3)+m1[1]*sg*tb/2,m1[1]*sg,m1[2]); fn=np.cross(q[0][q[2][:,1]]-q[0][q[2][:,0]],q[0][q[2][:,2]]-q[0][q[2][:,0]]); q=q if (fn*q[1][q[2][:,0]]).sum()>0 else (q[0],q[1],q[2][:,::-1]); TB.append((nm,[q]))
    if nm.endswith('kuning'): bb_=np.concatenate([S[:,0],S[-1,1:-1],S[::-1,-1]]); TB.append(('tabung__bis_emas',pipa(bb_,.0030,False,8)))
yy=np.array([-.022,-.021,-.001,.0002]); TB.append(('tabung__bis_emas',loft(yy,0*yy,LW(yy)+[.0006,.0022,.0022,.0006],LT_(yy)+[.0006,.0022,.0022,.0006],40,6.)))
yy=np.linspace(-hq-.052,-hq+.030,9); TB.append(('tabung__merah',loft(yy,0*yy,LW(yy)+np.interp(yy,[-hq-.052,-hq-.004,-hq+.028,-hq+.030],[.012,.0035,.0022,.0004]),LT_(yy)+np.interp(yy,[-hq-.052,-hq-.030,-hq-.004,-hq+.028,-hq+.030],[-.028,-.012,.0025,.0020,.0004]),40,5.)))
def grs(P_,h=.0030):   # garis hias krem di muka tabung: P_ [(x bagian dari setengah lebar, y)]
    q=np.array([[a*LW(y_)*.93,y_] for a,y_ in P_]); o=[]
    for a,b in zip(q[:-1],q[1:]):
        n_=max(2,int(np.linalg.norm(b-a)/.02)+1); l=np.linspace(0,1,n_)[:,None]; p=a+(b-a)*l; z=LT_(p[:,1])*(1-np.clip(abs(p[:,0])/LW(p[:,1]),0,.999)**6)**(1/6.)+.0003; d=(b-a)/np.linalg.norm(b-a); o.append(pita(np.column_stack([p,z]),np.tile([-d[1],d[0],0],(n_,1)),.0014,h))
    return o
gr=[]; e_=.86
gr+=grs([(-e_,-.030),(-e_,-.625)])+grs([(e_,-.030),(e_,-.625)])+grs([(-e_,-.030),(e_,-.030)])+grs([(-e_,-.625),(e_,-.625)])
gr+=grs([(-.52,-.055),(-.52,-.185),(-.12,-.225),(-.12,-.345)])+grs([(.52,-.055),(.52,-.185),(.12,-.225),(.12,-.345)])
gr+=grs([(-e_,-.255),(-.42,-.300),(-.42,-.395),(0,-.440),(.42,-.395),(.42,-.300),(e_,-.255)])+grs([(-e_,-.455),(-.45,-.495),(-.45,-.600),(.45,-.600),(.45,-.495),(e_,-.455)])+grs([(0,-.480),(0,-.575)])
TB.append(('tabung__krem',gr))
TB=lengkung(TB,0,.24,-1); R2,T2=tempel(TB,range(243,266,6),YS-.075,(-.05,.05,.12,.20),0.,1,np.array([[x,y,z] for x in(-.055,.055) for y in(.05,.13) for z in(-.022,.016)]))
for n,l in TB: k.isi(n,l)
def panah(kk,nm,p0,d,L,putar=0.,mata=False,lod=1):   # p0 kepala -> ujung ekor di p0+d*L
    kk.pipa(nm+'__kayu',np.array([p0,p0+d*L*.5,p0+d*L]),.0040,ns=7); a=u_(np.cross(d,[.2,.1,1])); b=np.cross(d,a)
    for q in range(3):
        w=np.cos(putar+q*2.094)*a+np.sin(putar+q*2.094)*b; s=np.linspace(0,1,7); yy=L-.028-.130*(1-s); hg=.0115*np.interp(s,[0,.12,.9,1],[.15,.8,1,.75]); A_=p0+d*yy[:,None]; S=np.stack([A_+w*.003,A_+w*(.003+hg)[:,None]],1); nn=np.cross(d,w)
        for sg in(1,-1): m=kisi(S+nn*sg*.0004); kk.tambah(nm+'__bulu_panah_',m if (m[1]@nn).sum()*sg>0 else (m[0],-m[1],m[2][:,::-1]))
    for yy in(L-.170,L-.022): kk.pipa(nm+'__benang',np.array([p0+d*(yy-.006),p0+d*(yy+.006)]),.0049,ns=7)
    if mata:
        s=np.array([.004,.0,-.010,-.022,-.050,-.066]); w=np.array([.0050,.0052,.0045,.0140,.0085,.0006]); t=np.array([.0050,.0052,.0040,.0022,.0018,.0005]); P=p0+d*s[:,None]; ph=np.arange(10)*2*np.pi/10; S=P[:,None]+(w[:,None]*np.cos(ph))[...,None]*a+(t[:,None]*np.sin(ph))[...,None]*b; m=kisi(S,True); cc=np.repeat(P,10,0); kk.tambah(nm+'__baja',m if ((m[0]-cc)*m[1]).sum()>0 else (m[0],-m[1],m[2][:,::-1]))
rg=np.random.default_rng(6); LP=.780; ARR=None; PIL=int(__import__('os').environ.get('PIL','8'))      # tabung kulit kayu berdasar lebar: bulu di bawah, mata panah di atas (seperti temuan masa Mongol)
for i in range(11):
    j,b=(i//2,i%2-.5) if i<10 else (2,0); a=(j-2)/2; q=np.array([a*.060,-hq+.030,b*.030-(a*.060)**2/(2*.24)]); m_=np.array([a*.046+rg.normal()*.002,0,b*.024-(a*.046)**2/(2*.24)]); d=u_(m_-q); l=LP+(.0 if i==PIL else rg.uniform(-.035,.035))
    if i==PIL: ARR=(q,d)      # anak panah yang akan diambil: dibuat sebagai benda sendiri
    else: panah(k,'tabung',q+d*l,-d,l,rg.uniform(0,2),True)
panah(k,'panah',np.array([0,0,LP]),np.array([0,0,-1.]),LP,0.,True)       # ruang lokal: ekor di titik nol, kepala ke +Z
zf=R2@ARR[1]; xf=u_(np.cross([.3,.2,1.],zf)); RA=np.stack([xf,np.cross(zf,xf),zf],1); TA=R2@ARR[0]+T2; print('ekor anak panah di tabung',TA.round(3),'mata',(TA+zf*LP).round(3),'mulut tabung',T2.round(3))
# lidah kulit dari sabuk ke wadah dan tabung
for R,T,xs,nm,half,Rr,xm,yt in((R1,T1,(-.155,-.020),'wadah',None,1.6,-.09,YM),(R2,T2,(-.040,.040),'tabung',None,.24,0.,0.)):
    sg_=np.sign(R[:,2]@np.array([T[0],0,T[2]-CZ])); cs=1 if nm=='wadah' else -1; hb=(.0308 if nm=='wadah' else .0340)
    for xx in xs:
        zk=-sg_*hb+cs*(xx-xm)**2/(2*Rr); a=R@np.array([xx,yt-.060,zk])+T; a1=R@np.array([xx,yt-.012,zk])+T; ta=np.arctan2(a1[0],a1[2]-CZ); b=Sc(np.array(ta),np.array(YS+.002),OS+.0058); b2=Sc(np.array(ta),np.array(YS-.016),OS+.0058); m_=(a1+b)/2; o=u_(np.array([np.sin(ta),0,np.cos(ta)])); p=Cs(np.arange(5),np.array([a,a1,m_,b2,b]))(np.linspace(0,4,26)); pita_(k,'lidah_'+nm+'__kulit_sabuk',p,np.tile(o,(26,1)),.0042,.0145); k.bola('lidah_'+nm+'__kuningan',b+o*.002,.0058,sub=1)
dat=dict(R1=R1,T1=T1,RB=RB,TB=TB_,R2=R2,T2=T2,RA=RA,TA=TA,DT=DT,TL=TL,YN=YN,HB=HB_,LP=LP,cxTip=0)
np.save(D_+'kaku_b.npy',np.array([k.hasil(),BK,dat],dtype=object),allow_pickle=True); H=k.hasil(); print({n:len(m[2]) for n,m in H.items()},'bingkai',[sum(len(m[2]) for m in b.values()) for b in BK][:2],'total',sum(len(m[2]) for m in H.values()))
