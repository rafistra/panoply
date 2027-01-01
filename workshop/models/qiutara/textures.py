# lempeng besi persegi yang diikat tali merah kecokelatan
import cv2,numpy as np,os,sys
sys.path.insert(0,'/home/claude/zirah/bengkel/qiutara'); from toolkit import tekstur_lempeng
import run; DEST=run.alih('/home/claude/zirah/page/armours/qiutara')
def lukis(k,u,v,c): return k*(1-.45*np.clip((.30-u)/.10,0,1))[...,None]
tekstur_lempeng(DEST,'plate',lubang=[(.60,.12),(.88,.12),(.60,.30),(.88,.30),(.74,.86)],tali=[(.60,.12,.60,.30),(.88,.12,.88,.30),(.38,.58,.60,.58)],dasar=(118,114,110),warna_tali=(30,38,104),logam=.94,kasar=.44,karat=.10,warna_karat=(46,70,104),gelap=.20,lukis=lukis,kilap_tepi=1.0,tebal_tali=.042,tempaan=.30,ukur=(384,224),seed=23)
