# Eques gladiator sekitar tahun 50: tunik bergaris, helm berpinggiran dengan dua bulu, perisai bundar kecil, tombak dan gladius
import sys; sys.path.insert(0,'/home/claude/zirah/bengkel')
exec(compile(open('/home/claude/zirah/bengkel/roman/kit.py').read(),'roman/kit.py','exec'))
Z=Zirah('equesgladiator'); K=Z.K
Z.bahan('besi','besi_tempa','besi_gelap','besi_terang','perunggu','perunggu_terang','linen','linen_cawat','kulit_sabuk','tali_kulit','kulit_sarung','sol','kayu_tombak','kayu_gagang','kayu','kayu_perisai','tali_pegangan','tepi_perisai','kulit','tepi_sepatu','kuningan','tulang_gagang','gelap',kain_bantal='linen #d9d0bb',tali_gelap='kulit #5a3c26',wol_tunik='wol_halus #e4dcc8',biru='polos #2f4468',kulit_hitam='kulit #2f2723',kain_lilit='linen #e2dbc9',muka=dict(jenis='ubin',peta='shield.jpg',kasar=.55),bulu_jingga='polos #d08a2c')
Z.sepatu_tali('sepatu','kulit_hitam',tinggi=.100)
Z.selubung_kaki('lilit','kain_lilit',atas=-1.205,bawah=-1.530,tebal=.0052,naik=.0020,gel=.036,n=12000)
Z.tunika(hem=-1.06,lengan=0.,ikat=-.600,gombrong_=0) if False else Z.tunika(hem=-1.06,lengan=0.)
Z.clavi('tunik__wol_tunik','biru',x=.088,w=.020)
Z.sabuk('sabuk','kulit_sabuk',y=-.600,w=.0150,logam='perunggu',ujung=0)
Z.manica_kain('lengan','kain_bantal',n=15,tebal=.0066,sisi=-1,tali='tali_gelap',tangan=True)
H=helm_pinggiran(Z,'perunggu_terang',Yt=.176,depan=.062,samping=.062,belakang=.062,lengkung=.05,turun_b=.08); volut_dahi(H,'perunggu_terang',f=.12,naik=.14,t=74); H.bulu_samping('bulu_jingga',tinggi=.28,t=86,f=.44,logam='perunggu_terang',nm='hias',lb=.022,condong=.45,lengkung=.55)
KP=Kaku(); g=gladius(KP,'pompeii',sarung='kulit_sarung',logam='kuningan',LB=.45); Z.gantung(KP,g,sisi=1,pit=(66,76),yaw=(-8,0))
T=Kaku(); b=hasta(T,L=2.00,mata=.18)
c=Cat(.50,.50,'#2e3a30',px=1200); c.bulat((0,0),.222,'#78261f'); c.bulat((0,0),.196,'#e2dcc8'); c.bulat((0,0),.188,'#3c5a80'); c.bulat((0,0),.176,'#78261f'); q_s=.122; c.garis([(-q_s,-q_s),(q_s,-q_s),(q_s,q_s),(-q_s,q_s),(-q_s,-q_s)],'#d0a23e',.007); c.garis([(0,-q_s),(q_s,0),(0,q_s),(-q_s,0),(0,-q_s)],'#d0a23e',.007); c.daun((0,0),.034,'#d0a23e',n=8,pj=.036,lb=.020,buka=0); c.bulat((0,0),.016,'#d0a23e')
for sx in(1,-1):
    for sy in(1,-1): [c.garis([(sx*.108,sy*.108),(sx*(.108-.050*np.cos(W(a_))),sy*(.108-.050*np.sin(W(a_))))],'#d0a23e',.006) for a_ in(20,45,70)]
c.simpan(AS(Z)+'shield.jpg')
S=Kaku(); SP=bundar_(.25,.045); qp=perisai_siap(S,SP,muka='muka',dalam='kulit',tepi='tepi_perisai',genggam=.044,lebar_g=.12)
Z.selesai(['sepatu','lilit','tunik','sabuk','lengan','helm','pedang','tombak','perisai'],'pedang',kanan=dict(K=T,grup='tombak',nama='tombak',r=.0125,titik=(-.40,-.52,.215),lantai=b),perisai=qp)
