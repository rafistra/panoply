# kulit sapi putih berbercak cokelat tua untuk muka perisai
import run,os,numpy as np,cv2; DEST=run.alih('/home/claude/zirah/page/armours/tombakmesir'); os.makedirs(DEST,exist_ok=True)
exec(compile(open('/home/claude/zirah/bengkel/ornament.py').read(),'ornament.py','exec')); DEST=run.alih('/home/claude/zirah/page/armours/tombakmesir')
b=Bidang(576,1024,(226,214,192)); n1,n2,n3=nz(1024,576,70,11),nz(1024,576,28,12),nz(1024,576,9,13); u,v=b.u,b.v
m=n1*1.0+n2*.55+n3*.16; sis=np.clip(np.abs(u-.5)*2.6-.18,-.3,.9); b.tutup(np.clip((m+sis*1.0-.62)/.10,0,1),(74,44,26)); b.tutup(np.clip((nz(1024,576,5,17)-1.9)/.3,0,1)*np.clip(1-np.abs(m+sis-.35)/.8,0,1)*.8,(96,62,40))
r=np.random.default_rng(5).standard_normal((1024,576)).astype(np.float32); bulu=cv2.GaussianBlur(r,(0,0),sigmaX=.8,sigmaY=5); bulu/=bulu.std(); b.im*=(1+.055*bulu+.03*n2)[...,None]; b.rel+=.30*bulu; b.simpan('hide',84,.35)
