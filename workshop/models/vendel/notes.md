# Prajurit Vendel, makam perahu Valsgärde 8, sekitar tahun 600

Dasarnya makam perahu nomor 8 di Valsgärde, Uppland, Swedia (digali 1936, kini di Museum Gustavianum). Penanggalan museum: antara 560/570 dan 620/630. Yang tersisa dari makam: helm, 21 bilah besi dalam kotak kayu, 850 g pecahan rantai, dua perisai, pedang, tombak, kapak, dan panah. Bagian lain disusun dari temuan sezaman atau diperkirakan.

Menjalankan dari akar repo: `.venv/Scripts/python -X utf8 workshop/models/run.py workshop/models/vendel/<skrip>.py`. Urutannya: `cloth`, `head`, `splints`, `carry`, `textures`, `data`, `export_model`. Berkas `medan.npz` disalin dari folder `tadakatsu` (tidak masuk Git). Pemeriksaan: `check_floating.py`, lalu `workshop/models/check_armour.py vendel`.

## Ukuran yang diikuti
- Helm: 12 lempeng dan 2 pita besi, seluruhnya berlapis lembaran perunggu, 46 x 25 x 25 cm termasuk rantai (Alvin).
- Bilah lengan: 7 buah, 23,5 sampai 27,5 cm, lebar 1,3 sampai 3,5 cm. Bilah kaki: 7 buah per kaki, 33 sampai 37,6 cm, lebar 1,8 sampai 4,7 cm, lima baris paku kuningan, tiga baris bertali (skripsi Julian Blaine, 2023).
- Perisai 2: 12 hiasan mendatar dan 15 hiasan tepi. Letaknya diukur dari foto pajangan museum, garis tengah model 110 cm. Tebal papan mengikuti perisai 1 (pinus 5 mm di tepi).

Alamat semua sumber ada di `data.py`.

## Perkiraan kami
Semua pakaian dan warnanya (potongan mantel mengikuti pelat helm Vendel I dan XIV), sabuk, sarung pedang, ukuran pedang dan tombak, warna kulit perisai, pola lembaran helm, lapisan dalam helm, bentuk lembar rantai di tangan dan kaki, rambut dan janggut.

## Jangan diklaim sebagai fakta
- Baju rantai di badan: tidak terbukti untuk makam 8.
- Pelindung lengan pasti di kanan: hanya dugaan.
- Bilah besi pasti buatan Swedia: asalnya masih dibahas.
- Pedang dan tombak berukuran persis seperti model ini: ukuran aslinya tidak kami temukan.

## Catatan teknis
- `sembunyi` di armour.json memakai nama grup (sebelum `__`), bukan nama jala. Karena itu bagian badan kemeja menjadi grup `kemejabadan`, yang disembunyikan sesudah mantel dipakai supaya tidak menembus ketiak.
