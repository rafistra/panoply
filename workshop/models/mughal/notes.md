# Perwira Mughal, sekitar 1632

Dasarnya baju rantai berpelat yang pernah dimiliki Shah Jahan (Metropolitan Museum 2008.245, bertanggal 1042 H atau 1632-33). Bagian lain mengikuti benda India lain, jadi susunan ini gabungan, bukan satu set asli.

Menjalankan dari akar repo: `.venv/Scripts/python -X utf8 workshop/models/run.py workshop/models/mughal/<skrip>.py`. Urutannya: `cloth`, `head`, `plates`, `arms`, `carry`, `textures`, `data`, `export_model`. Berkas `medan.npz` disalin dari folder `tadakatsu` (tidak masuk Git). Pemeriksaan: `check_floating.py`, lalu `workshop/models/check_armour.py mughal`.

## Ukuran yang diikuti
- Baju: 81,3 x 78,8 x 101,5 cm, 10,7 kg. Dua pelat dada kira-kira 18 x 25 cm, dua pelat samping, tiga tali bergesper ikan, punggung rantai polos.
- Helm (Met 36.25.68, abad ke-16): 49,5 cm dengan rantai, 15,6 cm tanpa rantai, 20,3 x 22,1 cm. Dua tabung bulu, duri, dan pelindung hidung geser.
- Pelindung lengan (Met 36.25.60): 32,5 x 9,8 cm. Penutup tangan mengikuti pasangan abad ke-18 (Met, benda 24208).
- Perisai: 52 cm, di dalam rentang 43 sampai 61 cm. Talwar: 86 cm, bilah 78 cm, dari pedang India yang lebih muda.

Alamat semua sumber ada di `data.py`.

## Perkiraan kami
Warna dan motif jama, celana, selempang, dan sepatu; sarung pedang dan gantungannya; bulu helm (tabung aslinya kosong); lapisan helm; warna dan hiasan perisai; rambut dan janggut.

## Jangan diklaim sebagai fakta
- Helm, pelindung lengan, pedang, dan perisai milik Shah Jahan: hanya bajunya.
- Tokoh ini Shah Jahan: ia perwira tinggi tanpa nama.
- Tulisan di pelat: aslinya ayat Al-Qur'an, di model ini sengaja diganti sulur bunga.
- Baju rantai dan pelatnya dibuat bersama: rantainya lebih tua, mungkin abad ke-15.

## Catatan teknis
- Badan dan pangkal lengan jama menjadi grup `jamabadan`, yang disembunyikan sesudah baju rantai dipakai supaya tidak menembus rantai di ketiak.
- Tiap langkah punya tepat satu benda di `inventaris`. Situs mencocokkan keduanya lewat nomor urut, jadi dua benda dalam satu langkah menggeser semua benda sesudahnya.
- Latar halaman `background_india` dibuat dengan kode, tidak dari gambar luar.
