# menyatukan pakaian, kepala, dua pedang dan gerak menghunusnya -> model.json
from toolkit import *
exec(open('/home/claude/zirah/bengkel/japan/export.py').read())
JL={}; [JL.update(muat(f+'.npy')) for f in('kain','kepala')]
P_,G,BD=pedang_masamune(2.,9.,12.,tali_nila='tali_hitam',tali_biru='tali_hitam',kain_nila='kain_obi',emas='besi',emas_tua='besi'); JL|=P_; print(sorted(P_))
BB={}
for n,m in JL.items():
    g=n.split('__')[0]
    if g in('katabira','kimono','haori','tasuki'): BB[n]=bagi_badan(m,seperti_kulit(m))
    elif g in('lengankimono','lenganhaori'): BB[n]=bobot_lengan_longgar(m)
    elif g=='lenganrantai': BB[n]='lengan'
    elif g=='kote': BB[n]='tangan'
Q=titik(saring(JL,'kimono','hakama','obi','katabira'),.004); t=cKDTree(Q)
for n in('wakizashi','sarung','selempang'): q=np.concatenate([m[0] for a,m in JL.items() if a.startswith(n)]); d,i=t.query(q); print(n,'ke badan mm',round(d.min()*1000,1),q[d.argmin()].round(3),'rentang',q.min(0).round(2),q.max(0).round(2))
tembus(JL,BB,G,[3,9.35,9.95,12.3,12.5,12.66,13],badan=('hakama','obi','selempang','wakizashi')); simpan_model('shinsengumi',JL,BB,{},G,BD)
