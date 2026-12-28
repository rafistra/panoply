"""Menyusun kamus Indonesia ke Inggris dari translations/*.txt dan data zirah."""
import json
import kumpul
from cuirassier_text import EN2

buka=lambda f:open(f,encoding='utf-8')
pasangan=lambda f:[b.rstrip('\n').split('|',1) for b in buka(f)]
# teks taji ksatria, bagian yang ditambahkan ke data Ksatria 1310 oleh tools/prepare_data.py
TAJI=('Taji memberi aba-aba pada kuda lewat tumit, jadi kedua tangan tetap bebas. Yang emas menandai seorang ksatria. Sekitar 1300, taji satu paku seperti ini masih dipakai bersama taji beroda.',
      'Spurs tell the horse what to do through the heels, so both hands stay free. Gold ones marked a knight. Around 1300, single-point spurs like these were still worn alongside spurs with a wheel.')
SUB_KIRASIR=('Eropa, kavaleri berat','Europe, heavy cavalry')

def susun_kamus():
    """-> (kamus lengkap, kamus awal yang ikut di kode, teks yang belum diterjemahkan)"""
    teks=[s for s,_ in kumpul.L];nomor=json.load(buka('translations/id.json'));awal=dict(pasangan('translations/initial.txt'));semua={}
    for k in range(1,8):
        for n,t in pasangan(f'translations/en_{k}.txt'):semua[nomor[int(n)]]=t
    semua.update(pasangan('translations/tambah.txt'));semua.update(awal)
    kamus={s:semua[s] for s in teks if s in semua and s!=semua[s]}
    kirasir=json.load(buka('translations/en_kirasir.json'));z=json.load(buka('assets/site/paket/kirasir/zirah.json'))
    kamus.update({'Taji':'Spurs',TAJI[0]:TAJI[1],**kirasir,**EN2,SUB_KIRASIR[0]:SUB_KIRASIR[1]})
    muka={z[k]:kirasir.get(z[k],z[k]) for k in('nama','tempat','pembuka')}
    muka|={z['peta']['x']:kirasir[z['peta']['x']],SUB_KIRASIR[0]:SUB_KIRASIR[1]}
    # teks kartu tiap zirah tampil sebelum en.json dimuat
    kartu=[s for i in json.load(buka('web/src/data/armours.json')) for z in [json.load(buka(f'assets/site/paket/{i}/zirah.json'))] for s in (z['nama'],z['tempat'],z.get('sub'),z['peta']['x'])]
    muka|={s:semua[s] for s in kartu if s in semua}|awal
    sama=set(buka('translations/sama.txt').read().split('\n'))
    return kamus,muka,[s for s in teks if s and s not in semua and s not in kamus and s not in sama and not s.endswith('.jpg')]
