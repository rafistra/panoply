# baju pendek dan celana kuning bergaris, sepatu bot kain bergaris, ujung lengan putih seperti cakar; uv tiap jala dihitung dari letaknya di badan -> kain.npy, luar_*.npz
from toolkit import *
pi=np.pi; TL=.64      # panjang satu ubin corak (m)
jubah('baju','kain_harimau',kelim=-.800,kerah='bulat',bahan_kerah='kain_tepi',mekar=.004,gelombang=.005,pita=.016,longgar=-.001,segitiga=11000,kelim_pita=.011,lengan=lambda s,a,no:.0030*ss((s+.10)/.18)+.0012*(1+np.sin(s*70+1.4*no+a*2)))
celana('celana','kain_harimau',gembung=.008,bawah=-1.49,segitiga=7000,kerut=.003)
bot('sepatu','kain_harimau',atas=-1.345,lis='kain_tepi',sol='sol',tebal_sol=.0085,longgar=.003)
o=simpan_kain(); ax=u_(P['hand']-P['elbow']); f1=u_(P['elbow']-P['shoulder'])
S0,S1,S2=P['shoulder']-f1*.05,P['elbow'],P['hand']+ax*.05; l1,l2=np.linalg.norm(S1-S0),np.linalg.norm(S2-S1); _d=np.linspace(0,l1+l2,320); GL=np.where((_d<l1)[:,None],S0+(S1-S0)*(_d/l1)[:,None],S1+(S2-S1)*((_d-l1)/l2)[:,None]); GL=N.gaussian_filter1d(GL,18,axis=0,mode='nearest'); TGL=u_(np.gradient(GL,axis=0)); AL=_d
def sumbu_uv(v,bag):      # u: 0 di depan, 1 di belakang (simetris, jadi tidak ada sambungan); v: sepanjang anggota badan
    a=np.abs(v[:,0]); w=np.stack([a,v[:,1],v[:,2]],1)
    if bag=='badan': u=np.abs(np.arctan2(v[:,0],v[:,2]+.015))/pi; t=v[:,1]-.10*np.cos(u*pi)*.5
    elif bag=='lengan':      # mengikuti garis tengah lengan yang menekuk halus di siku
        i=cKDTree(GL).query(w)[1]; c,tt=GL[i],TGL[i]; d=w-c; d=d-(d*tt).sum(1,keepdims=True)*tt; r0=np.array([.35,0,1.]); e=u_(r0-tt*(tt@r0)[:,None]); k=np.cross(tt,e); u=np.abs(np.arctan2((d*k).sum(1),(d*e).sum(1)))/pi; t=-(AL[i]+((w-c)*tt).sum(1))+.40
    else: u=np.abs(np.arctan2(v[:,0]-np.sign(v[:,0])*J['knee'][0],v[:,2]-J['knee'][2]))/pi; t=v[:,1]
    return np.stack([.02+.96*u,-t/TL],1)
def bagian(m,bag): f=np.asarray(m[2]); u,g=np.unique(f,return_inverse=True); v=np.asarray(m[0])[u]; return (v,np.asarray(m[1])[u],g.reshape(-1,3),sumbu_uv(v,bag))
H={}
m=o['baju__kain_harimau']; f=np.asarray(m[2]); c=np.asarray(m[0])[f].mean(1); a=np.abs(c[:,0]); u=np.stack([a,c[:,1],c[:,2]],1)-P['shoulder']; s1=np.linalg.norm(u-np.outer(np.maximum(u@f1,0),f1),axis=1); u2=np.stack([a,c[:,1],c[:,2]],1)-P['elbow']; s2=np.linalg.norm(u2-np.outer(np.maximum(u2@ax,0),ax),axis=1); lg=(a>.158)&(np.minimum(s1,s2)<.088)
L_=[bagian((m[0],m[1],f[~lg]),'badan'),bagian((m[0],m[1],f[lg]),'lengan')]; H['baju__kain_harimau']=sambung(L_)
H['celana__kain_harimau']=bagian(o['celana__kain_harimau'],'kaki'); H['sepatu__kain_harimau']=bagian(o['sepatu__kain_harimau'],'kaki')
for n in o: n in H or H.__setitem__(n,o[n])
# ujung lengan putih: selubung di atas kain lengan, sisi punggung tangan lebih panjang, dengan tiga garis jari
q=np.load(SINI+'luar_atas.npz'); lo,h=q['lo'],float(q['h']); G_=np.minimum(q['lg'],.19); w=P['hand']-P['elbow']; LU=np.linalg.norm(w); e1=u_(np.array([1.,0,0])-ax*ax[0]); e2=np.cross(ax,e1); up=np.linspace(-pi,pi,49); K=Kaku()
def CK(a,t): a,t=np.broadcast_arrays(np.asarray(a,float),np.asarray(t,float)); d=np.cos(a)[...,None]*e1+np.sin(a)[...,None]*e2; s=LU-.018-.085+t*(.085+.016*np.exp(-(np.mod(a+pi,2*pi)-pi)**4/.8)); sq=np.minimum(s,LU-.030); c=P['elbow']+ax*sq[...,None]; r=radius(G_,lo,h,c,d,.075); r=N.gaussian_filter(r,(1.2,.8),mode=('wrap','nearest')) if r.ndim==2 and min(r.shape)>5 else r; return P['elbow']+ax*s[...,None]+d*(np.clip(r,.030,.062)+.0026)[...,None]
T_=CK(up[:,None],np.linspace(0,1,13)[None]); T_[-1]=T_[0]; F=dari_tabel(up,np.linspace(0,1,13),T_); N_=arah_luar(F,lambda Q:Q-(P['elbow']+((Q-P['elbow'])@ax)[...,None]*ax)); relief_(K,'baju__kain_putih',F,N_,up,np.linspace(0,1,13),.0,.0034,uv=False); tepi_pipa(K,'baju__kain_putih',di_permukaan(F,N_,up[:-1],1.,.0012),.0036); tepi_pipa(K,'baju__kain_tepi',di_permukaan(F,N_,up[:-1],0.,.0020),.0026)
for a0 in(-.52,0,.52): t=np.linspace(.52,1.,9); K.pipa('baju__cat_hitam',di_permukaan(F,N_,a0*(1-.25*(1-t)),t,.0034),.0016,ns=5)
for n,m in K.hasil().items(): z=sambung([m[:3],tuple(cermin([m[:3]])[0])]); H[n]=sambung([H[n][:3],z]) if n in H else z
# belahan depan dengan lima simpul kain
K=Kaku(); Fd=np.minimum(q['bdn'],.2); ys=np.linspace(-.800,-.165,60); g=np.stack([0*ys,ys,.0+radius(Fd,lo,h,np.stack([0*ys,ys,0*ys-.01],1),np.repeat([[0,0,1.]],60,0),.24)-.01],1); g=N.gaussian_filter1d(g,2,axis=0,mode='nearest')+[0,0,.0022]; K.pipa('baju__kain_tepi',g,.0034,ns=6)
for y0 in(-.205,-.330,-.455,-.580,-.705):
    i=np.argmin(np.abs(ys-y0)); p=g[i]+[0,0,.003]; K.bola('baju__kain_tepi',p+[0,0,.002],.0068,(1,1,.9),1)
    for sg in(1,-1): x=sg*np.linspace(.004,.046,7); z=radius(Fd,lo,h,np.stack([x,0*x+p[1],0*x-.01],1),np.repeat([[0,0,1.]],7,0),.24)-.01+.0028; K.pipa('baju__kain_tepi',np.stack([x,0*x+p[1],z],1),.0026,ns=5); K.bola('baju__kain_tepi',np.array([x[-1],p[1],z[-1]]),.0046,(1,1,.7),1)
for n,m in K.hasil().items(): H[n]=sambung([H[n][:3],m[:3]])
simpan('kain.npy',H); jumlah(H)
# sabuk kain di pinggang
K=Kaku(); YS=-.560; A=np.linspace(-pi,pi,121); CZ=-.015; d=np.stack([np.sin(A),0*A,np.cos(A)],1); r=np.max([radius(Fd,lo,h,np.stack([0*A,0*A+YS+y,0*A+CZ],1),d,.24) for y in(-.02,-.01,0,.01,.02)],0); r=N.gaussian_filter1d(r,1.5,mode='wrap')+.0020
Fs=lambda a,y:(lambda a,y:np.stack([np.interp(np.mod(a+pi,2*pi)-pi,A,r)*np.sin(a),y,CZ+np.interp(np.mod(a+pi,2*pi)-pi,A,r)*np.cos(a)],-1))(*np.broadcast_arrays(np.asarray(a,float),np.asarray(y,float))); Ns=arah_luar(Fs,lambda Q:(Q-[0,0,CZ])*[1,0,1])
relief_(K,'sabuk__kain_sabuk',Fs,Ns,A,np.linspace(YS-.019,YS+.019,7),lambda a,b:.0022+.0012*np.sin(b*420),.0026,uv=False); p=Fs(np.array([.55]),np.array([YS]))[0]; n=Ns(np.array([.55]),np.array([YS]))[0]; K.bola('sabuk__kain_sabuk',p+n*.011,.0165,(1,1.1,.9),2)
for dx,pj in((.016,.20),(-.010,.165)):
    t=np.linspace(0,1,14); a=.55+dx*3*t+dx; yy=YS-.010-pj*t; rr=radius(Fd,lo,h,np.stack([0*t,yy,0*t+CZ],1),np.stack([np.sin(a),0*a,np.cos(a)],1),.28); rr=np.maximum.accumulate(N.gaussian_filter1d(rr,1,mode='nearest'))+.006; Pq=np.stack([rr*np.sin(a),yy,CZ+rr*np.cos(a)],1); Nq=np.stack([np.sin(a),0*a,np.cos(a)],1); pita_di(K,'sabuk__kain_sabuk',Pq,Nq,(.0135+.006*t)[:,None],.0030)
S_={n:m[:3] for n,m in K.hasil().items()}; simpan('sabuk.npy',S_); jumlah(S_)
