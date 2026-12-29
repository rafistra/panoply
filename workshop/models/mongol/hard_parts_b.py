# senjata: pedang, sarung, wadah + busur (biasa dan 12 bingkai tarikan), tabung + panah -> kaku_b.npy
from my_tools import *
A,X_=np.load(D_+'kaku_a.npy',allow_pickle=True); zs=np.load(D_+'zirah_s.npz'); CZ=-.020; k=Kaku()
_f=Rb(np.concatenate([zs['tG']-2*np.pi,zs['tG'],zs['tG']+2*np.pi]),-zs['ys'],np.concatenate([zs['R']]*3),kx=3,ky=3,s=0)
def Sc(t,y,o=0.): t,y=np.broadcast_arrays(np.asarray(t,float),np.asarray(y,float)); r=_f.ev(np.mod(t+np.pi,2*np.pi)-np.pi,-np.clip(y,zs['ys'][-1],zs['ys'][0]))+o; return np.stack([r*np.sin(t),y+0*r,CZ+r*np.cos(t)],-1)
YS,OS=-.604,.0172
# ================= pedang lengkung (ruang lokal: Y arah bilah) =================
GP,YB,LB=.058,.070,.820; cx=lambda y:.078*np.maximum(np.asarray(y,float)-YB,0)**2
y=np.linspace(YB-.004,YB+LB,60); q=(y-YB)/LB; w=.0160*(1-.12*q)*np.where(q>.84,np.sqrt(np.clip((1-q)/.16,.0008,1)),1); k.loft('pedang__baja',y,cx(y),w,.0034*(1-.40*q)*np.clip(w/.008,.05,1),16,1.7)
y=np.linspace(-GP,GP,47); gx=lambda y:.010*np.clip((-np.asarray(y,float)+.01)/.07,0,1)**2; k.loft('pedang__kulit_gagang',y,gx(y),.0142+.0006*abs(np.sin((y+GP)*np.pi/.0116)),.0108+.0005*abs(np.sin((y+GP)*np.pi/.0116)),20)
yy=np.array([-GP-.030,-GP-.0285,-GP-.020,-GP-.003,-GP+.002]); k.loft('pedang__perunggu',yy,gx(yy),np.array([.004,.0115,.0158,.0160,.0150]),np.array([.004,.0090,.0122,.0125,.0115]),20); k.loft('pedang__perunggu',np.array([GP-.004,GP-.003,GP+.012,GP+.013]),0,np.array([.0145,.0160,.0160,.0145]),np.array([.0110,.0125,.0125,.0110]),20)
x=np.linspace(-.052,.052,25); a=np.arange(12)*2*np.pi/12; hy=.0046+.0030*(abs(x)/.052)**2; S=np.stack([np.repeat(x[:,None],12,1),GP+.0070+.010*(np.repeat(x[:,None],12,1)/.052)**2*0+hy[:,None]*np.cos(a),.0064*np.sin(a)[None]+0*x[:,None]],-1); m=kisi(S,True); c=np.stack([np.repeat(x,12),0*np.repeat(x,12)+GP+.0070,0*np.repeat(x,12)],1); m=m if ((m[0]-c)*m[1]).sum()>0 else (m[0],-m[1],m[2][:,::-1]); k.tambah('pedang__perunggu',m)
for sg in(1,-1): k.bola('pedang__perunggu',np.array([sg*.053,GP+.0070,0]),.0082,(1,1,.85),sub=2)
ysr=np.linspace(YB+.007,YB+LB+.018,50); q=(ysr-YB)/LB; ws=.0208*(1-.12*np.clip(q,0,1))*np.where(q>.93,np.sqrt(np.clip((1.022-q)/.092,.02,1)),1); ts=.0092-.0022*np.clip(q,0,1); k.loft('sarung__kulit_sarung',ysr,cx(ysr),ws,ts,24,2.3); wi=lambda yy:np.interp(yy,ysr,ws); ti=lambda yy:np.interp(yy,ysr,ts); GT=(.055,.285)
for a_,b_ in((-.002,.036),(GT[0]+.010,GT[0]+.034),(GT[1]+.010,GT[1]+.034)): yy=ysr[0]+np.array([a_,a_+.0015,b_-.0015,b_]); k.loft('sarung__perunggu',yy,cx(yy),wi(yy)+[.0006,.0024,.0024,.0006],ti(yy)+[.0006,.0024,.0024,.0006],24,2.3)
yy=np.append(np.linspace(ysr[-1]-.080,ysr[-1]-.001,14),ysr[-1]+.003); k.loft('sarung__perunggu',yy,cx(yy),np.append(wi(yy[:-1])+.0020,.004),np.append(ti(yy[:-1])+.0020,.003),24,2.3)
# ================= permukaan terluar sabuk + zirah (tabel silinder) =================
BD=np.concatenate([titik_permukaan(m[0],m[2],.006) for n,m in A.items() if n.startswith(('zirah__','sabuk__'))]+[titik_permukaan(np.load(D_+'kain.npy',allow_pickle=True).item()['deel__brokat'][0],np.load(D_+'kain.npy',allow_pickle=True).item()['deel__brokat'][2],.008)]); BD=BD[(np.abs(BD[:,0])<.36)&((BD[:,1]<-.70)|(np.abs(BD[:,0])<.23))]
TY,TS_,Ny=-.38,1.08,108; tg=np.zeros((120,Ny)); it=(np.arctan2(BD[:,0],BD[:,2]-CZ)%(2*np.pi)/(2*np.pi)*120).astype(int)%120; iy=((TY-BD[:,1])/TS_*Ny).astype(int); o=(iy>=0)&(iy<Ny); np.maximum.at(tg,(it[o],iy[o]),np.hypot(BD[o,0],BD[o,2]-CZ)); tg=N.maximum_filter(tg,(3,3),mode=('wrap','nearest')); print('tabel kosong',int((tg==0).sum()))
rs_=lambda p:tg[(np.arctan2(p[:,0],p[:,2]-CZ)%(2*np.pi)/(2*np.pi)*120).astype(int)%120,np.clip(((TY-p[:,1])/TS_*Ny).astype(int),0,Ny-1)]
# ---- letak pedang bersarung di pinggul kiri
best=None; ysm=np.concatenate([[-GP-.024,-GP,0,GP],np.linspace(ysr[0]+.02,YB+LB,18)]); tbl=np.array([.0165]*3+[.0150]+[.0112]*18)
for t0 in W(np.arange(48,69,4)):
    e_r=np.array([np.sin(t0),0,np.cos(t0)]); e_t=np.array([np.cos(t0),0,-np.sin(t0)])
    for pit in W(np.arange(52,77,4)):
        for tr in np.arange(-.40,.41,.05):
            dr=u_(e_t*np.cos(pit)-np.array([0,1.,0])*np.sin(pit)+e_r*tr); at_=u_(np.array([0,1.,0])-dr*dr[1]); L_=np.stack([np.where(ysm>YB,cx(ysm),0),ysm-ysr[0],0*ysm],1); Rk=np.stack([at_,dr,np.cross(at_,dr)],1); p0=np.array([0,-.660,CZ])+e_r*.3+L_@Rk.T; gp=lambda s_:(np.hypot(p0[:,0]+e_r[0]*s_,p0[:,2]-CZ+e_r[2]*s_)-rs_(p0+e_r*s_))-tbl
            s_=min((q for q in np.arange(-.2,.25,.002) if gp(q).min()>.001),default=.3); gg_=gp(s_); ok_=p0[:,1]>-1.35; biaya=gg_[ok_].mean()+.8*gg_[4:9].mean()+.3*gg_[ok_].max()+max(0,-1.52-p0[:,1].min())*5+.0004*np.degrees(pit)
            if best is None or biaya<best[0]: best=(biaya,t0,pit,tr,Rk,p0[4]-Rk[:,1]*.02+e_r*s_,gg_)
_,t0,pit,tr,RS,M0,gg_=best; TS=M0-RS@np.array([cx(ysr[0]),ysr[0],0]); print('sarung sudut',np.degrees(t0).round(),'turun',np.degrees(pit).round(),'mulut',M0.round(3),'ujung',(TS+RS@np.array([cx(YB+LB),YB+LB,0])).round(3),'celah mm',(gg_*1000).round().astype(int))
def ulur(nm,a,b,lebar=.0080,n=22,ang=.0035):   # tali pipih dari a ke b yang berbaring di permukaan zirah
    ta,tb=[np.arctan2(q[0],q[2]-CZ) for q in(a,b)]; ra,rb_=[np.hypot(q[0],q[2]-CZ) for q in(a,b)]; kk=np.linspace(0,1,n); d=(tb-ta+np.pi)%(2*np.pi)-np.pi; t=ta+d*kk; y=a[1]+(b[1]-a[1])*kk; g=np.stack([np.sin(t),y,CZ+np.cos(t)],1); r_=np.maximum(rs_(g)+ang,0); lp=ra+(rb_-ra)*kk; w=np.clip(np.minimum(kk,1-kk)*n/4,0,1); r_=np.maximum(r_*w+lp*(1-w),0); r_[1:-1]=g1(r_,1.0)[1:-1]; p=np.stack([r_*np.sin(t),y,CZ+r_*np.cos(t)],1); o=np.stack([np.sin(t),0*t,np.cos(t)],1); pita_(k,nm,p,o,.0030,lebar)
for g_,dt_ in zip(GT,(-.05,.34)):
    yy=ysr[0]+g_+.022; a=RS@np.array([cx(yy)+wi(yy)+.0030,yy,0])+TS; ta=np.arctan2(a[0],a[2]-CZ); b=Sc(np.array(ta+dt_),np.array(YS-.004),OS+.0062); ulur('gantungan__sabuk_kulit',a,b); k.bola('gantungan__perunggu',a,.0062,sub=1); k.bola('gantungan__perunggu',b,.0060,sub=1)
_q=np.concatenate([m[0]@RS.T+TS for n in k.Z if n.startswith(('sarung__','pedang__perunggu')) for m in k.Z[n]]+[m[0] for n in k.Z if n.startswith('gantungan') for m in k.Z[n]]); it=(np.arctan2(_q[:,0],_q[:,2]-CZ)%(2*np.pi)/(2*np.pi)*120).astype(int)%120; iy=((TY-_q[:,1])/TS_*Ny).astype(int); o=(iy>=0)&(iy<Ny); np.maximum.at(tg,(it[o],iy[o]),np.hypot(_q[o,0],_q[o,2]-CZ))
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
        f=lambda q:q[j]; batang(kk,nm+'__tanduk',f(y),f(z),f(ang),f(wb),f(tb_)*.55,sg,-f(tb_)*.42,nj); i=ss_[j]<.60; batang(kk,nm+'__lak_merah',f(y)[i],f(z)[i],f(ang)[i],f(wb)[i]*1.03,f(tb_)[i]*.58,sg,f(tb_)[i]*.42,nj)
        for s0,b_ in((.085,.008),(.215,.005),(.345,.010),(.425,.008),(.585,.006))[::1 if lod==1 else 2]:
            q=np.array([s0-b_,s0-b_+.001,s0+b_-.001,s0+b_]); g=lambda A:np.interp(q,ss_,A); batang(kk,nm+'__perunggu' if s0 in(.085,.345) else nm+'__urat',g(y),g(z),g(ang),g(wb)+[.0004,.0014,.0014,.0004],g(tb_)+[.0008,.0018,.0018,.0008],sg,0.,nj)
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
for y0,d_ in((YM-.010,.010),(YM-.165,.006),(-.560,.006)): yy=y0+np.array([-d_,-d_+.001,d_-.001,d_]); WB.append(('wadah__perunggu',loft(yy,np.interp(yy,yc,xc),np.interp(yy,yc,wc)+[.0008,.0024,.0024,.0008],np.interp(yy,yc,tc)+[.0008,.0024,.0024,.0008],34,3.4)))
def bunga(cx_,cy,r,sg):    # hiasan tempel: mawar delapan kelopak di muka wadah
    a=np.linspace(0,2*np.pi,65)[:-1]; rr=r*(.80+.20*np.abs(np.cos(4*a))); q=np.array([1,.94,.5,0]); zt=np.interp(cy,yc,tc); G=np.stack([cx_+q[:,None]*rr*np.cos(a),cy+q[:,None]*rr*np.sin(a),np.repeat(sg*(zt+np.array([-.002,.0016,.0030,.0034]))[:,None],64,1)],-1); m=kisi(G,True); return m if (m[1][:,2]*sg).sum()>0 else (m[0],-m[1],m[2][:,::-1])
bung=lambda sg:[('wadah__perunggu',[bunga(np.interp(-.330,yc,xc),-.330,.040,sg),bunga(np.interp(-.450,yc,xc),-.450,.024,sg)])]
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
R1,T1=tempel(lengkung(WB,-.09,1.6,1),range(102,127,6),YS-.055,(-.05,.0,.05),YM,-1,lainB); sg1=np.sign(R1[:,2]@np.array([T1[0],0,T1[2]-CZ])); WB=lengkung(WB+bung(sg1),-.09,1.6,1)
for n,l in WB: k.isi(n,l)
MB=np.array([[0,0,1.],[0,1,0],[-1,0,0]])     # ruang busur -> ruang wadah (x'=z, y'=y, z'=-x)
RB,TB_=R1@MB,T1.copy(); print('genggaman busur di wadah',TB_.round(3),'poros busur',RB[:,1].round(2),'sisi luar z lokal',sg1)
# ================= tabung panah =================
hq=.66; yq=np.linspace(-hq,0,20); wq=np.interp(yq,[-hq,-hq+.02,-.26,0],[.086,.094,.060,.068]); tq=np.interp(yq,[-hq,-hq+.02,-.26,0],[.030,.038,.030,.034]); TB=[('tabung__kulit_kayu',loft(yq,0*yq,wq,tq,34,2.8)),('tabung__gelap',loft(np.array([-.002,.0012]),0,.0620,.0275,30,2.8))]
for y0,d_ in((-.010,.011),(-.150,.007),(-.420,.007),(-hq+.026,.012)): yy=y0+np.array([-d_,-d_+.001,d_-.001,d_]); TB.append(('tabung__tulang',loft(yy,0*yy,np.interp(yy,yq,wq)+[.0006,.0022,.0022,.0006],np.interp(yy,yq,tq)+[.0006,.0022,.0022,.0006],34,2.8)))
TB=lengkung(TB,0,.24,-1); R2,T2=tempel(TB,range(232,247,7),YS-.035,(-.05,.05,.12),0.,1,np.array([[x,y,z] for x in(-.055,.055) for y in(.06,.16) for z in(-.022,.016)]))
for n,l in TB: k.isi(n,l)
def panah(kk,nm,p0,d,L,putar=0.,mata=False,lod=1):   # p0 kepala -> ujung ekor di p0+d*L
    kk.pipa(nm+'__kayu',np.array([p0,p0+d*L*.5,p0+d*L]),.0040,ns=7); a=u_(np.cross(d,[.2,.1,1])); b=np.cross(d,a)
    for q in range(3):
        w=np.cos(putar+q*2.094)*a+np.sin(putar+q*2.094)*b; s=np.linspace(0,1,7); yy=L-.028-.130*(1-s); hg=.0115*np.interp(s,[0,.12,.9,1],[.15,.8,1,.75]); A_=p0+d*yy[:,None]; S=np.stack([A_+w*.003,A_+w*(.003+hg)[:,None]],1); nn=np.cross(d,w)
        for sg in(1,-1): m=kisi(S+nn*sg*.0004); kk.tambah(nm+'__bulu_panah_',m if (m[1]@nn).sum()*sg>0 else (m[0],-m[1],m[2][:,::-1]))
    for yy in(L-.170,L-.022): kk.pipa(nm+'__tali_merah',np.array([p0+d*(yy-.006),p0+d*(yy+.006)]),.0049,ns=7)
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
        zk=-sg_*hb+cs*(xx-xm)**2/(2*Rr); a=R@np.array([xx,yt-.060,zk])+T; a1=R@np.array([xx,yt-.012,zk])+T; ta=np.arctan2(a1[0],a1[2]-CZ); b=Sc(np.array(ta),np.array(YS+.002),OS+.0058); b2=Sc(np.array(ta),np.array(YS-.016),OS+.0058); m_=(a1+b)/2; o=u_(np.array([np.sin(ta),0,np.cos(ta)])); p=Cs(np.arange(5),np.array([a,a1,m_,b2,b]))(np.linspace(0,4,26)); pita_(k,'lidah_'+nm+'__sabuk_kulit',p,np.tile(o,(26,1)),.0042,.0145); k.bola('lidah_'+nm+'__perunggu',b+o*.002,.0058,sub=1)
dat=dict(RS=RS,TS=TS,R1=R1,T1=T1,RB=RB,TB=TB_,R2=R2,T2=T2,RA=RA,TA=TA,DT=DT,TL=TL,YN=YN,HB=HB_,LP=LP,cxTip=0)
np.save(D_+'kaku_b.npy',np.array([k.hasil(),BK,dat],dtype=object),allow_pickle=True); H=k.hasil(); print({n:len(m[2]) for n,m in H.items()},'bingkai',[sum(len(m[2]) for m in b.values()) for b in BK][:2],'total',sum(len(m[2]) for m in H.values()))
