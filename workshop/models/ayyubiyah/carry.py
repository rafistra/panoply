# pedang lurus di kiri, gada di kanan, perisai rotan, dan tombak -> bawaan.npy, perisai.npy, tombak.npy
from toolkit import *; from shield import RP,ZG,zf
K=Kaku(); ZI=muat('zirah.npy'); KN=muat('kain.npy'); AL=np.concatenate([awan_titik(KN['kazaghand__sutra_lajur'][:3],KN['kazaghand__kain_lis'][:3],h=.006),awan_titik(KN['rantai__rantai'][:3],h=.008),awan_titik(KN['bot__kulit_bot'][:3],h=.008),awan_titik(ZI['sabuk__kulit_sabuk'][:3],ZI['sabuk__perak'][:3],h=.004)]); AL=AL[(np.abs(AL[:,0])<.25)|(AL[:,1]<-.70)]; kt=cKDTree(AL); c=ZI['sabuk__kulit_sabuk'][0]
def ke_sabuk(nm,p1,bahan='kulit_sabuk'): i=int(np.argmin(np.linalg.norm((c-p1)*[1,.5,1],axis=1))); q=c[i]; n=u_(q*[1,0,1]); tali_antara(K,f'{nm}__{bahan}',q+n*.0040,p1,kt,r=.0036); gelung(K,f'{nm}__perak',q+n*.0020,n,np.array([0,1.,0]),.0180,.0062)
KH=Kaku(); LS=.800; w_,t_=.0270,.0088; B=lambda nm,y,w,t,pang=2.8,k=KH,nn=18:balok(k,nm,np.asarray(y,float),w,t,pang,nn=nn)
B('pedang__kulit_sarung',[-LS,-LS+.002,-LS+.05,-.10,-.004,0],[w_*.60,w_*.68,w_*.80,w_*.97,w_,w_],t_); B('pedang__perak',[-LS-.012,-LS-.010,-LS+.030,-LS+.060,-LS+.061],[w_*.40,w_*.62,w_*.79,w_*.83,w_*.78],[t_*.8,t_+.001,t_+.0016,t_+.0014,t_])
for y0 in(-.020,-.230):
    ww=float(np.interp(y0,[-.10,0],[w_*.96,w_])); B('pedang__perak',[y0-.0115,y0-.0105,y0+.0105,y0+.0115],ww+.0020,t_+.0018); [gelung(KH,'pedang__perak',np.array([sx*(ww+.0075),y0,0]),np.array([1.,0,0]),np.array([0,1.,0]),.0070,.0075,r=.0018) for sx in(-1,1)]
B('pedang__perak',[.0006,.0012,.0110,.0118],[.0620,.0650,.0640,.0600],[.0084,.0092,.0090,.0080],3.); [KH.bola('pedang__perak',np.array([sx*.0660,.0062,0]),.0088,(1,1,.9),0) for sx in(-1,1)]
B('pedang__kulit_gagang',[.0116,.0122,.040,.070,.095,.1020],[.0135,.0142,.0126,.0136,.0124,.0132],[.0100,.0104,.0096,.0102,.0096,.0100],2.2); [B('pedang__perak',[y0-.0018,y0-.0014,y0+.0014,y0+.0018],.0140,.0110,2.2) for y0 in(.030,.056,.082)]
B('pedang__perak',[.1020,.1026,.110,.120,.128,.1300],[.0190,.0210,.0230,.0200,.0110,.0030],[.0150,.0165,.0180,.0160,.0090,.0026],2.); gelung(KH,'pedang__perak',np.array([0,.1365,0]),np.array([1.,0,0]),np.array([0,1.,0]),.0075,.0085,r=.0018)
lg=lengan_siaga('ki',np.concatenate([KN['rantai__rantai'][0],KN['kazaghand__sutra_lajur'][0]])); R,T=sandang(K,KH.hasil(),1,arah_pedang((0,10,20,30),(50,56,62,68)),[w_,-.060,0],-.740,(-.04,0,.04,.08),kt,lg,ideal=60,nama='pedang')
for y0 in(-.020,-.230): sx=1 if (R@np.array([1.,0,0]))[1]>0 else -1; ke_sabuk('pedang',R@np.array([sx*(w_+.0090),y0,0])+T)
# gada besi berkepala tonjol, tergantung kepala di atas
KG=Kaku(); G_=lambda nm,y,w,t,pang=2.,nn=14:balok(KG,nm,np.asarray(y,float),w,t,pang,nn=nn); G_('gada__kayu',[-.520,-.518,-.300,-.060,0],[.0120,.0130,.0118,.0120,.0120],[.0120,.0130,.0118,.0120,.0120]); G_('gada__besi',[-.030,-.0290,.000,.0050],[.0140,.0155,.0160,.0140],[.0140,.0155,.0160,.0140]); KG.bola('gada__besi',np.array([0,.036,0]),.0320,(1,1.05,1),2); G_('gada__besi',[.064,.066,.074,.0750],[.0130,.0120,.0070,.0010],[.0130,.0120,.0070,.0010])
for j,(y,r) in enumerate(((.014,.0240),(.036,.0322),(.058,.0240))):
    for a in np.arange(8)*pi/4+(j%2)*pi/8: e=np.array([np.cos(a)*r,(y-.036),np.sin(a)*r]); n=u_(e); p=np.array([0,.036,0])+n*.0315; KG.pipa('gada__besi',np.stack([p,p+n*.0045,p+n*.0085]),np.array([.0058,.0046,.0008]),ns=6)
for y in(-.400,-.120): G_('gada__kulit_gagang',[y-.030,y-.029,y+.029,y+.030],.0138,.0138)
kt2=cKDTree(np.concatenate([AL,awan_titik(*[m[:3] for m in K.hasil().values()],h=.006)])); lk=lengan_siaga('ka',np.concatenate([KN['rantai__rantai'][0],KN['kazaghand__sutra_lajur'][0]])); R,T=sandang(K,KG.hasil(),-1,arah_pedang((0,10,20,30),(66,72,78,84)),[.0140,-.060,0],-.690,(-.02,.02,.06,.10),kt2,lk,ideal=76,nama='gada')
ke_sabuk('gada',R@np.array([0,-.120,0])+T)
o={n:m[:3] for n,m in K.hasil().items()}; simpan('bawaan.npy',o); jumlah(o)
# ---- perisai: satu gulungan rotan dari tengah ke tepi, diikat benang katun berwarna
K=Kaku(); dr=.0118; a=[0.]; 
while (r:=.030+dr*a[-1]/(2*pi))<RP-.004: a.append(a[-1]+.0185/r)
a=np.array(a); r=.030+dr*a/(2*pi); C=np.stack([r*np.sin(a),r*np.cos(a),zf(r)],1); warna=lambda q:'katun_merah' if .100<q<.128 or .222<q<.262 else 'katun_biru' if .165<q<.186 else 'rotan'; b0=0; nm=[warna(q) for q in r]
for i in range(1,len(r)+1):
    if i==len(r) or nm[i]!=nm[b0]: K.pipa(f'perisai__{nm[b0]}',C[b0:min(i+1,len(r))],.0064,ns=6); b0=i
cangkang(K,'perisai__rotan',RP-.006,lambda q:zf(q)-.0005,-.0052,-1,n=65,nr=14); gelang_perisai(K,'perisai__kulit_lis',RP-.002,.0078,float(zf(RP-.002))); q_=np.linspace(0,.052,12); w=np.linspace(0,2*pi,41); G=np.stack([np.stack([q*np.sin(w),q*np.cos(w),0*w+float(zf(.040))+.0045+.032*np.sqrt(max(1-(q/.053)**2,0))],1) for q in q_]); m=kisi(G); K.tambah('perisai__besi',m[:3] if m[1][:,2].sum()>0 else (m[0],-m[1],m[2][:,::-1])); gelang_perisai(K,'perisai__besi',.052,.0036,float(zf(.052))+.0066,ns=7,n=48)
yb=np.linspace(-.150,.150,33); zb=np.where(np.abs(yb)>.100,zf(np.abs(yb))-.0052-.009,ZG); K.pipa('perisai__kulit_lis',np.stack([0*yb,yb,N.gaussian_filter1d(zb,1.8,mode='nearest')],1),.0100,ns=10); [paku(K,'perisai__besi',np.array([[0,y0,float(zf(abs(y0)))-.0225]]),np.array([[0,0,-1.]]),.0062,.0030) for y0 in(-.138,.138)]
o={n:m[:3] for n,m in K.hasil().items()}; simpan('perisai.npy',o); jumlah(o)
K=Kaku(); tombak(K,3.00,'kayu','besi',mata=.260,w=.0210,t=.0075,r=.0150,selongsong=.130,kaki='besi',ikat='kulit_lis',rusuk=.0050); o={n:m[:3] for n,m in K.hasil().items()}; simpan('tombak.npy',o); jumlah(o)
