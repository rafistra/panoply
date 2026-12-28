"""Menyusun kamus Indonesia ke Inggris dari bahasa/*.txt dan data zirah."""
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
    teks=[s for s,_ in kumpul.L];nomor=json.load(buka('bahasa/id.json'));awal=dict(pasangan('bahasa/initial.txt'));semua={}
    for k in range(1,8):
        for n,t in pasangan(f'bahasa/en_{k}.txt'):semua[nomor[int(n)]]=t
    semua.update(pasangan('bahasa/tambah.txt'));semua.update(awal)
    kamus={s:semua[s] for s in teks if s in semua and s!=semua[s]}
    kirasir=json.load(buka('bengkel/kirasir/en_kirasir.json'));z=json.load(buka('page/paket/kirasir/zirah.json'))
    kamus.update({'Taji':'Spurs',TAJI[0]:TAJI[1],**kirasir,**EN2,SUB_KIRASIR[0]:SUB_KIRASIR[1]})
    muka={z[k]:kirasir.get(z[k],z[k]) for k in('nama','tempat','pembuka')}
    muka|={z['peta']['x']:kirasir[z['peta']['x']],SUB_KIRASIR[0]:SUB_KIRASIR[1]}
    muka|={s:semua[s] for p in json.load(buka('bahasa/paket_awal.json')) for s in p if s in semua}|awal
    sama=set(buka('bahasa/sama.txt').read().split('\n'))
    return kamus,muka,[s for s in teks if s and s not in semua and s not in kamus and s not in sama and not s.endswith('.jpg')]
