# Prajurit tinggi Edo, Kerajaan Benin, sekitar 1550 sampai 1570, menurut plakat kuningan Met 1979.206.97
import sys; sys.path.insert(0,'/home/claude/zirah/bengkel')
exec(compile(open('/home/claude/zirah/bengkel/africa/kit.py').read(),'africa/kit.py','exec'))
Z=Zirah('benin'); K=Z.K
Z.bahan('kuningan','besi','tali_kulit','linen','papan','tali_pegangan','kulit_sarung',baju_jala=dict(jenis='ubin',peta='net.jpg',kasar=.95,dua=True),kain=dict(jenis='ubin',peta='cloth.jpg',kasar=.95,dua=True),kain_dasar='katun #6a2420',pita_kain='pita #d8c8a0',rumbai='katun #cdbb92',macan=dict(jenis='ubin',peta='leopard.jpg',kasar=.95,dua=True),tepi_macan='kulit #4a3018',kain_merah='wol #7c2420',gigi='polos #ded2b2',rambut_kepala='polos #17110e',buaya='kulit #4e3a26',buaya_terang='kulit #8f7a52',kayu_lembing='kayu #6b4a2e',muka=dict(jenis='ubin',peta='shield.jpg',kasar=.85),tepi_perisai='kulit #3a281b')
rng=np.random.default_rng(3); uv_=lambda a,v:np.stack([np.asarray(a)*.5+.5,np.asarray(v)],-1)
def wajik(d,x,y,r,f,g=None,w=5,q=1.): p=[(x,y-r*q),(x+r,y),(x,y+r*q),(x-r,y)]; d.polygon(p,fill=f); g and d.line(p+[p[0]],fill=g,width=w)
im=kanvas(1000,360,(214,198,160)); d=ImageDraw.Draw(im); W_,H_=im.size
for i in range(-20,70):
    for s in(1,-1): x=i*W_/52; d.line([x,0,x+s*H_,H_],fill=(118,58,40),width=5)
simpan_cat(im,AS(Z)+'net.jpg',aus=.1,seed=2)
Z.baju('baju_dalam','baju_jala',hem=-.640,lengan=.235,tebal=.0062,longgar=.0015,lengan_prof=[(0,.002),(.20,.002),(.235,.006)],kibar=0,lipat=.001,leher=-.120,kerut=0,tepi='tali_kulit',tepi_w=.006,tepi_di=('lengan',)); Z.peta_silinder(['baju_dalam__baju_jala'],-.660,-.100)
# kain pinggang: lembar dasar lalu lembar kanan yang menumpang dengan tepi melengkung
Z.kain_lilit('kain','kain_dasar',atas=-.600,hem=-1.040,kibar=.030,lipat=.004,nl=7,tebal=.0062,longgar=.0026,n=11500,tepi='pita_kain',tepi_w=.018,tepi_di=('hem',))
im=kanvas(1100,620,(112,34,30)); d=ImageDraw.Draw(im); W_,H_=im.size; kr=(218,202,164)
for _ in range(30000): x,y=rng.uniform(0,W_),rng.uniform(0,H_); k=int(rng.normal(0,8)); d.point([x,y],fill=(112+k,34+k,30+k))
for x,y in((.14,.50),(.30,.30),(.33,.68),(.50,.48),(.66,.28),(.70,.66),(.86,.46)):
    cx,cy=x*W_,y*H_
    if (int(x*100)%2)==0: d.ellipse([cx-58,cy-76,cx+58,cy+76],outline=kr,width=9); d.line([cx-36,cy-16,cx-8,cy-16],fill=kr,width=8); d.line([cx+8,cy-16,cx+36,cy-16],fill=kr,width=8); d.line([cx,cy-30,cx,cy+20],fill=kr,width=8); d.line([cx-22,cy+40,cx+22,cy+40],fill=kr,width=8); [d.line([cx+q,cy-72,cx+q,cy-44],fill=kr,width=5) for q in(-24,-8,8,24)]
    else:
        for a in range(4): an=a*np.pi/2+.4; d.ellipse([cx+46*np.cos(an)-26,cy+46*np.sin(an)-26,cx+46*np.cos(an)+26,cy+46*np.sin(an)+26],outline=kr,width=7)
        d.ellipse([cx-12,cy-12,cx+12,cy+12],fill=kr)
simpan_cat(im,AS(Z)+'cloth.jpg',aus=.12,seed=5)
lk_=lambda a:np.interp(a,[-1,-.55,0,.45,.8,1],[0.,-.004,.060,.190,.320,.395])
Z.celemek('kain','kain',y0=-.604,y1=-1.030,t0=-22,lebar=lambda v:.205+.050*v,tebal=.0050,ruang=.0035,lipat=.003,nl=2,bawah=lk_,uv=uv_,nu=57,nv=33,lapis='linen'); FC=Z.FC
a=np.linspace(-1,1,70); c=FC(a,.985,.0052); K.pipa('kain__pita_kain',c,.0034,ns=7)
for q in(.90,.945): K.pipa('kain__pita_kain',FC(a,q,.0050),.0016,ns=5)
m=np.linspace(-1,1,150); K.pipa('kain__pita_kain',FC(m,.922+.012*np.sin(m*150),.0052),.0015,ns=5)
e=np.linspace(0,1,20); p0=FC(.97,.15,.006); K.isi('kain__kain_dasar',[Sj.pita(np.array([p0+[-.030,-.030,.002],p0+[.004,.012,.010],p0+[.026,.046,.018]]),np.repeat([[.6,-.5,.3]],3,0),.0050,.060)]) ; Z.gulungan('kain','kain_dasar',y=-.612,n=2,r=.0100,jarak=.0150)
Z.celemek('kain','baju_jala',y0=-.690,y1=-.805,t0=2,lebar=lambda v:.115*np.sqrt(np.clip(1-np.clip(v,0,1)**2*.93,0,1)),tebal=.0040,ruang=.0100,lipat=0.,rumbai=('rumbai',.030,40),uv=uv_)
# zirah macan tutul dengan wajah macan di perut bawah
im=kanvas(1000,760,(176,128,66)); d=ImageDraw.Draw(im); W_,H_=im.size; gl=(40,27,18)
for _ in range(90000): x,y=rng.uniform(0,W_),rng.uniform(0,H_); k=int(rng.normal(0,11)); d.line([x,y,x+rng.normal(0,2),y+rng.uniform(4,10)],fill=(176+k,128+k,66+k),width=2)
for _ in range(5200): x,y=rng.uniform(0,W_),rng.uniform(0,H_); d.ellipse([x-3,y-3,x+3,y+3],fill=(104,70,36))
def totol(x,y,r,i): d.ellipse([x-r-5,y-r-5,x+r+5,y+r+5],fill=(192,146,80)); (wajik(d,x,y,r*1.05,gl,(214,176,110),4) if i%3==1 else d.ellipse([x-r,y-r,x+r,y+r],outline=gl,width=10)); i%3!=1 and d.ellipse([x-r*.36,y-r*.36,x+r*.36,y+r*.36],fill=(132,88,44))
cx=W_*.5; i=0
for j,y in enumerate(np.arange(30,H_,66)):
    for x in np.arange(33+(j%2)*36,W_,72):
        i+=1; yy=y/H_
        if abs(x-cx)<250 and .60<yy<.99: continue
        totol(x+rng.normal(0,3),y+rng.normal(0,3),25,i)
for s in(1,-1):      # mata, kumis, pinggir wajah
    ex,ey=cx+s*118,H_*.70; q=[(ex-s*78,ey+34),(ex-s*20,ey-36),(ex+s*66,ey-50),(ex+s*40,ey+14),(ex-s*20,ey+42)]; d.polygon(q,fill=(226,206,158)); d.line(q+[q[0]],fill=gl,width=10); d.ellipse([ex-22,ey-26,ex+22,ey+22],fill=gl)
    for k in range(3): d.line([cx+s*60,H_*.865+k*20,cx+s*190,H_*.845+k*34],fill=(232,220,186),width=6)
d.polygon([(cx-34,H_*.66),(cx+34,H_*.66),(cx+48,H_*.84),(cx,H_*.885),(cx-48,H_*.84)],fill=(150,100,50)); d.line([(cx-34,H_*.66),(cx-48,H_*.84),(cx,H_*.885),(cx+48,H_*.84),(cx+34,H_*.66)],fill=gl,width=9); d.ellipse([cx-46,H_*.815,cx+46,H_*.875],fill=gl)
d.line([(cx+q*16,H_*(.935+.018*np.cos(q*1.1))) for q in range(-9,10)],fill=gl,width=11); [totol(cx+qx,qy*H_,20,0) for qx,qy in((-190,.60),(190,.60),(0,.60),(-95,.615),(95,.615))]
simpan_cat(im,AS(Z)+'leopard.jpg',aus=.12,seed=7)
def lidah_(a): a=np.abs(np.mod(a+np.pi,2*np.pi)-np.pi); return np.where(a<.44,-.072*np.sqrt(np.clip(1-(a/.44)**2,0,1)),np.where(np.abs(a-.83)<.20,-.058*np.sqrt(np.clip(1-((a-.83)/.20)**2,0,1)),0.))
Z.baju('zirah','macan',hem=-.690,lengan=0.,tebal=.0084,jarak=.0016,longgar=.0045,kibar=.006,lipat=.002,leher=-.140,dekolte=.055,kerut=0,hem_prof=lidah_,tepi='tepi_macan',tepi_w=.006,tepi_di=('leher','hem','lengan')); Z.peta_silinder(['zirah__macan'],-.765,-.120)
# tali dada, dua bungkus berumbai, kalung gigi, lonceng
Z.tali_sudut('hiasan_dada','tali_kulit',[(-62,-.262),(-30,-.272),(0,-.276),(30,-.272),(62,-.262)],w=.0080,teb=.0034,off=.0014)
for sg in(1,-1):
    Z.celemek('hiasan_dada','kain_merah',y0=-.262,y1=-.312,t0=sg*33,lebar=lambda v:.036+0*v,tebal=.0070,ruang=.0040,lipat=0.,rumbai=('kain_merah',.046,26),tepi='pita_kain',tepi_w=.005,sudut=4,medan=False)
Z.kalung_manik('kalung','tali_kulit',y=-.146,r=.0042,turun=.034,ruang=.0015); KL=Z._licin(np.minimum(Z.B,Z.L))
for x in(-58,-40,-22,22,40,58,0)[:6]:
    q=np.array([np.sin(W(x)),0,np.cos(W(x))]); y=-.150-.028*np.cos(W(x))**2; r=float(radius(KL.F,Z.lo,Z.h,np.array([[0,y,Z.CZ]]),q[None],.3)[0]); p=np.array([0,y,Z.CZ])+q*(r+.004); e=np.linspace(0,1,9)[:,None]; K.pipa('kalung__gigi',p+q*(.030*e)+np.array([0,.026,0])*e**2-np.array([0,.006,0])*np.sin(e*np.pi),np.interp(e[:,0],[0,.3,1],[.0066,.0064,.0006]),ns=8); K.pipa('kalung__tali_kulit',p+np.stack([.0068*np.cos(np.linspace(0,6.283,9)[:-1])[:,None]*np.array([q[2],0,-q[0]])+.0068*np.sin(np.linspace(0,6.283,9)[:-1])[:,None]*np.array([0,1.,0])]).reshape(-1,3)+q*.004,.0018,True,ns=5)
yb_=-.205; T6=TabungBadan(np.minimum(Z.B,.2),Z.lo,Z.h,Z.CZ,-.36,-.16,.0,None,None); z0=float(max(T6.r(np.array([0.]),np.array([y]))[0] for y in(-.22,-.26,-.30,-.31)))+Z.CZ+.006
e=np.linspace(0,1,12); hw=.030+.010*e+.004*np.exp(-((e-1)/.05)**2); hz=.0185+.0060*e+.004*np.exp(-((e-1)/.05)**2); K.loft('lonceng__kuningan',(-.210-.108*e)[::-1],0.,hw[::-1],hz[::-1],nj=32,pang=6.,z=z0+.0245)
zf=lambda y:z0+.0245+np.interp(-y,[.210,.318],[.0185,.0245])+.0006
for x0 in(-.022,.022): K.pipa('lonceng__kuningan',np.array([[x0*1.,-.216,zf(-.216)],[x0*1.28,-.306,zf(-.306)]]),.0016,ns=5)
for x0 in(-.010,.010): yy=np.linspace(-.222,-.300,13); K.pipa('lonceng__kuningan',np.stack([x0+.0050*(-1)**np.arange(13),yy,zf(yy)],1),.0012,ns=5)
for y in(-.216,-.306): K.pipa('lonceng__kuningan',np.array([[-.028,y,zf(y)],[.028,y,zf(y)]]),.0016,ns=5)
for sg in(1,-1): K.pipa('lonceng__kuningan',np.array([[sg*.013,-.212,z0+.024],[sg*.015,-.196,z0+.022],[sg*.021,-.194,z0+.021],[sg*.023,-.212,z0+.022]]),.0032,ns=7); K.pipa('lonceng__tali_kulit',np.array([[sg*.018,-.197,z0+.022],[sg*.022,-.185,z0+.008],[sg*.026,-.176,z0-.012]]),.0022,ns=6)
# manset lengan bawah
T_,ke_,_=Z.di_anggota('hasta',.120,.245,.0016); K2=Kaku(); K2.lembar('gelang__kuningan',lambda a,v:T_(np.asarray(a),.010+.100*np.asarray(v),.0),np.linspace(-np.pi,np.pi,49),np.linspace(0,1,13),0.,.0022,lambda Q:T_.luar(Q)); t=np.linspace(-np.pi,np.pi,49)[:-1]
[K2.pipa('gelang__kuningan',T_(t,0*t+x,.0024),r,True,ns=7) for x,r in((.010,.0040),(.110,.0040),(.046,.0018),(.074,.0018))]; tt=np.linspace(-np.pi,np.pi,97)[:-1]; [K2.pipa('gelang__kuningan',T_(tt,x+.0085*np.sin(tt*12+f),.0026+.0008*np.cos(tt*12+f)),.0016,True,ns=4) for x in(.028,.060,.092) for f in(0,np.pi)]; Z.pasang_anggota(K2,'hasta_')
# helm tinggi: bentuk daun di tampak depan, dengan rusuk tengah dan empat cincin
Z.rambut_keriting(tebal=.0060,tinggi=.001,ikal=.0014,n=8000)
def prof_(f): return np.interp(f,[0,.10,.18,.30,.46,.62,.78,.90,.97,1],[1.,1.,1.02,1.12,1.16,1.03,.75,.46,.22,.05])
fp=np.linspace(0,1,31); H=Helm(Z,AX=.1030,AF=.1160,AB=.1200,Yb=.040,Yt=.285,pang=2.2,profil=[(float(f),float(v)) for f,v in zip(fp,N.gaussian_filter1d(prof_(fp),1.,mode='nearest'))],rim=lambda t:.010*np.cos(t)-.014*np.clip(-np.cos(t),0,1))
def rh(t,f):
    t,f=np.broadcast_arrays(np.asarray(t,float),np.asarray(f,float)); p=H.dasar(t,f); x=p[...,0]; y=p[...,1]-.040; dp=np.cos(t)>0; h=.0012*np.abs(np.sin(t*15))*np.abs(np.sin(f*34))
    d_=np.where(dp,.0110*np.exp(-(x/.0085)**2)*np.clip((y-.110)/.02,0,1)+.0090*np.exp(-(x/.022)**4)*np.clip((y-.036)/.01,0,1)*np.clip((.125-y-.9*np.abs(x))/.01,0,1),0)
    for cx,cy,r0 in((.048,.172,.0165),(.082,.108,.0165)): r=np.hypot(np.abs(x)-cx,y-cy); d_=d_+dp*(.0075*np.exp(-((r-r0)/.0042)**2)+.0040*np.exp(-((r-r0*1.95)/.0040)**2)*(y>cy))
    return np.clip(h*(y>.036)+d_,0,.02)
H.relief=rh; H.kubah('buaya',teb=.0045,nu=157,nv=57,gulung=.0022,lapis='linen'); q=H.tahap('dahi',12,(0,.05,.08)); t=np.linspace(0,2*np.pi,121)[:-1]; [K.pipa(f'{q}__buaya_terang',H(t,f,.0008),.0046,True,ns=8) for f in(.012,.048,.084,.120)]
H.tali_dagu('tali_kulit',turun=.118,z=.030,w=.0060)
e=np.linspace(0,1,50); c=np.array([[.064,.020,-.050],[.106,-.026,-.060],[.128,-.066,-.062],[.146,-.076,-.060],[.152,-.058,-.058],[.140,-.052,-.058]]); c=Cs(np.linspace(0,1,6),c)(e); K.pipa('kabuto_kepang__rambut_kepala',c,.0082*(1+.20*np.abs(np.sin(e*np.pi*11)))*np.interp(e,[0,.9,1],[1,.8,.4]),ns=8); Z.HT['kabuto_kepang']=(3,[.06,0,-.02],0,1)
# pedang bersarung di sisi kiri di bawah lengan; ujung sarung melebar di belakang bahu kiri
Z.sabuk('pedang','tali_kulit',y=-.585,w=.0095,tebal=.0036,ujung=0); KP=Kaku(); LB=.460; g=sarung_pedang(KP,LB,[(0,.0210),(.5,.0250),(.85,.0270),(1,.0230)],kulit='kulit_sarung',logam='kuningan',gelang=(.10,.30),nm='pedang',ujung=.03,lebih=.0042,cincin=False); keping(KP,'pedang__kulit_sarung',[(-.026,LB-.05),(.026,LB-.05),(.046,LB+.055),(.020,LB+.040),(0,LB+.022),(-.020,LB+.040),(-.046,LB+.055)],-.0065,.0065,lambda Q:Q,.0020); gagang_pedang(KP,'pedang__kuningan',GP=.046,w=.0120); bonggol(KP,'pedang__kuningan',-.050,'cakram',r=.022,t=.010)
Z.gantung(KP,g,sisi=1,pit=(50,58,66),yaw=(-10,-2,6),zz=(.02,.05,.08))
# tiga lembing di tangan kanan
T=Kaku()
for dx,dz,dy in((-.0095,-.0040,0.),(.0095,-.0040,-.030),(0,.0095,-.014)):
    k=lambda q:np.stack([dx*(1+1.1*np.abs(q[:,1])/.6)+q[:,0],q[:,1]+dy,dz*(1+.8*np.abs(q[:,1])/.6)+q[:,2]],1); ln=lambda y0,y1,r0,r1,b:T.pipa(f'lembing__{b}',k(np.array([[0,y0,0],[0,(y0+y1)/2,0],[0,y1,0]])),np.array([r0,(r0+r1)/2,r1]),ns=9); ln(-.560,.560,.0066,.0060,'kayu_lembing'); ln(-.600,-.545,.0165,.0075,'kayu_lembing'); [ln(y-.010,y+.010,.0100,.0100,'kayu_lembing') for y in(-.330,-.210)]; ln(.540,.620,.0072,.0038,'besi')
    Ps=[(.0034,.600),(.0085,.640),(.0060,.700),(0,.745),(-.0060,.700),(-.0085,.640),(-.0034,.600)]; keping(T,'lembing__besi',Ps,-.0018,.0018,k,.0010); [T.pipa('lembing__besi',k(np.array([[s*.004,.632,0],[s*.013,.606,0]])),np.array([.0030,.0006]),ns=5) for s in(1,-1)]
# perisai trapesium 72 x 47 cm
im=kanvas(620,950,(120,84,52)); d=ImageDraw.Draw(im); W_,H_=im.size; kr=(206,178,128); gl=(44,29,19)
for _ in range(40000): x,y=rng.uniform(0,W_),rng.uniform(0,H_); k=int(rng.normal(0,9)); d.ellipse([x-2,y-2,x+2,y+2],fill=(120+k,84+k,52+k))
for j,y in enumerate(np.linspace(.09,.91,13)):
    yy=y*H_; d.line([0,yy,W_,yy],fill=gl,width=8); n=18
    for i in range(n): x0=W_*i/n; x1=W_*(i+1)/n; h=H_*.030; (d.polygon([(x0,yy+h*1.75),((x0+x1)/2,yy+h*.45),(x1,yy+h*1.75)],outline=gl,fill=(154,112,70)) if j%2 else [d.line([x0+q*(x1-x0)/3,yy+h*.4,x0+(q+1)*(x1-x0)/3,yy+h*1.8],fill=gl,width=5) for q in range(3)])
d.rectangle([W_*.455,0,W_*.545,H_],fill=(178,130,70)); d.ellipse([W_*.245,H_*.285,W_*.755,H_*.715],fill=(178,130,70),outline=gl,width=12); [d.line([W_*x,0,W_*x,H_*.30],fill=gl,width=9) or d.line([W_*x,H_*.70,W_*x,H_],fill=gl,width=9) for x in(.455,.545)]
i=0
for j,y in enumerate(np.arange(.02,1.,.040)):
    for x in np.arange(.5-.36,.5+.37,.060):
        x2=x+(.030 if j%2 else 0); ins=((x2-.5)/.235)**2+((y-.5)/.200)**2<.94; i+=1
        if (ins or abs(x2-.5)<.02) and not(abs(x2-.5)/.105+abs(y-.5)/.115<1): (wajik if i%3==1 else lambda d,x,y,r,f:d.ellipse([x-r,y-r,x+r,y+r],outline=f,width=9))(d,x2*W_,y*H_,20,gl)
wajik(d,W_*.5,H_*.5,W_*.085,gl,kr,8,1.9); simpan_cat(im,AS(Z)+'shield.jpg',aus=.2,seed=9)
S=Kaku(); y0_,y1_=-.360,.360; lb=lambda y:np.interp(y,[-.360,-.318,-.290,.285,.322,.360],[.150,.222,.235,.140,.118,.060]); SF=bentuk_garis(lb,y0_,y1_,cekung=.050,lengkung=.010); uvp=lambda u,v:(lambda p:np.stack([.5+p[...,0]/.48,.5-p[...,1]/.74],-1))(SF(u,v)); dl,bl=perisai_kulit(S,SF,TK=.009,rt=.0060,pegang=('tengah',-.046),paku_pegang=False,uv=uvp)
Z.ikut=dict(rambut='helm')
Z.selesai(['baju_dalam','kain','zirah','hiasan_dada','kalung','lonceng','gelang','helm','pedang','lembing','perisai'],'helm',kanan=dict(K=T,grup='lembing',nama='lembing',r=.0170,titik=(-.40,-.52,.215),poros=(0,1,.05)),perisai=dict(K=S,dalam=dl,belakang=bl,HZ=[0,0,-.046],r=.0098))
