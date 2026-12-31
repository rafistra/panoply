# Zirah Dendra, sekitar 1450 SM

Bangsawan Mikene dari makam 12 di Dendra, Yunani. Pelat perunggunya mengikuti temuan tahun 1960. Pakaian dan sebagian perlengkapannya diambil dari sumber lain.

Menjalankan dari akar repo: `.venv/Scripts/python -X utf8 workshop/models/run.py workshop/models/dendra/<skrip>.py`. Urutannya: `cloth`, `plates`, `head`, `carry`, `data`, `export_model`. Berkas `medan.npz` disalin dari folder `tadakatsu` (tidak masuk Git). Pemeriksaan: `check_floating.py`, lalu `workshop/models/check_armour.py dendra`.

## Yang diikuti
- Lima belas pelat: badan depan dan belakang, tiga pasang pelat rok, dua bahu, dua pelat dada kecil, dua pelat lengan atas, dan kerah.
- Tebal 1 sampai 1,5 mm, engsel di kiri dan tali di kanan, lubang jahitan di tepi, cincin 12 mm di bahu kanan, lubang lengan kanan lebih besar.
- Dua pelindung betis dan satu pelindung lengan menurut denah makam.
- Pedang salib Sandars tipe Di dengan ukuran tiruan yang dipakai Flouris dkk. (2024).

Alamat semua sumber ada di `data.py`.

## Perkiraan kami
Tunik, balutan betis, sepatu, warna kain, bentuk topi dan kenop helm, kepala paku emas di gagang, letak pelindung lengan di kanan, serta ukuran tiap pelat (dari perbandingan pada foto museum).

## Jangan diklaim sebagai fakta
- Zirah Perang Troya atau pahlawan Homer: makamnya lebih tua satu sampai dua abad.
- Tepat tahun 1450 SM: sumber menyebut akhir abad ke-15 sampai sekitar 1400 SM.
- Dibuat khusus untuk kereta perang, hanya untuk prajurit berjalan kaki, atau hanya untuk upacara.
- Zirah tertua di dunia, atau temuan yang utuh: makamnya pernah dijarah.
- Menutup sampai lutut: pelatnya berakhir jauh di atas lutut.

## Catatan teknis
- Tahun Sebelum Masehi ditulis sebagai angka negatif di `content.js`; `tulisTahun` di `web/src/engine/base.js` mengubahnya menjadi SM atau BC. Garis waktu di `lists.js` punya jeda supaya zaman kuno tidak memakan tempat.
- Lengan tunik diturunkan ke bawah pelat bahu. Kalau lubang lengan pelat badan dinaikkan, kain menembus di ketiak kiri.
