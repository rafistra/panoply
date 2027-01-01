# garis tepi perisai angka delapan 96 x 56 cm dan lengkungnya
import numpy as np
def tepi(n=240): y=.480*np.cos(np.linspace(0,2*np.pi,n+1)[:-1]); s=np.sign(np.sin(np.linspace(0,2*np.pi,n+1)[:-1])); u=np.abs(y)/.480; w=(.205+.075*np.clip((u-.02)/.46,0,1)**1.3*(3-2*np.clip((u-.02)/.46,0,1)**1.3)/1.0*1.0)*np.sqrt(np.clip(1-np.clip((u-.62)/.38,0,1)**2.2,0,1)); return np.stack([s*np.minimum(w,.280),y],1)
zf=lambda x,y:.045*(1-(np.asarray(x)/.30)**2)+.012*(1-(np.asarray(y)/.48)**2)
