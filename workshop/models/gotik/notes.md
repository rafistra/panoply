# Ksatria Gotik, Augsburg, sekitar 1485

Model ini mengikuti zirah berkuda A 62 di Kunsthistorisches Museum, Wina, buatan Lorenz Helmschmid. Pedangnya mengikuti pedang 1988.26 di The Met.

Menjalankan dari akar repo: `.venv/Scripts/python -X utf8 workshop/models/run.py workshop/models/gotik/<skrip>.py`. Urutannya: `cloth`, `legs`, `body`, `arms`, `head`, `gauntlets`, `carry`, `data`, `export_model`. Berkas `medan.npz` disalin dari folder `tadakatsu` (tidak masuk Git). Pemeriksaan: `check_floating.py`, lalu `workshop/models/check_armour.py gotik`.

## Yang diikuti
- Berat 21,25 kg, baja terang tanpa etsa, dan tepi kuningan berlapis emas (tali pilin dengan jambul kecil).
- Helm sallet satu keping dengan ekor, penutup mata bercelah tunggal, dan pelindung dagu terpisah.
- Dada dan punggung tiga lapis, hiasan bunga bakung berlubang, sandaran tombak, tanpa tasset.
- Bahu yang tidak sama, siku berkenop runcing, manset runcing, dan pelat buku jari kuningan.
- Belakang paha dan tumit terbuka, sepatu besi berujung panjang.

Alamat semua sumber ada di `data.py`.

## Perkiraan kami
Ukuran tiap bagian (dari foto, bisa meleset sekitar 10%), jaket, kaus kaki, warna kain, letak rantai, tali kulit, lapisan dalam helm, dan pasangan pedangnya.

## Jangan diklaim sebagai fakta
- Zirah Sigismund, atau pasti milik Maximilian.
- Ekor helm berlame, besagew, atau tasset pada A 62.
- Ujung sepatu besinya bisa dilepas.
- Ksatria perlu derek untuk naik kuda.

## Catatan teknis
- Alur dibuat sebagai geometri lewat `fluting.py`: `pelat(...)` menerima fungsi `relief(a,b)`, dan `tepi_emas` membuat tali pilin di sepanjang garis mana pun.
- Pelat baja hanya satu lapis karena bahannya dua sisi. Itu menghemat kira-kira separuh segitiga.
- Pelat siku berbagi bobot antara lengan atas dan lengan bawah, supaya tetap di tengah sendi waktu siku ditekuk.
