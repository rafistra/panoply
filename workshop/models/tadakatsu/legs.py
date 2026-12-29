# suneate (29 cm, bilah shino di rami biru tua), haidate (51,5 cm, kain kesemek dengan rantai, karuta, shino, krisan di lutut), tali waraji -> kaki.npy
from toolkit import *
exec(pinjam('body.py',[('-1.532,-1.176','-1.532,-1.242')],sampai='for a,b_ in((-92,-1),(1,112))'))
# ================= suneate =================
us=np.linspace(W(-122),W(122),31); vs=np.linspace(yt,yb,11); KK.lembar('suneate__rami_biru',Ssu,us,vs,-.0040,.0030,rl); A_,V_=tepian(Ssu,us,vs); q,_=tata(Ssu,A_,V_,-.0022,rl); KK.pipa('suneate__kulit_nila',q,.0032,True,ns=6)
KK.isi('suneate__rantai',muka(Ssu,np.linspace(W(-92),W(106),33),np.linspace(yt-.012,yb+.012,11),-.0010,.0010,rl))
PS=np.radians(np.linspace(-84,98,8))
for i,p in enumerate(PS):
    ya,yz=yt-.016-.006*abs(i-3.4)/3.5,yb+.016; s=np.linspace(ya,yz,13); q,n=tata(Ssu,p,s,.0002,rl); KK.isi('suneate__lak',cembung(q,n,.0098,.0046,7))
    for y in(ya-.020,(ya+yz)/2,yz+.020): q,_=tata(Ssu,p,y,.0050,rl); KK.bola('suneate__lak',q,.0022,(1,1,1),0)
for y in(yt-.022,yb+.030):   # dua tali kain mengikat di belakang betis
    p=np.linspace(-np.pi,np.pi,49); q=Ssu(p,y,.0085); r=np.where(np.abs(p)<W(104),.0056,.0005); r=g1(r,2.); d=arah(p); KK.isi('suneate__tali_hitam',[Sj.pita(q+d*r[:,None],[0,1,0],.0022,.0060)]); simpul(KK,'suneate__tali_hitam',q[0]+d[0]*.0020,d[0],[0,1,0],.024,.0026,.8,5)
exec(pinjam('body.py',dari='# tali waraji',sampai='# ================= haidate'))
exec(pinjam('body.py',[('-1.150,64','-1.172,64'),('YH0,YH1=-.655,-1.135','YH0,YH1=-.655,-1.165'),('.108+(.151-.108)','.108+(.151-.108)')],dari='# ================= haidate',sampai="us=np.linspace(-1,1,25); KH.lembar('haidate__kain_hitam'"))
# ================= haidate =================
us=np.linspace(-1,1,25); KH.lembar('haidate__kain_kesemek',Sh,us,np.linspace(0,1,17),0.,.0026,rh)
A_,V_=tepian(Sh,us,np.linspace(.36,1,18)); q,_=tata(Sh,A_[24:],V_[24:],.0014,rh); KH.pipa('haidate__kulit_nila',q,.0032,ns=6); q,_=tata(Sh,us,us*0+.36,.0028,rh); KH.pipa('haidate__kulit_nila',q,.0022,ns=5)
KH.isi('haidate__rantai',muka(Sh,np.linspace(-.955,.955,27),np.linspace(.372,.985,16),.0028,.0010,rh))
KL=np.linspace(-.82,.82,8); d_=.090
for r_ in range(3):
    for a in KL: karuta(KH,'haidate',Sh,a-d_,a+d_,.385+r_*.074,.385+r_*.074+.062,.0040,rh)
for a in KL: s=np.linspace(.622,.842,9); q,n=tata(Sh,a,s,.0040,rh); KH.isi('haidate__lak',cembung(q,n,.0092,.0048,7))
for a in KL:
    if a>.12 or a<-.62: karuta(KH,'haidate',Sh,a-d_,a+d_,.866,.866+.092,.0040,rh)
c,n=tata(Sh,-.30,.915,.0056,rh); krisan(KH,'haidate__lakkrisan',c,n,[0,1,0],.0300,.0110)
dua(KH)
exec(pinjam('body.py',dari='# tali pinggang haidate',sampai='# ================= badan zirah',ganti=[('haidate__kain_hitam','haidate__kain_kesemek')]))
D=K.hasil(); simpan('kaki.npy',D); jumlah(D)
