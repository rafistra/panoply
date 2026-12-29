import json
from toolkit import LAYAR
import laptop,mobile as hp
B={};T={};x0=0;y=0
BR=[('masuk','Masuk ke buku: peta, pertanyaan, dan daftar isi',['Main','L-Eropa','L-Pertanyaan','L-Daftar']),
('bab','Satu zirah, enam bab',['L-Siapa','L-Pakai','L-Bagian','L-Tempur']),
('bab2','Lanjutan bab: kuda, sumber, dan alat belajarnya',['L-Kuda','L-Serbu','L-Sumber','L-Tukar','L-Dalam']),
('luar','Di luar satu zirah: bandingkan, benda, ordo, dan tokoh',['L-Bandingkan','L-Lampiran','L-Benda','L-Ordo','L-Tokoh']),
('budaya','Bingkai mengikuti budayanya',['L-Samurai','L-Majapahit','L-Mamluk'])]
for k,t,L in BR:
    x=0
    for n in L:
        h='H-Peta' if n=='Main' else 'H-'+n[2:]
        for q,s in((n,', laptop'),(h,', HP')):
            j,w,hh,_=LAYAR[q];B[q+'.dc.html']={'x':x,'y':y,'w':w,'h':hh,'title':j+s};x+=w+(80 if q==n else 160)
    T[k]={'x':0,'y':y-250,'text':t,'kind':'title1','maxW':3700};y+=844+480
assert len(B)==len(LAYAR),set(LAYAR)-{k[:-8] for k in B}
json.dump({'v':3,'createdOnFiles':{'v':1,'at':'2026-12-26T13:25:00Z'},'title':'Panoply, atlas sejarah','launch':{'view':'canvas'},'pages':[],'boards':B,'order':list(B),'notes':T,'designSystems':[]},open('/home/claude/pb/k/project/canvas.json','w'),ensure_ascii=False,indent=1)
print(json.dumps([{"as":"project/"+f,"path":"/home/claude/pb/k/project/"+f} for f in ['canvas.json']+list(B)]))
