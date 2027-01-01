# sisik kulit mentah mengilap, merah dan hijau, dengan rusuk timbul di tengah; pita tepi bertingkat merah dan hijau
import cv2,numpy as np,os,sys; sys.path.insert(0,'/home/claude/zirah/bengkel/keretamesir'); from toolkit import tekstur_lempeng
import run; DEST=run.alih('/home/claude/zirah/page/armours/keretamesir'); os.makedirs(DEST,exist_ok=True)
def rusuk(k,u,v,c): d=np.abs(u-.52-.03*(c%2)); m=np.clip((.055-d)/.03,0,1)*np.clip((v-.10)/.06,0,1)*np.clip((.90-v)/.06,0,1); e=np.clip((.11-d)/.04,0,1)*(1-m)*np.clip((.90-v)/.06,0,1); return k*(1+.22*m-.28*e)[...,None]
for nm,w,sd in(('scalered',(32,38,136),51),('scalegreen',(64,98,46),52)): tekstur_lempeng(DEST,nm,dasar=w,logam=0.,kasar=.46,karat=0.,gelap=.34,kilap_tepi=.35,tempaan=.45,ukur=(256,192),seed=sd,lukis=rusuk)
exec(compile(open('/home/claude/zirah/bengkel/ornament.py').read(),'ornament.py','exec')); DEST=run.alih('/home/claude/zirah/page/armours/keretamesir')
b=Bidang(1024,64,(150,36,28)); n=44
for i in range(n):
    u=i/n; w=1/n; b.isi([np.array([[u,.12],[u+w*.5,.12],[u+w*.5,.50],[u+w,.50],[u+w,.88],[u+w*.5,.88],[u+w*.5,.50],[u,.50]])],(52,96,62) if i%2 else (226,210,176),naik=1.)
b.garis([[[0,.06],[1,.06]],[[0,.94],[1,.94]]],.0022,(226,210,176),naik=1.); b.derau(.06,4); b.simpan('band',86,.4)
