# börk: topi kempa putih yang berdiri di dahi lalu terlipat ke belakang sampai bahu, dengan pita emas, tabung bulu, dan satu bulu -> kepala.npy
from toolkit import *
K=Kaku(); ss3=np.linspace(0,1,13); PI=__import__('scipy.interpolate',fromlist=['x']).PchipInterpolator
O=np.array([(.028,.130),(.085,.133),(.145,.129),(.197,.114),(.233,.074),(.247,.014),(.240,-.056),(.214,-.116),(.160,-.156),(.080,-.166),(-.020,-.160),(-.120,-.158),(-.230,-.172)]); I=np.array([(.028,-.127),(.070,-.131),(.104,-.130),(.131,-.122),(.149,-.113),(.160,-.110),(.160,-.116),(.147,-.127),(.115,-.139),(.055,-.146),(-.030,-.140),(-.120,-.138),(-.230,-.152)]); A=np.array([.1085,.1080,.1060,.1030,.0995,.0970,.0950,.0935,.0920,.0910,.0915,.0935,.0960]); E=np.array([2.,2.,2.05,2.1,2.2,2.4,2.7,3.,3.4,3.8,4.,4.,4.])
fo,fi,fa,fe=[PI(ss3,a) for a in(O,I,A,E)]
def S(t,s,o=0.):      # t 0 = depan atau luar lipatan; s 0 tepi bawah .. 1 ujung kain di punggung
    t,s=np.broadcast_arrays(np.asarray(t,float),np.asarray(s,float)); P0,P1=fo(s),fi(s); d=P0-P1; h=np.linalg.norm(d,axis=-1)/2; d=d/(2*h[...,None]); c=(P0+P1)/2; e=2/fe(s); cs,sn=np.cos(t),np.sin(t); a=(fa(s)+o)*np.sign(sn)*np.abs(sn)**e; b=(h+o)*np.sign(cs)*np.abs(cs)**e; return np.stack([a,c[...,0]+d[...,0]*b,c[...,1]+d[...,1]*b],-1)
t=np.linspace(0,2*pi,73); s=np.linspace(0,1,61); T,Z=np.meshgrid(t,s,indexing='ij'); g=np.random.default_rng(4); w=.0012*np.sin(3*T+5*Z*6)*np.sin(Z*17)
def luar(G): cc=G.mean(0,keepdims=True); return G-cc
for o_,sg in((0.,1),(-.0045,-1)):
    G=S(T,Z,o_+w); m=kisi(G); k=np.sign((m[1].reshape(G.shape)*luar(G)).sum())*sg; K.tambah('kabuto_bork__kempa',m[:3] if k>0 else (m[0],-m[1],m[2][:,::-1]))
for s0,nm in((0.,'kabuto_bork__kempa'),(1.,'kabuto_bork__kempa')): K.pipa(nm,S(t[:-1],0*t[:-1]+s0,-.0022),.0034,True,ns=8)
# pita anyaman emas di dahi
def pita(a,b,o,nm,n=5):
    v=np.linspace(a,b,n); U,V=np.meshgrid(t,v,indexing='ij'); G=S(U,V,o); m=kisi(G); k=(m[1].reshape(G.shape)*luar(G)).sum(); uv=np.stack([U/(2*pi)*2,(V-a)/(b-a)],-1).reshape(-1,2); K.tambah(nm,(*(m[:3] if k>0 else (m[0],-m[1],m[2][:,::-1])),uv))
pita(.006,.086,.0022,'kabuto_pita__pita_emas'); [K.pipa('kabuto_pita__benang_emas',S(t[:-1],0*t[:-1]+v,.0018),.0019,True,ns=6) for v in(.006,.086)]
# tabung bulu: perak bersepuh emas dengan batu kecil; satu bulu melengkung ke belakang
zf=lambda y:float(np.interp(y,O[:5,0],O[:5,1])); b=Kaku(); yy=np.array([.034,.0345,.040,.050,.100,.145,.150,.158,.1585]); balok(b,'kabuto_tabung__emas',yy,[.0050,.0070,.0085,.0095,.0110,.0128,.0150,.0155,.0140],[.0045,.0060,.0066,.0070,.0078,.0088,.0104,.0108,.0098],2.2,nn=18)
for v,nm in((.060,'batu_merah'),(.082,'batu_biru'),(.104,'batu_merah'),(.126,'batu_biru')): b.bola(f'kabuto_tabung__{nm}',np.array([0,v,.0078+.02*(v-.06)]),.0048,(1,1.15,.7),1); gelung(b,'kabuto_tabung__emas',np.array([0,v,.0080+.02*(v-.06)]),np.array([1.,0,0]),np.array([0,1.,0]),.0056,.0062,r=.0011,ns=5)
d=u_(np.array([0,.128-.045,zf(.128)-zf(.045)])); R=np.stack([np.array([1.,0,0]),d,np.cross([1.,0,0],d)],1); p0=np.array([0,.085,zf(.085)+.0120])
for n_,m in b.hasil().items(): K.tambah(n_,((np.asarray(m[0])-[0,.085,0])@R.T+p0,np.asarray(m[1])@R.T,*m[2:]))
q=np.linspace(0,1,15); poros=np.stack([0*q,.150+.235*q-.045*q**3,zf(.15)+.011-.004*q-.085*q**2.4],1); K.pipa('kabuto_bulu__bulu',poros,.0016*(1-.7*q),ns=5)
for sg in(1,-1):
    f=np.linspace(0,1,6); W0=.030*np.sin(np.pi*np.clip(.10+.86*q,0,1))**.7; W0[:3]*=[.1,.35,.75]; tg=u_(np.gradient(poros,axis=0)); G=np.stack([poros+np.array([sg,0,0])*(W0*k)[:,None]-tg*(W0*k*.55)[:,None]+np.stack([0*q,0*q,-.010*k**2+.0016*np.sin(q*34)*k],1) for k in f],1)
    for h in(1,-1): m=kisi(G+np.array([0,0,h*.0004])); K.tambah('kabuto_bulu__bulu',m[:3] if m[1][:,2].sum()*h>0 else (m[0],-m[1],m[2][:,::-1]))
o=K.hasil(); o={n:(m if 'pita_emas' in n else m[:3]) for n,m in o.items()}; simpan('kepala.npy',o); jumlah(o)
H=MANEKIN['manekin'][0]; H=H[H[:,1]>.03]; u=S(T,np.linspace(0,.55,61)[None]*0+Z*.45).reshape(-1,3); print('kepala ke topi mm',round(cKDTree(u).query(H)[0].min()*1000,1)); DN=awan_titik(muat('kain.npy')['dolama__kain_dolama'][:3],h=.006); u=S(T,.6+.4*Z).reshape(-1,3); print('kain punggung mm',round(cKDTree(DN).query(u)[0].min()*1000,1))
