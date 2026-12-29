# bagian kaku Hospitaller: pelindung lutut, sabuk, helm kerucut, perisai -> kaku.npy
import sys; sys.path.insert(0,'/home/claude/zirah/bengkel/teutonik'); from shared import *; from scipy.interpolate import RectBivariateSpline as RB
D_='/home/claude/zirah/bengkel/hospitaller/'; P_='/home/claude/zirah/page/armours/hospitaller/'; os.makedirs(P_,exist_ok=True)
dj=dict(np.load(D_+'jubah.npz')); M=lama()[0]
with antre(): Dr=Benda([M[n] for n in('baju_rantai','tudung_rantai')],.004,(-.36,-1.0,-.30),(.36,-.02,.30)); DA=Benda([(dj['X'],nor(dj['X'],dj['F']),dj['F'])]+[M[n] for n in('baju_rantai','tudung_rantai','celana_rantai')],.005,(-.50,-1.60,-.42),(.50,.05,.36))
DA.d=np.abs(DA.d); dj=ratakan(rapikan_tepi(dj,LEHER,Dr),GARIS,Dr,gap=.0045); dj=dorong_rantai(dj,np.load(D_+'gerak.npy',allow_pickle=True)[0],(10.09,10.15,10.21,10.28,10.4,10.52,10.76,11,11.4,12)); np.savez(D_+'jubah2.npz',**dj); J=kain_jala(dj,'jubah',D=DA)
with antre(): D=Benda([(dj['X'],nor(dj['X'],dj['F']),dj['F']),potong(M['baju_rantai'],lama()[1]['baju_rantai'][:,0][M['baju_rantai'][2]].mean(1)>.5),M['tudung_rantai'],M['sabuk_pedang']],.004,(-.30,-1.0,-.30),(.30,-.05,.30)); Dk=Benda([M['celana_rantai']],.003,(.02,-1.26,-.16),(.27,-1.0,.10))
k=Kaku(); sabuk_pinggang(k,D,'jubah','sabuk',ujung=.18)
# ---- pelindung lutut kiri (kanan = cermin): mangkuk besi mengikuti rantai, diikat dua sabuk ke belakang lutut
yc=-1.127; C0=np.array([.151,yc,-.034]); ey=u_(np.array([-.275,1.,.20])); ez=u_(np.array([np.sin(np.radians(9)),0,np.cos(np.radians(9))])); ez=u_(ez-ey*(ez@ey)); ex=np.cross(ey,ez)   # sumbu mengikuti arah kaki
Hh,TH=.053,np.radians(80); th=np.radians(np.arange(-180,180,4)); yy=np.linspace(-.085,.085,35); r=np.arange(.115,.02,-.0006); R=np.zeros((len(th),len(yy)))
titik=lambda t,y,rr:C0+np.asarray(y)[...,None]*ey+(np.sin(t)*rr)[...,None]*ex+(np.cos(t)*rr)[...,None]*ez
for i,a in enumerate(th):
    for j,y in enumerate(yy): f=Dk.at(titik(np.full(len(r),a),np.full(len(r),y),r)); q=np.where(f<.0004)[0]; R[i,j]=r[q[0]] if len(q) else .06
per=lambda A:np.r_[A,A[:1]]; md=('wrap','nearest'); tt=np.radians(np.arange(-180,181,4)); fR=RB(tt,yy,per(N.gaussian_filter(N.maximum_filter(R,3,mode=md),(1.5,1.5),mode=md)),kx=3,ky=3)
# permukaan licin di bawah mangkuk: deret cos rendah x kuadrat, dinaikkan sampai menutup rantai
A_=lambda t,y:np.stack([np.cos(n*t)*(y/.08)**m for n in range(4) for m in range(3)]+[np.sin(n*t)*(y/.08)**m for n in(1,2) for m in range(2)],-1); TT,YY=np.meshgrid(th,yy,indexing='ij'); m=(np.abs(TT)<np.radians(100))&(np.abs(YY)<.066); kf=np.linalg.lstsq(A_(TT[m],YY[m]),R[m],rcond=None)[0]; naik=np.percentile((R[m]-A_(TT[m],YY[m])@kf),97); print('lutut: licin naik mm',round(naik*1000,1))
petak=lambda a,b:(a*np.sqrt(1-.42*b*b)*(1-.10*b),b*np.sqrt(1-.42*a*a)); n_=1/np.sqrt(1-.42)
def S(U,V,o=0.):
    x,y=petak(U,V); t=x*TH; Y=y*Hh; c=np.clip(1-(x/.96)**2-(y/.98)**2,0,1); w=ss(c*2.2); lic=A_(t,Y)@kf+naik; rr=np.maximum(lic,0)*w+np.maximum(fR.ev(t,Y),lic-.003)*(1-w)+.0020+o+.0170*c**.8+.0040*c*np.exp(-(t/.15)**2); return titik(t,Y,rr)
cen=lambda y:C0+(np.asarray(y,float)[...,None]-C0[1])/ey[1]*ey
g=np.linspace(-1,1,33); ruj=lambda Q:Q-C0-((Q-C0)@ey)[...,None]*ey; L=Kaku(); L.lembar('lutut__baja',S,g,g,0.,.0017,ruj)
e=np.linspace(-1,1,41)[:-1]; o=np.ones(40); tp=S(np.r_[e,o,-e,-o],np.r_[-o,e,o,-e],.0009); L.pipa('lutut__baja',tp,.0019,True,8)
for b in(-.50,.50):   # sabuk melingkar di belakang; ujungnya dipaku di sisi mangkuk
    lok=lambda p:(np.arctan2((p-C0)@ex,(p-C0)@ez),(p-C0)@ey,np.hypot((p-C0)@ex,(p-C0)@ez)); q=lambda s:lok(S(s*np.array([.80,.90,1.0]),np.array([b,b,b]),.0030)); t1,y1,r1=q(1); t2,y2,r2=q(-1); y0=y1.mean()
    t=np.linspace(t1[0],2*np.pi+t2[0],120); bel=lambda t:np.array([max(fR.ev((a+np.pi)%(2*np.pi)-np.pi,y0+d) for d in(-.006,0,.006)) for a in t])+.0019; rr=bel(t)
    rr=np.where(t<t1[2],np.interp(t,t1,r1),rr); rr=np.where(t>2*np.pi+t2[2],np.interp(t,2*np.pi+t2[::-1],r2[::-1]),rr); rr=np.maximum(N.gaussian_filter1d(rr,1.6),rr-.0004); P0=titik(t,np.full(120,y0),rr); L.tambah('lutut__sabuk',Sj.pita(P0,ey,.0022,.0070)); lu=np.sin(t)[:,None]*ex+np.cos(t)[:,None]*ez
    for i in(2,-3): L.bola('lutut__paku',P0[i]+lu[i]*.0010,.0031,(1,1,1),2)
    i=36; c=P0[i]; d=lu[i]; tg=u_(P0[i+1]-P0[i-1]); s_=np.linspace(0,2*np.pi,24,endpoint=False); br=np.stack([np.sign(np.cos(s_))*np.abs(np.cos(s_))**.6*.0075,np.sign(np.sin(s_))*np.abs(np.sin(s_))**.6*.0100],1); L.pipa('lutut__logam',c+br[:,:1]*tg+br[:,1:]*ey+d*.0022,.0014,True,6); L.pipa('lutut__logam',np.array([c-tg*.0075+d*.0030,c+d*.0036,c+tg*.0080+d*.0030]),.0011,False,6)
for n,m in L.Z.items(): k.isi(n,m); k.isi(n,cermin(m))
J.update({n:m[:3] for n,m in k.hasil().items() if n not in J})
hj,ht=helm(D_+'helmet/out3/helmet_conical.glb',.1681,miring=6.5); u=hj['kabuto_tutup__helm'][3]; u=np.array(u); m=u[:,0]>.69; u[m,1]=.2895+(u[m,1]-.2895)*.84; hj['kabuto_tutup__helm']=hj['kabuto_tutup__helm'][:3]+(u,); J.update(hj); atlas(D_+'helmet/out3/helmet_conical.glb',P_)
w=.038; perisai_tekstur(P_+'shield.jpg',(.50,.085,.062),[[(-w,.3),(w,.3),(w,-.6),(-w,-.6)],[(-.4,.075+w),(.4,.075+w),(.4,.075-w),(-.4,.075-w)]],(.88,.85,.78),rng=np.random.default_rng(23))
np.save(D_+'kaku.npy',np.array([J,ht],dtype=object),allow_pickle=True); print({n:len(m[2]) for n,m in J.items() if 'kabuto' not in n},sum(len(m[2]) for m in J.values()))
