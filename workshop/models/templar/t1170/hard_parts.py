import sys; sys.path[:0]=['/home/claude/zirah/bengkel/templar','/home/claude/zirah/bengkel/templar/t1170']; from common import *; from modelkit import J as JS
D_=D0+'t1170/'; P_='/home/claude/zirah/page/armours/templar1170/'; os.makedirs(P_,exist_ok=True); dj=dict(np.load(D_+'jubah.npz')); M,Bb,_,_=lama()
G_=np.load(D_+'gerak.npy',allow_pickle=True)[0] if os.path.exists(D_+'gerak.npy') else gerak_ksatria(8,10,11)[0]
with antre(): Dr=Benda([M['baju_rantai'],M['tudung_rantai']],.004,(-.36,-1.0,-.30),(.36,-.02,.30)); DA=Benda([(dj['X'],nor(dj['X'],dj['F']),dj['F']),M['baju_rantai'],M['tudung_rantai'],M['celana_rantai']],.005,(-.50,-1.60,-.42),(.50,.05,.36)); DL=padat(Benda([M[n] for n in('baju_rantai','tudung_rantai','sarung_tangan','gambeson')]+[MANEKIN['manekin']],.004,(.06,-.99,-.24),(.48,-.06,.30)))
DA.d=np.abs(DA.d); dj=ratakan(rapikan_tepi(dj,LEHER,Dr),GARIS,Dr,gap=.0060); dj=dorong_rantai(dj,G_,(9.3,9.5,9.8,10,10.4,10.6,10.8,11),sela=.0060); np.savez(D_+'jubah2.npz',**dj); J=kain_jala(dj,'jubah',D=DA)
# lengan jubah: selongsong longgar mengikuti lengan rantai, pangkalnya masuk ke bawah kain badan (kiri; kanan dicerminkan lalu dipas ulang)
def lengan(sg,D):
    SH,EL,HA=[np.array(JS[n],float) for n in('shoulder','elbow','hand')]; L1,L2=np.linalg.norm(EL-SH),np.linalg.norm(HA-EL); f1,f2=(EL-SH)/L1,(HA-EL)/L2; ns,nt=64,56; s=np.linspace(-.112,L1+L2-.012,ns); th=np.arange(nt)*2*np.pi/nt; w=ss((s-L1+.05)/.10)[:,None]; C=np.where(s[:,None]<L1,SH+f1*s[:,None],EL+f2*(s-L1)[:,None]); C[1:-1]=N.gaussian_filter1d(C,2.,axis=0,mode='nearest')[1:-1]; T=u_(f1*(1-w)+f2*w); z=u_(np.array([0,0,1.])-T*T[:,2:]); x=np.cross(z,T); r=np.arange(.014,.128,.0008); R=np.zeros((ns,nt))
    for i in range(ns):
        d=np.cos(th)[:,None]*z[i]+np.sin(th)[:,None]*x[i]; P=C[i]+r[:,None,None]*d[None]; q=D.at((P*[sg,1,1]).reshape(-1,3)).reshape(len(r),nt); k=np.array([np.argmax(q[:,j]>0) if (q[:,j]>0).any() else 999 for j in range(nt)]); R[i]=np.where(k<999,r[np.minimum(k,len(r)-1)],np.nan)
    lim=np.interp(s,[-.13,-.02,.05,.12,.25,L1+L2],[.112,.095,.084,.072,.070,.066]); isi=np.interp(s,[-.13,-.02,.03,.08],[.030,.045,.070,.084])[:,None]; bk=np.isnan(R)|(R>lim[:,None]); R=np.where(bk,np.minimum(lim[:,None],isi),R); R0_=R.copy(); Dc=np.cos(th[:,None]-th[None]); H=np.array([np.nanmin((a[None]*Dc).max(1)[None]/np.where(Dc>.05,Dc,np.nan),1) for a in R]); wh=ss((s-.03)/.06)[:,None]; H=H*wh+R0_*(1-wh); H=np.maximum(N.gaussian_filter(N.maximum_filter(H,3,mode=('nearest','wrap')),(1.6,1.6),mode=('nearest','wrap')),R*wh+(R-.004)*(1-wh))
    t=(s/(L1+L2))[:,None]; lon=.0036+.0109*ss((t-.10)/.25)-.0055*ss((t-.72)/.25); kr=ss((s-.10)/.08)[:,None]; l=.0030*np.sin(s[:,None]*2*np.pi/.046+1.1*np.cos(th)[None]+.8*np.sin(2*th+1)[None])*np.exp(-((s[:,None]-L1)/.085)**2)+.0016*np.sin(s[:,None]*2*np.pi/.033+1.5*np.sin(th)[None])*ss((s[:,None]-L1-.05)/.06)+.0022*np.sin(3*th[None]+6*s[:,None]); Rr=H+lon+kr*l-.013*ss((-.066-s[:,None])/.044)
    S=C[:,None]+Rr[...,None]*(np.cos(th)[None,:,None]*z[:,None]+np.sin(th)[None,:,None]*x[:,None]); v=S.reshape(-1,3)*[sg,1,1]; f=[]
    for i in range(ns-1):
        for j in range(nt): a,b,c,e=i*nt+j,(i+1)*nt+j,(i+1)*nt+(j+1)%nt,i*nt+(j+1)%nt; f+=[(a,b,c),(a,c,e)]
    f=np.array(f); n=nor(v,f); ct=np.repeat(C*[sg,1,1],nt,0)
    if ((v-ct)*n).sum()<0: f=f[:,::-1]; n=-n
    k=Kaku(); k.tambah('lengan__wol',(v,n,f)); k.pipa('lengan__wol',v[-nt:],.0016,True,6); k.pipa('lengan__lipit',(v[-2*nt:-nt]*.5+v[-3*nt:-2*nt]*.5+n[-2*nt:-nt]*.0004),.0008,True,4); return k.hasil()
DR=Benda.__new__(Benda); 
with antre(): DR=padat(Benda([M[n] for n in('baju_rantai','tudung_rantai','sarung_tangan','gambeson')]+[MANEKIN['manekin']],.004,(-.48,-.99,-.24),(-.06,-.06,.30)))
ki,ka=lengan(1,DL),lengan(-1,DR)
for n in ki: J['jubah'+n]=tuple(np.concatenate([np.asarray(ki[n][i]),np.asarray(ka[n][i])+(len(ki[n][0]) if i==2 else 0)]) for i in range(3))+((None,np.full((len(ki[n][0])+len(ka[n][0]),3),.997)) if 'wol' in n else ())
with antre(): D=Benda([(dj['X'],nor(dj['X'],dj['F']),dj['F']),potong(M['baju_rantai'],Bb['baju_rantai'][:,0][M['baju_rantai'][2]].mean(1)>.5),M['tudung_rantai'],M['sabuk_pedang']],.004,(-.30,-1.0,-.30),(.30,-.05,.30))
k=Kaku(); sabuk_pinggang(k,D,'jubah','sabuk',ujung=.18); J.update({n:m[:3] for n,m in k.hasil().items()})
for n in [n[:-2] for n in BL if n.startswith('kabuto') and n.endswith('|v')]: J[n.replace('__besi','__baja')]=licin(bl(n),40 if 'hidung' in n else 60,.5 if 'dalam' in n else 1.)
ht={'kabuto_hidung':(1,[0,-.02,.13],0,1),'kabuto_pita':(2,[0,-.0,.0],0,1),'kabuto_batok':(3,[0,.17,0],0,1),'kabuto_dalam':(4,[0,.0,0],0,1)}; ht['kabuto_pita']=(2,[0,-.075,0],0,1)
import shield11 as P1; P1.lukis(P_+'shield.jpg'); np.save(D_+'kaku.npy',np.array([J,ht],dtype=object),allow_pickle=True); print({n:len(m[2]) for n,m in J.items()},sum(len(m[2]) for m in J.values()))
