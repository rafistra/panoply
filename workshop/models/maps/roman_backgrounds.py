# Latar zirah Romawi: saluran air di perbukitan Italia, gelanggang gladiator, benteng perbatasan di tepi hutan, dan jalan bertiang di kota gurun Suriah.
# PAKAI: python3 workshop/models/run.py workshop/models/maps/roman_backgrounds.py <folder>
import sys
from pathlib import Path
exec(compile((Path(__file__).resolve().parent/'greek_backgrounds.py').read_text().split('for fungsi,nm,sd in')[0],'greek_backgrounds.py','exec'))
BATU=(.86,.78,.62,.98)
def busur(x,y,a,t):      # lubang lengkung: kaki di (x,y), setengah lebar a, tinggi sampai awal lengkung t
    return [(x-a,y),(x-a,y-t)]+[(x-a*math.cos(k),y-t-a*math.sin(k)) for k in np.linspace(0,math.pi,11)]+[(x+a,y)]
def pinus(L,x,y,u,wr=(.31,.42,.27)):      # pinus payung: batang tinggi, tajuk mendatar
    L.garis([(x,y),(x+1.2*u,y-20*u),(x-.4*u,y-44*u)],3.*u,.92,(.40,.27,.18),j=.25)
    for a in((-13,-50),(12,-51),(-5,-52)): L.garis([(x-.2*u,y-38*u),(x+a[0]*.5*u,y-45*u),(x+a[0]*u,y+a[1]*u)],1.5*u,.9,(.40,.27,.18),j=.2)
    for cx,cy,r in((-15,-52,10),(15,-52,10),(0,-56,14),(-8,-55,10),(8,-55,10)):
        p=[(x+(cx+math.cos(t)*r*(1+.07*math.sin(t*7+cx)))*u,y+(cy+math.sin(t)*r*(.52 if math.sin(t)<0 else .30)*(1+.08*math.sin(t*5)))*u) for t in np.linspace(0,6.28,34)]; L.isi(p,(*wr,.96)); L.garis(p,.95,.72,j=.3)
    for _ in range(22): cx,cy=x+L.q.normal(0,12)*u,y+L.q.uniform(-62,-50)*u; L.garis([(cx,cy),(cx+1.8*u,cy-1.4*u)],.8,.5,(.18,.27,.15),j=.1)
def akuaduk(L,z,y,u,n,x0):      # saluran air dua tingkat
    d=15*u; x1=x0+n*d; isi=lambda a,b,c,e:[(a,b),(c,b),(c,e),(a,e)]
    p=isi(x0,y,x1,y-49*u); L.isi(p,BATU)
    for i in range(n):
        c=x0+(i+.5)*d; b=busur(c,y,5.0*u,15*u); L.isi(b,(*[v/255 for v in LANGIT],.98)); L.garis(b,1.,.85,j=.15); b=busur(c,y-25.5*u,5.0*u,10*u); L.isi(b,(*[v/255 for v in LANGIT],.98)); L.garis(b,1.,.85,j=.15)
        for yy in(5,10,15,30,35): L.garis([(c+5.2*u,y-yy*u),(c+9.6*u,y-yy*u)],.7,.38,j=.08)
    for yy,w in((23.,1.1),(25.3,1.1),(43.5,1.1),(46,1.),(49,1.3)): L.garis([(x0,y-yy*u),(x1,y-yy*u)],w,.85,j=.25)
    L.garis([(x0,y),(x0,y-49*u)],1.1,.85,j=.2); L.garis([(x1,y),(x1,y-49*u)],1.1,.85,j=.2)
def italia(w,h,nm,sd):
    L,z,q=alas(w,h,sd,(104,34,32)); S=w/470; lereng(L,z,h*.555,h*.050,(154,166,152),.9); lereng(L,z,h*.615,h*.030,(170,176,128),2.3); L.tinta(); klip(L,z); n=int((w-2*z)/(15*1.45*S))+2; akuaduk(L,z,h*.730,1.45*S,n,z-6*S); lepas(L); L.tinta()
    f=lereng(L,z,h*.725,h*.016,(176,170,104),1.2); L.tinta(); klip(L,z)
    for a,u in((.20,.95),(.27,.8),(.62,.9),(.90,1.)): sipres(L,a*w,f(a*w)+8*S,u*S)
    for a,u in((.10,.95),(.46,.85),(.77,1.)): pinus(L,a*w,f(a*w)+10*S,u*S)
    lepas(L); L.tinta(); lereng(L,z,h*.862,h*.012,(188,170,106),3.1); L.tinta(); klip(L,z); pinus(L,w*.925,h*.91,1.9*S); zaitun(L,w*.10,h*.91,1.8*S); lepas(L); rumput(L,z,h*.885,int(w*h/6400)); L.tinta()
    langit(L,S,((.20,.12,1.2),(.78,.10,1.1),(.60,.23,.9)),((.30,.36,1.),(.36,.34,.8),(.25,.38,.7))); tepi(L,z,EMS,ketupat); L.simpan(nm)
def gelanggang(w,h,nm,sd):      # pasir, tembok rendah, tiga tingkat lengkung, dan tiang berpanji
    L,z,q=alas(w,h,sd,(92,40,34)); S=w/470; X=np.linspace(z,w-z,61); c=(z+w-z)/2; lk=lambda y,a:y-a*(1-((X-w/2)/(w/2-z))**2)
    klip(L,z); ys=[h*.700,h*.590,h*.490,h*.395]; am=[h*.030,h*.022,h*.012,0.]
    for k in range(3):
        b0=lk(ys[k],-am[k]); b1=lk(ys[k+1],-am[k+1]); p=list(zip(X,b0))+list(zip(X[::-1],b1[::-1])); L.isi(p,(.85-.03*k,.76-.03*k,.59-.02*k,.98))
        n=15; W_=(w-2*z)/n
        for i in range(n):
            x=z+(i+.5)*W_; yb=float(np.interp(x,X,b0)); yt=float(np.interp(x,X,b1)); t=(yb-yt); a=W_*.30; b=busur(x,yb-t*.13,a,t*.42); L.isi(b,(.34,.25,.17,.88)); L.garis(b,1.,.85,j=.15)
            x2=z+i*W_; L.garis([(x2,yb-t*.06),(x2,yt+t*.10)],1.5*S,.55,j=.1)
            if k<2:
                for m in(-.35,.35): L.isi(lingk(x+m*a,yb-t*.13-t*.16,2.5*S,10),(.66,.44,.30,.95)); L.isi([(x+m*a-3.4*S,yb-t*.13),(x+m*a-2.2*S,yb-t*.13-t*.11),(x+m*a+2.2*S,yb-t*.13-t*.11),(x+m*a+3.4*S,yb-t*.13)],((.60,.24,.18,.92) if (i+k+(m>0))%3 else (.36,.44,.52,.92)))
        L.garis(list(zip(X,b1)),1.5,.88,j=.25); L.garis(list(zip(X,b1+3.4*S)),.9,.6,j=.2)
    y0=lk(ys[0],-am[0]); p=list(zip(X,y0+h*.052))+list(zip(X[::-1],y0[::-1])); L.isi(p,(.56,.24,.19,.98)); L.garis(list(zip(X,y0)),1.6,.9,j=.25); L.garis(list(zip(X,y0+5*S)),1.,.7,(.88,.74,.44),j=.2); L.garis(list(zip(X,y0+h*.052)),1.5,.9,j=.25)
    gx=w*.5; gy=float(np.interp(gx,X,y0))+h*.052; b=busur(gx,gy,15*S,13*S); L.isi(b,(.20,.14,.10,.98)); L.garis(b,1.3,.9,j=.1); [L.garis([(gx+k*5*S,gy),(gx+k*5*S,gy-26*S+abs(k)*3*S)],1.1,.8,(.52,.44,.34),j=.05) for k in(-2,-1,0,1,2)]; [L.garis([(gx-14*S,gy-t*S),(gx+14*S,gy-t*S)],1.,.7,(.52,.44,.34),j=.05) for t in(7,15)]
    L.tinta()
    for i in range(9):      # tiang berpanji di puncak
        x=z+(i+.5)*(w-2*z)/9; L.garis([(x,h*.395),(x,h*.300)],1.8*S,.9,(.38,.26,.17),j=.1)
    for i in range(9): x=z+(i+.5)*(w-2*z)/9; s=1 if i<4 else -1; p=[(x,h*.301),(x+15*S,h*.308),(x,h*.317)]; L.isi(p,(.66,.28,.20,.95)); L.garis(p+p[:1],.9,.8,j=.15)
    lepas(L); L.tinta(); yl=float(y0[30])+h*.052; L.poli(list(zip(X,y0+h*.052))+[(w-z,h-z),(z,h-z)]); L.cat((214,186,128),bl=.7)
    for _ in range(int(w*h/2600)): x=q.uniform(z+6,w-z-14); y=q.uniform(yl+h*.03,h-z-5); L.garis([(x,y),(x+q.uniform(4,11),y+q.uniform(-.8,.8))],.9,.35,j=.15)
    L.tinta(); langit(L,S,((.22,.10,1.2),(.76,.12,1.1)),((.52,.19,1.),(.58,.17,.8),(.47,.21,.7))); tepi(L,z,EMS,silang); L.simpan(nm)
def menara(L,x,y,u):      # menara jaga kayu beratap dengan obor
    KY=(.50,.35,.22,.97); k=lambda a,b,c,d:[(x+a*u,y-b*u),(x+c*u,y-b*u),(x+c*u,y-d*u),(x+a*u,y-d*u)]
    p=k(-9,0,9,20); L.isi(p,(.80,.72,.56,.98)); L.garis(p+p[:1],1.1,.88,j=.15); [L.garis([(x+q_*u,y-r*u),(x+(q_+4.4)*u,y-r*u)],.7,.4,j=.1) for q_,r in((-7,4),(1,6),(-4,9),(3,12),(-8,14),(-1,16))]
    p=k(-9,20,9,33); L.isi(p,KY); L.garis(p+p[:1],1.,.86,j=.15); [L.garis([(x+a*u,y-20*u),(x+a*u,y-33*u)],.8,.6,j=.1) for a in(-5.4,-1.8,1.8,5.4)]; p=k(-2.2,24,2.2,30); L.isi(p,(.20,.14,.09,.95))
    p=k(-13,32,13,34); L.isi(p,KY); L.garis(p+p[:1],1.,.86,j=.15)
    for a in(-12,-6,0,6,12): L.garis([(x+a*u,y-34*u),(x+a*u,y-40*u)],1.1,.85,(.35,.24,.15),j=.05)
    for s in(1,-1): L.garis([(x-s*12*u,y-34*u),(x-s*6*u,y-40*u),(x,y-34*u),(x+s*6*u,y-40*u)],.9,.7,(.35,.24,.15),j=.05)
    L.garis([(x-12*u,y-40*u),(x+12*u,y-40*u)],1.2,.85,(.35,.24,.15),j=.05); p=[(x-11*u,y-42*u),(x+11*u,y-42*u),(x,y-54*u)]; L.isi(p,(.64,.34,.23,.97)); L.garis(p+p[:1],1.1,.9,j=.15); [L.garis([(x+a*u,y-40*u),(x+a*u,y-43*u)],1.1,.85,(.35,.24,.15),j=.05) for a in(-9,9)]
    L.garis([(x+11*u,y-36*u),(x+22*u,y-41*u)],1.3,.9,(.35,.24,.15),j=.05); L.isi([(x+20*u,y-41*u),(x+21*u,y-48*u),(x+23.5*u,y-52*u),(x+25*u,y-46*u),(x+24*u,y-41*u)],(.88,.48,.18,.95))
def pagar(L,z,f,u,d):      # pagar kayu runcing mengikuti tanah
    x=z+2
    while x<L.w-z-2: y=f(x); t=(15+L.q.uniform(-1.2,1.2))*u; p=[(x,y+4*u),(x,y-t),(x+d*.5,y-t-4*u),(x+d,y-t),(x+d,y+4*u)]; L.isi(p,(.56,.40,.25,.98)); L.garis(p,.9,.82,j=.12); x+=d
    X=np.linspace(z,L.w-z,50); L.garis([(a,f(a)-7*u) for a in X],1.4*u,.8,(.36,.24,.15),j=.2)
def perbatasan(w,h,nm,sd):
    L,z,q=alas(w,h,sd,(38,66,58)); S=w/470; lereng(L,z,h*.540,h*.045,(150,164,160),1.9); f0=lereng(L,z,h*.610,h*.030,(130,150,120),.4); L.tinta(); klip(L,z)
    for i in range(30): x=z+(i+.5+q.uniform(-.3,.3))*(w-2*z)/30; cemara(L,x,f0(x)+6*S,q.uniform(.55,.75)*S,(.33,.45,.36))
    lepas(L); L.tinta(); f=lereng(L,z,h*.705,h*.018,(166,170,108),2.6); L.tinta(); klip(L,z); menara(L,w*.24,f(w*.24)+5*S,1.55*S); menara(L,w*.86,f(w*.86)+3*S,.95*S); lepas(L); L.tinta(); klip(L,z); pagar(L,z,lambda x:f(x)+13*S,1.25*S,6.4*S); lepas(L); L.tinta()
    g=lereng(L,z,h*.800,h*.012,(176,172,106),.8); L.tinta(); klip(L,z)
    for a,u in((.55,1.1),(.66,.95),(.44,.8)): birk(L,a*w,g(a*w)+10*S,u*S)
    cemara(L,w*.085,h*.915,2.2*S); cemara(L,w*.925,h*.92,2.4*S); lepas(L); rumput(L,z,h*.86,int(w*h/5200)); L.tinta()
    langit(L,S,((.22,.11,1.3),(.72,.10,1.2),(.55,.23,1.),(.90,.27,.8)),((.60,.36,1.),(.66,.34,.8),(.55,.38,.7))); tepi(L,z,EMS,ketupat); L.simpan(nm)
def palem(L,x,y,u):
    a=[(x,y),(x+2*u,y-18*u),(x+1*u,y-38*u)]; L.garis(a,3.4*u,.92,(.46,.33,.21),j=.2); [L.garis([(x-1.2*u+k*.1*u,y-(4+k*4)*u),(x+3*u,y-(5+k*4)*u)],.8,.5,j=.1) for k in range(8)]
    for t in(-1.25,-.85,-.45,-.1,.25,.6,1.,1.35):
        e=np.linspace(0,1,9); p=[(x+1*u+math.sin(t)*20*k*u,y-38*u-math.cos(t)*12*k*u+13*k*k*u) for k in e]; L.garis(p,1.5*u,.9,(.30,.40,.22),j=.15)
        for (px,py),k in list(zip(p,e))[2:]: L.garis([(px,py),(px-2.2*u,py+5.4*u*(1.15-k*.6))],.9,.75,(.33,.44,.24),j=.1); L.garis([(px,py),(px+2.2*u,py+5.4*u*(1.15-k*.6))],.9,.75,(.33,.44,.24),j=.1)
def gurun(w,h,nm,sd):
    L,z,q=alas(w,h,sd,(112,60,32)); S=w/470; lereng(L,z,h*.560,h*.050,(196,168,128),.5); lereng(L,z,h*.630,h*.022,(208,176,122),2.1); L.tinta(); klip(L,z); yb=h*.745; u=1.5*S
    d=17*u; x=z-4*S; n=int((w-2*z)/d)+2; BT=(.90,.80,.60,.98); gap=(int(n*.42),int(n*.42)+1)
    for i in range(n):
        c=x+i*d; t=52 if i not in gap else 0
        if i in gap: continue
        p=[(c-3.0*u,yb),(c+3.0*u,yb),(c+2.5*u,yb-44*u),(c-2.5*u,yb-44*u)]; L.isi(p,BT); L.garis(p+p[:1],1.,.86,j=.12); p=[(c-4.2*u,yb),(c+4.2*u,yb),(c+4.2*u,yb-3*u),(c-4.2*u,yb-3*u)]; L.isi(p,BT); L.garis(p+p[:1],.9,.8,j=.1)
        p=[(c-2.5*u,yb-44*u),(c-4.6*u,yb-50*u),(c+4.6*u,yb-50*u),(c+2.5*u,yb-44*u)]; L.isi(p,BT); L.garis(p+p[:1],1.,.85,j=.1); [L.garis([(c+a*u,yb-44.5*u),(c+a*1.5*u,yb-48.5*u)],.8,.6,j=.05) for a in(-1.6,0,1.6)]; p=[(c+2.7*u,yb-20*u),(c+6.2*u,yb-20*u),(c+5.4*u,yb-23*u),(c+2.7*u,yb-23*u)]; L.isi(p,BT); L.garis(p+p[:1],.8,.8,j=.05); [L.garis([(c+a*u,yb-5*u),(c+a*.9*u,yb-43*u)],.7,.3,j=.05) for a in(-1,1)]
    for a,b in((0,gap[0]-1),(gap[1]+1,n-1)): p=[(x+a*d-5*u,yb-50*u),(x+b*d+5*u,yb-50*u),(x+b*d+5*u,yb-58*u),(x+a*d-5*u,yb-58*u)]; L.isi(p,BT); L.garis(p+p[:1],1.15,.88,j=.15); L.garis([(x+a*d-5*u,yb-53*u),(x+b*d+5*u,yb-53*u)],.8,.6,j=.15)
    xa,xb=x+(gap[0]-1)*d,x+(gap[1]+1)*d; c=(xa+xb)/2; r=(xb-xa)/2; o=[(c-r*1.10*math.cos(k),yb-50*u-r*.86*math.sin(k)) for k in np.linspace(0,math.pi,25)]; i_=[(c-r*.80*math.cos(k),yb-50*u-r*.60*math.sin(k)) for k in np.linspace(0,math.pi,25)]; L.isi(o+i_[::-1],BT); L.garis(o,1.2,.88,j=.12); L.garis(i_,1.1,.85,j=.12); [L.garis([o[k],i_[k]],.8,.55,j=.05) for k in range(2,24,3)]
    lepas(L); L.tinta(); f=lereng(L,z,h*.742,h*.010,(214,182,122),1.); L.tinta(); klip(L,z)
    for a,s in((.13,.95),(.19,.75),(.79,.9),(.70,.7)): palem(L,a*w,f(a*w)+10*S,s*S)
    lepas(L); L.tinta(); lereng(L,z,h*.868,h*.012,(206,170,110),2.9); L.tinta(); klip(L,z); palem(L,w*.095,h*.925,1.9*S); palem(L,w*.915,h*.93,2.1*S); lepas(L); rumput(L,z,h*.89,int(w*h/11000),(.44,.38,.18)); L.tinta()
    langit(L,S,((.24,.12,1.1),(.76,.10,1.)),((.44,.20,1.),(.50,.18,.8),(.39,.22,.7))); tepi(L,z,EMS,silang); L.simpan(nm)
for fungsi,nm,sd in((italia,'italy',411),(gelanggang,'arena',421),(perbatasan,'frontier',431),(gurun,'syria',441)): fungsi(470,590,nm,sd); fungsi(350,350,nm+'_mobile',sd+1)
