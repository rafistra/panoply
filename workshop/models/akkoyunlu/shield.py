# perisai rotan berbalut sutra (kalkan), 57 cm, dengan tonjolan besi
import numpy as np
RP,ZG=.285,-.050
def zf(r): r=np.clip(np.asarray(r,float),0,RP); return .060*(1-(r/RP)**1.8)
