# Thraex sekitar tahun 70: helm berkepala grifin (MANN 5649), sepasang pelindung kaki tinggi, pedang bengkok, perisai kecil
import sys; sys.path.insert(0,'/home/claude/zirah/bengkel')
exec(compile(open('/home/claude/zirah/bengkel/roman/kit.py').read(),'roman/kit.py','exec'))
Z=Zirah('thraex'); K=Z.K
Z.bahan('besi','besi_tempa','besi_gelap','besi_terang','perunggu','perunggu_terang','linen','linen_cawat','kulit_sabuk','tali_kulit','kulit_sarung','sol','kayu_tombak','kayu_gagang','kayu','kayu_perisai','tali_pegangan','tepi_perisai','kulit','tepi_sepatu','kuningan','tulang_gagang','gelap',kain_bantal='linen #d6ccb4',kain_cawat='linen #93422f',tali_gelap='kulit #4a3324',muka=dict(jenis='ubin',peta='shield.jpg',kasar=.55),bulu_putih='polos #e6e1d4')
Z.cawat('cawat','kain_cawat',sabuk='kulit_sabuk',logam='perunggu',y=-.590,turun=-.955,w=.040,sisi=.19)
Z.bantalan_kaki('bantalan','kain_bantal',y0=-.915,y1=-1.505,tebal=.015,gel=.040,tali='tali_gelap',sisi=0,nt=11)
def gambar(a_,x): b=lambda cx,cy,sx,sy,h:h*np.exp(-(((a_-cx)/sx)**2+((x-cy)/sy)**2)); return b(0,.125,.0085,.022,.0050)+b(0,.088,.0070,.0080,.0050)+b(-.006,.160,.0040,.016,.0040)+b(.006,.160,.0040,.016,.0040)+b(.018,.120,.0022,.042,.0032)+b(-.013,.112,.0060,.0035,.0035)+.0014*np.exp(-((np.abs(a_)-.022-.012*np.sin(x*70))/.0018)**2)*(x<-.020)
ocrea_tinggi(Z,'betis','perunggu_terang',gambar=gambar)
Z.manica_kain('lengan','kain_bantal',n=14,tebal=.0070,sisi=-1,tali='tali_gelap',tangan=True)
H=helm_pinggiran(Z,'perunggu_terang',Yt=.180,depan=.066,samping=.066,belakang=.070,lengkung=.06,turun_b=.18); volut_dahi(H,'perunggu_terang',f=.12,naik=.20,t=72)
q=H.tahap('jambul',8,[0,.22,0]); e=np.linspace(0,1,26); C=Cs(range(7),np.array([[0,.120,-.118],[0,.170,-.075],[0,.196,-.020],[0,.226,.026],[0,.266,.050],[0,.298,.072],[0,.300,.100]]))(e*6); r=np.interp(e,[0,.3,.6,.85,1],[.0045,.0095,.0125,.0120,.0105]); K.pipa(f'{q}__perunggu_terang',C,r,ns=14); K.pipa(f'{q}__perunggu_terang',np.array([[0,.150,-.096],[0,.165,-.060],[0,.172,-.015],[0,.176,.030]]),np.array([.006,.010,.011,.005]),ns=12)
kepala_griffin(K,f'{q}__perunggu_terang',C[-1]+[0,-.006,.002],[0,-.18,1.],[0,1.,.18],sk=1.55)
t_=u_(np.gradient(C,axis=0)); [K.pipa(f'{q}__perunggu_terang',np.array([C[i]+n_*r[i]*.7,C[i]+n_*(r[i]+.013)-t_[i]*.006]),np.array([.0058,.0008]),ns=5) for i in range(5,25) for n_ in[u_(np.cross(t_[i],[1.,0,0]))*np.sign(np.cross(t_[i],[1.,0,0])[1]+1e-9)]]
KV=Kanvas(.20,.11,px=2600); KV.garis([(0,-.052),(0,.020)],[.0075,.0045],175)
for sg in(1,-1):
    for a0,L in((75,.030),(48,.040),(20,.046),(-8,.044)): x=np.linspace(0,1,5); KV.garis(np.stack([sg*L*x*np.cos(W(a0)),.020+L*x*np.sin(W(a0))-.020*x**2],1),[.0035,.0060,.0062,.0045,.0020],170)
relief_helm(H,KV,'perunggu_terang',tinggi=.0060,f=.50,n=(110,70))
for sg in(1,-1): p=H.Fm(W(sg*26),-.088,.002); d=u_(H.Fm(W(sg*26),-.088,.01)-H.Fm(W(sg*26),-.088,0.)); [K.pipa('kabuto_topeng__perunggu_terang',np.array([H.Fm(W(sg*(26+k*12)),-.064,.0016),H.Fm(W(sg*(26-k*12)),-.114,.0016)]),.0018,ns=6) for k in(1,-1)]; bubut(K,'kabuto_topeng__perunggu_terang',[0,.001,.0042,.0050],[.0165,.0165,.0100,.0004],28,R=np.stack([u_(np.cross([0,1.,0],d)),d,np.cross(u_(np.cross([0,1.,0],d)),d)],1),T=p)
H.bulu_samping('bulu_putih',tinggi=.24,t=88,f=.42,logam='perunggu_terang',nm='hias',lb=.020)
T=Kaku(); sica(T,LB=.40,lebar=.0195,siku=.62,sudut=32.)
c=Cat(.64,.60,'#7e2a22',px=900); c.bingkai(.020,.020,'#c79a3c'); c.daun((0,0),.060,'#c79a3c',n=8,pj=.060,lb=.030,buka=0); c.bulat((0,0),.022,'#c79a3c'); c.simpan(AS(Z)+'shield.jpg')
S=Kaku(); SP=scutum(.55,.60,.12,'persegi'); qp=perisai_siap(S,SP,muka='muka',dalam='kayu_perisai',tepi='perunggu',genggam=.046)
Z.selesai(['cawat','bantalan','betis','lengan','helm','pedang','perisai'],'helm',kanan=dict(K=T,grup='pedang',nama='pedang',r=.0135,titik=(-.36,-.60,.22)),perisai=qp)
