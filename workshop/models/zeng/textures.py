# kulit berlak hitam kecokelatan dengan merah samar di bawahnya, dan muka perisai dengan 64 petak naga, burung, dan awan (digambar sendiri)
import sys; sys.path.insert(0,'/home/claude/zirah/bengkel/zeng'); from toolkit import tekstur_lempeng
exec(compile(open('/home/claude/zirah/bengkel/ornament.py').read(),'ornament.py','exec')); DEST='/home/claude/zirah/page/armours/zeng'; os.makedirs(DEST,exist_ok=True); import run; DEST=run.alih(DEST); pi=np.pi
tekstur_lempeng(DEST,'lacquer_small',dasar=(24,27,38),logam=0.,kasar=.34,karat=.30,warna_karat=(28,40,84),gelap=.25,ukur=(256,192),seed=21,tempaan=.45,kilap_tepi=.5)
W,H=768,768; b=Bidang(W,H,(42,29,25)); n2,n3,n1=nz(H,W,22,4),nz(H,W,70,5),nz(H,W,2.2,6); b.im*=(1+.05*n2+.07*n3+.03*n1)[...,None]; tp=np.clip(1-np.minimum(np.minimum(b.u,1-b.u),np.minimum(b.v,1-b.v))/.055,0,1); ka=np.clip((n2*.8+n3*.8+n1*.2-1.5)*.5,0,.30)+.34*tp**2*np.clip(.6+.5*n2,0,1); b.tutup(ka,(96,40,28)); b.rel+=.10*n2+.05*n1; b.simpan('lacquer',88,.5,(0*b.u,.33+.05*n2+.20*ka))
MERAH,KUNING,EMAS,HITAM=(138,42,28),(196,150,66),(178,132,62),(30,22,20); W,H=896,1504; b=Bidang(W,H,HITAM); A=np.array([1,W/H]); nx,ny=8,8; u0,u1,v0,v1=.075,.925,.045,.955; du,dv=(u1-u0)/nx,(v1-v0)/ny
def naga(c,r,w1,w2,m):      # naga berbentuk S dengan kepala, kaki, dan ekor berikal
    t=np.linspace(0,1,60); x=np.sin(t*2*pi)*.62*m; y=(t-.5)*1.75; P_=np.stack([x,y],1); b.garis([c+P_*r*A],r*.26,w1); b.garis([c+P_*r*A],r*.07,w2); k=np.array([.0,-.90]); s=np.linspace(0,1,24); q=.30*(1-.72*s); a=pi*.5*m+s*3.6*pi/1.5*m; b.garis([c+(k+np.stack([q*np.cos(a)+.22*m,q*np.sin(a)],1))*r*A],r*.12,w1); b.garis([c+(-k+np.stack([-q*np.cos(a)-.22*m,-q*np.sin(a)],1))*r*A],r*.12,w1); b.bintik([c+(k+[.20*m,.02])*r*A],r*.07,w2)
    for yy,s_ in((-.42,1),(.42,-1)): xx=np.sin((yy/1.75+.5)*2*pi)*.62*m; b.garis([c+np.array([[xx,yy],[xx+.30*s_*m,yy+.16],[xx+.46*s_*m,yy-.02]])*r*A],r*.10,w1)
def burung(c,r,w1,w2,m):      # burung bersayap terbuka, leher melengkung, ekor panjang
    t=np.linspace(0,1,30); leher=np.stack([m*(.10+.42*np.sin(t*pi*.9)),.05-.85*t],1); b.garis([c+leher*r*A],r*.15,w1); b.isi([c+np.stack([m*(.30+.32*(s_:=np.array([0,1,0]))),-.84+np.array([-.08,.02,.10])],1)*r*A],w1); b.isi([c+np.stack([.34*np.cos(t*2*pi),.16+.24*np.sin(t*2*pi)],1)*r*A],w1); b.bintik([c+np.array([m*.20,-.80])*r*A],r*.06,w2)
    for i in range(3): a=-.5+.42*i; P_=np.stack([-m*(.10+(.80-.10*i)*t),-.02+a*t**1.4*1.05+.22*np.sin(t*pi)],1); b.garis([c+P_*r*A],r*.10,w1 if i%2==0 else w2)
    for i in(-1,1): b.garis([c+np.stack([m*.05*i+.26*i*t**2,.36+.62*t],1)*r*A],r*.09,w1); b.garis([c+np.array([[0,.15],[m*.22,.22]])*r*A],r*.07,w2)
for j in range(ny):
    for i in range(nx):
        c=np.array([u0+du*(i+.5),v0+dv*(j+.5)]); m=1 if i<nx/2 else -1; merah=(i+j)%2==0 if i<nx/2 else (nx-1-i+j)%2==0; b.isi([c+np.array([[-.5,-.5],[.5,-.5],[.5,.5],[-.5,.5]])*[du*.94,dv*.96]],MERAH if merah else (46,30,26)); w1,w2=(KUNING,HITAM) if merah else (EMAS,MERAH); k=(min(i,nx-1-i)*3+j*5)%4; r=du*.50
        if k in(0,2): naga(c,r*.80,w1,w2,m)
        elif k==1: burung(c,r,w1,w2,m)
        else: awan(b,c-[0,dv*.16],r*.62,w1,r*.11,0.,m); awan(b,c+[0,dv*.22],r*.62,w1,r*.11,pi,m)
# pinggir mengikuti garis luar perisai (ukuran dari carry.py)
yy=np.array([.4625,.4625,.445,.415,.402,.398,.375,.330,.300,.285,.255,.16,.05,-.06,-.18,-.34,-.4625]); xx=np.array([.0,.060,.085,.100,.125,.160,.180,.190,.215,.255,.272,.262,.258,.262,.272,.275,.275]); P_=np.stack([np.r_[xx,-xx[::-1]]/.56+.5,.5-np.r_[yy,yy[::-1]]/.94],1); m=b.topeng(lambda m,f:cv2.fillPoly(m,[f(P_)],255,cv2.LINE_AA,4)); d=cv2.distanceTransform((m>.5).astype(np.uint8),cv2.DIST_L2,5)/W*.56      # jarak dari tepi dalam meter
b.tutup((.0335-d)/.0008,HITAM); b.tutup(np.minimum(d-.014,.024-d)/.0008,MERAH); b.tutup(np.minimum(d-.0275,.0315-d)/.0008,KUNING)
n2,n3,n1=nz(H,W,30,4),nz(H,W,90,5),nz(H,W,2.,6); b.im*=(1+.06*n2+.06*n3+.05*n1)[...,None]; au=np.clip((n2*.9+n3*.7+n1*.3-1.9)*.7,0,.6); b.tutup(au,(48,34,28)); b.simpan('shield',86)
