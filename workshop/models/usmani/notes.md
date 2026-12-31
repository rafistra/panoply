# Sipahi Usmani, sekitar 1500

Model ini gabungan beberapa benda dari sekitar 1500, bukan satu perangkat milik satu orang. Dasarnya:

- Helm: Met 04.3.210 (tinggi 30,2 cm, garis tengah 22,9 cm, 1.273 g); pelindung hidung dan tirai yang menutup wajah: Met 50.87.
- Baju rantai berpelat: Met 36.25.362 (9.349 g). Kami menghitung 59 pelat dari foto; katalog Met dikutip menyebut 69.
- Enam gesper: Royal Armouries XXVIA.245.
- Pelindung paha dan lutut (dizçek): Royal Armouries XXVIA.194. Pelindung betis: Met 36.25.457 (39,7 x 10,8 cm).
- Pedang dan sarung: Royal Armouries XXVIS.293 (96 cm, bilah 81,7 cm, sarung 83 cm).

Menjalankan dari akar repo: `.venv/Scripts/python -X utf8 workshop/models/run.py workshop/models/usmani/<skrip>.py`. Urutannya: `textures`, `cloth`, `plates`, `legs`, `arms`, `head`, `carry`, `data`, `export_model`. Berkas `medan.npz` disalin dari folder `mughal` (tidak masuk Git). Pemeriksaan: `check_floating.py`, lalu `workshop/models/check_armour.py usmani`.

## Perkiraan kami
- Pelindung lengan (contoh terukur yang kami temukan dari abad ke-17), jubah, celana, sepatu bot, sabuk, kancing, dan semua warna.
- Jumlah alur helm (38, dihitung dari foto satu sisi).
- Tulisan pada benda aslinya diganti sulur. Jangan membuat tulisan Arab tiruan.
- Panjang pedang di model 92 cm karena gagangnya ditekuk; ukuran asli 96 cm.

## Jangan diklaim sebagai fakta
- Sorban dililitkan di luar helm ini. Nama itu dijelaskan dari bentuknya (Alexander 1983).
- Semua sipahi memakai zirah seperti ini, atau zirahnya pasti dibuat di Istanbul.
- Cap gudang Hagia Irene menunjukkan tempat pembuatan. Cap itu menunjukkan tempat penyimpanan.
- Alur helm atau puncaknya punya arti gaib.

## Catatan teknis
- Tanpa perisai: kalkan yang terukur baru dari abad ke-17.
- `export_model.py` memisahkan bagian jubah yang tertutup baju rantai menjadi `jubahdalam`, disembunyikan sesudah langkah 6.
- Lidah rantai di punggung tangan beralih dari hasta ke tangan di pergelangan.
