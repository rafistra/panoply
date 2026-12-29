"""gabungkan klip dan jala menjadi berkas situs. results/situs/{base,clips,<z>}0.json (sebelum disederhanakan)"""
import json,pickle,base64,os,numpy as np
ZZ='templar sersan hospitaller1250 hospitaller teutonik'.split(); os.makedirs('results/situs',exist_ok=True)
def jalur(q,B):
    t={};g=[]
    for b in B:
        if np.abs(q[:,b]-q[:1,b]).max()<1e-4:
            if abs(q[0,b,3])<.99999: t[str(b)]=[round(float(x),4) for x in q[0,b]]
        else: g.append(b)
    return dict(t=t,g=g,q=base64.b64encode(np.round(q[:,g]*32767).astype('<i2').tobytes()).decode())
NM=pickle.load(open('sim_templar.pkl','rb'))[0]; LK=[i for i,n in enumerate(NM) if n.endswith('_ki') and n.startswith(('lengan','siku','hasta','tangan','jari')) and not n.startswith('jarik')]
for z in ZZ:
    RB,o=pickle.load(open(f'clip_{z}.pkl','rb')); J=json.load(open(f'results/z0_{z}.json')); J['rok']=[jalur(r['q'],RB) for r in o]
    if 'p' in o[0]: J['pr']=[jalur(r['p'],LK) for r in o]
    json.dump(J,open(f'results/situs/{z}0.json','w'),separators=(',',':'))
    if z=='templar': json.dump([dict(n=r['n'],f=len(r['q']),**jalur(r['q'],[b for b in range(len(NM)) if b not in RB]),r=base64.b64encode(np.round(r['r']*10000).astype('<i2').tobytes()).decode()) for r in o],open('results/situs/clips.json','w'),separators=(',',':'))
