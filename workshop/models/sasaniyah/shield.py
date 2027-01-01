# perisai bundar cembung 50 cm dengan tonjolan kecil
import numpy as np
RP,ZG=.250,-.052
def zf(r): r=np.clip(np.asarray(r,float),0,RP); return .055*(1-(r/RP)**2)+.020*np.sqrt(np.clip(1-(r/.046)**2,0,1))
def dalam(r): r=np.clip(np.asarray(r,float),0,RP); return .055*(1-(r/RP)**2)
