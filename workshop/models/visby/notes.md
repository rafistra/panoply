# Pembela Visby, 27 Juli 1361

Pembela kota Visby di Gotland. Baju berpelatnya mengikuti zirah nomor 1 dari kuburan massal di Korsbetningen, sarung tangannya mengikuti nomor 3. Helm, perisai, kapak, dan pakaiannya diambil dari sumber lain.

Menjalankan dari akar repo: `.venv/Scripts/python -X utf8 workshop/models/run.py workshop/models/visby/<skrip>.py`. Urutannya: `cloth`, `coat`, `head`, `gauntlets`, `carry`, `data`, `export_model`. Berkas `medan.npz` disalin dari folder `tadakatsu` (tidak masuk Git). Pemeriksaan: `check_floating.py`, lalu `workshop/models/check_armour.py visby`.

## Yang diikuti
- Baju kulit satu potong lewat kepala, sayap yang menutup di tengah punggung, satu tali dan satu gesper, tujuh belas lidah kulit polos, lima baris pelat di perut, dan pelat bahu runcing.
- Tudung rantai terpisah dengan ujung persegi di dada dan punggung, dipakai di bawah baju berpelat.
- Sarung tangan dengan manset dari kira-kira lima belas bilah dan pelat kecil bertumpuk di jari.

Alamat semua sumber ada di `data.py`.

## Perkiraan kami
Topi besi (bentuknya dari temuan Vestfold), jaket berlapis, guntingan dan warna tunik, kaus kaki, sepatu, perisai polos 60 x 48 cm, kapak dengan gagang 75 cm, warna kulit, serta ukuran pelat (dari foto rekonstruksi, bisa meleset beberapa sentimeter).

## Jangan diklaim sebagai fakta
- 1.800 orang ada di kuburan ini: yang digali 1.185.
- Semua korban orang Gotland, petani yang tidak terlatih, atau anak-anak dan orang tua.
- Pemakai zirah nomor 1 orang Gotland.
- Zirahnya sudah kuno pada zamannya.
- Zirah tidak dilucuti karena panas: itu penjelasan, bukan catatan.

## Catatan teknis
- Kain di balik baju berpelat dikunci ke badan di `export_model.py`. Tanpa itu, jaket menembus lubang lengan waktu tangan terangkat.
- `sarung_kulit` di `assemble.py` memakai kulit tangan manekin, jadi jarinya ikut menggenggam. Bilah besi menempel kaku pada tiap ruas jari.
