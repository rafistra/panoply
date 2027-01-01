# senapan sumbu (tanegashima): laras segi delapan, popor pendek, kancing kuningan di sisi kanan, sumbu -> senapan.npy
# ruang sendiri: y dari popor ke moncong, z ke atas (arah bidik), x ke kiri. y=0 di genggaman (leher popor)
from toolkit import *
K=Kaku(); LL,YL=.990,.085        # panjang laras, letak pangkal laras
def profil(nm,y,x,z,w,t,nj=16,pang=2.6):      # batang berpenampang superelips di sepanjang y; w setengah lebar (x), t setengah tinggi (z)
    y,x,z,w,t=[np.broadcast_to(np.asarray(q,float),np.shape(y)) for q in(y,x,z,w,t)]; a=np.arange(nj)*2*np.pi/nj; c=np.sign(np.cos(a))*abs(np.cos(a))**(2/pang); s=np.sign(np.sin(a))*abs(np.sin(a))**(2/pang); S=np.stack([np.stack([x+w*i,y,z+t*j],1) for i,j in zip(c,s)],1); v_,n,f=kisi(S,True); cc=np.repeat(np.stack([x,y,z],1),nj,0); K.tambah(nm,(v_,n,f) if ((v_-cc)*n).sum()>0 else (v_,-n,f[:,::-1]))
    for e,sg in((0,-1.),(-1,1.)): q=np.vstack([S[e],S[e].mean(0)]); j=np.arange(nj); f=np.stack([j,(j+1)%nj,np.full(nj,nj)],1); fn=np.cross(q[f[0,1]]-q[f[0,0]],q[f[0,2]]-q[f[0,0]]); K.tambah(nm,(q,np.tile([0,sg,0.],(nj+1,1)),f if fn[1]*sg>0 else f[:,::-1]))
# popor: dari ujung pipi yang melengkung turun sampai bawah laras
y=np.array([-.190,-.186,-.165,-.135,-.100,-.060,-.020,.020,.060,.095,.140,.300,.600,.900,YL+LL-.045,YL+LL-.040]); z=np.array([-.082,-.081,-.076,-.066,-.050,-.034,-.024,-.019,-.016,-.014,-.013,-.0125,-.012,-.0115,-.011,-.011]); w=np.array([.012,.015,.0165,.0165,.0155,.0145,.0145,.0165,.0185,.0185,.0180,.0165,.0150,.0140,.0135,.0125]); t=np.array([.019,.024,.027,.026,.022,.0175,.0160,.0170,.0180,.0180,.0165,.0140,.0120,.0110,.0105,.0095])
ys=np.linspace(0,1,70); u0=np.linspace(0,1,len(y)); from scipy.interpolate import PchipInterpolator as Pc; yy=Pc(u0,y)(ys); g=lambda q:Pc(y,q)(yy); profil('senapan__kayu',yy,0.,g(z),g(w),g(t),18,2.8)
# laras segi delapan dengan moncong menebal
a=np.pi/8+np.arange(8)*np.pi/4; yb=np.r_[YL-.012,YL,YL+.03,YL+.40,YL+LL-.055,YL+LL-.045,YL+LL-.002,YL+LL]; rb=np.array([.0125,.0140,.0140,.0118,.0106,.0132,.0136,.0125]); zb=.0060
S=np.stack([np.stack([rb*np.cos(x),yb,zb+rb*np.sin(x)],1) for x in a],1)
for i in range(8): q=np.stack([S[:,i],S[:,(i+1)%8]],1); m=kisi(q); c=np.stack([0*yb,yb,0*yb+zb],1); K.tambah('senapan__besi_laras',m if (m[1].reshape(q.shape)*(q-c[:,None])).sum()>0 else (m[0],-m[1],m[2][:,::-1]))
for e,sg in((0,-1.),(-1,1.)): q=np.vstack([S[e],S[e].mean(0)]); j=np.arange(8); f=np.stack([j,(j+1)%8,0*j+8],1); fn=np.cross(q[f[0,1]]-q[f[0,0]],q[f[0,2]]-q[f[0,0]]); K.tambah('senapan__besi_laras',(q,np.tile([0,sg,0.],(9,1)),f if fn[1]*sg>0 else f[:,::-1]))
e_=np.arange(12)*np.pi/6; ym=YL+LL+.0004; q=np.vstack([np.stack([.0072*np.cos(e_),0*e_+ym,zb+.0072*np.sin(e_)],1),[[0,ym,zb]]]); j=np.arange(12); f=np.stack([j,(j+1)%12,0*j+12],1); fn=np.cross(q[1]-q[0],q[12]-q[0]); K.tambah('senapan__gelap',(q,np.tile([0,1.,0],(13,1)),f if fn[1]>0 else f[:,::-1]))      # lubang laras
for yv,h in((YL+.030,.0060),(YL+LL-.030,.0055)): K.pipa('senapan__besi_laras',np.array([[0,yv-.006,zb+.0125],[0,yv,zb+.0125+h],[0,yv+.006,zb+.0125]]),[.0022,.0026,.0022],ns=6)      # bidikan
for yv in(YL+.26,YL+.55,YL+.80): a2=np.linspace(-.42*np.pi,1.42*np.pi,15); i=np.interp(yv,y,z),np.interp(yv,y,w),np.interp(yv,y,t); K.isi('senapan__kuningan',[Sj.pita(np.stack([(i[1]+.0008)*np.cos(a2),0*a2+yv,np.where(np.sin(a2)>0,zb+.0128*np.sin(a2),i[0]+(i[2]+.0008)*np.sin(a2)) if False else np.where(np.sin(a2)>0,zb+.0122*np.sin(a2),zb*(1+np.sin(a2))*.0+i[0]*-np.sin(a2)-(i[2]+.0008)*-np.sin(a2)*1. if False else i[0]+(i[2]+.0008)*np.sin(a2)+(zb-i[0])*(1+np.sin(a2)))],1),[0,1,0],.0012,.0050)])      # gelang pengikat laras
# kancing: pelat kuningan, ular penjepit sumbu, mangkuk mesiu, pelatuk. Sisi kanan = -x
xk=-.0178
def pelat(nm,P_,x0,x1):      # lempeng datar bertepi P_ (y,z) antara x0 dan x1
    P_=np.asarray(P_,float); n=len(P_); c=P_.mean(0)
    for x,sg in((x0,-1.),(x1,1.)): q=np.vstack([np.c_[np.full(n,x),P_],[x,*c]]); j=np.arange(n); f=np.stack([j,(j+1)%n,0*j+n],1); fn=np.cross(q[f[0,1]]-q[f[0,0]],q[f[0,2]]-q[f[0,0]]); K.tambah(nm,(q,np.tile([sg,0,0.],(n+1,1)),f if fn[0]*sg>0 else f[:,::-1]))
    R=np.vstack([P_,P_[:1]]); S=np.stack([np.c_[np.full(n+1,x0),R],np.c_[np.full(n+1,x1),R]],1); m=kisi(S); K.tambah(nm,m if (m[1].reshape(S.shape)[...,1:]*(R-c)[:,None]).sum()>0 else (m[0],-m[1],m[2][:,::-1]))
pelat('senapan__kuningan',[(-.055,-.026),(.085,-.022),(.098,-.014),(.090,-.005),(-.030,-.010),(-.055,-.016)],xk-.0030,xk+.004)
for q in((-.045,-.021),(.086,-.013)): K.bola('senapan__besi_gelap',[xk-.003,*q],.0030,(.6,1,1),1)
h=Cs(range(5),np.array([[xk-.006,-.010,-.014],[xk-.008,-.006,.012],[xk-.008,.016,.034],[xk-.007,.046,.036],[xk-.006,.062,.026]]))(np.linspace(0,4,26)); K.pipa('senapan__kuningan',h,np.linspace(.0046,.0034,26),ns=8); K.bola('senapan__kuningan',h[0],.0068,(.8,1,1),1)      # ular (hibasami)
K.isi('senapan__kuningan',[Sj.pita(np.stack([0*ys[:5]+xk-.006,np.linspace(.060,.075,5),np.linspace(.0275+s,.0165+s,5)],1),[1,0,0],.0016,.0042) for s in(.0028,-.0028)])
pelat('senapan__besi_laras',[(.072,-.004),(.104,-.004),(.104,.004),(.072,.004)],xk-.010,xk+.006); pelat('senapan__kuningan',[(.074,.004),(.110,.004),(.110,.0062),(.074,.0062)],xk-.011,xk+.004)      # mangkuk mesiu dan tutupnya
pelat('senapan__kuningan',[(.106,-.006),(.110,-.006),(.110,.026),(.106,.026)],xk-.012,xk+.006)      # pelindung percikan
q=Cs(range(4),np.array([[0,.004,-.034],[0,.002,-.046],[0,-.006,-.056],[0,-.016,-.060]]))(np.linspace(0,3,12)); K.pipa('senapan__kuningan',q,np.linspace(.0030,.0026,12),ns=7); K.bola('senapan__kuningan',q[-1],.0042,(1,1,1),1)      # pelatuk tanpa pelindung
K.pipa('senapan__kayu_pelantak',np.array([[0,YL+.28,-.0245],[0,YL+LL+.004,-.0228]]),.0042,ns=8); K.bola('senapan__kayu_pelantak',[0,YL+LL+.006,-.0228],.0050,(1,1,1),1)
# sumbu: terjepit di ular, lalu melingkar ke bawah popor
q=Cs(range(7),np.array([[xk-.006,.082,.010],[xk-.006,.062,.0255],[xk-.012,.035,.050],[xk-.016,-.010,.040],[xk-.014,-.050,-.010],[xk-.006,-.085,-.040],[xk+.004,-.100,-.058]]))(np.linspace(0,6,60)); utas(K,'senapan__sumbu',q,.0034,.012,3,5); K.bola('senapan__bara',q[0],.0030,(1,1,1),1)
ya=-.112; zc,ww,tt=[np.interp(ya,y,q_) for q_ in(z,w,t)]
for i in range(3): e=np.linspace(0,2*np.pi,29)[:-1]; K.pipa('senapan__sumbu',np.stack([(ww+.0026)*np.cos(e),np.full(28,ya+i*.0066),zc-.002*i*-1+(tt+.0026)*np.sin(e)],1),.0033,True,ns=6)
D={n:m[:3] for n,m in K.hasil().items()}; simpan('senapan.npy',D); jumlah(D); al=np.concatenate([m[0] for m in D.values()]); print('panjang cm',round(np.ptp(al[:,1])*100,1))
