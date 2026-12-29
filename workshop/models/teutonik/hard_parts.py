# bagian kaku Teutonik: sabuk, tali mantel, helm, perisai -> kaku.npy
import sys; sys.path.insert(0,'/home/claude/zirah/bengkel/teutonik'); from shared import *
D_='/home/claude/zirah/bengkel/teutonik/'; P_='/home/claude/zirah/page/armours/teutonik/'; os.makedirs(P_,exist_ok=True)
dj,dm=dict(np.load(D_+'jubah.npz')),dict(np.load(D_+'mantel.npz'))
with antre(): Dr=Benda([lama()[0][n] for n in('baju_rantai','tudung_rantai')],.004,(-.36,-1.0,-.30),(.36,-.02,.30))
leh=lambda X:(X[:,1]>-.24)&(np.abs(X[:,0])<.135)
dj=ratakan(rapikan_tepi(dj,LEHER,Dr),GARIS,Dr,gap=.0045); np.savez(D_+'jubah2.npz',**dj)
with antre(): Dk=Benda([lama()[0][n] for n in('baju_rantai','tudung_rantai')]+[(dj['X'],nor(dj['X'],dj['F']),dj['F'])],.004,(-.36,-1.0,-.30),(.36,-.02,.30))
dm=rapikan_tepi(dm,lambda X:(X[:,1]>-.30)&(np.abs(X[:,0])<.215),None,tahan=dm['pin'],n=24,cincin=9); dm=ratakan(dm,lambda d:(d['r']<.300)&((1-np.abs(d['al']))*np.radians(68)*d['r']<.050),Dk); dm=dorong_rantai(dm,np.load(D_+'gerak.npy',allow_pickle=True)[0],(10.09,10.15,10.21,10.28,10.4,10.52,10.76,11,11.4,12),sela=.0065,tahan=dm['pin']); dj=tekan_bawah(dj,dm,Dr); 
def medan_teduh(L):
    with antre(): DA=Benda([(q['X'],nor(q['X'],q['F']),q['F']) for q in L]+[lama()[0][n] for n in('baju_rantai','tudung_rantai','celana_rantai')],.005,(-.50,-1.60,-.42),(.50,.05,.36))
    DA.d=np.abs(DA.d); return DA
J=kain_jala(dj,'jubah',D=medan_teduh([dj])); J.update(kain_jala(dm,'mantel',bahan='wolm',D=medan_teduh([dj,dm])))
with antre(): D=Benda([(dj['X'],nor(dj['X'],dj['F']),dj['F'])]+[potong(lama()[0]['baju_rantai'],lama()[1]['baju_rantai'][:,0][lama()[0]['baju_rantai'][2]].mean(1)>.5),lama()[0]['tudung_rantai'],lama()[0]['sabuk_pedang']],.004,(-.30,-1.0,-.30),(.30,-.05,.30))
k=Kaku(); sabuk_pinggang(k,D,'jubah','sabuk',ujung=.18)
# tali mantel: dari sudut kiri ke sudut kanan melintasi dada, ujungnya diikat dan terjuntai
pin=dm['pin']; X=dm['X']; al=dm['al']; a,b=[X[pin&(al*s>0)].mean(0) for s in(1,-1)]; n_=lambda p:D.grad(p[None])[0]
A,B_=a+n_(a)*.004,b+n_(b)*.004; q=np.linspace(0,1,40)[:,None]; tl=A*(1-q)+B_*q+np.array([0,-.030,0])*(4*q*(1-q)); tl=tl+np.array([0,0,.03])*(4*q*(1-q)); r=.0034
for _ in range(20): g=D.at(tl); tl[1:-1]+=D.grad(tl[1:-1])*np.clip(r+.0006-g[1:-1],-.004,.004)[:,None]; tl[1:-1]=(tl[1:-1]*2+tl[:-2]+tl[2:])/4
def anyam(p,r,nm):   # tali pilin: dua utas saling melilit
    p=Cs(np.r_[0,np.cumsum(np.linalg.norm(np.diff(p,axis=0),axis=1))],p); L=p.x[-1]; m=max(12,int(L/.0022)); s=np.linspace(0,L,m); c=p(s); t=u_(np.gradient(c,axis=0)); e=u_(np.cross(t,[.2,.1,1.])); f=np.cross(t,e)
    for o in(0,np.pi): w=s/.0135*2*np.pi+o; k.pipa(nm,c+(e*np.cos(w)[:,None]+f*np.sin(w)[:,None])*r*.5,r*.62,False,6)
anyam(tl,r,'mantel__tali')
for s,c in((1,a),(-1,b)):   # kancing cakram timah di sudut mantel, tempat tali masuk
    n=n_(c); c=c+n*.0036; R=np.stack([u_(np.cross([0,1.,0],n)),n,u_(np.cross(u_(np.cross([0,1.,0],n)),n))],1)
    L=putar_bubut([.0008,.004,.0062,.0082,.0095,.0098,.0088,.0002],[.0042,.0040,.0030,.0026,.0018,.0004,-.0014,-.0016],28); k.isi('mantel__timah',pindah(L,R,c)); 
    m=A if s>0 else B_; e=c+n*.0040; p=[c+n*.0035+np.array([-s*.002,0,0]),e+[-s*.004,-.010,.002],e+[-s*.002,-.030,0],e+[-s*.003,-.055,0],e+[-s*.001,-.078,0]]; p=Cs(range(5),np.array(p))(np.linspace(0,4,26))
    for _ in range(12): g=D.at(p[4:]); p[4:]+=D.grad(p[4:])*np.clip(r+.0008-g,-.004,.004)[:,None]; p[1:-1]=(p[1:-1]*2+p[:-2]+p[2:])/4
    anyam(p,r*.9,'mantel__tali'); k.bola('mantel__tali',p[-1],.0052,(1,1.25,1),2)
    for j in range(9): w=j*2*np.pi/9; k.pipa('mantel__tali',np.array([p[-1]+[.002*np.cos(w),-.003,.002*np.sin(w)],p[-1]+[.0042*np.cos(w),-.014,.0042*np.sin(w)],p[-1]+[.0050*np.cos(w),-.026,.0050*np.sin(w)*.7]]),.0011,False,4)
J.update({n:m[:3] for n,m in k.hasil().items() if n not in J}); 
hj,ht=helm(D_+'helmet/out3/helmet_f7_steel_cross.glb',.1673,miring=6.5); J.update(hj); atlas(D_+'helmet/out3/helmet_f7_steel_cross.glb',P_)
# perisai putih, salib hitam sampai ke tepi
w=.034; perisai_tekstur(P_+'shield.jpg',(.86,.83,.75),[[(-w,.3),(w,.3),(w,-.6),(-w,-.6)],[(-.4,.075+w),(.4,.075+w),(.4,.075-w),(-.4,.075-w)]],(.045,.042,.042))
np.save(D_+'kaku.npy',np.array([J,ht],dtype=object),allow_pickle=True); print({n:len(m[2]) for n,m in J.items() if 'kabuto' not in n},sum(len(m[2]) for m in J.values()))
