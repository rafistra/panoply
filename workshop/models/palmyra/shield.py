# perisai bundar kecil 38 cm: hampir datar, tepi timbul, tonjolan kecil di tengah
import numpy as np
RP,ZG=.190,-.050
def zf(r): r=np.clip(np.asarray(r,float),0,RP); return .010*(1-(r/RP)**2)+.016*np.clip(1-(r/.036)**2,0,1)**.6
