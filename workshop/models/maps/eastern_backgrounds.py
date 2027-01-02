# Latar zirah Eropa Timur dan Kaukasus: padang rumput, hutan, dan pegunungan, dengan tinta dan cat yang sama seperti latar lain.
# PAKAI: python3 workshop/models/run.py workshop/models/maps/eastern_backgrounds.py <folder>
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
def padang(w,h,nm,sd):      # stepa: dataran bergelombang, gundukan makam (kurgan), rumput bulu
    L,z,q=alas(w,h,sd,(128,52,38)); S=w/470; lereng(L,z,h*.61,h*.012,(158,160,138),.5); f=lereng(L,z,h*.665,h*.016,(172,164,108),2.2); L.tinta()
    for cx,r,t in((.24,.17,.078),(.72,.12,.052),(.90,.07,.030)): X=np.linspace(-1,1,40); y=f(cx*w)+h*.014; p=[(cx*w+a*r*w,y-t*h*(math.cos(a*math.pi)+1)/2) for a in X]; klip(L,z); L.poli(p); L.cat((160,156,98),bl=.6); lepas(L); L.garis([c for c in p if z<c[0]<w-z],1.1,.8,j=.5)
    L.tinta(); lereng(L,z,h*.735,h*.018,(190,172,102),4.1); L.tinta()
    a=lentur([(w*.60,h*.765),(w*.50,h*.785),(w*.70,h*.805),(w*.44,h*.838),(w*.55,h*.872)]); b=lentur([(w*.70,h*.872),(w*.60,h*.838),(w*.82,h*.805),(w*.55,h*.785),(w*.615,h*.765)]); sp=L.rapat(a+b,4,True); L.poli(sp); L.cat((120,160,158)); L.garis(sp,1.,.75,j=.5); L.tinta()
    lereng(L,z,h*.865,h*.010,(176,160,84),1.1); rumput(L,z,h*.885,int(w*h/5200),bulu=True); L.tinta()
    for x,y,u in((.20,.13,1.3),(.78,.10,1.1),(.64,.25,.9),(.12,.33,.9),(.90,.36,.8)): awan(L,w*x,h*y,u*S)
    for x,y,u in((.80,.215,1.),(.86,.195,.8),(.75,.19,.7)): burung(L,w*x,h*y,u*S*1.1)
    L.tinta(); tepi(L,z,EMS,ketupat); L.simpan(nm)
def hutan(w,h,nm,sd):       # hutan cemara dan birk di tepi sungai
    L,z,q=alas(w,h,sd,(44,70,62)); S=w/470; f=lereng(L,z,h*.57,h*.020,(142,156,138),.9); L.tinta()
    klip(L,z); [cemara(L,x,f(x)+3*S,.52*S*q.uniform(.8,1.2),(.45,.53,.44)) for x in np.arange(z+4,w-z,10.5*S)]; lepas(L); L.tinta()
    f=lereng(L,z,h*.665,h*.016,(128,146,98),3.); L.tinta(); klip(L,z); [cemara(L,x,f(x)+4*S,.85*S*q.uniform(.85,1.2),(.33,.44,.32)) for x in np.r_[np.arange(z+6,w*.38,17*S),np.arange(w*.66,w-z,17*S)]]; lepas(L); L.tinta()
    a=lentur([(w*.50,h*.675),(w*.42,h*.705),(w*.60,h*.745),(w*.32,h*.80),(w*.30,h*.875)]); b=lentur([(w*.66,h*.875),(w*.60,h*.80),(w*.76,h*.745),(w*.50,h*.705),(w*.53,h*.675)]); sp=L.rapat(a+b,4,True); L.poli(sp); L.cat((112,152,156)); L.garis(sp,1.1,.8,j=.6)
    for _ in range(int(16*S)+4): y=q.uniform(h*.76,h*.855); x=w*.50+q.uniform(-.09,.07)*w; L.garis([(x-7*S,y),(x-2*S,y-2*S),(x+3*S,y),(x+8*S,y-1.5*S)],.9,.6,(.20,.36,.42),j=.2)
    L.tinta(); bukit(L,z,h*.862,4,sd+1,(112,130,72)); klip(L,z)
    for x,y,u in((.085,.885,1.9),(.20,.872,1.35),(.93,.89,1.8)): cemara(L,w*x,h*y,u*S)
    birk(L,w*.805,h*.885,1.55*S); lepas(L); L.tinta()
    for x,y,u in((.22,.12,1.2),(.76,.09,1.1),(.60,.24,.9),(.10,.30,.8)): awan(L,w*x,h*y,u*S)
    L.tinta(); tepi(L,z,EMS,silang); L.simpan(nm)
def gunung(w,h,nm,sd):      # puncak bersalju, lereng batu, cemara
    L,z,q=alas(w,h,sd,(58,66,92)); S=w/470
    def puncak(T,wr,salju):
        P=[(a*w,b*h) for a,b in T]; r=[P[0]]
        for (a,b),(c,d) in zip(P[:-1],P[1:]):
            for t in(.33,.66): r.append((a+(c-a)*t+q.normal(0,2.2)*S,b+(d-b)*t+q.normal(0,3)*S))
            r.append((c,d))
        klip(L,z); L.poli(r+[(w,h*.9),(0,h*.9)]); L.cat(wr,bl=.7)
        for k in range(1,len(P)-1):
            x,y=P[k]
            if y<P[k-1][1] and y<P[k+1][1]:
                if salju:
                    t=salju; (a,b),(c,d)=P[k-1],P[k+1]; l=(x+(a-x)*t,y+(b-y)*t); m=(x+(c-x)*t,y+(d-y)*t); n=7; g=[(l[0]+(m[0]-l[0])*i/n,l[1]+(m[1]-l[1])*i/n+(9 if i%2 else -3)*S) for i in range(n+1)]; L.isi([(x,y)]+[m]+g[::-1][1:-1]+[l],(.94,.92,.85,.97)); L.garis([m]+g[::-1][1:-1]+[l],.8,.55,j=.3)
                L.garis([(x,y),(x+5*S,y+26*S),(x-2*S,y+50*S),(x+9*S,y+84*S)],1.,.6,j=.6)
                for i in range(5): u=q.uniform(.25,.8); xx=x+(P[k+1][0]-x)*u*.55; yy=y+(P[k+1][1]-y)*u*.8+14*S; L.garis([(xx,yy),(xx+6*S,yy+13*S)],.9,.5,j=.3)
        L.garis(r,1.3,.88,j=.5); lepas(L); L.tinta()
    puncak(((-.02,.53),(.16,.385),(.27,.47),(.45,.30),(.60,.455),(.74,.36),(1.02,.54)),(150,152,150),.34)
    puncak(((-.02,.60),(.10,.53),(.25,.60),(.36,.535),(.55,.625),(.80,.50),(1.02,.60)),(138,134,118),.16)
    f=lereng(L,z,h*.665,h*.030,(126,138,92),2.); L.tinta(); klip(L,z); [cemara(L,x,f(x)+4*S,.70*S*q.uniform(.8,1.2),(.33,.43,.32)) for x in np.r_[np.arange(z+4,w*.44,15*S),np.arange(w*.70,w-z,15*S)]]; lepas(L); L.tinta()
    lereng(L,z,h*.765,h*.022,(146,146,88),4.6); L.tinta()
    for _ in range(int(9*S)+4):
        x,y,u=q.uniform(z+20,w-z-20),q.uniform(h*.80,h*.85),q.uniform(5,11)*S; p=[(x-u,y),(x-u*.7,y-u*.7),(x+u*.1,y-u*.95),(x+u*.8,y-u*.5),(x+u,y)]; L.isi(p,(.62,.59,.52,.96)); L.garis(p+p[:1],1.,.85,j=.3); L.garis([(x,y-u*.9),(x+u*.15,y-u*.3)],.8,.5,j=.2)
    L.tinta(); bukit(L,z,h*.868,4,sd+1,(128,132,72)); klip(L,z)
    for x,y,u in((.075,.89,1.7),(.94,.888,1.9),(.84,.876,1.2)): cemara(L,w*x,h*y,u*S)
    lepas(L); L.tinta()
    for x,y,u in((.18,.14,1.2),(.80,.11,1.1),(.60,.21,.8)): awan(L,w*x,h*y,u*S)
    for x,y,u in((.30,.235,1.1),(.245,.215,.8)): burung(L,w*x,h*y,u*S*1.1)
    L.tinta(); tepi(L,z,EMS,titik); L.simpan(nm)
_s=Lembar.simpan
def simpan(s,nm,q=82): I=s.I+np.random.default_rng(1).normal(0,1.2,(s.h*K,s.w*K,1)); Image.fromarray(np.clip(I,0,255).astype(np.uint8)).save(keluar/f'background_{nm}.webp',quality=q,method=6)
Lembar.simpan=simpan
for fungsi,nm,sd in((padang,'steppe',211),(hutan,'forest',221),(gunung,'mountains',231)): fungsi(470,590,nm,sd); fungsi(350,350,nm+'_mobile',sd+1)
