# Penunggang Flavinus menurut batu nisannya di Hexham: helm berbulu besar, baju rantai, panji berwajah bersinar, perisai lonjong
import sys; sys.path.insert(0,'/home/claude/zirah/bengkel')
exec(compile(open('/home/claude/zirah/bengkel/roman/kit.py').read(),'roman/kit.py','exec'))
Z=Zirah('flavinus'); K=Z.K
Z.bahan('besi','besi_tempa','besi_gelap','besi_terang','perunggu','perunggu_terang','linen','linen_cawat','kulit_sabuk','tali_kulit','kulit_sarung','sol','kayu_tombak','kayu_gagang','kayu','kayu_perisai','tali_pegangan','tepi_perisai','kulit','tepi_sepatu','kuningan','tulang_gagang','gelap','rantai','emas_sepuh','perak',wol_tunik='wol_halus #a5503c',wol_celana='wol_halus #6b4e38',kulit_sepatu='kulit #4f3423',sarung_hitam='kulit #33251c',bulu_putih='polos #e4ddcc',bulu_merah='polos #9c2c22',muka=dict(jenis='ubin',peta='shield.jpg',kasar=.55))
Z.brakae('celana','wol_celana',bawah=-1.18)
Z.sepatu_tali('sepatu','kulit_sepatu',tinggi=.075)
Z.tunika(hem=-.975,lengan=.235)
Z.hamata('rantai',hem=-.905,lengan=.185)
kalung_batang(Z,'kalung','perunggu_terang',y=-.152,r=.0110,condong=.030,celah=8.,pilin=.0026,kenop=.0155)
KP=Kaku(); g=gladius(KP,'spatha',sarung='sarung_hitam',logam='perunggu_terang',LB=.62,hias=False); Z.telamon(KP,g,w=.0120,sisi=-1)
b='perak'; H=helm_galea(Z,'besi_terang',b,jenis='polos',leher=.038,turun=.064,alis=False,bos=False,jambul_duduk=None,Yt=.166,pipi=PIPI_LEBAR,panjang=.130,dahi=False,tepi=b,rusuk=0); H.pita_busur(b,-86,86,.02,.17,teb=.0016,nm='dahi',urut=20); [H.garis_kubah(b,np.linspace(W(-85),W(85),45),0*np.linspace(0,1,45)+f,.0016,o=.0018,nm='dahi') for f in(.035,.155)]
q=H.tahap('jambul',6,(0,.24,0)); c=H.pusat(.0); bubut(K,f'{q}__perunggu_terang',c[1]+np.array([-.003,0,.006,.010,.040,.044,.046]),[.020,.019,.013,.0105,.0100,.0125,.010],20,T=np.array([0,0,c[2]])); c=c+[0,.040,0]
def palem(p0,d0,d1,L,wm,n,miring=.9,warna=('bulu_merah','bulu_putih'),sisi_=None):      # bulu besar seperti daun palem
    e=np.linspace(0,1,33); d=u_(np.outer(1-e,d0)+np.outer(e,d1)); C=p0+np.cumsum(np.r_[[0*d0],.5*(d[1:]+d[:-1])],0)*L/32; K.pipa(f'{q}__{warna[1]}',C[::2],np.interp(e[::2],[0,1],[.0060,.0014]),ns=8); s0=u_(np.cross(d,sisi_)) 
    for i in range(n):
        x=.10+.88*(i+.5)/n; k=x*32; i0=int(k); p=C[i0]+(C[min(i0+1,32)]-C[i0])*(k-i0); t=d[i0]; w=wm*np.sin(np.pi*np.clip(x*.86+.10,0,1))**.7
        for s_ in(1,-1): a=u_(s0[i0]*s_+t*miring); u=np.linspace(0,1,6); P_=p+a*(w*1.25*u)[:,None]+t*(.16*w*u**2)[:,None]; K.pipa(f'{q}__{warna[0]}',P_+sisi_*(.0020*np.sin(i*2.4)),L/n*.62*np.interp(u,[0,.15,.6,.9,1],[.45,.9,1.,.7,.1]),ns=5)
palem(c,np.array([0,1.,.04]),np.array([0,1.,-.10]),.29,.085,26,sisi_=np.array([1.,0,0]))
for sg in(1,-1): palem(c+[sg*.006,-.004,-.006],u_(np.array([sg*.30,.80,-.55])),u_(np.array([sg*.16,-.70,-.62])),.34,.030,26,miring=1.5,warna=('bulu_putih','bulu_merah'),sisi_=u_(np.array([1.,0,-sg*.1])))
T=Kaku(); b_=tiang(T,'panji',bawah=-1.10,atas=1.02,r=.0160,palang=0); y=1.125; zs=.0; Rm=np.stack([[1.,0,0],[0,0,1.],np.cross([1.,0,0],[0,0,1.])],1); a=np.linspace(0,2*np.pi,61)[:-1]; T.pipa('panji__emas_sepuh',np.stack([.095*np.cos(a),y+.095*np.sin(a),0*a],1),.0165,True,ns=12); bubut(T,'panji__emas_sepuh',[-.010,-.0098,-.0020,-.0015],[.0003,.090,.090,.0003],48,R=Rm,T=np.array([0,y,0])); bubut(T,'panji__emas_sepuh',[.985,.990,1.010,1.030,1.034],[.016,.022,.022,.017,.012],20)
Fd=lambda x,y_,o=0.:(lambda x,y_,o:np.stack([x,y+y_,o-.0015],-1))(*KET(x,y_,o)); timbul(T,'panji__emas_sepuh',Fd,wajah_bulat(0,-.004,.038,.022),1.,(-.044,.044),(-.048,.040),61,61,.0002,topeng_=lambda x,y_:np.hypot(x,y_+.004)>.0415)
for i in range(10): t=W(-126+28*i); T.pipa('panji__emas_sepuh',np.array([[r*np.sin(t),y-.004+r*np.cos(t),zz] for r,zz in((.034,.006),(.055,.008),(.078,.003))]),np.array([.0090,.0062,.0008]),ns=8)
for i in range(15): t=W(-112+16*i); T.bola('panji__emas_sepuh',[.041*np.sin(t),y-.004+.041*np.cos(t),.007],.0068,(1,1,.9),1)
c=Cat(.65,1.15,'#7c2a22'); bt=lambda v:np.clip(1-np.abs(v)**2.2,0,1)**(1/2.2); c.bingkai(.045,.012,'#d9cba0',bt); c.simpan(AS(Z)+'shield.jpg')
S=Kaku(); SP=scutum(.65,1.15,.0,'lonjong',p=2.2); qp=perisai_siap(S,SP,muka='muka',dalam='kayu_perisai',tepi='perunggu'); umbo(S,SP,'besi_tempa',r=.066,h=.060,flens=.034)
Z.selesai(['celana','sepatu','tunik','rantai','kalung','pedang','helm','panji','perisai'],'helm',kanan=dict(K=T,grup='panji',nama='panji',r=.0160,titik=(-.40,-.52,.215),lantai=b_),perisai=qp)
