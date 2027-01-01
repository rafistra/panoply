# Latar zirah Yunani: kuil di atas bukit zaitun, dan teluk dengan benteng, dengan tinta dan cat yang sama seperti latar lain.
# PAKAI: python3 workshop/models/run.py workshop/models/maps/greek_backgrounds.py <folder>
import sys,runpy
from pathlib import Path
M=Path(__file__).resolve().parent; keluar=Path(sys.argv[1]).resolve(); t=(M/'hand_drawn_map.py').read_text().split('def ras(')[0]; g=(M/'frame.py').read_text().split("if __name__=='__main__':")[0]
t=t.replace('/home/claude/rd/',str(M)+'/')
exec(t+'\n'+'\n'.join(b for b in g.split('\n') if not b.startswith('src=open')))
LANGIT=(222,203,158); RANGKA=(70,58,40)
def alas(w,h,sd,warna):
    L=Lembar(w,h,sd); z=pinggir(L,11,warna,EMAS,5); L.poli(L.kotak(z,z,w-z,h-z)); L.cat(LANGIT,bl=.5); return L,z,L.q
# kotak potong tetap berlaku sesudah cat() dan tinta(), yang membuat kanvas baru
_lap=Lembar.lap
def lap(s):
    _lap(s); z=getattr(s,'_z',None)
    if z: s.c.rectangle(z,z,s.w-2*z,s.h-2*z); s.c.clip()
Lembar.lap=lap
def klip(L,z): L.tinta(); L._z=z; L.lap()
def lepas(L): L.tinta(); L._z=None; L.lap()
def lereng(L,z,y0,a,wr,f,bl=.6,tb=1.2):
    X=np.linspace(z,L.w-z,80); p=[(x,y0+a*(math.sin(x/L.w*6.5+f)*.6+math.sin(x/L.w*14+f*2)*.28)) for x in X]; L.poli(p+[(L.w-z,L.h-z),(z,L.h-z)]); L.cat(wr,bl=bl); L.garis(p,tb,.82,j=.6); return lambda x:np.interp(x,X,[q[1] for q in p])
def lentur(p,n=4):      # memotong sudut berulang kali, ujungnya tetap
    for _ in range(n): p=[p[0]]+[q for a,b in zip(p[:-1],p[1:]) for q in((a[0]*.75+b[0]*.25,a[1]*.75+b[1]*.25),(a[0]*.25+b[0]*.75,a[1]*.25+b[1]*.75))]+[p[-1]]
    return p
def burung(L,x,y,u): L.garis([(x-7*u,y-2*u),(x-3*u,y-4*u),(x,y),(x+3*u,y-4*u),(x+7*u,y-2*u)],1.1,.75,j=.2)
def awan(L,x,y,u):
    for dy,a,b in((0,-26,24),(5,-14,34),(10,-30,12)): L.garis([(x+a*u,y+dy*u),(x+(a*.6+b*.4)*u,y+(dy-2.2)*u),(x+(a*.3+b*.7)*u,y+(dy+.6)*u),(x+b*u,y+(dy-.6)*u)],1.2,.5,(.50,.38,.24),j=.4)
def cemara(L,x,y,u,wr=(.27,.38,.27)):
    q=L.q; L.garis([(x,y),(x+.5*u,y-9*u)],2.6*u,.9,(.34,.24,.16),j=.2)
    for k in range(5):
        b=y-(5+k*8.4)*u; r=(14.5-k*2.5)*u; p=[(x-r,b+q.uniform(-1,1)*u),(x-r*.45,b-1.6*u),(x,b+1.0*u),(x+r*.45,b-1.6*u),(x+r,b+q.uniform(-1,1)*u),(x+r*.24,b-9*u),(x,b-13.5*u),(x-r*.24,b-9*u)]; L.isi(p,(*wr,.97)); L.garis(p+p[:1],.95,.85,j=.25)
def birk(L,x,y,u):
    q=L.q; a=[(x,y),(x+1.5*u,y-24*u),(x-.5*u,y-52*u)]; L.garis(a,4.2*u,.95,(.90,.87,.78),j=.2); L.garis([(c-2.1*u,d) for c,d in a],.8,.8,j=.2); L.garis([(c+2.1*u,d) for c,d in a],.8,.8,j=.2)
    for k in range(7): yy=y-(5+k*6.3)*u; s=1 if k%2 else -1; L.garis([(x+s*2*u+.6*u,yy),(x+.4*u,yy-.4*u)],1.3*u,.8,j=.1)
    for cx,cy,r in((-11,-46,13),(11,-52,13),(0,-66,15),(-7,-58,11),(8,-38,9)):
        p=[(x+(cx+math.cos(t)*r*(1+.09*math.sin(t*7)))*u,y+(cy+math.sin(t)*r*.86*(1+.09*math.sin(t*5)))*u) for t in np.linspace(0,6.28,36)]; L.isi(p,(.55,.60,.31,.95)); L.garis(p,.9,.7,j=.3)
    for _ in range(26): cx,cy=x+q.normal(0,10)*u,y+q.uniform(-76,-36)*u; L.garis([(cx,cy),(cx+1.2*u,cy+2.6*u)],.8,.55,(.30,.36,.18),j=.1)
def rumput(L,z,y0,n,wr=(.34,.32,.15),t_=8,bulu=False):
    q=L.q
    for _ in range(n):
        x,y=q.uniform(z+8,L.w-z-8),q.uniform(y0,L.h-z-5)
        for k in(-1,0,1): L.garis([(x+k*1.5,y),(x+k*2.4+1,y-t_*.6),(x+k*4+3,y-t_*(1.15 if k==0 else .85))],.8,.65,wr,j=.1)
        if bulu: L.garis([(x+3,y-t_*1.1),(x+8,y-t_*1.35),(x+12,y-t_*1.15)],1.7,.8,(.93,.88,.70),j=.1)
def tepi(L,z,warna,bentuk):
    w,h=L.w,L.h
    for x in np.arange(17,w-10,14.6): bentuk(L,x,8.5,warna); bentuk(L,x,h-8.5,warna)
    for y in np.arange(31.6,h-24,14.6): bentuk(L,8.5,y,warna); bentuk(L,w-8.5,y,warna)
    garispinggir(L,(3,1.9),(14,1.2),(z,1.3)); L.tinta()
ketupat=lambda L,x,y,c:L.isi([(x-3.4,y),(x,y-3.4),(x+3.4,y),(x,y+3.4)],(*c,.95))
def silang(L,x,y,c): L.garis([(x-2.8,y-2.8),(x+2.8,y+2.8)],1.5,.9,c,j=.1); L.garis([(x-2.8,y+2.8),(x+2.8,y-2.8)],1.5,.9,c,j=.1)
def titik(L,x,y,c): L.isi(lingk(x,y,2.5,12),(*c,.95))
EMS=(.90,.78,.48)
def zaitun(L,x,y,u,wr=(.50,.55,.37)):      # pohon zaitun: batang terpilin, tajuk abu-abu kehijauan
    q=L.q
    for a in([(x,y),(x-1.5*u,y-8*u),(x+1*u,y-15*u),(x-7*u,y-27*u)],[(x+1*u,y),(x+.5*u,y-9*u),(x+3*u,y-16*u),(x+11*u,y-28*u)]): L.garis(a,4.6*u,.9,(.36,.28,.20),j=.3)
    for cx,cy,r in((-13,-30,12),(13,-32,12.5),(0,-39,14),(-5,-27,9),(7,-26,9)):
        p=[(x+(cx+math.cos(t)*r*(1+.10*math.sin(t*6+cx)))*u,y+(cy+math.sin(t)*r*.74*(1+.10*math.sin(t*5)))*u) for t in np.linspace(0,6.28,34)]; L.isi(p,(*wr,.95)); L.garis(p,.95,.75,j=.3)
    for _ in range(24): cx,cy=x+q.normal(0,11)*u,y+q.uniform(-48,-22)*u; L.garis([(cx,cy),(cx+2.2*u,cy-1.6*u)],.8,.55,(.25,.31,.18),j=.1)
def sipres(L,x,y,u,wr=(.28,.38,.27)):
    L.garis([(x,y),(x,y-7*u)],2.2*u,.9,(.34,.24,.16),j=.1); t=np.linspace(0,1,16); r=6.2*np.sin(np.pi*np.clip(t*.94+.04,0,1)**.62)**.8; p=[(x+a*u,y-(5+b*50)*u) for a,b in zip(r,t)]+[(x-a*u,y-(5+b*50)*u) for a,b in zip(r[::-1],t[::-1])]; L.isi(p,(*wr,.97)); L.garis(p+p[:1],1.,.85,j=.4)
    for k in range(7): L.garis([(x+(k%3-1)*1.8*u,y-(10+k*5)*u),(x+(k%3-1)*1.4*u,y-(15+k*5)*u)],.8,.5,j=.1)
def laut(L,z,y0,y1,warna=(112,156,164)):
    q=L.q; w=L.w; L.poli([(z,y0),(w-z,y0),(w-z,y1),(z,y1)]); L.cat(warna,bl=.5); L.garis([(z,y0),(w-z,y0)],1.1,.8,j=.3)
    for _ in range(int(w*(y1-y0)/1500)): x,y=q.uniform(z+8,w-z-26),q.uniform(y0+5,y1); k=.6+.9*(y-y0)/max(y1-y0,1); L.garis([(x,y),(x+5*k,y-1.8*k),(x+10*k,y),(x+16*k,y-1.4*k)],.9,.55,(.18,.34,.42),j=.2)
    L.tinta()
def kuil(L,x,y,u):      # kuil Doria: tiga anak tangga, enam tiang, atap segitiga
    BT=(.90,.84,.70,.98); kt=lambda a,b,c,d:[(x+a*u,y-b*u),(x+c*u,y-b*u),(x+c*u,y-d*u),(x+a*u,y-d*u)]
    for k in range(3): p=kt(-34+k*1.6,k*2.,34-k*1.6,(k+1)*2.); L.isi(p,BT); L.garis(p+p[:1],.95,.85,j=.15)
    L.isi(kt(-28,6,28,27),(.55,.46,.34,.85))
    for i in range(6):
        c=-27+i*10.8; p=[(x+(c-2.3)*u,y-6*u),(x+(c+2.3)*u,y-6*u),(x+(c+1.8)*u,y-25*u),(x+(c-1.8)*u,y-25*u)]; L.isi(p,BT); L.garis(p+p[:1],.95,.85,j=.12); L.garis([(x+c*u,y-7*u),(x+c*u,y-24*u)],.7,.4,j=.05); g=kt(c-3.2,25,c+3.2,27); L.isi(g,BT); L.garis(g+g[:1],.8,.8,j=.1)
    p=kt(-31,27,31,33); L.isi(p,BT); L.garis(p+p[:1],1.,.85,j=.15); [L.garis([(x+(-29+i*5.3)*u,y-28.5*u),(x+(-29+i*5.3)*u,y-32*u)],1.1,.7,(.25,.36,.50),j=.05) for i in range(12)]
    p=[(x-33*u,y-33*u),(x+33*u,y-33*u),(x,y-45*u)]; L.isi(p,(.72,.38,.26,.97)); L.garis(p+p[:1],1.1,.9,j=.15); p=[(x-25*u,y-34.5*u),(x+25*u,y-34.5*u),(x,y-43*u)]; L.isi(p,BT); L.garis(p+p[:1],.8,.7,j=.1)
def benteng(L,x,y,u):      # tembok kota dengan dua menara bundar
    BT=(.80,.70,.52,.98)
    def dinding(a,c,t,n):
        g=[]; d=(c-a)/(2*n+1)
        for i in range(2*n+1): h=t+(3.4 if i%2==0 else 0); g+=[(x+(a+i*d)*u,y-h*u),(x+(a+(i+1)*d)*u,y-h*u)]
        p=[(x+a*u,y)]+g+[(x+c*u,y)]; L.isi(p,BT); L.garis(p+p[:1],1.05,.88,j=.15)
        for _ in range(int((c-a)*t/38)): xx,yy=L.q.uniform(a+2,c-6),L.q.uniform(3,t-3); L.garis([(x+xx*u,y-yy*u),(x+(xx+4)*u,y-yy*u)],.7,.4,j=.1)
    dinding(-62,62,19,13); dinding(-44,-24,33,3); dinding(20,42,38,3); dinding(-5,9,27,2); p=[(x-1.5*u,y)]+[(x+(2+3.5*math.cos(t))*u,y-(8+4*math.sin(t))*u) for t in np.linspace(math.pi,0,12)]+[(x+5.5*u,y)]; L.isi(p,(.25,.19,.13,.95))
    for a,b in((-34,24),(31,28),(2,20)): L.garis([(x+a*u,y-b*u),(x+a*u,y-(b+4)*u)],1.6,.85,j=.05)
def kapal(L,x,y,u):      # perahu layar
    p=[(x-15*u,y-4*u),(x-10*u,y+2*u),(x+9*u,y+2*u),(x+16*u,y-5*u)]; L.isi(p,(.42,.28,.18,.97)); L.garis(p+p[:1],1.,.85,j=.2); L.garis([(x,y-2*u),(x,y-27*u)],1.3,.85,j=.1); p=[(x-9*u,y-25*u),(x+9*u,y-25*u),(x+11*u,y-9*u),(x-7*u,y-8*u)]; L.isi(p,(.90,.84,.68,.97)); L.garis(p+p[:1],1.,.8,j=.3)
def langit(L,S,A,B):
    for x,y,u in A: awan(L,L.w*x,L.h*y,u*S)
    for x,y,u in B: burung(L,L.w*x,L.h*y,u*S*1.1)
    L.tinta()
def bukit_kuil(w,h,nm,sd):
    L,z,q=alas(w,h,sd,(36,74,100)); S=w/470; laut(L,z,h*.585,h*.74); lereng(L,z,h*.575,h*.022,(160,158,146),2.9); L.tinta(); laut(L,z,h*.612,h*.76)
    X=np.linspace(0,1,50); p=[(z,h*.80)]+[(z+(w*.66-z)*a,h*(.672-.130*float(np.interp(a,[0,.12,.26,.36,.70,.80,.93,1],[0,.25,.72,1,1,.74,.24,0])))) for a in X]+[(w*.66,h*.80)]; klip(L,z); L.poli(p); L.cat((178,166,112),bl=.7); L.garis(p[1:-1],1.25,.85,j=.7)
    for _ in range(26): a=q.uniform(.1,.9); x=z+(w*.58-z)*a; y=q.uniform(h*.63,h*.72); L.garis([(x,y),(x+5*S,y+6*S)],.9,.45,j=.3)
    kuil(L,w*.335,h*.548,1.45*S); lepas(L); L.tinta(); f=lereng(L,z,h*.735,h*.020,(168,168,104),1.4); L.tinta(); klip(L,z)
    for a,u in((.07,.8),(.17,.95),(.46,.85),(.60,.9),(.74,.95),(.93,.9)): zaitun(L,a*w,f(a*w)+8*S,u*S)
    for a,u in((.27,1.),(.305,.85),(.84,1.05)): sipres(L,a*w,f(a*w)+7*S,u*S)
    lepas(L); L.tinta(); lereng(L,z,h*.862,h*.012,(184,170,104),3.3); L.tinta(); klip(L,z); zaitun(L,w*.10,h*.905,2.0*S); zaitun(L,w*.915,h*.90,1.75*S); lepas(L); rumput(L,z,h*.885,int(w*h/6400)); L.tinta()
    langit(L,S,((.20,.12,1.2),(.78,.10,1.1),(.62,.24,.9),(.10,.31,.8)),((.80,.33,1.),(.86,.31,.8),(.74,.35,.7))); tepi(L,z,EMS,ketupat); L.simpan(nm)
def teluk(w,h,nm,sd):
    L,z,q=alas(w,h,sd,(96,44,40)); S=w/470; laut(L,z,h*.57,h*.80); lereng(L,z,h*.560,h*.020,(156,154,146),.6); L.tinta(); laut(L,z,h*.598,h*.80,(104,150,162)); klip(L,z)
    p=[(w*.40,h*.70)]+[(w*(.40+.62*a),h*(.70-.085*math.sin(min(a*1.6,1)*math.pi/2)**.9)) for a in np.linspace(0,1,40)]+[(w,h*.72),(w*.55,h*.725)]; L.poli(p); L.cat((180,164,116),bl=.6); L.garis(p[1:-2],1.2,.85,j=.6); benteng(L,w*.765,h*.642,1.25*S); kapal(L,w*.25,h*.675,1.35*S); kapal(L,w*.12,h*.628,.75*S); lepas(L); L.tinta()
    f=lereng(L,z,h*.775,h*.020,(166,162,100),2.2); L.tinta(); klip(L,z)
    for a,u in((.06,1.),(.33,.9),(.55,.95),(.80,1.),(.94,.9)): zaitun(L,a*w,f(a*w)+8*S,u*S)
    for a,u in((.17,1.1),(.205,.9),(.68,1.)): sipres(L,a*w,f(a*w)+7*S,u*S)
    lepas(L); L.tinta(); lereng(L,z,h*.872,h*.012,(184,166,104),.9); L.tinta(); klip(L,z); sipres(L,w*.085,h*.91,2.1*S); zaitun(L,w*.91,h*.905,1.9*S); lepas(L); rumput(L,z,h*.89,int(w*h/6400)); L.tinta()
    langit(L,S,((.22,.11,1.2),(.74,.09,1.2),(.58,.22,.9),(.90,.28,.8)),((.18,.34,1.),(.24,.32,.8),(.13,.36,.7))); tepi(L,z,EMS,silang); L.simpan(nm)
_s=Lembar.simpan
def simpan(s,nm,q=82): I=s.I+np.random.default_rng(1).normal(0,1.2,(s.h*K,s.w*K,1)); Image.fromarray(np.clip(I,0,255).astype(np.uint8)).save(keluar/f'background_{nm}.webp',quality=q,method=6)
Lembar.simpan=simpan
for fungsi,nm,sd in((bukit_kuil,'greece',311),(teluk,'aegean',321)): fungsi(470,590,nm,sd); fungsi(350,350,nm+'_mobile',sd+1)
