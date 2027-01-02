# Pejuang Somali sekitar 1890 menurut foto pejuang Issa 1885, potret Révoil, dan uraian Swayne dan Burton
import sys; sys.path.insert(0,'/home/claude/zirah/bengkel')
exec(compile(open('/home/claude/zirah/bengkel/africa/kit.py').read(),'africa/kit.py','exec'))
Z=Zirah('somalia'); K=Z.K
Z.bahan('besi','kuningan','tali_pegangan',kain='katun #e9e1cc',kain_dalam='katun #dccfae',kulit_putih='kulit #d9caa4',sol='kulit #b79b6c',manik_kayu='polos #33221a',kulit_jimat='kulit #6b3a22',tanduk='polos #2b211b',timah='perak #b9bbb8',kulit_sarung='kulit #cdbb92',kayu_tombak='kayu #a5834c',rambut_kepala='polos #221a15',papan='kulit #b59a6b',tepi_perisai='kulit #cbb68c',muka=dict(jenis='ubin',peta='shield.jpg',kasar=.82))
Z.sandal('sandal','sol','kulit_putih',tebal=.0090,lebih=.0070,jenis='jepit',lebar=.0100); x,z=Z.denah_kaki(); zu=z.max(); xu=x[z>zu-.012].mean(); [K.bola('sandal__sol',[sg*xu,yF+.003,zu+.011],.0085,(1.1,.9,1.25),2) for sg in(1,-1)]
Z.kain_lilit('kain','kain',atas=-.560,hem=-1.235,kibar=.050,lipat=.022,nl=10,tebal=.0062,longgar=.0040,belah=(('depan',-.80),),miring=.02)
Z.gulungan('lilitan','kain',y=-.498,n=5,r=.0165,jarak=.021,t_simpul=24)
Z.celemek('lilitan','kain',y0=-.590,y1=-.905,t0=27,lebar=lambda v:.030+.030*v,tebal=.0036,ruang=.0040,lipat=.009,nl=3,rumbai=('kain_dalam',.030,26))
Z.kalung_manik('tasbih','manik_kayu',y=-.128,r=.0044,turun=.265)
Z.kalung_manik('jimat','kulit_jimat',y=-.120,r=.0018,turun=.120); Z.jimat('jimat','kulit_jimat',[(0,-.264,.0215,.0260)],tb=.0080)
LB=.45; lb=[(0,.0150),(.35,.0165),(.70,.0200),(.90,.0150),(1,.0006)]
def gagang_bilawa(T,y0=0.): T.loft('bilawa__tanduk',[y0-.100,y0-.096,y0-.080,y0-.050,y0-.018,y0-.004,y0+.002],0.,[.0300,.0320,.0230,.0125,.0120,.0200,.0210],[.0100,.0110,.0105,.0098,.0098,.0105,.0100],nj=18,pang=2.6); [T.loft('bilawa__timah',[y0-.132,y0-.126,y0-.104,y0-.098],sg*.0225,[.0010,.0034,.0062,.0066],[.0010,.0034,.0060,.0062],nj=10) for sg in(1,-1)]; T.loft('bilawa__timah',[y0-.0015,y0,y0+.008,y0+.009],0.,[.0195,.0215,.0215,.0195],[.0105,.0120,.0120,.0105],nj=16)
Z.sabuk('bilawa','kulit_sarung',y=-.560,w=.0100,tebal=.0030,ujung=0); KP=Kaku(); g=sarung_pedang(KP,LB,lb,kulit='kulit_sarung',logam='kulit_sarung',gelang=(.06,.14,.22,.30),nm='bilawa',gelang_h=.014,ujung=.03,lebih=.0060,tt=.0076,cincin=False); gagang_bilawa(KP); Z.gantung(KP,g,sisi=1,pit=(58,66,74,82),yaw=(-16,-8,0),zz=(.04,.07,.10),tali='kulit_sarung',tali_w=.0080)
H=Helm(Z,AX=.1260,AF=.1160,AB=.1360,Yb=.044,Yt=.196,pang=2.2,profil=[(0,.93),(.14,1.0),(.36,.99),(.58,.90),(.78,.70),(.91,.44),(1,.04)],rim=lambda t:.018*np.exp(-(t/.85)**2),relief=lambda t,f:(.0048*np.sin(t*21+2.2*np.sin(f*17))*np.sin(f*29+1.7*np.sin(t*9))+.0022*np.sin(t*47+f*11)*np.sin(f*53+t*5))*np.clip((1-f)*4,.2,1))
H.kubah('rambut_kepala',teb=.0120,nu=221,nv=71,nm='rambut_atas',gulung=0,lapis='rambut_kepala')
rambut_gumpal(H,'rambut_kepala',lambda t:.098+.016*np.clip(-np.cos(t),0,1)+.004*np.sin(t*9),lambda t:.006+.006*np.clip(-np.cos(t),0,1)+.003*np.sin(t*7),t0=66.,nu=221,nv=57)
Z.rambut(janggut=True,garis=((0,.064),(.55,.060),(.95,.040),(1.25,.012),(1.50,.030),(3.15,-.05)),tebal=.0034)
T=Kaku(); tombak_lengkap(T,-1.100,.345,.555,.0100,'tombak',bentuk=((0,.10,.20,.27,.50,.72,.90,1),(.0080,.0090,.0095,.0120,.0250,.0205,.0110,.0006)),besi='besi',kayu='kayu_tombak',ikat='kuningan'); T.loft('tombak__kuningan',[.318,.320,.372,.374],0.,[.0108,.0118,.0118,.0108],[.0108,.0118,.0118,.0108],nj=14); T.loft('tombak__besi',[-1.100,-1.098,-1.03,-1.028],0.,[.0112,.0122,.0118,.0108],[.0112,.0122,.0118,.0108],nj=14)
# perisai kulit pucat bergaris tekan, 44 cm, dalam 15 cm
R_=.220; im=kanvas(900,900,(214,197,158)); d=ImageDraw.Draw(im); W_=im.size[0]; c0=W_/2; rng=np.random.default_rng(6); gl,tr=(158,136,96),(232,218,184)
for _ in range(1500): a,q=rng.uniform(0,6.28),c0*np.sqrt(rng.uniform(0,1)); x,y=c0+q*np.cos(a),c0+q*np.sin(a); s=rng.uniform(10,46); k=int(rng.normal(0,7)); d.ellipse([x-s,y-s*.7,x+s,y+s*.7],fill=(212+k,195+k,156+k))
im=im.filter(ImageFilter.GaussianBlur(9)); d=ImageDraw.Draw(im); ling=lambda f,w=4,c=gl:d.ellipse([c0-f*c0,c0-f*c0,c0+f*c0,c0+f*c0],outline=c,width=w); rad=lambda f0,f1,a,w=4,c=gl:d.line([c0+f0*c0*np.cos(a),c0+f0*c0*np.sin(a),c0+f1*c0*np.cos(a),c0+f1*c0*np.sin(a)],fill=c,width=w)
[ling(f) for f in(.20,.22,.24,.27,.29,.32,.38,.40,.49,.51,.60,.62,.70,.78,.80,.92,.94)]; [rad(.405,.485,a,5) for a in np.arange(0,2*np.pi,2*np.pi/120)]; [rad(.515,.595,a,5) for a in np.arange(0,2*np.pi,2*np.pi/150)]
for i,a in enumerate(np.arange(0,2*np.pi,2*np.pi/40)):
    if i%2==0: [rad(.63+.073*j,.69+.073*j,a+k*.018+.078*j,4) for k in range(8) for j in(0,1)]
e=np.linspace(0,2*np.pi,361); q=.86+.040*np.sign(np.sin(e*36))*1.; [d.line([(c0+(f+.035*np.where(np.arange(361)%10<5,np.arange(361)%5,5-np.arange(361)%5)/5)[i]*c0*np.cos(e[i]),c0+(f+.035*np.where(np.arange(361)%10<5,np.arange(361)%5,5-np.arange(361)%5)/5)[i]*c0*np.sin(e[i])) for i in range(361)],fill=gl,width=4) for f in(.80,.835,.87)]
simpan_cat(im,AS(Z)+'shield.jpg',aus=.18,seed=5)
def SF(u,v):
    u,v=np.broadcast_arrays(np.asarray(u,float),np.asarray(v,float)); a=np.arctan2(u,v)+0.; r=np.maximum(np.abs(u),np.abs(v)); z=np.interp(r,[0,.05,.09,.11,.20,.45,.80,.94,1],[.150,.147,.138,.126,.100,.060,.018,.007,.016])-.0; return np.stack([R_*r*np.sin(a),R_*r*np.cos(a),z],-1)
S=Kaku(); perisai_papan(S,SF,TK=.006,nu=61,nv=61,rt=.0042,pegang=('tengah',-.030),paku_pegang=False,uv=lambda u,v:(lambda p:np.stack([.5+p[...,0]/(2*R_),.5-p[...,1]/(2*R_)],-1))(SF(u,v))); [S.bola('perisai__tepi_perisai',[sx*.016,sy*.095,.0665],.0085,(1,1.1,.7),2) for sx in(1,-1) for sy in(1,-1)]; dl,bk=dalam_dari(SF)
Z.ikut=dict(janggut='helm',rambut='helm')
Z.selesai(['kain','sandal','lilitan','tasbih','jimat','bilawa','helm','tombak','perisai'],'helm',kanan=dict(K=T,grup='tombak',nama='tombak',r=.0115,titik=(-.40,-.52,.215),lantai=-1.100),perisai=dict(K=S,dalam=dl,belakang=bk(.006),HZ=[0,0,-.030],r=.0098))
