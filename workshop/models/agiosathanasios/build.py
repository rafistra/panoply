# Penjaga makam Agios Athanasios sekitar 315 SM menurut lukisan muka makam: kausia, jubah bertepi oker, perisai petir bersayap
import sys; sys.path.insert(0,'/home/claude/zirah/bengkel')
exec(compile(open('/home/claude/zirah/bengkel/greek/kit.py').read(),'greek/kit.py','exec'))
Z=Zirah('agiosathanasios'); K=Z.K
AS='assets/site/armours/agiosathanasios/'
im=kanvas(768,768,'#8f2f28'); d=ImageDraw.Draw(im); W_=im.width
for sg in(1,-1):      # dua sayap putih tegak ke atas dan ke bawah
    for s2 in(1,-1):
        for k in range(7): a=.10+.20*k; L=.40-.030*k; q=np.linspace(0,1,12); w=.026; x=lambda t,o:.5+s2*(np.sin(a)*L*t*1.05+np.cos(a)*o+.015); y=lambda t,o:.5-sg*(.045+np.cos(a)*L*t-np.sin(a)*o*1.); poli(im,[(x(t,w*np.sin(np.pi*min(t*.9+.1,1))**.6),y(t,w*np.sin(np.pi*min(t*.9+.1,1))**.6)) for t in q]+[(x(t,-w*.6*np.sin(np.pi*min(t*.9+.1,1))**.6),y(t,-w*.6*np.sin(np.pi*min(t*.9+.1,1))**.6)) for t in q[::-1]],'#ece5d6' if k%2==0 else '#d8d3cb','#8a8790',2)
for sg in(1,-1):      # lidah api mendatar
    for k in(-2,-1,0,1,2): q=np.linspace(0,1,16); L=.36-.035*abs(k); up=[(.5+sg*(.05+L*t),.5+k*.030*t*(1+.6*t)+.013*np.sin(t*9+k)+.014*(1-t)) for t in q]; dn=[(.5+sg*(.05+L*t),.5+k*.030*t*(1+.6*t)+.013*np.sin(t*9+k)-.014*(1-t)) for t in q[::-1]]; poli(im,up+dn,'#d99b2f' if k%2 else '#eebc54','#8a5518',2)
bulat(im,(.5,.5),.062,'#4f83b5','#28466a',4); bulat(im,(.5,.5),.030,'#d9a53c'); simpan_cat(im,AS+'shield.jpg',aus=.4)
Z.bahan('besi','besi_tempa','perunggu','perunggu_terang','linen','kulit_sabuk','tali_kulit','sol','kayu_tombak','kulit_perisai','tali_pegangan','rambut_kepala','tepi_sepatu',kulit_bot='kulit #3a2c26',abu_ungu='wol_halus #a79bb0',cokelat_ungu='wol_halus #54384a',oker='wol_halus #c79a3c',kempa='wol #e3d8c0',biru='polos #4f83b5',muka=dict(jenis='ubin',peta='shield.jpg'))
Z.sepatu('bot','kulit_bot',tinggi=.095,tepi='tepi_sepatu')
Z.baju('tunik','abu_ungu',hem=-1.120,leher=-.135,lengan=.25,longgar=.008,lengan_prof=[(0,.006),(.25,.024)],kibar=.050,lipat=.028,ikat=-.60)
Z.rambut(janggut=False,nm='rambut',garis=((0,.064),(.55,.060),(.95,.038),(1.25,-.018),(1.50,.005),(1.75,-.045),(2.10,-.095),(3.15,-.108)),tebal=.0080)
H=Helm(Z,AX=.1000,AF=.1170,AB=.1250,CZ=-.012,Yb=.044,Yt=.146,pang=2.,profil=[(0,1),(.08,1.005),(.16,1.06),(.25,1.22),(.35,1.38),(.46,1.45),(.57,1.45),(.67,1.37),(.73,1.31),(.79,1.27),(.87,1.12),(.94,.78),(1,.03)],condong=-.016,relief=lambda t,f:.0030*np.sin(5*t+.6)*np.exp(-((f-.45)/.25)**2)+.0016*np.sin(11*t+2*f)*np.exp(-((f-.5)/.3)**2)+.0012*np.sin(3*t-1)*(f>.6)); H.kubah('kempa',gulung=.0026,nv=49)
Z.jubah_mulus('jubah','cokelat_ungu',y1=-1.44,geser=-58,lebar=84.,bros='perunggu_terang',lipat=.018,tepi='oker',tepi_w=.100)
T=Kaku(); b=dory(T,L_atas=2.10,bawah=-1.10,mata=.35,r=.0150,tumit='besi')
S=Kaku(); dl,bl,HZ=aspis(S,R=.45,dalam_=.095,bibir=.065,bibir_b='biru',porpax='perunggu',tali='tali_pegangan',anyam=False)
Z.ikut=dict(rambut='tunik')
Z.selesai(['bot','tunik','helm','jubah','tombak','perisai'],'jubah',kanan=dict(K=T,grup='tombak',nama='tombak',r=.0150,titik=(-.42,-.52,.235),lantai=b),perisai=dict(K=S,dalam=dl,belakang=bl,HZ=HZ,r=.0082,hadap=65))
