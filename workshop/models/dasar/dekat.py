import numpy as np,cv2
from lihat2 import render
K={'manekin':(190,200,210),'celana_rantai':(95,95,100),'ikat_lutut':(40,70,120),'gambeson':(120,165,205),'baju_rantai':(110,108,108),'topi_kain':(205,220,235),'topi_baja':(150,145,140),'tudung_rantai':(95,95,100),'jubah':(225,232,236),'sabuk':(35,60,110)}
L=np.load('lapis2_male.npy',allow_pickle=True)[0]; P=[(L[k],K[k]) for k in K]
if __name__=="__main__": cv2.imwrite("dekat.jpg",np.hstack([render(P,z,560,1300,690) for z in(0,-.8,1.9,3.14)]))
