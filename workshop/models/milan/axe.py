"""kapak perang (azza / pollaxe): ruang lokal, y=0 titik genggam, Z = ke arah mata kapak"""
from toolkit import *
k=Kaku(); BAWAH,ATAS=-1.1145,.640   # gagang dari dekat lantai sampai pangkal kepala
b_='kapak__baja'; ro=.0148
y=np.linspace(BAWAH+.03,ATAS,40); k.loft('kapak__kayu',y,0*y,ro+0*y,ro*1.12+0*y,8,2.6)
# paku bawah (queue) dan selongsong
k.loft(b_,np.array([BAWAH-.022,BAWAH-.018,BAWAH+.012,BAWAH+.016,BAWAH+.07,BAWAH+.072]),0,np.array([.0015,.0040,.0100,.0165,.0168,.0160]),np.array([.0015,.0040,.0100,.0180,.0184,.0176]),12,2.2)
# cakram pelindung tangan
a=np.arange(36)*2*np.pi/36; yr=.150; rr=np.array([.013,.030,.044,.0455,.044,.030,.013]); yy=np.array([.0036,.0030,.0008,-.0006,-.0020,-.0002,.0002]); G=np.stack([rr[:,None]*np.cos(a),yr+np.repeat(yy[:,None],36,1)*1.4,rr[:,None]*np.sin(a)],-1); m=kisi(G,True); c=np.array([0,yr+.001,0]); m=m if (m[1]*(m[0]-c)*[1,6,1]).sum()>0 else (m[0],-m[1],m[2][:,::-1]); k.tambah(b_,m); k.loft(b_,np.array([yr-.012,yr-.011,yr+.011,yr+.012]),0,np.array([.0160,.0178,.0178,.0160]),np.array([.0175,.0194,.0194,.0175]),12,2.4)
# langet: empat bilah baja di sepanjang gagang bagian atas, berpaku
for d in((1,0),(-1,0),(0,1),(0,-1)):
    d=np.array([d[0],0,d[1]],float); q=np.linspace(yr+.012,ATAS+.02,14); r=ro+.0010 if d[0] else ro*1.12+.0010; p=np.stack([0*q,q,0*q],1)+d*r; tali(k,b_,p,d,.0070,.0024)
    for yy_ in(.22,.34,.46,.58): kepala(k,'kapak__kuningan',np.array([0,yy_,0])+d*(r+.0012),d,.0032)
# kepala: selongsong, mata kapak, palu, duri atas
Y0=ATAS+.030; k.loft(b_,np.array([ATAS-.030,ATAS-.028,Y0-.024,Y0+.030,Y0+.034]),0,np.array([.0185,.0200,.0205,.0195,.0150]),np.array([.0195,.0212,.0220,.0205,.0150]),16,3.)
u=np.linspace(0,1,26); w=np.linspace(-1,1,25)     # mata kapak: pangkal sempit, mata melengkung lebar
def Ax(u,w): u,w=np.broadcast_arrays(u,w); h=.021+.056*u**1.9; z=.016+.092*u-.020*u*w**2*np.abs(w)**.2; return np.stack([0*u,Y0+w*h+.0*u,z],-1)
U,Wg=np.meshgrid(u,w,indexing='ij'); S=Ax(U,Wg); tb=np.interp(U,[0,.75,1],[.0062,.0036,.0003])*np.clip((1-np.abs(Wg))/.10,.12,1)**.5
for sg in(1,-1): A=S+np.stack([sg*tb,0*tb,0*tb],-1); m=kisi(A); k.tambah(b_,m if m[1][:,0].sum()*sg>0 else (m[0],-m[1],m[2][:,::-1]))
for w0 in(-1,1): e=S[:,0 if w0<0 else -1]; t_=tb[:,0 if w0<0 else -1]; G=np.stack([e+np.stack([t_,0*t_,0*t_],1),e-np.stack([t_,0*t_,0*t_],1)],1); m=kisi(G); k.tambah(b_,m if m[1][:,1].sum()*w0>0 else (m[0],-m[1],m[2][:,::-1]))
def putar(L): return [(m[0]@np.array([[1,0,0],[0,0,-1.],[0,1.,0]]).T,m[1]@np.array([[1,0,0],[0,0,-1.],[0,1.,0]]).T)+tuple(m[2:]) for m in L]   # y -> z
pal=loft(np.array([.012,.013,.040,.046,.066,.069]),0,np.array([.0170,.0175,.0150,.0215,.0235,.0220]),np.array([.0185,.0190,.0165,.0235,.0255,.0240]),16,5.); pal=[(m[0]*[1,1,1],)+tuple(m[1:]) for m in pal]; R=np.array([[1.,0,0],[0,0,1.],[0,-1.,0]])   # y -> -z
k.isi(b_,pindah(pal,R,(0,Y0,0)))
for i in(-1,0,1):
    for j in(-1,0,1):   # muka palu bergigi
        gg=loft(np.array([.068,.0755]),0,np.array([.0068,.0012]),np.array([.0072,.0012]),4,2.); k.isi(b_,pindah([(m[0]+[i*.0138,0,j*.0150],)+tuple(m[1:]) for m in gg],R,(0,Y0,0)))
q=np.array([Y0+.028,Y0+.040,Y0+.052,Y0+.10,Y0+.165,Y0+.172]); k.loft(b_,q,0,np.array([.0130,.0105,.0112,.0072,.0020,.0004]),np.array([.0130,.0105,.0112,.0072,.0020,.0004]),4,2.)
for s in(1,-1): kepala(k,'kapak__kuningan',np.array([s*.0205,Y0,0]),np.array([s,0,0.]),.0062,.6,12)
simpan('kapak',k)
