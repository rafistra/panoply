# topi, tirai rantai helm -> mam_kain.npy
R_=open('skeleton.py').read(); exec(R_[:R_.index("# ---- sarung tangan rantai")])
lapis={}; body=trimesh.Trimesh(v,Fb,process=False); rng=np.random.default_rng(3); M=np.load('mam_medan.npz')
h=.003; g2=Grid([-.30,-.42,-.24],[.30,.22,.24],h); X2,Y2,Z2=g2.X,g2.Y,g2.Z; e0=bertanda(g2,body); S=g2.S; T=lambda f,r,sm=.004:g2.tutup(f,r,sm,1)
d=np.where(Y2>-.115,np.maximum(e0,np.abs(X2)-.0795),e0); n2=S(rng.standard_normal(g2.n).astype(np.float32),.02); n2/=n2.std(); a2=np.arctan2(X2,Z2+.02)
dh=np.minimum(S(T(np.maximum(d,-.02-Y2),.05),.004),np.maximum(d,-.02-Y2)+.0015); bw=(.034-.20*np.clip(.05-Z2,0,.16))-Y2
tp=dh-.0062-.0012*np.abs(np.sin(a2*4))-.0004*n2; jala(g2,'topi__kuninglah',mx(tp,-(tp+.0050),bw),6000)
jala(g2,'topi__tiraz',mx(tp-.0014,-(tp+.0042),np.abs(bw+.010)-.0060),2400)
qq=N.map_coordinates(M['hit'],[((A-M['lo'][i])/float(M['h'])) for i,A in enumerate((X2,Y2,Z2))],order=1,mode='constant',cval=.2)
# tirai: turun dari tepi helm (elips), menutup leher, terbuka di wajah
he=(np.sqrt((X2/.1015)**2+((Z2-0.)/.1165)**2)-1)*.108; he=np.maximum(he,np.abs(Y2-.030)-.020)
isi=mn(d-.004,qq,he); dm=np.minimum(T(isi,.070,.005),isi); w=np.clip((-.05-Y2)/.10,0,1); dm=np.minimum(S(dm,.004),isi)-.0010-w*np.clip(.0016+.0012*n2+.0020*np.sin(a2*12+1.4*n2),0,.006)
muka=(np.sqrt((X2/.060)**2+((Y2+.028)/.086)**2)-1)*.060; klim=np.where(Y2>-.10,-.05,np.sqrt(X2**2+(Y2+.120)**2+(Z2+.012)**2)-.196+.004*n2)
jala(g2,'kabuto_tirai__rantai',mx(dm-.0046,-(dm+.0010),np.where(Z2>0,-muka,-1.),klim,Y2-.040),13000)
A1=np.load('mam_a.npy',allow_pickle=True).item(); np.save('mam_kain.npy',np.array({**A1,**lapis},dtype=object),allow_pickle=True)
np.savez_compressed('mam_kepala.npz',luar=np.maximum(dm-.0046,klim).astype(np.float32),lo=g2.lo,h=h)
