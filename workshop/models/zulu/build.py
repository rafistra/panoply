# Prajurit Zulu resimen iNgobamakhosi, Isandlwana 22 Januari 1879, pakaian tempur; menurut foto Dabulamanzi, Mitford 1883, dan perisai museum
import sys; sys.path.insert(0,'/home/claude/zirah/bengkel')
exec(compile(open('/home/claude/zirah/bengkel/africa/kit.py').read(),'africa/kit.py','exec'))
Z=Zirah('zulu'); K=Z.K
Z.bahan('tali_kulit','besi','kulit_sabuk',ekor_coklat='bulu_pendek #6a5038',ekor_abu='bulu_pendek #8d8271',ekor_krem='bulu_pendek #c9b58e',kulit_hitam='bulu_pendek #221c19',alas='bulu_pendek #3a2a1f',ekor_sapi='rambut #e7dfcb',pita_pucat='kulit #d6c7a2',rambut_kepala='polos #17120f',kayu_tombak='kayu #7d5b38',kayu_gelap='kayu #3b2418',anyam='anyaman #8c6a3d',bulu_gelap='rambut #1f1915',papan='kulit #8f7350',tepi_perisai='bulu_pendek #2a211c',tali_pegangan='kulit #7a5836',muka=dict(jenis='ubin',peta='shield.jpg',kasar=.95))
Z.sabuk('ikat_pinggang','kulit_sabuk',y=-.632,w=.0105,tebal=.0036,ujung=0)
Z.kain_lilit('isinene','alas',atas=-.628,hem=-.948,kibar=.004,lipat=.002,tebal=.0060,longgar=.0026); Z.celemek('isinene','alas',y0=-.636,y1=-.880,lebar=lambda v:.150+.020*v,tebal=.0036,ruang=.0015,lipat=.003)
rg=np.random.default_rng(2)
for lap,(n,pj,o) in enumerate(((19,.245,.004),(15,.215,.022))):
    for i in range(n):
        a=(i+.5)/n*2-1; b=('ekor_coklat','ekor_abu','ekor_krem')[(i+lap)%3]; e=np.linspace(0,1,34); p=Z.FC(a*.97+.02*np.sin(e*3+i),e*pj*rg.uniform(.9,1.06)/.236,o+.006*np.sin(e*2.6)); w=.0118*np.interp(e,[0,.08,.7,.95,1],[.55,1.,1.05,.7,.15])*(1+.13*np.sin(e*46+i)); K.pipa(f'isinene__{b}',p,w,ns=9)
        for j in range(26): v=rg.uniform(.1,.98); q=int(v*33); d=u_(rg.normal(0,1,3)*[1,.2,1]+[0,-.9,.5]); K.pipa(f'isinene__{b}',np.stack([p[q],p[q]+d*.019]),np.array([.0012,.0003]),ns=3)
Z.celemek('ibeshu','kulit_hitam',y0=-.628,y1=-.962,t0=180,lebar=lambda v:.172+.016*np.sin(np.clip(v,0,1)*np.pi),tebal=.0050,ruang=.0045,lipat=.006,nl=2,bawah=lambda a:.040*np.abs(a)**3+.004*np.sin(a*13))
Z.umbai('umbai_kaki','ekor_sapi','betis',-1.165,.135,n=150,r=.0016,kembang=.016,ikat='tali_kulit',ikat_h=.0045,lapis=3)
t=np.linspace(-np.pi,np.pi,170); U=np.minimum(Z.B,Z.L); y=-.126-.022*(.5+.5*np.cos(t))**2; d=np.stack([np.sin(t),0*t,np.cos(t)],1); c=np.stack([0*t,y,0*t+Z.CZ+.010],1); Pt=c+d*(radius(U,Z.lo,Z.h,c,d,.26)+.003)[:,None]; K.pipa('kalung__tali_kulit',N.gaussian_filter1d(Pt[::3],1,axis=0,mode='wrap'),.0040,True,ns=7)
for k in range(3): Z.umbai_badan('kalung','ekor_sapi',Pt[np.abs(t)<2.75]+[0,-.001,0],.150-.012*k,r=.0017,naik=.006+.004*k,seed=k)
Z.rambut_keriting(tebal=.0110,tinggi=.004,ikal=.0020,n=11000); Z.ikat_kepala('pita_pucat',y=.060,w=.0095,teb=.0022,condong=.008,simpul=.045,o=.0018)
# iklwa: tombak tusuk berbilah lebar
T=Kaku(); tongkat(T,'iklwa',-.420,.300,.0118,.0105,bahan='kayu_tombak'); T.loft('iklwa__kayu_tombak',[-.445,-.440,-.425,-.410],0.,[.0110,.0165,.0160,.0118],[.0110,.0165,.0160,.0118],nj=14); T.loft('iklwa__anyam',[.205,.207,.325,.330],0.,[.0118,.0136,.0112,.0070],[.0118,.0136,.0112,.0070],nj=14); T.loft('iklwa__besi',[.320,.400,.410],0.,[.0062,.0055,.0050],[.0062,.0055,.0050],nj=10)
e=np.linspace(0,1,24); w=np.interp(e,[0,.06,.18,.45,.75,.92,1],[.0060,.0165,.0245,.0240,.0185,.0095,.0006]); y=.385+.355*e; keping(T,'iklwa__besi',[(a,b) for a,b in zip(w,y)]+[(-a,b) for a,b in zip(w[::-1],y[::-1])],-.0019,.0019,lambda q:q,.0014); T.pipa('iklwa__besi',np.array([[0,.39,0],[0,.72,0]]),np.array([.0042,.0008]),ns=6)
# perisai besar 122 x 62 cm, hitam dengan jalinan putih, bertongkat
Lb,Hb=.310,.610; im=cat_kulit(640,1260,(38,31,27),None,tepi_gelap=.1,bulu_=46000,ragam=8,seed=4); d=ImageDraw.Draw(im); W_,H_=im.size; rng=np.random.default_rng(7)
for sx in(-1,1):
    for g0,g1 in((.045,.455),(.545,.955)):
        for y in np.linspace(g0,g1,17): x=W_*(.5+sx*.062); w=W_*.034; h=H_*.0070; j=rng.uniform(-2,2); d.rectangle([x-w-3,H_*y-h-4+j,x+w+3,H_*y+h+4+j],fill=(18,14,12)); d.rectangle([x-w,H_*y-h+j,x+w,H_*y+h+j],fill=tuple(int(v+rng.normal(0,7)) for v in(226,216,192)))
simpan_cat(im,AS(Z)+'shield.jpg',aus=.15,seed=6)
S=Kaku(); SF=bentuk_garis(garis_lonjong(Lb,Hb,1.72),-Hb,Hb,cekung=.030,lengkung=.018); dl,bl=perisai_kulit(S,SF,TK=.006,rt=.0038,pegang=('tengah',-.046),paku_pegang=False); S.pipa('perisai__kayu_gelap',np.array([[0,-.770,-.022],[0,-.4,-.019],[0,0,-.0165],[0,.4,-.019],[0,.770,-.022]]),.0098,ns=9)
rg=np.random.default_rng(8)
for i in range(620): q=rg.uniform(0,1); a=rg.uniform(0,6.283); p=np.array([0,.622+.150*q,-.0215]); k=np.array([np.cos(a),0,np.sin(a)]); S.pipa('perisai__bulu_gelap',np.array([p+k*.006,p+k*.019+[0,.010,0],p+k*.027+[0,.016,0]]),np.array([.0013,.0012,.0003]),ns=3)
for sg,dx in((1,.040),):      # satu tombak lempar di balik perisai
    S.pipa('tombak_lempar__kayu_tombak',np.array([[dx+.010,-.560,-.050],[dx,0,-.044],[dx-.010,.330,-.040]]),.0078,ns=8); S.pipa('tombak_lempar__besi',np.array([[dx-.010,.320,-.040],[dx-.017,.545,-.038]]),.0036,ns=7); v=np.array([dx-.017,.540,-.038]); e=np.linspace(0,1,14); w=np.interp(e,[0,.2,.5,1],[.0030,.0130,.0125,.0005]); keping(S,'tombak_lempar__besi',[(a,b*.18) for a,b in zip(w,e)]+[(-a,b*.18) for a,b in zip(w[::-1],e[::-1])],-.0014,.0014,lambda q:np.stack([q[:,0]-q[:,1]*.03+v[0],q[:,1]+v[1],q[:,2]+v[2]],1),.0010)
Z.ikut=dict(rambut='helm',tombak_lempar='perisai')
Z.selesai(['ikat_pinggang','ibeshu','isinene','umbai_kaki','kalung','helm','iklwa','perisai'],'helm',kanan=dict(K=T,grup='iklwa',nama='iklwa',r=.0125,titik=(-.37,-.55,.24),poros=(-.06,1,.40)),perisai=dict(K=S,dalam=dl,belakang=bl,HZ=[0,0,-.046],r=.0098))
