# bentuk perisai Kayan: enam sisi, rusuk tegak di tengah. Titik nol di tengah muka depan
import numpy as np
H=.690; TK=.0100; HG=-.050
lebar=lambda v:.195*np.clip((1.004-np.abs(v))/.265,.02,1)
lengkung=lambda x,v:-.26*np.sqrt(np.asarray(x)**2+.012**2)+.26*.012-.020*np.asarray(v)**2
def S(u,v): u,v=np.broadcast_arrays(np.asarray(u,float),np.asarray(v,float)); x=u*lebar(v); return np.stack([x,H*v,lengkung(x,v)],-1)
def dalam(x,y): v=np.clip(y/H,-1,1); return (np.abs(y)<H+.004)&(np.abs(x)<lebar(v)+.004)
def belakang(x,y): return lengkung(x,np.clip(y/H,-1,1))-TK-.003
