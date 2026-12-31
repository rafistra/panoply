# Pembela Dongnae, 1592

Model ini gabungan temuan parit kota Dongnae (Busan) dan benda lain dari abad ke-16, bukan satu perangkat milik satu orang. Dasarnya:

- Zirah lempeng besi (chalgap) dan pelindung bahu: temuan parit Dongnae, digali 2005, dan salinan museumnya.
- Mangkuk helm: helm milik Ryu Seong-ryong (tinggi mangkuk 24 cm).
- Celana, cheollik, dan sabuk anyam: makam Byeon Su (meninggal 1524) dan ukuran rata-rata cheollik abad ke-16.
- Pedang hwando: ukuran di antara ukuran yang dilaporkan dari parit.
- Busur tanduk: busur akhir Joseon di Museum Tentara Korea, karena contoh terukur dari 1592 tidak kami temukan.

Menjalankan dari akar repo: `.venv/Scripts/python -X utf8 workshop/models/run.py workshop/models/joseon/<skrip>.py`. Urutannya: `cloth`, `armour`, `head`, `carry`, `data`, `export_model` (`plate.py` dibaca oleh skrip lain). Berkas `medan.npz` disalin dari folder `mughal` (tidak masuk Git). Pemeriksaan: `check_floating.py`, lalu `workshop/models/check_armour.py joseon`.

## Perkiraan kami
- Sepatu bot, tabung panah, pelindung leher helm, tali dagu, dan semua warna.
- Lebar tepi helm, ukuran rumbai dan kenop, tebal lempeng, serta letak lubang dan tali.
- Ukuran pelindung bahu dan jumlah ikatannya.
- Ukuran busur dan jumlah anak panah.

## Jangan diklaim sebagai fakta
- Semua prajurit Joseon memakai zirah sisik merah, atau brigandin berpaku adalah zirah baku tahun 1592.
- Zirah ini milik Laksamana Yi Sun-sin, atau ia pasti memakai yang sama.
- Kapal kura-kura berlapis besi.
- Lapisan besinya dilapisi raksa ("zirah raksa").
- Semua orang yang tewas di parit adalah prajurit.
- Puncak trisula, tabung bulu tinggi, atau naga emas pada helm ini: bukti dari 1592 tidak kami temukan.

## Catatan teknis
- `plate.py` hanya membuat muka lempeng, tepi atas, dan satu tepi samping supaya paketnya di bawah batas.
- Di `export_model.py` tiap lempeng bergerak sebagai benda kaku (`per_potong`).
- Bagian cheollik yang tertutup zirah dipisah menjadi `cheollikdalam` dan disembunyikan.
