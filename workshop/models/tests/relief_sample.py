"""Contoh paling pendek: pelat 60 x 90 mm dengan bingkai, simpul, dan sulur. Motifnya buatan sendiri.
Pakai: python3 workshop/models/tests/relief_sample.py <folder hasil>"""
import sys
from pathlib import Path
import numpy as np
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
import relief as R, rigid as K
from glb import tulis_glb
W,H=60.,90.                      # mm
def panel(k=10):
    P=R.Panel(W,H,k)
    P.anyam(R.anyaman(12,4,4.2,4.2,R.putusan(12,4,3,2,1),4.8,6.,geser=1),1.)
    batang=[(30,80,2.4),(30,66,2.2),(29,52,2.),(24,43,1.7),(17,40.5,1.6),(11,43,1.5),(9.5,49,1.4),(14,53,1.3),(18.5,50.5,1.1),(17,47.5,.9)]
    P.kelompok([batang,[(30,60,1.8),(38,54,1.7),(45,53,1.6),(49.5,57,1.4),(47.5,61.5,1.2),(43.5,60.5,1.)],[(30,72,1.6),(20,68,1.4),(13,72,1.)]])     # satu tanaman: cabangnya menyatu
    P.kelompok([[(10,58,1.3),(24,60,1.5),(38,68,1.5),(50,76,1.2)]])                                                       # lewat di atas batang
    t=np.linspace(0,2*np.pi,24,endpoint=False); P.isi(np.stack([46+3*np.cos(t),44+3*np.sin(t)],1),.8)
    for a,b in(((-1,1.2),(W+1,1.2)),((-1,H-1.2),(W+1,H-1.2)),((1.2,-1),(1.2,H+1)),((W-1.2,-1),(W-1.2,H+1))): P.gores([a,b],1.2,1.1,sela=.3)
    return P
def buat(folder,k=10):
    d=Path(folder); d.mkdir(parents=True,exist_ok=True); P=panel(k); R.peta(P,d/'pelat')
    S=lambda U,V:np.stack([(U-.5)*W/1000,(.5-V)*H/1000,.012*np.cos((U-.5)*2)],-1)
    z=K.Kaku(); luar,*sisa=K.lembar(S,np.linspace(0,1,17),np.linspace(0,1,9),0.,.0015,lambda q:q*0+[0,0,1])      # sisi luar selalu jala pertama
    z.isi('pelat__ukir',[luar]); z.isi('pelat__baja',sisa); f=d/'relief-sample.glb'
    tulis_glb(f,z.hasil(),{'ukir':{'peta':d/'pelat'},'baja':{'warna':(.5,.5,.5),'logam':.95,'kasar':.4}}); return f
if __name__=='__main__': print(buat(sys.argv[1],14))
