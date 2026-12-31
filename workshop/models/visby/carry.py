# kapak satu tangan dan perisai kayu berbentuk setrika (ruang sendiri) -> bawaan.npy, perisai.npy
from toolkit import *
K=Kaku()
# ================= kapak: gagang 75 cm, kepala 16 cm, mata 12 cm. Titik nol di tempat genggaman, gagang sepanjang y, mata ke arah +x =================
y=np.r_[-.150,-.149,-.144,np.linspace(-.13,.585,30),.594,.596]; k=np.clip((-.09-y)/.06,0,1); w=.0142+.0030*k**2; w[[0,-1]]=.004; w[[1,-2]]=.0125; t=.0112+.0012*k; t[[0,-1]]=.003; t[[1,-2]]=.0098; K.loft('kapak__kayu_gagang',y,0.*y-.006*np.clip((-.02-y)/.13,0,1)**1.6,w,t,16,2.3)
YH=.560; s=np.r_[-.032,-.0315,np.linspace(-.029,.018,9),np.linspace(.028,.120,15),.1240]; ya=np.interp(s,[-.032,-.026,.016,.045,.075,.100,.124],[.020,.0225,.0225,.0235,.0320,.0440,.0570]); yb=np.interp(s,[-.032,-.026,.016,.045,.075,.100,.124],[-.020,-.0225,-.0225,-.0240,-.0350,-.0490,-.0640]); ya,yb=[N.gaussian_filter1d(v,1.) for v in(ya,yb)]
tz=np.interp(s,[-.032,-.029,0,.018,.036,.060,.112,.124],[.0110,.0140,.0168,.0140,.0062,.0036,.0022,.0002]); u=np.linspace(-1,1,13); lk=.012*np.clip((s-.06)/.064,0,1)[:,None]**2*(1-u**2)
for z in(1,-1):
    S=np.stack([s[:,None]+lk,YH+(ya+yb)[:,None]/2+(ya-yb)[:,None]/2*u,z*tz[:,None]*np.clip(1-np.abs(u)**8,0,1)**.5],-1); m=kisi(S); a,n,f=m[:3] if m[1][:,2].sum()*z>0 else (m[0],-m[1],m[2][:,::-1]); tj=a[f][:,:,0].min(1)>.098
    for nm,kk in(('kapak__besi_gelap',~tj),('kapak__baja',tj)): g=f[kk]; i,g=np.unique(g,return_inverse=True); K.tambah(nm,(a[i],n[i],g.reshape(-1,3)))
G=K.hasil(); al=np.concatenate([m[0] for m in G.values()]); print('kapak cm',(np.ptp(al,axis=0)*100).round(1)); simpan('bawaan.npy',{n:m[:3] for n,m in G.items()}); jumlah(G)
# ================= perisai: 60 x 48 cm, tebal 1 cm, sedikit melengkung. Titik nol di tengah, z keluar =================
H=Kaku(); YA,YB,HW,TB,RL=.270,-.330,.240,.0095,.62
lebar=lambda v:HW*np.clip(1-np.clip((v-.22)/.78,0,1)**2.05,0,1)**.92      # v: 0 di tepi atas, 1 di ujung bawah
muka=lambda x:np.sqrt(RL**2-x**2)-RL; yy=lambda v:YA+(YB-YA)*v
v=np.r_[0,.006,np.linspace(.02,.96,26),.985,.9985]; u=np.linspace(-1,1,25); U,V=np.meshgrid(u,v); X=U*lebar(V); Y=yy(V)+.012*(1-V)*(1-(X/HW)**2)*0; uv=np.stack([Y/.6,X/.6+.5],-1).reshape(-1,2)
for z,o,nm in((1,0.,'perisai__kayu'),(-1,-TB,'perisai__kayu')): m=kisi(np.stack([X,Y,muka(X)+o],-1)); H.tambah(nm,(m[:3] if m[1][:,2].sum()*z>0 else (m[0],-m[1],m[2][:,::-1]))+(uv,))
vt=np.linspace(0,.9985,34); L=np.vstack([np.stack([np.linspace(-1,1,21)[:-1]*HW,np.full(20,YA)],1),np.stack([lebar(vt),yy(vt)],1),np.stack([-lebar(vt),yy(vt)],1)[::-1][1:-1]]); c=np.c_[L,muka(L[:,0])-TB/2]; d=np.gradient(np.vstack([c[-1:],c,c[:1]]),axis=0)[1:-1]
a=np.linspace(0,2*np.pi,11); sp=lambda q:np.sign(q)*np.abs(q)**.7; kel=u_(np.c_[-d[:,1],d[:,0],0*d[:,0]]); kel=kel*np.sign((kel*(c-[0,0,c[:,2].mean()])).sum(1,keepdims=True)); R=np.stack([c+kel*(-.0045+.0085*sp(np.cos(q)))+np.array([0,0,1.])*(TB/2+.0020)*sp(np.sin(q)) for q in a],1); R=np.concatenate([R,R[:1]]); m=kisi(R); pt=np.repeat(np.concatenate([c,c[:1]])-np.concatenate([kel,kel[:1]])*.0045,11,0); H.tambah('perisai__kulit_tepi',m[:3] if ((m[0]-pt)*m[1]).sum()>0 else (m[0],-m[1],m[2][:,::-1]))
for i in range(0,len(c),3):      # paku kecil di pinggiran kulit
    p=c[i]-kel[i]*.0078; H.isi('perisai__paku',[x for x in(lambda k:(paku(k,'q',np.array([p+[0,0,TB/2+.0016]]),[0,0,1.],.0026,.0014),k.Z['q'])[1])(Kaku())])
o=H.hasil(); simpan('perisai.npy',o); jumlah(o)
