import sys; sys.path.insert(0,'/home/claude/zirah/bengkel/templar'); from common import *
import scipy.spatial
D_=D0+'t1300/'; P_='/home/claude/zirah/page/armours/templar1300/'; os.makedirs(P_,exist_ok=True); H_='/home/claude/zirah/bengkel/hospitaller/'
dj=dict(np.load(D_+'jubah.npz')); M=lama()[0]; Z=np.load(D_+'tudung.npz'); TD=(Z['v'],Z['n'],Z['f']); RM=rompi(.20); G_=gerak_ksatria(9,12,13)[0]
with antre(): Dr=Benda([M['baju_rantai'],M['tudung_rantai']],.004,(-.36,-1.0,-.30),(.36,-.02,.30)); DA=Benda([(dj['X'],nor(dj['X'],dj['F']),dj['F']),M['baju_rantai'],TD,M['celana_rantai']],.005,(-.50,-1.60,-.42),(.50,.05,.36))
DA.d=np.abs(DA.d); dj=ratakan(rapikan_tepi(dj,LEHER,Dr),GARIS,Dr,gap=.0045); dj=dorong_rantai(dj,G_,(10.6,11.1,11.28,11.4,11.52,11.76,12,12.4,13)); np.savez(D_+'jubah2.npz',**dj); J=kain_jala(dj,'jubah',D=DA)
sb=M['sabuk_pedang']; v=np.array(sb[0],float); r=np.hypot(v[:,0],v[:,2]+.01); k_=1+0*r; v[:,0]*=k_; v[:,2]=(v[:,2]+.01)*k_-.01; SB=(v,)+tuple(sb[1:3]); J['sarung_sabuk__sabuk']=SB
with antre(): D=Benda([(dj['X'],nor(dj['X'],dj['F']),dj['F']),potong(M['baju_rantai'],lama()[1]['baju_rantai'][:,0][M['baju_rantai'][2]].mean(1)>.5),M['tudung_rantai'],SB],.004,(-.30,-1.0,-.30),(.30,-.05,.30))
k=Kaku(); sabuk_pinggang(k,D,'jubah','sabuk',ujung=.18); J.update({n:m[:3] for n,m in k.hasil().items()})
HM=buka_glb('/home/claude/zirah/page/armours/hospitaller/model.json')[0]; J.update({n:licin(HM[n][:3],40,.45) for n in HM if n.startswith('lutut__')})
def satu(*L): o=[[],[],[]];k=0; [(o[0].append(m[0]),o[1].append(m[1]),o[2].append(m[2]+0)) for m in L]; s=np.cumsum([0]+[len(m[0]) for m in L]); return np.concatenate(o[0]),np.concatenate(o[1]),np.concatenate([f+a for f,a in zip(o[2],s)])
for b,c in(('besi','baja'),('kulit','sabuk'),('paku','paku')): J['kering__'+c]=satu(*[licin(bl(f'kering_{x}__{b}'),40) for x in('ki','ka')])
J['rompi__kainr']=RM; J['rompi__tepi']=licin(bl('rompi__kulit'),60,.5); J['rompi__sabuk']=licin(bl('rompi__sabuk'),30); J['rompi__logam']=licin(bl('rompi__besi')); J['rompi__paku']=licin(bl('rompi__paku'),rasio=.6)
Tl=M['tudung_rantai']; cy=(Tl[0][Tl[2]].mean(1)[:,1]<-.125); padat_=lambda m,k:(lambda u:(m[0][u],m[1][u],np.searchsorted(u,m[2][k])))(np.unique(m[2][k])); J['tudung__rantai']=padat_(Tl,~cy); J['tudungb__rantai']=padat_(Tl,cy); J['tudungr__rantai']=padat_(TD,cy); tm_=trimesh.Trimesh(*(lambda V,i:(V,i.ravel()[TD[2]]))(*np.unique(np.round(TD[0],5),axis=0,return_inverse=True)),process=False); e_=tm_.face_adjacency_edges[tm_.face_adjacency_angles>.75]; btd=tm_.vertices[np.unique(e_)]; btd=btd[btd[:,1]<-.19]; print('tepi tudung',len(btd)); KB=[(lambda q:(lambda b:(b[1][:-1][~np.isnan(b[0])]+.01,b[0][~np.isnan(b[0])]))((lambda bn:(np.array([q[(q[:,0]>=a)&(q[:,0]<a+.02),1].min() if ((q[:,0]>=a)&(q[:,0]<a+.02)).any() else np.nan for a in bn[:-1]]),bn))(np.arange(-.22,.221,.02))))(btd[(btd[:,2]>-.03)==d_]) for d_ in(False,True)]   # tudung di atas rompi sampai baju luar dipakai
tt=trimesh.Trimesh(TD[0],TD[2],process=False)
for n in [n for n in J if n.startswith('rompi__')]:   # bagian rompi di bawah tudung dipisah supaya bisa disembunyikan
    v,nn,f=J[n]; c=v[f].mean(1); q,d,_=trimesh.proximity.closest_point(tt,c); ta=((c[:,1]>-.40)&(d<.024)&(c[:,1]>np.where(c[:,2]>-.03,np.interp(c[:,0],*KB[1]),np.interp(c[:,0],*KB[0]))+.012)); m_=J.pop(n); J[n]=padat_((v,nn,f),~ta); 
    if ta.any(): J[n.replace('rompi__','rompiatas__')]=padat_((v,nn,f),ta)
def ramping(m): v=np.array(m[0],float); s=.75+.25*ss((v[:,1]-.08)/.33); s=np.where(v[:,1]<-.10,.82,s); v[:,0]*=s; v[:,2]*=s; return (v,)+tuple(m[1:])
J['gada__kayu']=ramping(licin(bl('gada__kayu'))); J['gada__gagang']=ramping(licin(bl('gada__kulit'))); J['gada__besi']=satu(ramping(licin(bl('gada__besi'),40)),licin(bl('gada_sirip__besi'),30))
hj,ht=helm(H_+'helmet/out3/helmet_conical.glb',.1681,miring=6.5); u=np.array(hj['kabuto_tutup__helm'][3]); m=u[:,0]>.69; u[m,1]=.2895+(u[m,1]-.2895)*.84; hj['kabuto_tutup__helm']=hj['kabuto_tutup__helm'][:3]+(u,); J.update(hj); atlas(H_+'helmet/out3/helmet_conical.glb',P_)
yb=Sj.YT-Sj.H_*.50; cy=(Sj.YT+yb)/2-.012; w=.021; l=.150
perisai_tekstur(P_+'shield.jpg',(.90,.87,.80),[salib(0,cy,.205,.205,.040,.5)*[1,-1]+[0,2*cy]],(.60,.10,.075),rng=np.random.default_rng(31))
im=cv2.imread(P_+'shield.jpg').astype(np.float32); h,lb=im.shape[:2]; y0=int((Sj.YT-yb)/Sj.H_*h); g=cv2.GaussianBlur((np.arange(h)[:,None]>y0+2.0*np.sin(np.arange(lb)/37.)[None]).astype(np.float32),(0,0),.8)[...,None]; lum=im.mean(2,keepdims=True)/215.; hit=np.array([30,32,36.])*lum**1.4+np.clip(.62-lum,0,1)*120; im=im*(1-g)+hit*g; cv2.imwrite(P_+'shield.jpg',np.clip(im,0,255).astype(np.uint8),[1,90])
np.save(D_+'kaku.npy',np.array([J,ht],dtype=object),allow_pickle=True); print({n:len(m[2]) for n,m in J.items() if 'kabuto' not in n},sum(len(m[2]) for m in J.values()),[n for n in J if 'atas__' in n])
