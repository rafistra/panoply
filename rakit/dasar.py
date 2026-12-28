import json,base64,numpy as np,functools
D='/home/claude/zirah/rakit/'
ZL='ksatria samurai mamluk templar sersan hospitaller hospitaller1250 majapahit masamune kirasir milan mongol norman panah richard templar1170 templar1283 templar1300 teutonik turkopol'.split()
f32=lambda s:np.frombuffer(base64.b64decode(s),np.float32)
@functools.lru_cache(None)
def baca(k):
    j=json.load(open(D+f'mentah/{k}.json'))
    for m in j['L']:
        m['W']=f32(m['W']).reshape(-1,3).astype(float); m['I']=np.frombuffer(base64.b64decode(m['I']),np.uint32).astype(int).reshape(-1,3) if m['I'] else np.arange(len(m['W'])).reshape(-1,3); m['A']={a:f32(q[1]).reshape(-1,q[0]) for a,q in m['A'].items()}
    return j
u_=lambda a:a/(np.linalg.norm(a,axis=-1,keepdims=True)+1e-12)
