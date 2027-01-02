# Latar zirah Eropa: padang hijau Britania, pulau berbatu di utara, bukit kering dengan benteng, dataran rendah dengan kincir, bukit menara Italia, dan parit 1917.
# PAKAI: python3 workshop/models/run.py workshop/models/maps/europe_backgrounds.py <folder>
# Alat gambarnya sama dengan greek_backgrounds.py, jadi dibaca dari sana.
import sys
from pathlib import Path
M=Path(__file__).resolve().parent; _g=(M/'greek_backgrounds.py').read_text(); _a,_b=_g.index('def bukit_kuil'),_g.index('_s=Lembar.simpan'); exec(_g[:_a]+_g[_b:_g.index('for fungsi,nm,sd')])
def batu(L,x,y,u,wr=(.62,.60,.55)): p=[(x-9*u,y),(x-8*u,y-5*u),(x-3*u,y-8*u),(x+4*u,y-7*u),(x+9*u,y-3*u),(x+9*u,y)]; L.isi(p,(*wr,.97)); L.garis(p+p[:1],.95,.8,j=.3); L.garis([(x-2*u,y-7*u),(x-1*u,y-3*u),(x+2*u,y-2*u)],.7,.5,j=.2)
def batu_tegak(L,x,y,u): p=[(x-4*u,y),(x-4.6*u,y-20*u),(x-1.5*u,y-25*u),(x+3*u,y-22*u),(x+4.4*u,y)]; L.isi(p,(.66,.64,.58,.98)); L.garis(p+p[:1],1.05,.88,j=.35); [L.garis([(x+a*u,y-b*u),(x+(a+1.4)*u,y-(b-4)*u)],.7,.45,j=.2) for a,b in((-2,17),(1,12),(-1,8))]
def ek(L,x,y,u,wr=(.42,.50,.27)):      # pohon ek: batang pendek, tajuk lebar
    q=L.q; L.garis([(x,y),(x-.6*u,y-9*u),(x+.6*u,y-18*u)],5*u,.95,(.36,.27,.18),j=.3)
    for cx,cy,r in((-14,-27,12),(14,-28,12),(-6,-38,13),(8,-39,13),(0,-28,13)):
        p=[(x+(cx+math.cos(t)*r*(1+.09*math.sin(t*7+cx)))*u,y+(cy+math.sin(t)*r*.82*(1+.09*math.sin(t*5)))*u) for t in np.linspace(0,6.28,36)]; L.isi(p,(*wr,.96)); L.garis(p,.95,.75,j=.3)
    for _ in range(26): cx,cy=x+q.normal(0,11)*u,y+q.uniform(-48,-20)*u; L.garis([(cx,cy),(cx+1.8*u,cy+1.8*u)],.8,.5,(.24,.31,.15),j=.1)
def poplar(L,x,y,u): sipres(L,x,y,u,(.45,.54,.29))
def pagar(L,a,b,f,S):
    X=np.linspace(a,b,16); L.garis([(x,f(x)-4*S) for x in X],3.2*S,.9,(.36,.45,.24),j=.6); L.garis([(x,f(x)-6*S) for x in X],.8,.6,j=.5)
def rumah(L,x,y,u,at=(.66,.34,.24)):
    D=(.88,.81,.66,.98); p=[(x-9*u,y),(x-9*u,y-8*u),(x+9*u,y-8*u),(x+9*u,y)]; L.isi(p,D); L.garis(p+p[:1],.9,.85,j=.15); p=[(x-10.5*u,y-8*u),(x-7*u,y-15*u),(x+7*u,y-15*u),(x+10.5*u,y-8*u)]; L.isi(p,(*at,.98)); L.garis(p+p[:1],.9,.85,j=.15); p=[(x-1.5*u,y),(x-1.5*u,y-5*u),(x+1.5*u,y-5*u),(x+1.5*u,y)]; L.isi(p,(.30,.22,.15,.95))
def gereja(L,x,y,u):
    D=(.84,.78,.65,.98); p=[(x+4*u,y),(x+4*u,y-10*u),(x+26*u,y-10*u),(x+26*u,y)]; L.isi(p,D); L.garis(p+p[:1],.9,.85,j=.15); p=[(x+4*u,y-10*u),(x+6*u,y-18*u),(x+25*u,y-18*u),(x+27*u,y-10*u)]; L.isi(p,(.42,.44,.47,.98)); L.garis(p+p[:1],.9,.85,j=.15)
    p=[(x-5*u,y),(x-5*u,y-22*u),(x+5*u,y-22*u),(x+5*u,y)]; L.isi(p,D); L.garis(p+p[:1],.95,.88,j=.15); p=[(x-6*u,y-22*u),(x,y-42*u),(x+6*u,y-22*u)]; L.isi(p,(.42,.44,.47,.98)); L.garis(p+p[:1],.95,.88,j=.15)
    for a in(10,16,22): L.garis([(x+a*u,y-2.5*u),(x+a*u,y-7*u)],1.7*u,.85,(.30,.34,.40),j=.05)
    L.garis([(x,y-14*u),(x,y-18*u)],2*u,.85,(.30,.34,.40),j=.05)
def kincir(L,x,y,u):      # kincir tiang: kotak kayu di atas kaki silang
    for a in(-8,8): L.garis([(x,y-12*u),(x+a*u,y)],1.9*u,.9,(.36,.26,.17),j=.1)
    L.garis([(x,y-14*u),(x,y)],2.4*u,.9,(.36,.26,.17),j=.1); p=[(x-8*u,y-12*u),(x-8*u,y-29*u),(x,y-36*u),(x+8*u,y-29*u),(x+8*u,y-12*u)]; L.isi(p,(.63,.49,.33,.98)); L.garis(p+p[:1],.95,.88,j=.15); [L.garis([(x+a*u,y-13*u),(x+a*u,y-29*u)],.7,.45,j=.1) for a in(-4,0,4)]
    c=(x-2*u,y-28*u)
    for k in range(4):
        t=.5+k*math.pi/2; d=np.array([math.cos(t),math.sin(t)]); n=np.array([-d[1],d[0]]); a=np.array(c); L.garis([tuple(a),tuple(a+d*24*u)],1.3*u,.92,(.30,.22,.15),j=.05); p=[tuple(a+d*6*u),tuple(a+d*23*u),tuple(a+d*23*u+n*5*u),tuple(a+d*6*u+n*5*u)]; L.isi(p,(.91,.86,.72,.93)); L.garis(p+p[:1],.8,.8,j=.1)
def menara(L,x,y,u,h=34): p=[(x-4*u,y),(x-4*u,y-h*u),(x+4*u,y-h*u),(x+4*u,y)]; L.isi(p,(.82,.70,.52,.98)); L.garis(p+p[:1],.95,.88,j=.12); g=[(x-5*u,y-h*u)]+[(x+(-5+i*2)*u+s*2*u,y-(h+(3.2 if i%2==0 else 1))*u) for i in range(5) for s in(0,1)]+[(x+5*u,y-h*u)]; L.isi(g,(.82,.70,.52,.98)); L.garis(g+g[:1],.9,.85,j=.1); L.garis([(x,y-(h-8)*u),(x,y-(h-12)*u)],1.5*u,.85,j=.05)
def akhir(L,z,w,h,S,wr,bentuk,awan_,brg): langit(L,S,awan_,brg); tepi(L,z,EMS,bentuk); 
def padang(w,h,nm,sd):      # bukit rumput Britania, tebing kapur, batu tegak
    L,z,q=alas(w,h,sd,(34,84,60)); S=w/470; laut(L,z,h*.60,h*.72); klip(L,z)
    p=[(w*.52,h*.64),(w*.56,h*.565),(w*.66,h*.548),(w*.80,h*.535),(w,h*.525),(w,h*.68),(w*.56,h*.67)]; L.poli(p); L.cat((224,214,188),bl=.4); L.garis(p[:5],1.15,.85,j=.5); [L.garis([(x,h*(.56+.02*q.uniform())),(x+2*S,h*.63)],.8,.4,j=.3) for x in np.linspace(w*.58,w*.96,13)]; p=[(w*.55,h*.572),(w*.66,h*.546),(w*.80,h*.533),(w,h*.523),(w,h*.545),(w*.8,h*.556),(w*.66,h*.566)]; L.poli(p); L.cat((134,156,96),bl=.5); L.garis(p[4:],.9,.6,j=.4)
    lepas(L); L.tinta(); f=lereng(L,z,h*.665,h*.020,(142,164,102),2.1); L.tinta(); klip(L,z); pagar(L,z+4,w*.46,lambda x:f(x)+13*S,S); pagar(L,w*.55,w-z-4,lambda x:f(x)+17*S,S)
    for a,u in((.10,.72),(.30,.62),(.74,.66),(.92,.74)): ek(L,a*w,f(a*w)+10*S,u*S)
    lepas(L); L.tinta(); f=lereng(L,z,h*.765,h*.022,(124,150,86),4.0); L.tinta(); klip(L,z); batu_tegak(L,w*.17,f(w*.17)+12*S,1.5*S); batu_tegak(L,w*.845,f(w*.845)+10*S,1.15*S); [batu(L,a*w,f(a*w)+b*S,u*S) for a,b,u in((.25,22,.8),(.66,26,.7),(.76,16,.55))]; lepas(L); L.tinta()
    lereng(L,z,h*.875,h*.012,(112,138,76),.7); L.tinta(); klip(L,z); lepas(L); rumput(L,z,h*.89,int(w*h/5200),(.26,.33,.15)); L.tinta()
    akhir(L,z,w,h,S,None,ketupat,((.20,.13,1.2),(.74,.09,1.2),(.55,.25,.95),(.88,.30,.9)),((.24,.40,1.),(.31,.385,.8),(.18,.42,.7))); L.simpan(nm)
def pulau(w,h,nm,sd):      # laut utara: pulau batu rendah dengan cemara dan birk
    L,z,q=alas(w,h,sd,(38,62,96)); S=w/470; lereng(L,z,h*.555,h*.016,(150,160,164),1.2); L.tinta(); laut(L,z,h*.585,h*.86,(108,142,160)); klip(L,z)
    for a,b,y,t in((.02,.34,.625,.040),(.62,1.0,.615,.050),(.38,.58,.655,.022)):
        X=np.linspace(0,1,30); p=[(w*(a+(b-a)*k),h*(y-t*math.sin(math.pi*k)**.6*(1+.12*math.sin(k*17)))) for k in X]; L.poli(p); L.cat((150,150,138),bl=.5); L.garis(p,1.1,.85,j=.5); L.garis([(w*a,h*y),(w*b,h*y)],1.,.7,j=.4)
        for k in np.linspace(.2,.8,int((b-a)*26)): cemara(L,w*(a+(b-a)*k),h*(y-t*.82*math.sin(math.pi*k)**.6),q.uniform(.42,.58)*S)
        lepas(L); L.tinta(); klip(L,z)
    lepas(L); L.tinta(); klip(L,z); X=np.linspace(0,1,40); p=[(z,h*.90)]+[(z+(w-2*z)*k,h*(.795+.030*math.sin(k*5.2+.4)+.008*math.sin(k*19))) for k in X]+[(w-z,h*.90)]; L.poli(p); L.cat((158,156,142),bl=.6); L.garis(p[1:-1],1.2,.85,j=.6); [L.garis([(x,h*.84+q.uniform(-4,8)*S),(x+q.uniform(14,34)*S,h*.842+q.uniform(-4,8)*S)],.8,.45,j=.5) for x in q.uniform(z+6,w-z-40,16)]; lepas(L); L.tinta()
    lereng(L,z,h*.873,h*.012,(116,136,84),2.6); L.tinta(); klip(L,z); cemara(L,w*.085,h*.905,1.75*S); cemara(L,w*.155,h*.895,1.25*S); birk(L,w*.905,h*.90,1.25*S); [batu(L,a*w,h*b,u*S) for a,b,u in((.28,.895,.9),(.70,.90,.8),(.78,.885,.6))]; lepas(L); rumput(L,z,h*.90,int(w*h/6400),(.28,.33,.17)); L.tinta()
    akhir(L,z,w,h,S,None,silang,((.22,.10,1.2),(.76,.14,1.1),(.52,.24,.9),(.12,.30,.8)),((.70,.38,1.),(.77,.365,.8),(.64,.40,.7))); L.simpan(nm)
def sierra(w,h,nm,sd):      # bukit kering Spanyol dengan benteng
    L,z,q=alas(w,h,sd,(128,62,30)); S=w/470; lereng(L,z,h*.545,h*.034,(170,150,140),.3); L.tinta(); lereng(L,z,h*.610,h*.024,(190,160,118),2.0); L.tinta(); klip(L,z)
    X=np.linspace(0,1,50); p=[(w*.40,h*.76)]+[(w*(.40+.60*a),h*(.69-.135*float(np.interp(a,[0,.15,.32,.42,.80,.92,1],[0,.28,.80,1,1,.80,.62])))) for a in X]+[(w,h*.76)]; L.poli(p); L.cat((198,164,110),bl=.7); L.garis(p[1:-1],1.2,.85,j=.8); [L.garis([(x,h*y),(x+4*S,h*y+7*S)],.9,.45,j=.3) for x,y in zip(q.uniform(w*.55,w*.95,22),q.uniform(.61,.68,22))]; benteng(L,w*.775,h*.558,1.05*S); lepas(L); L.tinta()
    f=lereng(L,z,h*.725,h*.022,(200,176,112),1.1); L.tinta(); klip(L,z)
    for a,u in((.05,.8),(.14,.9),(.24,.8),(.36,.9),(.48,.8),(.60,.9),(.73,.85),(.86,.95),(.95,.8)): zaitun(L,a*w,f(a*w)+9*S,u*S*.9)
    lepas(L); L.tinta(); lereng(L,z,h*.80,h*.018,(206,178,106),3.0); L.tinta(); klip(L,z); [L.garis([(z+(w-2*z)*k,h*(y0+.018*math.sin(k*6+3)*.4)) for k in np.linspace(0,1,20)],.9,.35,j=.6) for y0 in(.825,.845,.865)]; lepas(L); L.tinta(); lereng(L,z,h*.882,h*.012,(188,160,92),.9); L.tinta(); klip(L,z); zaitun(L,w*.105,h*.915,2.0*S); batu(L,w*.86,h*.90,1.2*S,(.74,.64,.48)); batu(L,w*.91,h*.912,.9*S,(.74,.64,.48)); lepas(L); rumput(L,z,h*.90,int(w*h/6400)); L.tinta()
    akhir(L,z,w,h,S,None,ketupat,((.22,.12,1.2),(.72,.10,1.1),(.50,.25,.9)),((.28,.36,1.),(.35,.345,.8),(.22,.38,.7))); L.simpan(nm)
def dataran(w,h,nm,sd):      # dataran rendah: ladang, poplar, desa, kincir
    L,z,q=alas(w,h,sd,(44,52,98)); S=w/470; lereng(L,z,h*.600,h*.010,(146,160,150),1.0); L.tinta(); f=lereng(L,z,h*.632,h*.006,(160,172,112),2.0); L.tinta(); klip(L,z); gereja(L,w*.20,h*.648,1.15*S)
    for a,u in((.10,.85),(.145,.95),(.30,.95),(.345,.8),(.055,.75)): rumah(L,a*w,h*.655+2*S*u,u*S)
    kincir(L,w*.80,h*.645,1.45*S); [poplar(L,a*w,f(a*w)+7*S,u*S) for a,u in((.43,.8),(.47,.95),(.51,.85),(.55,.95),(.59,.8),(.93,.9),(.97,.8))]; lepas(L); L.tinta()
    for y0,wr,fs in((.685,(190,178,102),.4),(.735,(142,164,98),2.4),(.795,(182,172,98),1.3)):
        f=lereng(L,z,h*y0,h*.007,wr,fs); L.tinta(); klip(L,z); [L.garis([(w*.5+(x-w*.5)*.96,f(min(max(x,z),w-z))+2*S),(w*.5+(x-w*.5)*1.10,f(min(max(x,z),w-z))+h*.046)],.8,.32,j=.3) for x in np.arange(-w*.05,w*1.05,13*S)]; lepas(L); L.tinta()
    lereng(L,z,h*.868,h*.010,(122,146,82),.5); L.tinta(); klip(L,z); poplar(L,w*.08,h*.91,2.0*S); poplar(L,w*.145,h*.90,1.6*S); ek(L,w*.90,h*.91,1.5*S); lepas(L); rumput(L,z,h*.895,int(w*h/5600),(.28,.33,.15)); L.tinta()
    akhir(L,z,w,h,S,None,silang,((.18,.12,1.3),(.72,.10,1.2),(.50,.22,1.),(.88,.28,.9),(.12,.34,.8)),((.60,.42,1.),(.67,.405,.8),(.54,.44,.7))); L.simpan(nm)
def bukit_menara(w,h,nm,sd):      # bukit Italia dengan kota menara
    L,z,q=alas(w,h,sd,(112,40,48)); S=w/470; lereng(L,z,h*.545,h*.030,(154,160,160),2.2); L.tinta(); lereng(L,z,h*.610,h*.026,(170,172,128),.5); L.tinta(); klip(L,z)
    X=np.linspace(0,1,50); p=[(z,h*.76)]+[(z+(w*.64-z)*a,h*(.70-.125*float(np.interp(a,[0,.18,.34,.70,.86,1],[.45,.82,1,1,.55,0])))) for a in X]+[(w*.64,h*.76)]; L.poli(p); L.cat((166,166,104),bl=.7); L.garis(p[1:-1],1.2,.85,j=.7)
    for a,u,t in((.16,1.,26),(.21,1.1,40),(.27,1.,31),(.335,1.15,46),(.395,1.,28)): menara(L,a*w,h*.582,u*S,t)
    for a,u in((.13,.85),(.185,.9),(.245,.95),(.30,.9),(.365,.95),(.425,.85)): rumah(L,a*w,h*.588,u*S,(.72,.42,.27))
    lepas(L); L.tinta(); f=lereng(L,z,h*.722,h*.022,(176,172,104),3.4); L.tinta(); klip(L,z); [sipres(L,a*w,f(a*w)+7*S,u*S) for a,u in((.60,.9),(.635,1.05),(.67,.95),(.705,1.1),(.90,.9))]; [zaitun(L,a*w,f(a*w)+10*S,u*S) for a,u in((.08,.8),(.22,.9),(.36,.8),(.50,.85),(.80,.9))]; lepas(L); L.tinta()
    f=lereng(L,z,h*.795,h*.016,(158,160,92),1.5); L.tinta(); klip(L,z)
    for r_ in range(3): [(L.garis([(x,f(x)+(10+r_*13)*S),(x,f(x)+(2+r_*13)*S)],1.1*S,.8,(.36,.27,.18),j=.1),L.isi(lingk(x,f(x)+(1+r_*13)*S,3.6*S,14),(.40,.50,.26,.95))) for x in np.arange(z+10*S,w-z-6*S,15*S)]
    lepas(L); L.tinta(); lereng(L,z,h*.882,h*.012,(176,162,98),.8); L.tinta(); klip(L,z); sipres(L,w*.085,h*.915,2.1*S); sipres(L,w*.14,h*.905,1.6*S); zaitun(L,w*.91,h*.91,1.8*S); lepas(L); rumput(L,z,h*.90,int(w*h/6400)); L.tinta()
    akhir(L,z,w,h,S,None,ketupat,((.66,.11,1.2),(.24,.10,1.1),(.82,.25,.9)),((.76,.38,1.),(.83,.365,.8),(.70,.40,.7))); L.simpan(nm)
def parit(w,h,nm,sd):      # tanah berlumpur 1917: pohon patah, papan penahan parit
    L,z,q=alas(w,h,sd,(66,64,54)); S=w/470; lereng(L,z,h*.600,h*.014,(168,162,142),1.1); L.tinta(); f=lereng(L,z,h*.655,h*.014,(158,146,116),2.7); L.tinta(); klip(L,z)
    for a,t in((.07,44),(.16,30),(.27,52),(.36,24),(.62,34),(.73,56),(.84,28),(.94,46)):
        x=a*w; y=f(x)+6*S; L.garis([(x,y),(x+q.uniform(-2,2)*S,y-t*.5*S),(x+q.uniform(-4,4)*S,y-t*S)],3.4*S,.92,(.30,.25,.20),j=.6)
        for k in(.5,.72): s=q.choice((-1,1)); L.garis([(x,y-t*k*S),(x+s*8*S,y-(t*k+7)*S)],1.5*S,.9,(.30,.25,.20),j=.4)
    lepas(L); L.tinta(); f=lereng(L,z,h*.722,h*.016,(146,130,100),.9); L.tinta(); klip(L,z)
    for cx,cy,r in((.20,.755,24),(.52,.745,19),(.80,.765,27),(.38,.785,16)): p=[(w*cx+math.cos(t)*r*S,h*cy+math.sin(t)*r*.28*S) for t in np.linspace(0,6.28,30)]; L.isi(p,(.42,.40,.34,.9)); L.garis(p,1.,.75,j=.5)
    X=np.linspace(z,w-z,9); T=[(x,f(x)+2*S) for x in X]; [L.garis([(x,y+5*S),(x+q.uniform(-2,2)*S,y-17*S)],1.9*S,.92,(.32,.25,.18),j=.2) for x,y in T]; [L.garis([(x,f(x)+(2-o)*S+2*S*math.sin(x*.09)) for x in np.linspace(z,w-z,60)],.9,.7,(.25,.22,.20),j=.8) for o in(6,11,16)]; lepas(L); L.tinta()
    lereng(L,z,h*.835,h*.006,(128,110,80),2.0); L.tinta(); klip(L,z); [L.garis([(z,h*y),(w-z,h*(y+.003))],1.2,.75,j=.7) for y in(.862,.888,.914,.940)]; [L.garis([(x,h*.838),(x+q.uniform(-1,1)*S,h*.975)],3.6*S,.95,(.38,.29,.20),j=.3) for x in np.linspace(z+14*S,w-z-14*S,7)]; lepas(L); L.tinta()
    akhir(L,z,w,h,S,None,silang,((.20,.12,1.3),(.70,.09,1.3),(.48,.22,1.1),(.84,.26,1.),(.14,.33,.9)),((.50,.42,.9),(.56,.41,.7))); L.simpan(nm)
pilih=sys.argv[2:]
for fungsi,nm,sd in((padang,'downs',401),(pulau,'skerries',411),(sierra,'sierra',421),(dataran,'lowland',431),(bukit_menara,'towers',441),(parit,'trench',451)):
    if not pilih or nm in pilih: fungsi(470,590,nm,sd); fungsi(350,350,nm+'_mobile',sd+1)
