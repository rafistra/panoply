# Prajurit infanteri Qin, sekitar 210 SM

Model ini mengikuti patung prajurit berzirah dari Lubang 1 makam Qin Shi Huang (kelas 2, tipe II). Zirah kulit yang asli tidak ditemukan di sumber mana pun, jadi semuanya dibaca dari tanah liat. Ukurannya dari Gong Jian, *Sejarah zirah Tiongkok* jilid 1: panjang 53–68,5 cm, keliling 84–114,5 cm, kira-kira 140 lempeng. Ji mengikuti temuan utuh sepanjang 2,87 m dan bilah di museum makam (26,7 cm, mata tombak 17,5 cm).

Menjalankan dari akar repo: `.venv/Scripts/python -X utf8 workshop/models/run.py workshop/models/qin/<skrip>.py`. Urutannya: `cloth`, `armour`, `head`, `carry`, `data`, `export_model`. Berkas `medan.npz` disalin dari folder `mughal` (tidak masuk Git). Pemeriksaan: `check_floating.py`, lalu `workshop/models/check_armour.py qin`. Latarnya memakai `background_china` yang sudah ada.

## Yang diikuti
- 8 baris di depan (4 tetap, 4 bergerak) dan 7 di belakang (4 tetap, 3 bergerak), tepi bawah melengkung.
- Tindihan ke samping: di depan lempeng tengah paling atas, di belakang lempeng tengah paling bawah.
- Tindihan tegak: baris tetap ditindih baris di atasnya, baris bergerak dan pelindung bahu menindih baris di atasnya.
- Kancing di dada kanan atas, lempeng cokelat bertali merah, titik kecil berwarna putih.
- Sanggul di kanan, tiga kepang, jepit putih persegi, pita merah. Tanpa helm.
- Celana pendek lebar, pembebat betis, sepatu berujung persegi.

## Perkiraan kami
Jumlah kolom (7 di depan, 7 di belakang), jumlah baris bahu (4 x 5 lempeng), bentuk kancing, letak tali sepatu, tebal lempeng, penampang gagang ji, dan kombinasi warna (gabungan beberapa patung). Panjang jubah berasal dari kutipan pencarian yang halamannya tidak kami buka.

## Jangan diklaim sebagai fakta
- Senjata Qin dilapisi krom, atau pedangnya kembali lurus sendiri.
- Setiap patung adalah potret orang sungguhan, atau semua patung memakai seragam.
- Prajurit Qin tidak punya helm. Yang benar: patungnya tidak memakai helm.
- Zirah batu K9801 dipakai bertempur, atau berat zirah kulitnya sama dengan zirah batu.

## Catatan teknis
- `armour.py` memakai satu permukaan `F(sisi, kolom, tinggi)`: di bawah ketiak dari cincin mendatar, di atasnya dari garis dada sampai igir bahu. Tiap lempeng punya jarak sendiri dari permukaan itu, jadi tindihannya diatur di `tumpuk` dan `lapis_tegak`.
- Tidak ada grup helm. `bongkar` sengaja tidak ada di `data.py`; situs lalu menyembunyikan menu bongkar helm.
