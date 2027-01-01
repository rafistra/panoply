# Pasukan Suci Thebes di Leuktra 371 SM menurut nisan hitam Athanias: tunik satu bahu, helm pilos, perisai bergambar gada
import sys; sys.path.insert(0,'/home/claude/zirah/bengkel')
exec(compile(open('/home/claude/zirah/bengkel/greek/kit.py').read(),'greek/kit.py','exec'))
Z=Zirah('thebes'); K=Z.K
AS='assets/site/armours/thebes/'
im=kanvas(768,768,'#ddd3ba'); c=.5; kiri=[]; kanan_=[]
for t in np.linspace(0,1,60): y=.16+.68*t; w=np.interp(t,[0,.05,.22,.45,.85,.94,.97,1],[.020,.070,.082,.060,.028,.030,.044,.030])+.008*np.sin(t*34)*(t<.8); kiri.append((c-w,y)); kanan_.append((c+w,y))
poli(im,kiri+kanan_[::-1],'#4b3019','#21140b',5); r0=np.random.default_rng(2)
for i in range(22): t=r0.uniform(.03,.72); y=.16+.68*t; w=np.interp(t,[0,.05,.22,.45,.85],[.020,.070,.082,.060,.028])*.78; x=c+r0.uniform(-w,w); bulat(im,(x,y),.0085,'#6d4a28','#21140b',2); garis(im,[(x-.012,y+.016),(x,y+.022),(x+.012,y+.016)],'#21140b',2)
simpan_cat(im,AS+'shield.jpg',aus=.5)
Z.bahan('besi','besi_tempa','perunggu','perunggu_terang','linen','linen_putih','kulit_sabuk','tali_kulit','kulit_sarung','sol','kayu_tombak','gading','kulit_perisai','tali_pegangan','tepi_sepatu','bulu_kuda','rambut_kepala','gagang',wol_tunik='wol_halus #d3c7ac',tepi_bata='pita #96432c',sabuk_='pita #5a3a24',muka=dict(jenis='ubin',peta='shield.jpg'))
Z.sandal(naik=.040,silang=3)
exomis(Z,'tunik','wol_tunik',hem=-.975,tepi='tepi_bata')
Z.sabuk('sabuk','sabuk_',y=-.600,w=.0150,ujung=.10)
Z.rambut(janggut=True,garis=((0,.064),(.55,.060),(.95,.036),(1.25,-.020),(1.50,.000),(1.75,-.050),(2.10,-.110),(3.15,-.122)),tebal=.0085)
H=helm_pilos(Z,tumpul=.9,tepi=.010)
KP=Kaku(); g=sarung_xiphos(KP,LB=.46,gagang='gagang'); Z.telamon(KP,g)
S=Kaku(); dl,bl,HZ=aspis(S,R=.45,bibir=.050)
Z.ikut=dict(janggut='tunik')
T=Kaku(); b=dory(T,L_atas=1.32,bawah=-1.10,mata=.28,r=.0125)
Z.selesai(['sepatu','tunik','sabuk','helm','pedang','tombak','perisai'],'helm',kanan=dict(K=T,grup='tombak',nama='tombak',r=.0125,titik=(-.40,-.52,.225),lantai=b),perisai=dict(K=S,dalam=dl,belakang=bl,HZ=HZ,r=.0082,hadap=65))
