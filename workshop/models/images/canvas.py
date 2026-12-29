import json
from toolkit import LAYAR
import laptop,mobile as hp,sample as contoh,figures as tokoh,cultures2 as budaya2
B={};T={};x0=0;y=0
BR=[('masuk','Masuk ke buku: peta, pertanyaan, dan daftar isi',['Main','L-Eropa','L-Pertanyaan','L-Daftar']),
('bab','Satu zirah, empat bab. Tiap halaman: satu pertanyaan, satu hal untuk dicoba, satu kisah',['L-Siapa','L-Pakai','L-Bagian','L-Tempur','L-Serbu','L-Sumber']),
('benda','Benda dan kuda memakai pola yang sama. Datanya ada di lembar periksa',['L-Benda','L-BendaPeriksa','L-Kuda','L-KudaPeriksa']),
('alat','Alat belajar: tukar bagian, dari dalam helm, dan bandingkan',['L-Tukar','L-Dalam','L-Bandingkan']),
('tokoh','Zirah tokoh: bab yang sama, ditambah status zirahnya dan bagian yang khas',['L-Tokoh','L-TokohKhas','L-Richard','L-RichardKhas']),
('luar','Lampiran benda dan susunan ordo',['L-Lampiran','L-Ordo']),
('budaya','Di luar Eropa: pola yang sama, bingkai mengikuti budayanya',['L-Samurai','L-Majapahit','L-Mamluk'])]
for k,t,L in BR:
    x=0
    for n in L:
        h='H-Peta' if n=='Main' else 'H-'+n[2:]
        for q,s in((n,', laptop'),(h,', HP')):
            j,w,hh,_=LAYAR[q];B[q+'.dc.html']={'x':x,'y':y,'w':w,'h':hh,'title':j+s};x+=w+(80 if q==n else 160)
    T[k]={'x':0,'y':y-250,'text':t,'kind':'title1','maxW':3700};y+=max(LAYAR['H-Peta' if n=='Main' else 'H-'+n[2:]][2] for n in L)+480
assert len(B)==len(LAYAR),set(LAYAR)-{k[:-8] for k in B}
json.dump({'v':3,'createdOnFiles':{'v':1,'at':'2026-12-26T13:25:00Z'},'title':'Panoply, atlas sejarah','launch':{'view':'canvas'},'pages':[],'boards':B,'order':list(B),'notes':T,'designSystems':[]},open('/home/claude/pb/k/project/canvas.json','w'),ensure_ascii=False,indent=1)
print(json.dumps([{"as":"project/"+f,"path":"/home/claude/pb/k/project/"+f} for f in ['canvas.json']+list(B)]))
