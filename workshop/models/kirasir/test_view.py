# paket sementara untuk melihat bentuk (tanpa pose)
import sys; sys.path.insert(0,'/home/claude/zirah/bengkel'); from modelkit import *
D='/home/claude/zirah/bengkel/kirasir/'; Q={}
for f in('kain_a','kain_b'):
    if os.path.exists(D+f+'.npy'):
        a=np.load(D+f+'.npy',allow_pickle=True); Q.update(a.item() if a.shape==() else a[0])
def cer(Z): return {n:tuple(np.concatenate([a,b]) if i!=2 else np.concatenate([a,b+len(m[0])]) for i,(a,b) in enumerate(zip(m,cermin([m])[0]))) for n,m in Z.items()}
for f in sys.argv[1:]:
    c=f.endswith('+'); a=np.load(f'/home/claude/zirah/bengkel/kirasir/tmp/{f.strip("+")}.npy',allow_pickle=True)[0]; a=cer(a) if c else a
    for n,m in a.items(): Q[n]=m if n not in Q else tuple(np.concatenate([p,q]) if i!=2 else np.concatenate([p,q+len(Q[n][0])]) for i,(p,q) in enumerate(zip(Q[n],m)))
ekspor('kirasir',Q,{},{n.split('__')[0]:(1,[0,0,0],0,1) for n in Q if n.startswith('kabuto')},[],{},batas=900000)
gr=sorted({('helm' if n.startswith('kabuto') else n.split('__')[0]) for n in Q})
exec(open(D+'materials.py').read())
json.dump(dict(id='kirasir',nama='x',tahun=1620,tempat='x',peta=dict(w='eropa',x='x'),pembuka='',bahan=BAHAN,urut=gr,ikut={},datang={n:[0,.2,.1,1.1] for n in gr},ruang=[[0,.45,.2]],langkah=[dict(nama=str(i),petak=0,teks='',kenapa='',tombol='',keyakinan='terbukti') for i in range(len(gr))],bongkar=[],bagian=[],sumber=[],inventaris=[]),open('/home/claude/zirah/page/armours/kirasir/armour.json','w')); pass
