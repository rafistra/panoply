# bentuk perisai Urartu, dipakai bersama carry.py dan export_model.py: RP jari-jari, zf(r) tinggi muka dari bidang tepi, (XG, ZG) tempat genggaman, XS tempat tali siku
import numpy as np
RP,XG,XS,ZG=.360,-.135,.070,.045
def zf(r):
    r=np.clip(np.asarray(r,float),0,RP); dinding=np.clip((.2960-r)/.0050,0,1); k=np.clip(r/.290,0,1); kerucut=.155*(1-(k**2.2+.0)**.52)
    return .035*dinding*dinding*(3-2*dinding)+np.where(r<.290,kerucut,0)
