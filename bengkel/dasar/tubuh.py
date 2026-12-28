import numpy as np, trimesh, os
D='mh/makehuman/data/'
V=[];G={};g=None
for l in open(D+'3dobjs/base.obj'):
    if l.startswith('v '): V.append([float(x) for x in l.split()[1:4]])
    elif l.startswith('g '): g=l.split()[1]
    elif l.startswith('f '): G.setdefault(g,[]).append([int(x.split('/')[0])-1 for x in l.split()[1:]])
V=np.array(V)
def tgt(p,w):
    d=np.zeros_like(V)
    for l in open(D+'targets/'+p):
        if l[0]=='#' or not l.strip(): continue
        a=l.split(); d[int(a[0])]=[float(x) for x in a[1:4]]
    return d*w
def tri(q): return np.array([t for f in q for t in ([f[:3]] if len(f)==3 else [[f[0],f[1],f[2]],[f[0],f[2],f[3]]])])
def tubuh(s):
    v=V.copy()
    for r in('african','asian','caucasian'): v+=tgt(f'macrodetails/{r}-{s}-young.target',1/3)
    v+=tgt(f'macrodetails/universal-{s}-young-averagemuscle-averageweight.target',1)
    if s=='female':
        import glob
        f=[x for x in glob.glob(D+'targets/breast/female-young-averagemuscle-averageweight-averagecup-averagefirmness.target')]
        if f: v+=tgt(os.path.relpath(f[0],D+'targets'),1)
    return v*.1  # meter
if __name__=='__main__':
    for s in('male','female'):
        v=tubuh(s); f=tri(G['body']); m=trimesh.Trimesh(v,f,process=False); b=np.unique(f)
        print(s,v[b].min(0),v[b].max(0),len(b),len(f),m.is_watertight)
        for k in G:
            if 'eye' in k and 'helper' in k: q=np.unique(np.concatenate([np.array(x) for x in G[k]])); print(k,v[q].mean(0),v[q].max(0)-v[q].min(0))
        h=v[b]; top=h[:,1].max(); hd=h[h[:,1]>top-.20]; print('kepala lebar',np.ptp(hd[:,0]),'dalam',np.ptp(hd[:,2]),'z',hd[:,2].min(),hd[:,2].max())
