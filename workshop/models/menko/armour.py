# baju dan celana rami, sepatu hitam, mantel berisi dengan gambar pelat, tudung -> kain.npy, badan.npy
from toolkit import *
KN,_=kain_dasar(); L,_f=baju_lengan(KN,longgar=.014,o=.0030); K=Kaku(); KK=celana_longgar(KN,K,'hakama','kain_hakama','tali_hitam',yi=-1.190,y1=-1.560,besar=.022,lipat=11); KN={n:m for n,m in KN.items() if not n.startswith(('tabi','waraji','kyahan'))}
for sg in(1,-1): sepatu(K,'sepatu__kulit_sepatu',sg); leher_sepatu(K,'sepatu__kulit_sepatu',Kaki(titik({'m':MANEKIN['manekin']},.004),sg,-1.60,-1.40),-1.580,-1.535,.0045)
for n,m in K.hasil().items(): KN[n]=sambung([KN[n],m[:3]]) if n in KN else m[:3]
simpan('kain.npy',KN)
# ---- mantel: badan atas dari bentuk baju yang didorong keluar, makin ke bawah makin rata; bagian bawah kerucut
def uv_silinder(m,NP,tinggi=.104,y0=0.,fs=None):      # u = jumlah pelat keliling, v = ke bawah; segitiga yang melewati sambungan di belakang diberi titik sendiri. Gambarnya 4 x 2 pelat
    v,n,f=[np.asarray(x) for x in m[:3]]; u=np.arctan2(v[:,0],v[:,2]+.02)/(2*np.pi)*NP; w=(y0-v[:,1])/tinggi if fs is None else fs(v); U=u[f]; lintas=(U.max(1)-U.min(1))>NP/2; f=f.copy(); tv,tn,tu,tw=[v],[n],[u],[w]; k=len(v)
    for i in np.where(lintas)[0]:
        for j in range(3):
            if u[f[i,j]]<0: a=f[i,j]; tv.append(v[a:a+1]); tn.append(n[a:a+1]); tu.append(u[a:a+1]+NP); tw.append(w[a:a+1]); f[i,j]=k; k+=1
    return np.concatenate(tv),np.concatenate(tn),f,np.stack([np.concatenate(tu)/4,np.concatenate(tw)/2],1)
Qt=titik(saring(KN,'shitagi','hakama')); Qt=batang_tubuh(Qt[Qt[:,1]>-.95]); YP_=-.585; hl=tabel_luar(Qt,-.20,-.66); TB_=.015
def luar_(v,o,y0=-.30,l=.10): w=np.arctan2(v[:,0],v[:,2]+.02); r=hl(v[:,1],w)+o; q=np.stack([r*np.sin(w),v[:,1],-.02+r*np.cos(w)],1); k=ss((y0-v[:,1])/l)[:,None]; return q*k+v*(1-k)
m=geser(KN['shitagi__kain_baju'],TB_*1.); c=np.asarray(m[0])[np.asarray(m[2])][:,:,1]; yk=lambda t:np.interp(np.abs(t),W([0,28,60,90,130,180]),[-.275,-.226,-.176,-.160,-.152,-.150]); ck=np.asarray(m[0])[np.asarray(m[2])].mean(1); m=potong(m,(c.max(1)>-.625)&(ck[:,1]<yk(np.arctan2(ck[:,0],ck[:,2]+.02))+.006)); v=luar_(np.asarray(m[0]),TB_); m=(v,)+tuple(m[1:3]); import trimesh as _tm; _t=_tm.Trimesh(v,np.asarray(m[2]),process=False); na=np.asarray(_t.vertex_normals); na=np.where(((na*np.asarray(m[1])).sum(1)<0)[:,None],-na,na); badan_=(v,na,np.asarray(m[2]))
NP_=22; K=Kaku(); Qh=titik(saring(KN,'hakama'),.006); hb=tabel_luar(Qh,-.55,-1.29)
T0=lambda t,y:np.stack([(hl(y,t)+TB_)*np.sin(t),y+0*t,-.02+(hl(y,t)+TB_)*np.cos(t)],-1)
def SM(a,v):
    a,v=np.broadcast_arrays(np.asarray(a,float),np.asarray(v,float)); t=a*np.pi; y=-.580+(-1.262+.580)*v; r0=hl(np.full_like(t,-.580),t)+TB_; r=np.maximum(r0+.112*np.clip(v,0,1)**.8,hb(y,t)+.010*np.clip(v*6,0,1)); r=r+.0035*np.cos(t*9+1.3*np.sin(t*2))*np.clip(v,0,1); return np.stack([r*np.sin(t),y,-.02+r*np.cos(t)],-1)
us,vs=np.linspace(-1,1,97),np.linspace(0,1,30); Kx=Kaku(); Kx.lembar('a__a',SM,us,vs,0.,.0012,rd); a=Kx.hasil()['a__a']; fs_=lambda v:-v[:,1]/.104
atas_m=uv_silinder(badan_,NP_,fs=fs_); bawah_m=uv_silinder(a[:3],NP_,fs=fs_); K.tambah('mantel__pelat_gambar',atas_m); K.tambah('mantel__pelat_gambar',bawah_m); K.lembar('mantel__kain_dalam',SM,us,vs,-.0040,.0016,rd); q=SM(us[:-1],1.); K.pipa('mantel__kain_tepi',q+[0,-.001,0],.0068,True,ns=8)
S=lambda a,v:SM(a,.920+.080*np.asarray(v,float)); K.lembar('mantel__kain_tepi',S,us,np.linspace(0,1,5),.0016,.0030,rd)
# lengan lebar sampai siku
S0,E0=P['shoulder'],P['elbow']; La=np.linalg.norm(E0-S0); _q=titik(saring(KN,'lengandalam')|{'s':KN['shitagi__kain_baju'],'t':MANEKIN['tangan']}); L2=Lengan(_q[_q[:,0]>.14],.030,La+.030); o2=lambda u,t:.0120+.020*ss((u-.03)/.20)+.0025*np.cos(3*t+1)*ss((u-.05)/.1); F2=L2.S(o2); KL=Kaku(); al=lambda Q:Q-L2.g(np.clip((Q-S0)@u_(E0-S0),0,La)); uu,vv=np.linspace(-1,1,49),np.linspace(0,1,18)
Kx=Kaku(); Kx.lembar('a__a',F2,uu,vv,0.,.0012,al); a=Kx.hasil()['a__a'][:3]; p=np.asarray(a[0]); s=(p-S0)@u_(E0-S0); f=u_(E0-S0); e1=u_(np.array([1.,.25,0])-f*(np.array([1.,.25,0])@f)); e2=np.cross(f,e1); d=p-S0-np.outer(s,f); th=np.arctan2(d@e2,d@e1); Np=9
fx=np.asarray(a[2]).copy(); uq=th/(2*np.pi)*Np; U=uq[fx]; PV,PN,PU,PS=[p],[np.asarray(a[1])],[uq],[s]; kk=len(p)
for i in np.where(U.max(1)-U.min(1)>Np/2)[0]:
    for j in range(3):
        if uq[fx[i,j]]<0: q_=fx[i,j]; PV.append(p[q_:q_+1]); PN.append(np.asarray(a[1])[q_:q_+1]); PU.append(uq[q_:q_+1]+Np); PS.append(s[q_:q_+1]); fx[i,j]=kk; kk+=1
KL.tambah('lenganmantel__pelat_gambar',(np.concatenate(PV),np.concatenate(PN),fx,np.stack([np.concatenate(PU)/4,np.concatenate(PS)/.104/2],1))); KL.lembar('lenganmantel__kain_dalam',F2,uu,vv,-.0038,.0016,al); S=lambda a,v:F2(a,.82+.18*np.asarray(v,float)); KL.lembar('lenganmantel__kain_tepi',S,uu,np.linspace(0,1,5),.0016,.0028,al); KL.pipa('lenganmantel__kain_tepi',F2(uu[:-1],1.),.0062,True,ns=8); duakali(K,KL)
# pelipit bukaan: dari leher kiri menyilang ke kanan, lalu lurus ke bawah; kiri menimpa kanan
D=K.hasil(); M=medan_luar([D['mantel__pelat_gambar'],D['mantel__kain_tepi'],KN['shitagi__kain_baju'],MANEKIN['manekin']],(-.22,-1.30,-.12),(.22,-.14,.40),.005)
def pelipit(P0,y1,lebar=.024,ny=60,tebal=.0036,nm='mantel__kain_tepi',ruang=.0020):
    P0=np.array(P0); f=PchipInterpolator(-P0[:,1],P0[:,0]); y=np.linspace(P0[0,1],y1,ny); x=f(-y); tx=np.gradient(x,y); nx=1/np.sqrt(1+tx**2); w=np.linspace(-1,1,6); G=np.stack([x[:,None]+w[None]*lebar*nx[:,None],y[:,None]-w[None]*lebar*(tx*nx)[:,None]*1.,np.full((ny,6),-.02)],-1); G=rebahkan(G,M,ruang,lambda Q:np.array([0,0,1.])+0*Q,.40,(1.6,.8),n=180); S=kisi_S(G); K.lembar(nm,S,np.linspace(-1,1,ny),np.linspace(0,1,6),0.,tebal,lambda Q:np.array([0,0,1.])+0*Q); return S
pelipit([(-.046,-.222),(-.022,-.270),(.004,-.315)],-.300,ny=14); SP=pelipit([(.050,-.215),(.030,-.262),(-.010,-.345),(-.052,-.450),(-.070,-.560),(-.074,-.70),(-.080,-1.262)],-1.258,ny=70)
A0,V0=np.meshgrid(np.linspace(W(24),W(336),61),np.linspace(0,1,7),indexing='ij'); ta=np.where(A0>np.pi,A0-2*np.pi,A0); G=np.stack([.050*np.sin(A0),yk(ta)+.016-.042*V0,-.015+.050*np.cos(A0)*np.where(np.cos(A0)>0,.7,1.)],-1); G=rebahkan(G,M,.0022,lambda Q:u_((Q-np.array([0,0,-.015]))*[1,0,1]),.12,(1.5,.8),n=90); SK=kisi_S(G); rk=lambda Q:(Q-[0,0,-.015])*[1,0,1]; K.lembar('mantel__kain_tepi',SK,np.linspace(-1,1,61),np.linspace(0,1,7),0.,.0042,rk); K.pipa('mantel__kain_tepi',tata(SK,np.linspace(-1,1,61),0.,.0020,rk)[0],.0036,ns=6)
# sabuk kulit dan gesper
TS=lambda t,y,o:T0(t,y)+np.stack([np.sin(t),0*t,np.cos(t)],-1)*np.asarray(o)[...,None]; hx=lambda a:.0052+.0060*np.exp(-((a*180+14)/12)**2); SS=lambda a,v:(lambda a,v:TS(a*np.pi,-.588-.032*v,hx(a)))(*np.broadcast_arrays(np.asarray(a,float),np.asarray(v,float))); K.lembar('sabuk__kulit_sabuk',SS,np.linspace(-1,1,97),np.linspace(0,1,4),0.,.0040,rd); c=SS(np.array(.02),np.array(.5))+[0,0,.006]; w=np.linspace(0,2*np.pi,25)[:-1]; K.pipa('sabuk__kuningan',c+np.stack([.019*np.sign(np.cos(w))*np.abs(np.cos(w))**.5,.021*np.sign(np.sin(w))*np.abs(np.sin(w))**.5,0*w],1),.0024,True,ns=6); [K.bola('sabuk__kuningan',tata(SS,np.array([x]),np.array([.5]),.0045,rd)[0][0],.0068,(1,1,.55),1) for x in np.r_[np.linspace(.12,.95,9),np.linspace(-.95,-.16,8)]]
# ---- tudung berisi: menutup kepala, telinga, dan leher, muka terbuka, tepi bawah jatuh di bahu
D=K.hasil(); M=medan_luar([D['mantel__pelat_gambar'],D['lenganmantel__pelat_gambar'],D['lenganmantel__kain_tepi'],KN['shitagi__kain_kerah'],MANEKIN['manekin']],(-.30,-.46,-.30),(.30,.22,.30),.005)
pr=lambda *p:(lambda q:PchipInterpolator(-q[:,0],q[:,1:]))(np.array(p)); RD=pr((.205,.004,.004,.004),(.200,.030,.032,.034),(.180,.062,.068,.070),(.140,.088,.100,.104),(.090,.102,.116,.122),(.030,.107,.121,.126),(-.040,.103,.120,.122),(-.110,.090,.116,.108),(-.160,.092,.104,.104),(-.215,.122,.118,.122),(-.265,.160,.140,.140),(-.300,.190,.160,.158))
yc,hm=-.038,.096; fi_=lambda y:W(51)*np.sqrt(np.clip(1-((y-yc)/hm)**2,0,1)); aw=np.linspace(0,1,15); Yr=np.concatenate([.205-.071*(1-np.cos(np.linspace(0,np.pi/2,11)[:-1]))**.9*1.,yc+hm*np.cos(np.linspace(0,np.pi,25)),np.linspace(yc-hm,-.300,16)[1:]]); Yr[:10]=np.interp(np.linspace(0,1,11)[:-1],[0,.15,.4,1],[.205,.202,.180,yc+hm]); vr=np.linspace(0,1,len(Yr)); yv=lambda v:np.interp(v,vr,Yr)
def ST(a,v): a,v=np.broadcast_arrays(np.asarray(a,float),np.asarray(v,float)); y=yv(v); ph=fi_(y); t=np.pi+a*(np.pi-ph); R=RD(-y); c,s=np.cos(t),np.sin(t); az=np.where(c>0,R[...,1],R[...,2]); r=1/((np.abs(s)/R[...,0])**2.2+(np.abs(c)/az)**2.2)**(1/2.2); return np.stack([r*s,y-.030*np.clip((-.20-y)/.1,0,1)*np.abs(s)**2*0,-.005+r*c],-1)
at_,vt_=np.linspace(-1,1,73),vr; A0,V0=np.meshgrid(at_,vt_,indexing='ij'); G=ST(A0,V0); ak=lambda Q:u_(np.stack([Q[...,0],.035*ss((-.13-Q[...,1])/.10)*3.2+0*Q[...,0],Q[...,2]+.005],-1)+1e-6); G[:,5:]=rebahkan(G,M,.0100,ak,.09,(1.6,1.4))[:,5:]; ST=kisi_S(G); rt=lambda Q:Q-np.array([0,-.02-.25*0,-.005])*1.-np.stack([0*Q[...,0],np.where(Q[...,1]<-.1,Q[...,1]+.25,0),0*Q[...,0]],-1)
Kx=Kaku(); Kx.lembar('a__a',ST,at_,vt_[1:],0.,.0014,rt); a=Kx.hasil()['a__a'][:3]
pj=np.r_[0,np.cumsum(np.linalg.norm(np.diff(G[len(G)//2],axis=0),axis=1))]; yj=np.interp; fs2=lambda v:np.interp(-v[:,1],-Yr[::1]+np.arange(len(Yr))*1e-9,pj)/.104; K.tambah('kabuto_batok__pelat_gambar',uv_silinder(a,15,fs=fs2)); K.lembar('kabuto_batok__kain_dalam',ST,at_,vt_[1:],-.0070,.0060,rt)
e=np.where((Yr<=yc+hm+1e-9)&(Yr>=yc-hm-1e-9))[0]; q=np.concatenate([G[0,e],G[-1,e][::-1][1:-1]]); ar=u_(q-np.array([0,yc,.02])); K.pipa('kabuto_batok__kain_tepi',q,.0066,True,ns=8)
for sd in(0,-1): S=lambda a,v,sd=sd:ST((-1+.11*np.asarray(v,float))*(1 if sd==0 else -1),vr[e[0]]+(vr[e[-1]]-vr[e[0]])*(np.asarray(a,float)+1)/2); K.lembar('kabuto_batok__kain_tepi',S,np.linspace(-1,1,31),np.linspace(0,1,5),.0016,.0024,rt)
S=lambda a,v:ST(a,.90+.10*np.asarray(v,float)); K.lembar('kabuto_batok__kain_tepi',S,at_,np.linspace(0,1,5),.0016,.0026,rt); K.pipa('kabuto_batok__kain_tepi',G[:-1,-1],.0064,True,ns=8); K.bola('kabuto_batok__kain_tepi',np.array([0,.204,-.005]),.012,(1,.7,1),2); c=ST(np.array(1.),np.array(vr[e[-1]]+.03)); c=c*[0,1,1]+[0,0,.008]; simpul(K,'kabuto_batok__tali_merah',c,[0,0,1.],[0,1,0],.030,.0032,1.5,6)
D=K.hasil(); simpan('badan.npy',D); jumlah(D)
