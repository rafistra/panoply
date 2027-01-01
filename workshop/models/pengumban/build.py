# Pengumban Rhodos sekitar 400 SM: pakaian dari stater Aspendos, umban kepang dua tali dan peluru timah menurut Xenophon
import sys; sys.path.insert(0,'/home/claude/zirah/bengkel')
exec(compile(open('/home/claude/zirah/bengkel/greek/kit.py').read(),'greek/kit.py','exec'))
Z=Zirah('pengumban'); K=Z.K
Z.bahan('besi','besi_tempa','perunggu','linen','kulit_sabuk','tali_kulit','kulit_sarung','sol','kulit','gagang','rambut_kepala','tepi_sepatu',wol_tunik='wol_halus #e2d8c2',garis_biru='pita #2f4468',sabuk_kain='wol #7c6a4e',umban_='polos #a5855a',timah='logam #6f7276',kulit_kantong='kulit #7a5230')
Z.sandal(naik=.034)
Z.baju('tunik','wol_tunik',hem=-.930,leher=-.135,lengan=.0,longgar=.006,kibar=.058,lipat=.030,nl=11,tepi='garis_biru',tepi_w=.006,tepi_di=('hem',),ikat=-.600,cekik=.012,leher_lebar=.02)
Z.sabuk('sabuk','sabuk_kain',y=-.600,w=.0150,lilit=2,ujung=.13,t0=.5)
e=np.linspace(0,1,40)      # umban cadangan: gulungan yang diselipkan di sabuk kanan depan
for j in range(3): th=e*2*np.pi; c=Z.Sb(-.62,-1.2,.012+.004*j); K.pipa('sabuk__umban_',c+np.stack([.018*np.cos(th)*np.cos(.62),-.034-.040*np.sin(th)*(1+.05*j)+0*th,.018*np.cos(th)*np.sin(.62)],1),.0030,True,ns=6)
Z.rambut(janggut=False,nm='rambut',garis=((0,.066),(.55,.062),(.95,.040),(1.25,-.010),(1.50,.008),(1.75,-.030),(2.10,-.080),(3.15,-.092)),tebal=.0085)
KP=Kaku(); g=sarung_pedang(KP,.20,[(0,.0125),(.6,.0110),(1,.0010)],logam='perunggu',gelang=(.05,),nm='belati',gelang_h=.006,ujung=.022); gagang_pedang(KP,'belati__gagang',GP=.040,lilit=0,w=.0105,t=.0080); palang_pedang(KP,'belati__besi',.006,L=.018,h=.0040,t=.0080); bonggol(KP,'belati__gagang',-.040,'bola',r=.011); Z.gantung(KP,g,sisi=-1,pit=(64,72),zz=(-.02,.02,.05))
KT=Kaku(); w_=.082; kotak_pipih(KT,'kantong',[(-.050,0),(.050,0),(.066,.030),(w_,.100),(.068,.158),(.03,.172),(-.03,.172),(-.068,.158),(-w_,.100),(-.066,.030)],.030,bahan='kulit_kantong',pinggir='tali_kulit'); KT.pipa('kantong__tali_kulit',np.stack([.056*np.cos(e*2*np.pi),.014+0*e,.020*np.sin(e*2*np.pi)],1),.0026,True,ns=6)
def peluru(K_,nm,c,arah=(0,1.,0),L=.030,r=.0085):
    ar=u_(np.array(arah,float)); a=u_(np.cross(ar,[.3,.2,.9])); b=np.cross(ar,a); t=np.linspace(-1,1,13); f=np.linspace(0,2*np.pi,15)[:-1]; rr=r*np.clip(1-np.abs(t)**1.7,0,1)**.8+.0003; S=np.asarray(c)+(ar*L/2)*t[:,None,None]+rr[:,None,None]*(np.cos(f)[:,None]*a*1.05+np.sin(f)[:,None]*b)[None]; K_.tambah(nm,mrk(S,(np.asarray(c)+(ar*L/2)*t[:,None])[:,None],kisi(S,True))[:3])
for i,(x,z) in enumerate(((-.026,.004),(.0,-.006),(.026,.005),(-.012,.010),(.014,.011))): peluru(KT,'kantong__timah',[x,-.002-.004*(i%2),z],(1,.3*(i%3-1),.4*(i%2)))
Z.telamon(KT,[(-.050,.006,0),(.050,.006,0)],w=.0090,pit=(84,90),yaw=(-4,0,6),zz=(.00,.03,.06))
T=Kaku(); q=np.linspace(0,1,60); Lu=.80      # umban terlipat: kedua ujung di tangan, kantong berisi peluru di bawah
for s_ in(1,-1):
    for ph in(0,2*np.pi/3,4*np.pi/3): a=q*95+ph; x=s_*(.0042+.0245*np.clip((q-.80)/.20,0,1)**1.5); p=np.stack([x+.0019*np.cos(a),.05-(Lu+.05-.028)*q,.0019*np.sin(a)*1.0],1); T.pipa('umban__umban_',p,.0019,ns=5)
    T.bola('umban__umban_',[s_*.0050,.058,0],.0065,(1,1.1,1),2)
u=np.linspace(-1,1,21); v=np.linspace(-1,1,13)
T.lembar('umban__umban_',lambda a,b:(lambda a,b:np.stack([.030*a,-Lu+.022*(a**2)*1.0+.004-.016*(1-a**2),.019*b*np.sqrt(np.clip(1-a**2,.02,1))],-1)+np.stack([0*a,.016*b**2*(1-a**2),0*a],-1))(*np.broadcast_arrays(np.asarray(a,float),np.asarray(b,float))),u,v,0.,.0016,lambda Q:0*Q-[0,1.,0])
peluru(T,'umban__timah',[0,-Lu+.0015,0],(1,0,0)); T.pipa('umban__umban_',np.array([[0,.060,0],[.004,.085,.004],[-.004,.100,.008],[0,.078,.010]]),.0017,ns=5)
Z.ikut=dict(rambut='tunik')
Z.selesai(['sepatu','tunik','sabuk','belati','kantong','umban'],'kantong',kanan=dict(K=T,grup='umban',nama='umban',r=.0075,titik=(-.42,-.56,.22)))
