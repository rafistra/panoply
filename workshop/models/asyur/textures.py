# lempeng besi berujung bulat dengan jahitan kulit bersilang di tengah
import cv2,numpy as np,os,sys
sys.path.insert(0,'/home/claude/zirah/bengkel/asyur'); from toolkit import tekstur_lempeng
import run; DEST=run.alih('/home/claude/zirah/page/armours/asyur')
tekstur_lempeng(DEST,'scale',lubang=[(.28,.40),(.72,.40),(.28,.62),(.72,.62)],tali=[(.28,.40,.72,.62),(.72,.40,.28,.62)],dasar=(126,121,116),warna_tali=(36,52,84),logam=.94,kasar=.42,karat=.14,warna_karat=(46,70,104),gelap=.0,kilap_tepi=.9,tebal_tali=.040,tempaan=.35,ukur=(320,192),seed=31)
