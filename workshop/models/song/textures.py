# lempeng besi Song yang digosok mengilap di kedua sisi, diikat tali kulit: satu lempeng panjang (badan, rok) dan satu lempeng kecil (bahu, tirai helm)
import cv2,numpy as np,os,sys
sys.path.insert(0,'/home/claude/zirah/bengkel/song'); from toolkit import tekstur_lempeng
import run; DEST=run.alih('/home/claude/zirah/page/armours/song')
def lukis(k,u,v,c): return k*(1-.50*np.clip((v-.72)/.22,0,1))[...,None]*(1-.30*np.clip((.36-u)/.10,0,1))[...,None]      # bagian yang tertutup baris dan lempeng sebelahnya lebih gelap
atr=dict(dasar=(172,167,161),warna_tali=(44,70,110),logam=.96,kasar=.43,karat=.05,warna_karat=(58,84,116),gelap=0.,lukis=lukis,kilap_tepi=1.0,tebal_tali=.040,tempaan=.28)
tekstur_lempeng(DEST,'plate',lubang=[(.62,.10),(.62,.24),(.88,.10),(.88,.24),(.62,.50),(.88,.50),(.62,.62),(.88,.62)],tali=[(.62,.10,.62,.24),(.88,.10,.88,.24),(.44,.50,.62,.50),(.62,.62,.88,.62)],ukur=(448,224),seed=11,**atr)
tekstur_lempeng(DEST,'plate_small',lubang=[(.62,.12),(.62,.30),(.88,.12),(.88,.30),(.75,.56)],tali=[(.62,.12,.62,.30),(.88,.12,.88,.30)],ukur=(384,224),seed=17,**atr)
