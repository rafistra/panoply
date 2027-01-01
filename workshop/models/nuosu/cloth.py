# baju pendek biru tua berlengan lebar sampai bawah siku, celana lebar, pelindung lutut berhias lilitan, pembebat kain tebal, sandal jerami -> kain.npy, kaki.npy, luar_*.npz
from toolkit import *; from toolkit import _sol
pi=np.pi; YT,YB_=-.945,-1.165      # tepi atas dan bawah pelindung lutut
jubah('baju','kain_baju',kelim=-.840,kerah='silang',bahan_kerah='kain_kerah',mekar=.046,gelombang=.012,pita=.022,longgar=.002,ujung=-.040,segitiga=11000,lengan=lambda s,a,no:.0060+.0260*ss((s+.22)/.17)+.0050*(1+np.sin(a*5+1.3*no+s*9))*ss((s+.14)/.16))
celana('celana','kain_celana',gembung=.017,ikat=-.955,bawah=-1.20,mekar=-.010,kerut=.0060,segitiga=7600)
pembebat('pembebat','kain_pembebat',atas=-1.185,lebar=.046,tali=None,segitiga=7200)
with antre():      # sandal: sol jerami mengikuti telapak
    m=irisan(yF-.04,yA+.09,('dT',)); g=m.g; fk=g.S(g.tutup(m.dT,.066,.006,2,True),.011); _sol(g,'sandal','jerami',fk,fk,g.Y,.0095,.0045)
o=simpan_kain(); KT=Kulit(np.load(SINI+'medan.npz')['dT'],np.array([-.47,yF-.04,-.40]),.004)
# ---- pelindung lutut: selubung kain tebal di atas celana, dengan hiasan lilitan yang dijahit
kaki,kc,sis,g,_=SIMP['celana']; pb=SIMP['pembebat']; J0=J['knee']; A=np.linspace(-pi,pi,73); ys=np.linspace(YT,YB_,19); cx=np.interp(ys,[-1.573,-1.139,-.725],[J['ankle'][0],J['knee'][0],J['upper-leg'][0]]); cz=J0[2]; d=np.stack([np.sin(A),0*A,np.cos(A)],1)
Gk=np.minimum(np.minimum(kaki,kc-.004),.2); n=min(Gk.shape[1],pb.shape[1]); R_=radius(Gk,g.lo,g.h,np.stack([cx,ys,0*ys+cz],1)[None]+0*A[:,None,None],d[:,None]+0*cx[None,:,None],.16); R_=np.minimum(R_,.128); R_[-1]=R_[0]; R_=N.maximum_filter(np.concatenate([R_[:-1]]*3),(7,3),mode='nearest'); R_=N.gaussian_filter(R_,(3.,1.6),mode='nearest')[72:145]+.0040
K=Kaku(); S3=np.stack([cx[None]+R_*np.sin(A)[:,None],ys[None]+0*R_,cz+R_*np.cos(A)[:,None]],-1); F=dari_tabel(A,ys,S3); Nn=arah_luar(F,lambda Q:(Q-[J0[0],0,cz])*[1,0,1],.03,.01); relief_(K,'lutut__kain_lutut',F,Nn,A,ys,lambda a,b:.0015*np.sin(a*6+b*40)*np.clip((YT-b)/.02,0,1)*np.clip((b-YB_)/.02,0,1),.0040,uv=False)
p=lambda a,y,o=.0052:di_permukaan(F,Nn,a,y,o)
for y0 in(YT+.0,YB_+.0): tepi_pipa(K,'lutut__kain_putih',p(A[:-1],y0,.002),.0034)
for y0 in(YT-.016,YB_+.016): K.pipa('lutut__kain_putih',p(A[:-1],y0),.0020,True,ns=5)
def spiral(a0,y0,r,arah,putaran,sd0,n=28): t=np.linspace(0,1,n); q=r*(1-.80*t); th=sd0+arah*t*2*pi*putaran; return np.stack([a0+q*np.sin(th)/.088,y0+q*np.cos(th)],1)
ym=(YT+YB_)/2
for m_ in(1,-1):      # empat pasang tanduk domba mengelilingi berlian di depan, lalu lebih kecil di samping
    for s_ in(1,-1):
        q=spiral(m_*.52+.10,ym+s_*.045,.030,m_*s_,1.25,0 if s_<0 else pi); q=np.vstack([[[.10+m_*.06,ym+s_*.006]],q]); q=np.stack([N.gaussian_filter1d(q[:,i],1.2,mode='nearest') for i in(0,1)],1); K.pipa('lutut__kain_putih',p(q[:,0],q[:,1]),.0031,ns=5)
    for s_ in(1,-1): q=spiral(.10+m_*1.35,ym+s_*.034,.026,-m_*s_,1.1,0 if s_<0 else pi); K.pipa('lutut__kain_putih',p(q[:,0],q[:,1]),.0028,ns=5)
q=np.array([[.10,ym+.030],[.10+.20,ym],[.10,ym-.030],[.10-.20,ym]]); K.pipa('lutut__kain_putih',p(*np.vstack([np.linspace(q[i],q[(i+1)%4],7)[:-1] for i in range(4)]).T),.0028,True,ns=6)
# ---- tali pengikat di atas pembebat, dua lilitan dan satu simpul di sisi luar
Gp=pb[:,:n]; w=np.linspace(-pi,pi,49)
for y0 in(-1.1975,-1.2045):
    c0=np.array([np.interp(y0,[-1.573,-1.139],[J['ankle'][0],J['knee'][0]]),y0,cz]); dr=np.stack([np.sin(w),0*w,np.cos(w)],1); r=radius(Gp,g.lo,g.h,c0[None]+0*dr,dr,.15); r=np.minimum(r,.11); r[-1]=r[0]; r=N.gaussian_filter1d(N.maximum_filter1d(r[:-1],5,mode='wrap'),1.5,mode='wrap')+.0016; q=c0+dr[:-1]*r[:,None]+np.stack([0*r,.0012*np.sin(w[:-1]*3+y0*900),0*r],1); K.pipa('pembebat__tali_kain',q,.0036,True,ns=6)
k0=q[36]+[.003,.004,0]; K.bola('pembebat__tali_kain',k0,.0062,(1,1,1),1)
for d_ in(1,-1): K.pipa('pembebat__tali_kain',np.array([k0,k0+[.008,-.020,.010*d_],k0+[.008,-.048,.015*d_]]),.0030,ns=5)
# ---- tali sandal: dari sela jari ke kedua sisi, lilitan di pergelangan
ax_=J['ankle']; ft=MANEKIN['manekin'][0]; ft=ft[(ft[:,0]>0)&(ft[:,1]<yF+.03)]; ujung=ft[np.argmax(ft[:,2])]; print('ujung kaki',ujung.round(3),'tumit',ft[np.argmin(ft[:,2])].round(3),'lebar',ft[:,0].min().round(3),ft[:,0].max().round(3))
def tali(P0,r=.0036,off=.0030,nm='sandal__tali_jerami'): P0=np.asarray(P0,float); c=Cs(np.arange(len(P0)),P0)(np.linspace(0,len(P0)-1,40)); c=KT.tempel(c,off,6); c=N.gaussian_filter1d(c,1.2,axis=0,mode='nearest'); K.pipa(nm,c,r,ns=6)
zt=ujung[2]; x0=ujung[0]
tali([[x0-.002,yF+.030,zt-.045],[x0-.012,yF+.060,zt-.090],[ax_[0]-.040,yF+.050,ax_[2]+.045],[ax_[0]-.045,yF+.012,ax_[2]+.020]]); tali([[x0-.002,yF+.030,zt-.045],[x0+.008,yF+.055,zt-.090],[ax_[0]+.035,yF+.045,ax_[2]+.045],[ax_[0]+.042,yF+.012,ax_[2]+.020]])
for y0,z0 in((.040,.085),(.052,.060)): tali([[ax_[0]-.045,yF+.012,ax_[2]+z0],[ax_[0]-.015,yF+y0+.02,ax_[2]+z0],[ax_[0]+.020,yF+y0+.02,ax_[2]+z0],[ax_[0]+.046,yF+.012,ax_[2]+z0]])
# ---- ujung lengan baju: pinggir jala diratakan, lalu diberi lis
fa=u_(P['hand']-P['elbow']); BJ=[np.array(x) for x in o['baju__kain_baju'][:3]]; w=np.linspace(-pi,pi,49)[:-1]; e1=u_(np.array([1.,0,0])-fa*fa[0]); e2=np.cross(fa,e1)
for sg in(1,-1):
    V=BJ[0]*[sg,1,1]; sv=(V-P['elbow'])@fa; k=(V[:,0]>.15)&(sv>-.075)&(V[:,1]>-.62); q_=np.load(SINI+'medan.npz'); lT=np.array([-.47,yF-.04,-.40]); k&=sampel(q_['dA'],lT,.004,V)<sampel(q_['dT'],lT,.004,V)-.004; c0=V[k&(sv>-.055)].mean(0); c0=c0-fa*((c0-P['elbow'])@fa); q=V-c0; aa=np.arctan2(q@e2,q@e1); rr=np.linalg.norm(q-np.outer(q@fa,fa),axis=1); sm,rm=[],[]
    for x in w: d=k&(np.abs((aa-x+pi)%(2*pi)-pi)<.16); t=np.sort(sv[d])[-max(3,d.sum()//12):]; sm.append(t.mean()); rm.append(np.percentile(rr[d&(sv>t.mean()-.012)],70))
    sm,rm=[N.gaussian_filter1d(np.array(x),2.2,mode='wrap') for x in(sm,rm)]; batas=np.interp(aa,np.r_[w,pi],np.r_[sm,sm[0]]); m=k&(sv>batas-.007); BJ[0][m]-=np.outer((sv-batas+.003)[m],fa*[sg,1,1])
    if sg>0: print('ujung lengan s mm',(sm.min()*1000).round(),(sm.max()*1000).round(),'jari-jari',(rm.min()*1000).round(),(rm.max()*1000).round()); K.pipa('baju__kain_kerah',c0+np.outer(sm-.002,fa)+np.outer(rm*np.cos(w),e1)+np.outer(rm*np.sin(w),e2),.0058,True,ns=8)
o['baju__kain_baju']=tuple(BJ)+tuple(o['baju__kain_baju'][3:])
H={n:sambung([m[:3],tuple(cermin([m[:3]])[0])]) for n,m in K.hasil().items()}
for n,m in H.items(): o[n]=sambung([o[n][:3],m]) if n in o else m
simpan('kain.npy',o); jumlah(o)
