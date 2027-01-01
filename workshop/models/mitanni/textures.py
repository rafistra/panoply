# sisik perunggu berujung bulat dengan satu rusuk tegak; sisik kecil untuk lengan dan helm
import cv2,numpy as np,os,sys; sys.path.insert(0,'/home/claude/zirah/bengkel/mitanni'); from toolkit import tekstur_lempeng
import run; DEST=run.alih('/home/claude/zirah/page/armours/mitanni'); os.makedirs(DEST,exist_ok=True)
def rusuk(k,u,v,c): d=np.abs(u-.56); s=np.clip((v-.12)/.06,0,1)*np.clip((.86-v)/.06,0,1); m=np.clip((.050-d)/.03,0,1)*s; e=np.clip((.10-d)/.04,0,1)*(1-m)*s; return k*(1+.24*m-.24*e)[...,None]
tekstur_lempeng(DEST,'scale',dasar=(62,118,168),logam=.86,kasar=.44,karat=.03,warna_karat=(70,96,70),gelap=.06,kilap_tepi=.7,tempaan=.15,ukur=(256,256),seed=61,lukis=rusuk)
tekstur_lempeng(DEST,'scalesmall',dasar=(66,122,172),logam=.86,kasar=.44,karat=.03,warna_karat=(70,96,70),gelap=.06,kilap_tepi=.7,tempaan=.15,ukur=(192,192),seed=62,lukis=rusuk)
