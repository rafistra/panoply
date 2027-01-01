# perisai bundar 70 cm, sedikit cembung; ZG tempat genggaman
import numpy as np
RP,ZG=.350,-.030
zf=lambda r:.052*(1-(np.clip(np.asarray(r,float),0,RP)/RP)**2)
