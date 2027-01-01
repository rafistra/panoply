# sisik perunggu dengan mawar tujuh titik, dan sabuk perunggu bergambar singa, banteng, dan pohon (gambar sendiri mengikuti susunan sabuk Urartu)
import cv2,numpy as np,os,sys; sys.path.insert(0,'/home/claude/zirah/bengkel/urartu'); from toolkit import tekstur_lempeng
import run; DEST=run.alih('/home/claude/zirah/page/armours/urartu'); os.makedirs(DEST,exist_ok=True); pi=np.pi
def mawar(k,u,v,c):
    rt=256/192
    for i in range(7): x,y=(.5,.60) if i==6 else (.5+.17*np.cos(i*pi/3),.60+.17/rt*np.sin(i*pi/3)); d=np.hypot(u-x,(v-y)*rt); m=np.clip((.055-d)/.02,0,1); e=np.clip((.085-d)/.02,0,1)*(1-m); k=k*(1+.30*m-.35*e)[...,None]
    return k
tekstur_lempeng(DEST,'scale',dasar=(74,126,178),logam=.86,kasar=.47,karat=.08,warna_karat=(60,82,96),gelap=.30,kilap_tepi=.8,tempaan=.35,ukur=(256,192),seed=41,lukis=mawar)
exec(compile(open('/home/claude/zirah/bengkel/ornament.py').read(),'ornament.py','exec')); DEST=run.alih('/home/claude/zirah/page/armours/urartu')
W_,H_=1024,496; PER=(184,132,74); b=Bidang(W_,H_,PER); GEL=(104,70,36); TER=(214,164,98); A=W_/H_
def singa(x,y,s,d=1):      # singa berjalan; s tinggi badan dalam pecahan tinggi bidang
    f=lambda P_:np.stack([x+d*np.asarray(P_,float)[:,0]*s/A,y-np.asarray(P_,float)[:,1]*s],1); badan=[[-.62,.62],[-.45,.72],[0,.66],[.38,.80],[.52,.98],[.74,1.0],[.92,.84],[.90,.72],[.70,.66],[.62,.50],[.46,.40],[-.30,.36],[-.52,.38],[-.66,.48]]
    kaki=[[[-.62,.56],[-.38,.44],[-.44,.20],[-.34,.02],[-.20,.02],[-.20,-.02],[-.46,-.02],[-.58,.22]],[[-.40,.46],[-.16,.42],[-.26,.20],[-.08,.02],[.04,.02],[.04,-.02],[-.20,-.02],[-.40,.20]],[[.24,.48],[.44,.46],[.38,.20],[.44,.02],[.58,.02],[.58,-.02],[.32,-.02],[.26,.20]],[[.44,.50],[.62,.50],[.66,.24],[.78,.02],[.92,.02],[.92,-.02],[.66,-.02],[.54,.22]]]
    b.isi([f(badan)]+[f(k) for k in kaki],TER,naik=2.2); b.garis([f(badan+badan[:1])],.0016,GEL,naik=-.8); t=np.linspace(0,1,16); b.garis([f(np.stack([-.62-.26*np.sin(t*2.4),.60+.52*t],1))],.0040,TER,naik=2.); b.garis([f([[.40,.84],[.50,.52]]),f([[.50,.94],[.60,.56]]),f([[-.34,.66],[-.30,.42]]),f([[.72,.84],[.86,.80]])],.0016,GEL,naik=-.8); b.bintik([f([[.72,.92]])[0]],.0016,GEL)
def banteng(x,y,s,d=1):
    f=lambda P_:np.stack([x+d*np.asarray(P_,float)[:,0]*s/A,y-np.asarray(P_,float)[:,1]*s],1); badan=[[-.64,.74],[-.20,.72],[.24,.86],[.46,.88],[.62,.78],[.80,.60],[.84,.50],[.72,.48],[.56,.58],[.48,.40],[.30,.32],[-.30,.36],[-.50,.40],[-.66,.52]]
    kaki=[[[-.64,.56],[-.44,.44],[-.50,.20],[-.44,-.02],[-.58,-.02],[-.62,.22]],[[-.44,.46],[-.24,.42],[-.34,.20],[-.20,-.02],[-.34,-.02],[-.46,.20]],[[.20,.44],[.38,.42],[.32,.20],[.36,-.02],[.22,-.02],[.20,.20]],[[.34,.46],[.50,.46],[.52,.22],[.64,-.02],[.50,-.02],[.40,.20]]]
    b.isi([f(badan)]+[f(k) for k in kaki],TER,naik=2.2); b.garis([f(badan+badan[:1])],.0016,GEL,naik=-.8); b.garis([f([[.56,.82],[.72,.98],[.90,.96],[.98,1.04]])],.0034,TER,naik=2.); b.garis([f([[-.64,.72],[-.76,.50],[-.72,.26]])],.0030,TER,naik=2.); b.garis([f([[.34,.84],[.40,.50]]),f([[.22,.80],[.28,.44]]),f([[-.44,.72],[-.40,.44]])],.0016,GEL,naik=-.8)
def pohon(x,y,s):
    b.garis([[[x,y],[x,y-s]]],.0050,TER,naik=2.); L=[]
    for k in range(5): q=y-s*(.25+.17*k); t=np.linspace(0,1,12); L+=[np.stack([x+sg*s*.34/A*(1-.13*k)*np.sin(t*pi/1.7),q-s*.10*t**2+s*.04*np.sin(t*pi)],1) for sg in(1,-1)]
    b.garis(L,.0028,TER,naik=2.); bunga(b,(x,y-s*1.02),.012,TER,GEL,8,naik=1.5)
for v in(.060,.348,.642,.940):      # pita pemisah bergerigi
    b.garis([[[0,v-.018],[1,v-.018]],[[0,v+.018],[1,v+.018]]],.0022,TER,naik=2.); n=64; b.isi([np.array([[i/n,v+.013],[(i+.5)/n,v-.013],[(i+1)/n,v+.013]]) for i in range(n)],TER,naik=1.6)
for i in range(6): singa((i+.5)/6,.318,.196)
for i in range(6): (pohon(i/6+1/12,.606,.190) if i%2==0 else None)
for i in(1,3,5): banteng(i/6+1/12-.052,.612,.190,1 if 0 else -1); banteng(i/6+1/12+.052,.612,.190,1)
for i in range(6): singa((i+.5)/6,.906,.196)
n1,n2,n3=nz(H_,W_,2.,3),nz(H_,W_,26,4),nz(H_,W_,70,5); au=np.clip((n2*.8+n3*.7-1.5)*.5,0,.45); b.im*=(1+.03*n1+.06*n2)[...,None]; b.im*=(1-.10*np.clip(-cv2.GaussianBlur(b.rel,(0,0),3)+1.2,0,1))[...,None]; b.tutup(au,(96,84,60)); b.rel+=.05*n1; b.simpan('belt',86,.55,(.95-.35*au,.34+.05*n2+.30*au))
