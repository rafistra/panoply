# Latar zirah Afrika: gurun, sabana, lembah Nil, hutan hujan, dan dataran tinggi, dengan tinta dan cat yang sama seperti latar lain.
# PAKAI: python3 workshop/models/run.py workshop/models/maps/africa_backgrounds.py <folder>
import sys
from pathlib import Path
_M=Path(__file__).resolve().parent; _t=(_M/'eastern_backgrounds.py').read_text(); _a,_b=_t.split('def padang(')[0],_t.split('_s=Lembar.simpan')[1].split('for fungsi,nm,sd')[0]; exec(_a+'\n_s=Lembar.simpan'+_b)
keluar.mkdir(parents=True,exist_ok=True)
def kurma(L,x,y,u,miring=.10,n=11,wr=(.33,.42,.24)):      # pohon kurma
    q=L.q; T=lentur([(x,y),(x+miring*30*u,y-34*u),(x+miring*62*u,y-70*u)]); L.garis(T,5.2*u,.95,(.45,.33,.20),j=.2); L.garis([(a-2.6*u,b) for a,b in T],.9,.85,j=.2); L.garis([(a+2.6*u,b) for a,b in T],.9,.85,j=.2)
    for k in range(3,len(T)-2,2): a,b=T[k]; L.garis([(a-2.4*u,b-1*u),(a,b+.8*u),(a+2.4*u,b-1*u)],.8,.6,j=.1)
    cx,cy=T[-1]
    for k in range(n):
        a=math.pi*(1.16-1.32*k/(n-1))+q.normal(0,.05); r=(30+4*math.sin(k*2.1))*u; p=[(cx+math.cos(a)*r*t,cy-math.sin(a)*r*t*.85+13*u*t*t*(1.3 if abs(math.cos(a))>.5 else .8)) for t in np.linspace(0,1,9)]
        d=[(-(p[i+1][1]-p[i][1]),p[i+1][0]-p[i][0]) for i in range(8)]+[(0,0)]; w=[4.4*u*math.sin(math.pi*min(1,.12+t*.88))**.7 for t in np.linspace(0,1,9)]; N=[math.hypot(*v) or 1 for v in d]
        A=[(c[0]+v[0]/m*s,c[1]+v[1]/m*s) for c,v,m,s in zip(p,d,N,w)]; B=[(c[0]-v[0]/m*s,c[1]-v[1]/m*s) for c,v,m,s in zip(p,d,N,w)]; L.isi(A+B[::-1],(*wr,.96)); L.garis(A,.8,.8,j=.2); L.garis(B,.8,.8,j=.2); L.garis(p,.7,.6,j=.1)
    for k in(-1,1): L.isi(lingk(cx+k*4.2*u,cy+5.5*u,3.6*u,12),(.62,.36,.16,.95)); L.garis(lingk(cx+k*4.2*u,cy+5.5*u,3.6*u,12),.7,.8,j=.1)
def akasia(L,x,y,u,wr=(.44,.50,.25)):      # akasia bertajuk datar
    q=L.q; c=(.38,.28,.19)
    L.garis([(x,y),(x+1.5*u,y-16*u),(x-1*u,y-30*u)],4.4*u,.95,c,j=.3)
    for a,b in((-26,-44),(-12,-47),(9,-48),(25,-43)): L.garis([(x-1*u,y-28*u),(x+a*.45*u,y-37*u),(x+a*u,y+b*u)],2.2*u,.92,c,j=.3)
    for cx,cy,r,h in((-20,-47,20,6),(20,-46,20,6),(0,-53,27,7.5)):
        p=[(x+(cx+math.cos(t)*r*(1+.05*math.sin(t*9)))*u,y+(cy+math.sin(t)*h*(1+.14*math.sin(t*8)))*u) for t in np.linspace(0,6.2832,44)]; L.isi(p,(*wr,.97)); L.garis(p,1.,.85,j=.3)
    for _ in range(34): a,b=q.uniform(-36,36),q.uniform(-58,-44); L.garis([(x+a*u,y+b*u),(x+(a+2.4)*u,y+(b-.8)*u)],.8,.5,(.24,.30,.14),j=.1)
def gumuk(L,z,P,wr,gelap):      # gumuk pasir: punggung melengkung dengan satu sisi teduh
    w,h=L.w,L.h; p=lentur([(a*w,b*h) for a,b in P]); klip(L,z); L.poli(p+[(w,h),(0,h)]); L.cat(wr,bl=.5); L.garis(p,1.2,.85,j=.5)
    k=min(range(len(p)),key=lambda i:p[i][1]); c=p[k]; s=lentur([c,(c[0]+.03*w,c[1]+.045*h),(c[0]-.02*w,c[1]+.09*h),(c[0]+.05*w,c[1]+.16*h)]); L.isi([q for q in p[k:] if q[0]<c[0]+.42*w]+[(c[0]+.42*w,c[1]+.17*h)]+s[::-1],(*gelap,.34)); L.garis(s,1.,.6,j=.4)
    for i in range(3): L.garis([(c[0]-(.10+.06*i)*w,c[1]+(.07+.025*i)*h),(c[0]-(.05+.05*i)*w,c[1]+(.062+.027*i)*h),(c[0]+(.00-.05*i)*w,c[1]+(.078+.026*i)*h)],.8,.45,(.45,.30,.16),j=.3)
    lepas(L); L.tinta()
def langit(L,A,B=()):
    S=L.w/470; [awan(L,L.w*x,L.h*y,u*S) for x,y,u in A]; [burung(L,L.w*x,L.h*y,u*S*1.1) for x,y,u in B]; L.tinta()
def gigi(L,x,y,c): L.isi([(x-4.2,y+3.2),(x,y-3.6),(x+4.2,y+3.2)],(*c,.95))
def jampasir(L,x,y,c): L.isi([(x-3.6,y-3.6),(x+3.6,y-3.6),(x-3.6,y+3.6),(x+3.6,y+3.6)],(*c,.95))
def mata(L,x,y,c): L.garis(lingk(x,y,3.3,14),1.4,.95,c,j=.1); L.isi(lingk(x,y,1.2,8),(*c,.95))
def sahara(w,h,nm,sd):
    L,z,q=alas(w,h,sd,(44,62,92)); S=w/470; lereng(L,z,h*.60,h*.010,(196,164,118),1.,.5); L.tinta()
    gumuk(L,z,((-.05,.66),(.18,.60),(.34,.535),(.50,.60),(.72,.645),(1.05,.63)),(212,178,116),(.55,.36,.18)); gumuk(L,z,((-.05,.72),(.30,.72),(.58,.67),(.74,.60),(.90,.66),(1.05,.69)),(218,184,118),(.55,.36,.18)); gumuk(L,z,((-.05,.755),(.12,.72),(.26,.745),(.55,.80),(.80,.79),(1.05,.80)),(222,190,126),(.55,.36,.18))
    p=[(w*(.50+.155*math.cos(t)),h*(.832+.020*math.sin(t))) for t in np.linspace(0,6.2832,50)]; L.poli(p); L.cat((112,156,156)); L.garis(p,1.,.8,j=.5); L.tinta()
    klip(L,z); kurma(L,w*.845,h*.868,1.28*S,-.10); kurma(L,w*.935,h*.882,1.0*S,.10); kurma(L,w*.115,h*.872,1.1*S,.12); lepas(L); L.tinta()
    lereng(L,z,h*.872,h*.007,(214,180,116),2.); 
    for _ in range(int(26*S)+6): x,y=q.uniform(z+10,w-z-22),q.uniform(h*.90,h-z-8); L.garis([(x,y),(x+6*S,y-2*S),(x+13*S,y)],.9,.5,(.45,.30,.16),j=.2)
    L.tinta(); langit(L,((.20,.13,1.1),(.72,.22,.9))); tepi(L,z,EMS,jampasir); L.simpan(nm)
def sabana(w,h,nm,sd):
    L,z,q=alas(w,h,sd,(122,58,34)); S=w/470; f=lereng(L,z,h*.60,h*.020,(160,158,140),1.4); L.tinta()
    p=[(w*x,h*y) for x,y in((.56,.625),(.60,.585),(.63,.545),(.68,.52),(.73,.525),(.77,.555),(.82,.575),(.86,.625))]; p=lentur(p,2); klip(L,z); L.poli(p); L.cat((164,138,112),bl=.7); L.garis(p,1.1,.85,j=.5); [L.garis([(w*a,h*b),(w*(a+.012),h*(b+.03)),(w*(a+.004),h*(b+.06))],.9,.5,j=.3) for a,b in((.645,.55),(.70,.535),(.755,.56))]; lepas(L); L.tinta()
    g=lereng(L,z,h*.645,h*.012,(188,170,104),3.1); L.tinta(); klip(L,z); [akasia(L,w*x,g(w*x)+5*S,u*S) for x,u in((.10,.42),(.26,.34),(.43,.38),(.60,.30),(.93,.40))]; lepas(L); L.tinta()
    lereng(L,z,h*.72,h*.012,(200,174,98),.4); rumput(L,z,h*.735,int(w*h/9000),t_=6); L.tinta(); klip(L,z); akasia(L,w*.80,h*.80,1.62*S); akasia(L,w*.17,h*.765,1.05*S); lepas(L); L.tinta()
    lereng(L,z,h*.862,h*.010,(190,158,80),2.4); rumput(L,z,h*.885,int(w*h/4600),t_=9); L.tinta(); langit(L,((.24,.12,1.2),(.78,.17,1.),(.52,.27,.8)),((.36,.22,1.),(.42,.205,.8))); tepi(L,z,EMS,gigi); L.simpan(nm)
def nil(w,h,nm,sd):
    L,z,q=alas(w,h,sd,(40,78,86)); S=w/470; klip(L,z); p=[(0,h*.575)]
    for a,b in((.06,.50),(.22,.495),(.26,.53),(.40,.525),(.44,.56),(.60,.555),(.66,.50),(.90,.49),(1.0,.52)): p.append((w*a+q.normal(0,2)*S,h*b))
    L.poli(p+[(w,h*.7),(0,h*.7)]); L.cat((206,170,120),bl=.6); L.garis(p,1.2,.85,j=.6)
    for _ in range(int(34*S)+8): x=q.uniform(z,w-z); y=np.interp(x,[c[0] for c in p],[c[1] for c in p])+q.uniform(4,22)*S; L.garis([(x,y),(x+q.uniform(-2,2)*S,y+q.uniform(8,20)*S)],.8,.45,(.42,.28,.16),j=.3)
    lepas(L); L.tinta(); lereng(L,z,h*.635,h*.006,(134,152,84),.8); L.tinta(); klip(L,z); [kurma(L,w*x,h*.645,u*S,m) for x,u,m in((.07,.50,.1),(.14,.42,-.1),(.30,.46,.08),(.50,.38,-.08),(.68,.46,.1),(.77,.52,-.12),(.95,.44,.05))]; lepas(L); L.tinta()
    a=h*.655; L.poli([(z,a),(w-z,a),(w-z,h*.84),(z,h*.84)]); L.cat((112,156,160),bl=.6); L.garis([(z,a),(w*.3,a+1.5),(w*.7,a-1),(w-z,a)],1.1,.8,j=.5)
    for _ in range(int(40*S)+8): x,y=q.uniform(z+10,w-z-30),q.uniform(h*.675,h*.825); L.garis([(x,y),(x+6*S,y-2.2*S),(x+12*S,y),(x+18*S,y-2*S)],.9,.6,(.16,.34,.40),j=.2)
    L.tinta()
    lereng(L,z,h*.838,h*.008,(142,154,78),1.7); L.tinta(); klip(L,z)
    for x0 in(.045,.085,.12,.155,.86,.90,.935,.965):      # papirus
        for k in(-1,0,1):
            x=w*x0+k*5*S; t=(46+9*math.sin(x0*90+k))*S; y=h*.875; L.garis([(x,y),(x+k*2*S,y-t*.5),(x+k*5*S,y-t)],1.3*S,.9,(.32,.42,.22),j=.2)
            for a in np.linspace(.35,2.8,9): L.garis([(x+k*5*S,y-t),(x+k*5*S+math.cos(a)*9*S,y-t-math.sin(a)*9*S)],.9,.8,(.40,.48,.22),j=.1)
    lepas(L); L.tinta(); rumput(L,z,h*.895,int(w*h/6500),(.30,.36,.16)); L.tinta(); langit(L,((.20,.14,1.1),(.76,.11,1.),(.56,.25,.8)),((.62,.36,1.),(.68,.345,.8),(.57,.35,.7))); tepi(L,z,EMS,ketupat); L.simpan(nm)
def rimba(w,h,nm,sd):
    L,z,q=alas(w,h,sd,(98,42,34)); S=w/470
    def tajuk(x,y,r,wr,batang=0):
        if batang: L.garis([(x,y+batang),(x+1.5*S,y+batang*.5),(x,y)],r*.20,.95,(.42,.32,.22),j=.4); [L.garis([(x+k*r*.12,y+batang),(x+k*r*.10+1.5*S,y+batang*.5),(x+k*r*.10,y)],.9,.8,j=.3) for k in(-1,1)]
        p=[(x+math.cos(t)*r*(1+.09*math.sin(t*9+x)),y+math.sin(t)*r*.66*(1+.10*math.sin(t*7+y))) for t in np.linspace(0,6.2832,54)]; L.isi(p,(*wr,.98)); L.garis(p,1.,.82,j=.4)
        for _ in range(7): a,b=q.uniform(-.7,.6)*r,q.uniform(-.42,.35)*r; L.garis([(x+a,y+b),(x+a+.10*r,y+b-.07*r),(x+a+.2*r,y+b)],.8,.5,(.16,.24,.12),j=.1)
    lereng(L,z,h*.55,h*.02,(150,164,142),.6); L.tinta(); klip(L,z); [tajuk(x,h*.575+q.uniform(-5,5)*S,q.uniform(17,25)*S,(.50,.58,.44)) for x in np.arange(z,w,24*S)]; [tajuk(x,h*.615+q.uniform(-5,5)*S,q.uniform(22,31)*S,(.40,.50,.33)) for x in np.arange(z,w,30*S)]
    for x,r,y in((.10,54,.47),(.90,58,.455),(.27,36,.545),(.73,38,.54)): tajuk(w*x,h*y,r*S,(.31,.43,.25),h*.26)
    lepas(L); L.tinta(); lereng(L,z,h*.70,h*.008,(112,134,76),1.2); L.tinta()
    a=lentur([(w*.47,h*.705),(w*.40,h*.735),(w*.56,h*.775),(w*.30,h*.83),(w*.26,h*.885)]); b=lentur([(w*.66,h*.885),(w*.62,h*.83),(w*.74,h*.775),(w*.49,h*.735),(w*.52,h*.705)]); sp=L.rapat(a+b,4,True); L.poli(sp); L.cat((122,150,136)); L.garis(sp,1.1,.8,j=.6); L.tinta()
    klip(L,z)
    for x,y,u in((.07,.865,1.5),(.19,.885,1.1),(.94,.87,1.5),(.82,.89,1.1)):      # pisang dan pakis di tepi
        for k in range(7): a=math.pi*(.12+.76*k/6); r=40*u*S; p=[(w*x+math.cos(a)*r*t,h*y-math.sin(a)*r*1.15*t+16*u*S*t*t) for t in np.linspace(0,1,9)]; W=[6.5*u*S*math.sin(math.pi*min(1,.08+.9*t)) for t in np.linspace(0,1,9)]; A=[(c[0]-math.sin(a)*s,c[1]-math.cos(a)*s*.6) for c,s in zip(p,W)]; B=[(c[0]+math.sin(a)*s,c[1]+math.cos(a)*s*.6) for c,s in zip(p,W)]; L.isi(A+B[::-1],(.36,.50,.24,.97)); L.garis(A,.9,.82,j=.2); L.garis(B,.9,.82,j=.2); L.garis(p,.8,.65,j=.1)
    lepas(L); L.tinta(); lereng(L,z,h*.885,h*.006,(118,132,68),2.8); rumput(L,z,h*.90,int(w*h/5600),(.24,.32,.14)); L.tinta(); langit(L,((.24,.12,1.1),(.74,.16,1.),(.50,.25,.8)),((.44,.33,1.),(.50,.315,.8))); tepi(L,z,EMS,mata); L.simpan(nm)
def dataran(w,h,nm,sd):      # gunung berpuncak datar: amba Etiopia dan pegunungan Lesotho
    L,z,q=alas(w,h,sd,(64,84,52)); S=w/470
    def meja(T,wr,jejak):
        p=[(w*a+q.normal(0,1.2)*S,h*b+q.normal(0,1)*S) for a,b in T]; klip(L,z); L.poli(p+[(w*1.1,h*.95),(-.1*w,h*.95)]); L.cat(wr,bl=.7); L.garis(p,1.25,.88,j=.5); X,Y=[c[0] for c in p],[c[1] for c in p]
        for a,b in zip(p[:-1],p[1:]):
            if abs(a[1]-b[1])<h*.02:      # tebing di bawah puncak datar
                for x in np.arange(min(a[0],b[0])+3*S,max(a[0],b[0]),7*S): y=np.interp(x,X,Y); L.garis([(x,y+2*S),(x+q.uniform(-1,1)*S,y+q.uniform(12,26)*S)],.8,.5,(.34,.24,.16),j=.3)
        for d in jejak: L.garis([(x,np.interp(x,X,Y)+d*h+3*math.sin(x/23/S)*S) for x in np.linspace(z,w-z,60)],.9,.38,(.34,.28,.16),j=.5)
        lepas(L); L.tinta()
    meja(((-.05,.50),(.05,.50),(.08,.43),(.24,.428),(.28,.50),(.42,.545),(.54,.53),(.58,.455),(.64,.45),(.67,.475),(.84,.47),(.88,.535),(1.05,.56)),(158,160,152),(.06,))
    meja(((-.05,.60),(.10,.60),(.22,.625),(.34,.60),(.38,.535),(.52,.53),(.56,.60),(.72,.64),(.82,.60),(.85,.56),(1.05,.555)),(150,148,112),(.05,.085))
    f=lereng(L,z,h*.70,h*.022,(146,156,92),2.2); L.tinta(); lereng(L,z,h*.775,h*.016,(162,160,88),4.2); L.tinta()
    for _ in range(int(11*S)+4): x,y,u=q.uniform(z+20,w-z-20),q.uniform(h*.80,h*.86),q.uniform(5,11)*S; p=[(x-u,y),(x-u*.7,y-u*.7),(x+u*.1,y-u*.95),(x+u*.8,y-u*.5),(x+u,y)]; L.isi(p,(.62,.57,.47,.96)); L.garis(p+p[:1],1.,.85,j=.3)
    klip(L,z); akasia(L,w*.90,h*.80,1.0*S,(.40,.48,.26)); akasia(L,w*.10,h*.775,.7*S,(.40,.48,.26)); lepas(L); L.tinta(); lereng(L,z,h*.875,h*.008,(150,148,74),1.); rumput(L,z,h*.895,int(w*h/5200),(.32,.34,.15)); L.tinta()
    langit(L,((.20,.13,1.2),(.78,.11,1.),(.52,.23,.8)),((.40,.33,1.),(.46,.315,.8))); tepi(L,z,EMS,silang); L.simpan(nm)
if __name__=='__main__':
    for fungsi,nm,sd in((sahara,'sahara',311),(sabana,'savanna',321),(nil,'nile',331),(rimba,'rainforest',341),(dataran,'highlands',351)): fungsi(470,590,nm,sd); fungsi(350,350,nm+'_mobile',sd+1)
