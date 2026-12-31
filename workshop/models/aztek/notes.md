# Prajurit elang Aztek (Mexica), sekitar 1519

Model ini gabungan, bukan satu perangkat milik satu orang. Tidak ada baju elang asli yang tersisa. Dasarnya:

- Baju, sayap (sepuluh bulu terbang per lengan), kaki elang di bawah lutut, paruh terbuka, dan sandal bertumit: dua patung tanah liat dari Rumah Elang di Tenochtitlan (tinggi 171 cm). Patungnya lebih tua dari 1519.
- Perisai: pola cuexyo di Kodeks Mendoza (antara lain folio 20v), ukuran dan bahannya dari empat perisai bulu yang masih ada.
- Mācuahuitl: gambar dan ukuran benda dari Madrid yang terbakar pada 1884.
- Rompi kapas, sumbat bibir, sumbat telinga, dan bahan helm: tulisan abad ke-16 lewat Hassig dan Sullivan.
- Tali merah sandal: Kodeks Mendoza.

Daftar sumber lengkap ada di `data.py`.

Menjalankan dari akar repo: `.venv/Scripts/python -X utf8 workshop/models/run.py workshop/models/aztek/<skrip>.py`. Urutannya: `textures`, `cloth`, `suit`, `head`, `carry`, `data`, `export_model` (`feathers.py` dibaca oleh `suit` dan `head`). Berkas `medan.npz` disalin dari folder `mughal` (tidak masuk Git). Pemeriksaan: `check_floating.py`, lalu `workshop/models/check_armour.py aztek`.

## Perkiraan kami
- Warna elang emas, ukuran bulu, cakar, dan helm.
- Cara memasang kaki elang dan sayap.
- Dua pegangan perisai digenggam bersama.
- Tujuh bilah obsidian per sisi.
- Tebal rompi: sumber lama menyebut 1,5 sampai 2 jari, di model lebih tipis supaya muat di bawah baju bulu.
- Ukuran perhiasan dan tebal sol sandal.

## Jangan diklaim sebagai fakta
- Patung Rumah Elang pasti potret prajurit elang. Artinya diperdebatkan: prajurit, arwah prajurit, atau matahari terbit.
- Semua prajurit elang bertempur dengan baju ini, atau baju ini hanya untuk upacara.
- Siapa pun yang menangkap empat lawan menjadi prajurit elang.
- Prajurit elang adalah pasukan elite tersendiri.
- Mācuahuitl memenggal kepala kuda. Itu cerita Bernal Díaz.
- Perisai bulu yang tersisa milik Moctezuma, atau perisai bulu menahan pukulan pedang.
- Nama khusus untuk baju elang. Istilah yang kami pakai, tlahuiztli, berlaku umum untuk baju dan lambang perang.

## Catatan teknis
- Pola perisai dan semua tekstur digambar sendiri di `textures.py`. Tidak ada foto benda museum yang dipakai.
- Tiap bulu bergerak sebagai benda kaku (`per_potong`). Bulu yang lepas dari kain waktu lengan dibuka dibuang di `export_model.py`.
- Bagian tubuh dan rompi yang tertutup baju bulu disembunyikan.
- Peta dunia di situs tidak memuat Amerika, jadi Meksiko digambar di kotak kecil (`assets/images/map_mexico.webp`).
