# topi besi berpinggir lebar: empat lempeng dipaku di balik dua pita yang bersilangan, lapisan dalam, tali dagu -> kepala.npy
from toolkit import *
K=Kaku(); q=np.load(SINI+'luar_kepala.npz'); un,lo,h=np.minimum(q['un'],.2),q['lo'],float(q['h']); W=np.radians
for y in(.03,.06,.09,.12): a=np.linspace(0,2*np.pi,73)[:-1]; r=radius(un,lo,h,np.array([0,y,0]),np.stack([np.sin(a),0*a,np.cos(a)],1),.16); p=np.stack([r*np.sin(a),r*np.cos(a)],1); print('  tudung y',y,'x',p[:,0].min().round(3),p[:,0].max().round(3),'z',p[:,1].min().round(3),p[:,1].max().round(3))
AX,AZ,CZ,YR,HD=.1010,.1200,-.0060,.040,.140; TB=.0014; rujuk=lambda Q:Q-[0,.03,CZ]
def kubah(t,ph,o=0.):      # kubah agak meruncing
    t,ph=np.broadcast_arrays(np.asarray(t,float),np.asarray(ph,float)); c=np.cos(ph)**.88; p=np.stack([AX*c*np.sin(t),HD*np.sin(ph),AZ*c*np.cos(t)],-1); n=u_(p/np.array([AX,HD,AZ])**2); return p+n*(np.asarray(o)[...,None] if np.ndim(o) else o)+[0,YR,CZ]
t=np.linspace(0,2*np.pi,73)[:-1]
for y in(.05,.08,.11,.14): d=np.stack([np.sin(t),0*t,np.cos(t)],1); r=radius(un,lo,h,np.array([0,y,CZ]),d,.16); ph=np.arcsin((y-YR)/HD); k=kubah(t,np.full(72,ph))-[0,0,CZ]; print('  ruang topi mm y',y,round((np.hypot(k[:,0],k[:,2])-r).min()*1000,1))
for i in range(4): t0=i*np.pi/2; K.lembar('kabuto_kubah__besi_topi',lambda u,v,t0=t0:kubah(t0+W(1)+u*W(88),v*W(87)),np.linspace(0,1,17),np.linspace(0,1,15),-TB-.0003,TB,rujuk)
def pita_(t0,p0,p1,w=.0135,nm='kabuto_pita__besi_gelap'):      # pita melengkung di atas kubah, di bidang t0
    e=np.array([np.cos(t0),0,-np.sin(t0)]); S=lambda a,b:(lambda c:c+u_(rujuk(c))*0+e*(a*w)[...,None]-u_(rujuk(c))*((a*w)**2/(2*.105))[...,None])(kubah(np.full(np.shape(b),t0),b)); K.lembar(nm,lambda a,b:S(*np.broadcast_arrays(np.asarray(a,float),np.asarray(b,float))),np.linspace(-1,1,7),np.linspace(p0,p1,19),.0002,.0017,rujuk); return S
SS=[pita_(i*np.pi/2,W(-2),W(89.5)) for i in range(4)]
K.bola('kabuto_pita__besi_gelap',kubah(0.,np.pi/2)+[0,.0010,0],.0100,(1,.38,1),2)
for S in SS:
    for s_ in(1,-1): b=W(np.array([14,30,46,62])); P_=S(np.full(4,s_*.66),b); n=u_(rujuk(P_)); paku(K,'kabuto_pita__paku',P_+n*.0017,n,.0030,.0019)
# pinggir lebar, dipaku pada pita keliling; tepinya digulung
def Sp(t,v):
    t,v=np.broadcast_arrays(np.asarray(t,float),np.asarray(v,float)); s=np.clip(v,0,1); naik=np.clip(-v,0,1); L=.054; x=AX+.0010+L*(.10*s+.90*s**1.0); z=AZ+.0010+(L-.003)*s; y=YR+.0015+.020*naik-.030*s**1.25-.004*np.sin(np.pi*s)*0; k=1-.010*naik; return np.stack([x*k*np.sin(t),y,CZ+z*k*np.cos(t)],-1)
th=np.linspace(0,2*np.pi,97); lr=lambda Q:(Q-[0,-.30,CZ]); K.lembar('kabuto_pinggir__besi_topi',lambda t,v:Sp(t,v),th,np.r_[np.linspace(-1,0,5),np.linspace(0,1,13)[1:]],.0006,TB,lambda Q:(Q-[0,YR-.06,CZ])); e=Sp(th[:-1],1.); K.pipa('kabuto_pinggir__besi_topi',e+[0,.0010,0],.0025,True,ns=8)
a=np.linspace(0,2*np.pi,29)[:-1]+.11; P_=Sp(a,np.full(28,-.55)); n=u_((P_-[0,0,CZ])*[1,0,1]); paku(K,'kabuto_pinggir__paku',P_+n*.0020,n,.0032,.0020)
# lapisan dalam dan tali dagu yang mengikuti permukaan tudung
K.lembar('kabuto_dalam__lapis',lambda t,p:kubah(t,p),np.linspace(0,2*np.pi,49),np.linspace(W(-1),W(84),11),-.0050,.0030,rujuk)
c0=np.array([0,-.012,-.004]); a=np.linspace(W(-104),W(104),61); al=u_(np.array([0,-1.,.62])); d=np.sin(a)[:,None]*np.array([1.,0,0])+np.cos(a)[:,None]*al; r=radius(un,lo,h,np.broadcast_to(c0,d.shape),d,.18); r=N.gaussian_filter1d(N.maximum_filter1d(r,5),2.5,mode='nearest'); p=c0+d*(r+.0030)[:,None]; K.isi('kabuto_tali__kulit_tepi',[Sj.pita(p,np.repeat(u_(np.cross([1.,0,0],al))[None],61,0),.0026,.0085)])
i=44; n=d[i]; tg=u_(p[i+1]-p[i-1]); w=u_(np.cross(n,tg)); q4=bulatkan(.017,.024,.004,4); K.pipa('kabuto_tali__besi',p[i]+n*.0026+q4[:,:1]*tg+q4[:,1:]*w,.0015,True,ns=6); K.pipa('kabuto_tali__besi',np.array([p[i]+n*.0036-tg*.008,p[i]+n*.0036+tg*.008]),.0011,ns=6)
G=K.hasil(); al=np.concatenate([m[0] for n,m in G.items() if 'tali' not in n]); print('topi cm',np.ptp(al,axis=0).round(3)*100); simpan('kepala.npy',{n:m[:3] for n,m in G.items()}); jumlah(G)
