# sisik perunggu sempit berujung bulat dengan rusuk tengah; kulit sapi cokelat berbulu untuk perisai
import cv2,numpy as np,os,sys; sys.path.insert(0,'/home/claude/zirah/bengkel/het'); from toolkit import tekstur_lempeng
import run; DEST=run.alih('/home/claude/zirah/page/armours/het'); os.makedirs(DEST,exist_ok=True)
def rusuk(k,u,v,c): d=np.abs(u-.56); s=np.clip((v-.10)/.06,0,1)*np.clip((.84-v)/.06,0,1); m=np.clip((.060-d)/.035,0,1)*s; e=np.clip((.12-d)/.04,0,1)*(1-m)*s; return k*(1+.22*m-.22*e)[...,None]
tekstur_lempeng(DEST,'scale',dasar=(58,108,152),logam=.86,kasar=.46,karat=.03,warna_karat=(70,96,70),gelap=.06,kilap_tepi=.7,tempaan=.15,ukur=(192,256),seed=71,lukis=rusuk)
exec(compile(open('/home/claude/zirah/bengkel/ornament.py').read(),'ornament.py','exec')); DEST=run.alih('/home/claude/zirah/page/armours/het')
b=Bidang(576,1024,(122,74,42)); n1,n2=nz(1024,576,80,21),nz(1024,576,26,22); u,v=b.u,b.v; b.tutup(np.clip((n1+n2*.5-.75)/.16,0,1),(62,36,22)); b.tutup(np.clip((-n1-n2*.4-1.05)/.14,0,1),(206,186,150))
r=np.random.default_rng(6).standard_normal((1024,576)).astype(np.float32); bulu=cv2.GaussianBlur(r,(0,0),sigmaX=.8,sigmaY=5); bulu/=bulu.std(); b.im*=(1+.075*bulu+.04*n2)[...,None]; b.rel+=.30*bulu; b.simpan('hide',84,.35)
