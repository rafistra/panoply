# Legiuner Romawi, sekitar 125

Prajurit legiun di sekitar Tembok Hadrianus. Zirahnya mengikuti peti Corbridge (ditemukan 1964, dikubur sekitar 122 sampai 138), susunan tipe B. Bagian lain mengikuti temuan dan relief Romawi yang berbeda-beda, jadi susunan ini gabungan, bukan satu set asli.

Menjalankan dari akar repo: `.venv/Scripts/python -X utf8 workshop/models/run.py workshop/models/legiuner/<skrip>.py`. Urutannya: `cloth`, `cuirass`, `head`, `legs`, `carry`, `textures`, `data`, `export_model`. Berkas `medan.npz` disalin dari folder `tadakatsu` (tidak masuk Git). Pemeriksaan: `check_floating.py`, lalu `workshop/models/check_armour.py legiuner`.

## Yang diikuti
- Zirah: tujuh pasang lingkar, lima teratas berkait, pelat dada, tiga pasang pelat punggung, pelindung bahu berengsel lobus (Bishop 2002). Jangan dicampur dengan tipe A.
- Helm: berpalang silang dengan bulan sabit kuningan, dari gua dekat Hebron. Ukurannya tidak tercatat di sumber kami.
- Tonjolan perisai: pelat persegi 20 x 24 cm dari Sungai Tyne. Kubahnya di model ini 12 cm supaya kepalan tangan muat.
- Gladius tipe Pompeii: 70 cm, bilah 50 cm. Pugio: bilah kira-kira 25 cm. Pilum: 2 m, batang besi 60 cm.

Alamat semua sumber ada di `data.py`.

## Perkiraan kami
Warna dan potongan pakaian, warna kain leher, pola tali sandal, ukuran helm, ukuran dan gambar perisai, sarung pedang, serta tali berpaku di sabuk.

## Jangan diklaim sebagai fakta
- Nama lorica segmentata dipakai orang Romawi: nama itu baru muncul pada abad ke-16.
- Semua legiuner memakai zirah ini, atau semua tunik legiuner merah.
- Palang silang dibuat khusus untuk melawan sabit perang Dacia.
- Pilum dirancang supaya bengkok.
- Peti Corbridge berisi zirah utuh: isinya potongan bekas.

## Catatan teknis
- Tali pedang dijatuhkan dari luar ke permukaan paling luar, lalu direbahkan. Tanpa itu talinya masuk ke bawah pelat bahu.
- Letak perisai dicari dengan `cari_pegangan` di `assemble.py`; `export_model` mencetak bagian yang menembus papan.
