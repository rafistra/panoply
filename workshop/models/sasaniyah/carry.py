# pedang dengan dua dudukan P di kiri, tabung panah di kanan, perisai, dan tombak -> bawaan.npy, perisai.npy, tombak.npy
from toolkit import *; from shield import RP,ZG,zf,dalam
K=Kaku(); ZI=muat('zirah.npy'); KN=muat('kain.npy'); RT=awan_titik(KN['rantai__rantai'][:3],h=.005); RT=RT[(np.abs(RT[:,0])<.26)&(RT[:,1]<-.35)]; TN=awan_titik(KN['tunik__kain_medali'][:3],h=.007); TN=TN[TN[:,1]<-.80]
AL=np.concatenate([RT,TN,awan_titik(*[m[:3] for m in ZI.values()],h=.004),awan_titik(KN['bot__kulit_bot'][:3],h=.008)]); kt=cKDTree(AL); c=ZI['sabukpinggul__kulit_sabuk'][0]
def ke_sabuk(nm,p1,bahan='kulit_sabuk'): i=int(np.argmin(np.linalg.norm((c-p1)*[1,.5,1],axis=1))); q=c[i]; n=u_(q*[1,0,1]); tali_antara(K,f'{nm}__{bahan}',q+n*.0040,p1,kt,r=.0036); gelung(K,f'{nm}__perunggu',q+n*.0020,n,np.array([0,1.,0]),.0160,.0062)
KH=Kaku(); LS=.880; w_,t_=.0240,.0088; B=lambda nm,y,w,t,pang=2.8,k=KH,nn=18:balok(k,nm,np.asarray(y,float),w,t,pang,nn=nn)
G=sarung_dua_p(KH,'pedang',LS,w_,t_,'kulit_sarung','perak',(-.070,-.330),1)
B('pedang__perak',[.0006,.0012,.0100,.0110],[.0300,.0330,.0310,.0280],[.0100,.0112,.0108,.0098]); B('pedang__kulit_gagang',[.0110,.0116,.030,.050,.070,.090,.110,.1200],[.0130,.0138,.0118,.0136,.0118,.0134,.0120,.0136],[.0100,.0104,.0094,.0104,.0094,.0104,.0096,.0102],2.2); B('pedang__perak',[.1200,.1206,.140,.152,.1535],[.0146,.0156,.0160,.0120,.0060],[.0112,.0118,.0120,.0094,.0050],2.2)
for y0 in(.030,.100): KH.bola('pedang__perunggu',np.array([0,y0,.0098]),.0050,(1,1,.7),0)
lg=lengan_siaga('ki',KN['rantai__rantai'][0]); R,T=sandang(K,KH.hasil(),1,arah_pedang((0,10,20,30),(48,54,60,66)),[w_,-.070,0],-.730,(-.04,0,.04,.08),kt,lg,ideal=56,nama='pedang')
for g in G: ke_sabuk('pedang',R@g+T)
# tabung panah di pinggul kanan, mulut ke depan atas
KP=Kaku(); tabung_panah(KP,'panah','kulit_panah','perunggu',.640,.056,.046,pipih=.62,y_pita=(.06,.16,.93),panah=dict(n=12,batang='panah__batang_panah',bulu='panah__bulu_panah',tinggi=.15),dalam='kulit_gelap')
a=np.linspace(0,2*pi,21)[:-1]; 
for q in a: y=np.linspace(-.046,-.094,6); KP.pipa('panah__perunggu',np.stack([.0575*np.cos(q)+0*y,y,.0575*.62*np.sin(q)+0*y],1),.0022,ns=5)
kt2=cKDTree(np.concatenate([AL,awan_titik(*[m[:3] for m in K.hasil().values()],h=.006)])); lk=lengan_siaga('ka',KN['rantai__rantai'][0]); R,T=sandang(K,KP.hasil(),-1,arah_pedang((0,10,20,30),(58,64,70,76)),[.058,-.20,0],-.740,(-.02,.02,.06,.10),kt2,lk,ideal=66,nama='panah')
for y0 in(-.10,-.38): ps=[R@np.array([s*.058,y0,0])+T for s in(-1,1)]; ke_sabuk('panah',max(ps,key=lambda p:p[1]))
o={n:m[:3] for n,m in K.hasil().items()}; simpan('bawaan.npy',o); jumlah(o)
# ---- perisai bundar cembung dengan pasangan garis menjari
K=Kaku(); cangkang(K,'perisai__kulit_perisai',RP,dalam,0.,1,n=81,nr=20); cangkang(K,'perisai__kayu_papan',RP,dalam,-.0080,-1,n=65,nr=14); gelang_perisai(K,'perisai__perunggu',RP-.001,.0066,-.0030); gelang_perisai(K,'perisai__perunggu',.052,.0032,float(dalam(.052))+.0008,ns=7,n=48)
r_=np.linspace(0,.046,12); w=np.linspace(0,2*pi,41); G=np.stack([np.stack([r*np.sin(w),r*np.cos(w),0*w+float(zf(r))+.0010],1) for r in r_]); m=kisi(G); K.tambah('perisai__perunggu',m[:3] if m[1][:,2].sum()>0 else (m[0],-m[1],m[2][:,::-1]))
for i in range(12):
    for d in(-.055,.055): r=np.linspace(.054,RP-.006,14); q=i*pi/6+d*.9*(.12/np.maximum(r,.06))**.5; K.pipa('perisai__garis',np.stack([r*np.sin(q),r*np.cos(q),dalam(r)+.0012],1),.0021,ns=5)
w=np.linspace(0,2*pi,33)[:-1]; paku(K,'perisai__perunggu',np.stack([.232*np.sin(w),.232*np.cos(w),0*w+float(dalam(.232))],1),np.tile([0,0,1.],(32,1)),.0056,.0030)
yb=np.linspace(-.150,.150,33); zb=np.where(np.abs(yb)>.100,dalam(np.abs(yb))-.0080-.008,ZG); K.pipa('perisai__kulit_lis',np.stack([0*yb,yb,N.gaussian_filter1d(zb,1.8,mode='nearest')],1),.0100,ns=10)
for y0 in(-.138,.138): paku(K,'perisai__perunggu',np.array([[0,y0,float(dalam(abs(y0)))-.0245]]),np.array([[0,0,-1.]]),.0062,.0030)
o={n:m[:3] for n,m in K.hasil().items()}; simpan('perisai.npy',o); jumlah(o)
K=Kaku(); tombak(K,3.50,'kayu','besi',mata=.300,w=.0250,t=.0080,r=.0160,selongsong=.130,kaki='besi',ikat='kulit_lis',rusuk=.0052); o={n:m[:3] for n,m in K.hasil().items()}; simpan('tombak.npy',o); jumlah(o)
