"""python3 check_armour.py <id>: memeriksa kelengkapan armour.json terhadap model.json"""
import sys,json,re,os
sys.path.insert(0,'/home/claude/zirah/bengkel'); from modelkit import buka_glb,AKAR
id_=sys.argv[1]; d=f'{AKAR}/page/armours/{id_}'; z=json.load(open(d+'/armour.json')); M,Bb,E,j=buka_glb(d+'/model.json'); G=[]; ok=lambda c,p:None if c else G.append(p)
[z.setdefault(k,v) for k,v in dict(banding={},lambang='',datang={},langkah=[],bagian=[],sumber=[],inventaris=[],urut=[]).items() if k not in z and not G.append('kunci '+k+' belum ada')]
for k in 'id nama tahun tempat peta pembuka urut datang ruang langkah bagian sumber inventaris banding lambang'.split(): ok(k in z,f'armour.json: kunci {k} belum ada')
grup=sorted({('helm' if n.startswith('kabuto') else n.split('__')[0]) for n in M if '__' in n}); lap=z['urut']; ik=z.get('ikut',{})
for g in grup: ok(ik.get(g,g) in lap,f'grup {g} tidak ada di urut/ikut'); ok(g in z['datang'],f'datang untuk {g} belum ada')
for g in ik: ok(g in grup,f'ikut: {g} tidak punya jala')
ok(len(z['langkah'])==len(lap),f"langkah {len(z['langkah'])} harus sama dengan urut {len(lap)}")
Y={'terbukti','ditafsirkan','perkiraan'}; ni=len(z['inventaris'])
for i,l in enumerate(z['langkah']):
    for k,m in(('nama',34),('teks',125),('kenapa',170),('tombol',34)): ok(0<len(l.get(k,''))<=m,f'langkah {i+1} {k}: {len(l.get(k,""))} huruf, batas {m}')
    ok(l.get('keyakinan') in Y,f'langkah {i+1} keyakinan'); ok(isinstance(l.get('petak'),int) and 0<=l['petak']<ni,f'langkah {i+1} petak harus nomor urut inventaris')
ids=[b['id'] for b in z['bagian']]; ok(len(ids)==len(set(ids)),'id bagian ganda')
for b in z['bagian']: ok(0<len(b['teks'])<=210,f"bagian {b['id']} teks {len(b['teks'])}"); ok(b['keyakinan'] in Y,b['id']); ok(any(re.search(p[0],n) for p in b['kena'] for n in M),f"bagian {b['id']} tidak mengenai jala apa pun")
for n in M:
    if '__' in n: ok(any(re.search(p[0],n) and len(p)<2 for b in z['bagian'] for p in b['kena']),f'jala {n} tidak punya bagian tanpa kotak (ketukan bisa kosong)')
if z.get('bongkar'): t=sorted({e['tahap'] for n,e in E.items() if e}); ok(len(z['bongkar'])==len(t)+1,f"bongkar {len(z['bongkar'])} harus {len(t)+1} (Helm utuh + tiap tahap {t})"); [ok(b.get('keyakinan') in Y,f'bongkar {i} keyakinan') for i,b in enumerate(z['bongkar']) if i]
if z.get('tur'): [ok(h[0] in ids and len(h[2])==3,f'tur {h[0]}') for h in z['tur']['henti']]
ok(3<=ni<=15,f'inventaris {ni}, batas 15')
for a in z['inventaris']: ok(a['kat'] in('pakaian','zirah','helm','senjata'),a['id']+' kat'); ok(a['jala']=='helm' or any(re.search(a['jala'],n) for n in M),a['id']+' jala kosong'); [ok(k in a,a['id']+' '+k) for k in 'id kat nama sebutan jala langkah bahan teks keyakinan az el'.split()]; ok(1<=a.get('langkah',0)<=len(lap),a['id']+' langkah'); ok(len(a.get('teks',''))<=170,a['id']+' teks terlalu panjang')
for t in('semua','helm','badan','perisai','kaki','senjata'): b=z['banding'].get(t,{}); ok(0<len(b.get('isi',''))<=110 and 0<len(b.get('kenapa',''))<=150 and isinstance(b.get('t'),(int,float)),f'banding {t}: isi<=110, kenapa<=150, t'); 
ok(len(z['sumber'])>=4,'sumber kurang dari 4'); [ok(s['url'].startswith('http') and s['judul'] and s['klaim'],'sumber tidak lengkap') for s in z['sumber']]
def teks(x): return [x] if isinstance(x,str) else [t for v in(x.values() if isinstance(x,dict) else x if isinstance(x,list) else []) for t in teks(v)]
for t in teks(z): ok('—' not in t and '–' not in t.replace('–','–',0) or re.search(r'\d–\d',t),f'tanda pisah panjang: {t[:50]}')
uk=sum(os.path.getsize(os.path.join(d,f)) for f in os.listdir(d)); ok(uk<6.5e6,f'paket {uk/1e6:.1f} MB, batas 6,5 MB')
print(id_,'jala',len(M),'grup',grup,f'{uk/1e6:.1f} MB'); print('\n'.join('KURANG: '+g for g in G) or 'LENGKAP')
