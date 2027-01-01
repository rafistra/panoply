# perisai bundar dari rotan yang digulung melingkar, 58 cm, mengerucut landai
import numpy as np
RP,ZG=.290,-.050
def zf(r): r=np.clip(np.asarray(r,float),0,RP); return .070*(1-(r/RP)**1.5)
dalam=zf
