# serban kain hitam berlilit banyak dengan tanduk kain di atas dahi, dan anting kiri dari ambar dan koral -> kepala.npy
from toolkit import *
K=Kaku(); pi=np.pi; s=np.linspace(0,1,15); M=Mangkuk(s,.100*np.sin(s*pi/2)**1.02,np.cos(s*pi/2)**.86*1.,YR=.040,ZC=.000,AX=.0905,AF=.1085,AB=.1085); print('kepala ke kain mm',M.jarak_kepala()); a=np.linspace(0,2*pi,97); BH='kain_serban'
K.lembar('kabuto_dalam__'+BH,M,np.linspace(0,2*pi,49),np.linspace(.0,.985,14),-.0012,.0030,M.luar)
# ---- lilitan: kain digulung tebal, tiap putaran miring sedikit dan saling menindih
def lilit(nm,y0,y1,tebal,n,miring,fase,keluar):      # gulungan berbentuk cincin gembung dengan n lipatan miring
    def F(t,v):
        t,v=np.broadcast_arrays(np.asarray(t,float),np.asarray(v,float)); g=np.sin(pi*np.clip(v,0,1))**.62; lp=np.abs(np.sin(pi*(n*v+np.sin(t+fase)*miring+t/(2*pi)*1.)))**.55; y=y0+(y1-y0)*v+miring*.010*np.sin(t+fase)+.004*np.sin(2*t+fase*2)*g
        ex=np.hypot(np.sin(t)/.0905,np.cos(t)/.1085)**-1; r=ex+keluar*.0+.0015+tebal*g*(.90+.10*np.sin(t*2+fase*1.7))-.0062*(1-lp)*g+.0012*np.sin(t*7+v*9+fase)*g; return np.stack([r*np.sin(t),y,r*np.cos(t)],-1)
    vv=np.linspace(0,1,8*n+1); T=F(a[:,None],vv[None]); T[-1]=T[0]; f=dari_tabel(a,vv,T); K.lembar(nm,f,a,vv,0.,.0016,lambda Q:(Q-[0,(y0+y1)/2,0])*[1,.6,1]); return f
F1=lilit('kabuto_lilitan__'+BH,.034,.090,.0270,4,.55,.6,0); F2=lilit('kabuto_lilitan__'+BH,.066,.118,.0215,3,-.60,2.4,0); 
def puncak():      # lilitan terakhir berputar naik di atas kubah sampai menutup puncaknya
    def F(t,v):
        t,v=np.broadcast_arrays(np.asarray(t,float),np.asarray(v,float)); s=.36+.63*v; c,y=np.cos(s*pi/2)**.86,.040+.100*np.sin(s*pi/2); ex=np.hypot(np.sin(t)/.0905,np.cos(t)/.1085)**-1; lp=np.abs(np.sin(pi*(4*v+t/(2*pi))))**.55; e=.0016+.0085*np.clip((1-v)*3,0,1)-.0045*(1-lp)*np.clip((1-v)*4,0,1)+.0007*np.sin(t*7+v*9); return np.stack([(ex*c+e*c)*np.sin(t),y+e*np.sin(s*pi/2),(ex*c+e*c)*np.cos(t)],-1)
    vv=np.linspace(0,1,31); T=F(a[:,None],vv[None]); T[-1]=T[0]; f=dari_tabel(a,vv,T); K.lembar('kabuto_dalam__'+BH,f,a,vv,0.,.0014,lambda Q:Q-[0,.06,0])
puncak()
# ujung kain yang diselipkan di belakang telinga kanan
c=np.array([[-.098,.064,-.064],[-.112,.046,-.070],[-.108,.010,-.076],[-.112,-.030,-.078]]); Pq=Cs(np.arange(4),c)(np.linspace(0,3,20)); pita_di(K,'kabuto_lilitan__'+BH,Pq,np.repeat(u_(np.array([[-1.,0,-.55]])),20,0),(.0105+.0035*np.linspace(0,1,20))[:,None],.0022)
# ---- tanduk: kain yang digulung rapat menjadi kerucut panjang
base=np.array([.024,.086,.112]); arah=u_(np.array([.26,.72,.64])); L=.185; t=np.linspace(0,1,64); e1=u_(np.cross(arah,[1.,0,0])); cen=base+np.outer(L*t,arah)+np.outer(-.020*t**2,[0,0,1.])+np.outer(.012*t**2,[0,1.,0]); Tt=u_(np.gradient(cen,axis=0)); E1=u_(np.cross(Tt,[1.,0,0])); E2=np.cross(Tt,E1); ua=np.linspace(0,2*pi,29)
rr=(.0210*(1-t)**.75+.0052)*np.clip((1-t)/.03,0,1)**.5; rg=1+.11*(np.abs(np.sin(pi*(t[:,None]*13+ua[None]/(2*pi))))**.5-.6); S=cen[:,None]+(np.cos(ua)[None,:,None]*E1[:,None]+np.sin(ua)[None,:,None]*E2[:,None])*(rr[:,None]*rg)[...,None]; S[:,-1]=S[:,0]; m=kisi(S); ok=(m[1]*(m[0]-np.repeat(cen,29,0))).sum()>0; K.tambah('kabuto_tanduk__'+BH,m[:3] if ok else (m[0],-m[1],m[2][:,::-1]))
w=np.linspace(0,2*pi,25)[:-1]      # dua lilitan pengikat di pangkal tanduk
for d_,r_,o_ in((.000,.0270,.0062),(.012,.0240,.0052)): K.pipa('kabuto_tanduk__'+BH,base+arah*d_+np.outer(np.cos(w)*r_,E1[2])+np.outer(np.sin(w)*r_,E2[2]),o_,True,ns=8)
# ---- anting kiri: koral, ambar, koral, rumbai hitam
K.bola('kabuto_anting__perak',np.array([.0855,-.026,-.014]),.0022,(1,1,1),1); w=np.linspace(0,2*pi,17)[:-1]; K.pipa('kabuto_anting__perak',np.array([.0870,-.0315,-.014])+np.stack([.0016*np.cos(w),.0058*np.cos(w),.0052*np.sin(w)],1),.0009,True,ns=5)
x0,z0=.0885,-.014
for y,r,b in((-.0420,.0050,'koral'),(-.0560,.0092,'ambar'),(-.0700,.0050,'koral')): K.bola('kabuto_anting__'+b,np.array([x0,y,z0]),r,(1,1,1) if b=='koral' else (1,1.02,1),2)
K.pipa('kabuto_anting__tali_hitam',np.array([[x0,-.0365,z0],[x0,-.055,z0],[x0,-.080,z0]]),.0009,ns=5)
for i in range(12): an=i*2.4; d=np.array([np.cos(an),0,np.sin(an)])*.0030*np.sqrt((i+1)/12); K.pipa('kabuto_anting__tali_hitam',np.array([[x0,-.0745,z0]+d*.3,[x0,-.092,z0]+d,[x0,-.118,z0]+d*1.2]),.0010,ns=4)
o={n:m[:3] for n,m in K.hasil().items()}; simpan('kepala.npy',o); jumlah(o)
