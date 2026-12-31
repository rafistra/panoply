# Prajurit bangsawan Nias Selatan, sekitar 1900

Model ini terutama mengikuti foto studio C.B. Nieuwenhuis (TM-60042492, dua prajurit dari depan dan samping). Ukurannya dari benda museum: rompi Museum Pusaka Nias 03-0252 (55 × 55 cm, 2,61 kg), helm Wereldmuseum TM-6402-1b, perisai Metropolitan 36.25.648 (125,1 × 28,6 × 10,5 cm, 822 g), dan pedang Museum Pusaka Nias 03-0181 (69,6 cm).

Menjalankan dari akar repo: `.venv/Scripts/python -X utf8 workshop/models/run.py workshop/models/nias/<skrip>.py`. Urutannya: `textures`, `cloth`, `vest`, `head`, `carry`, `data`, `export_model`. Berkas `medan.npz` disalin dari folder `mughal` (tidak masuk Git). Pemeriksaan: `check_floating.py`, lalu `workshop/models/check_armour.py nias`.

## Yang diikuti
- Rompi terbuka dari lajur logam yang melebar ke bawah, bahu lebar yang naik, dua pelat bulat di tengkuk, dan deret gigi di punggung.
- Jaket gelap terbuka dengan pita segitiga di ujung lengan, kaki telanjang.
- Kalung kalabubu bergaris tengah dalam 23,2 cm dan cakram terbesar 4,8 cm.
- Gelang di tangan kanan dan anting di telinga kanan saja.
- Pedang di depan pinggang dengan bola jimat bertaring, sarung bergelang kuningan, dan gagang lasara.

Alamat semua sumber ada di `data.py`.

## Perkiraan kami
Warna dan motif kain, lebar tiap lajur rompi, garis tengah pelat tengkuk, letak setiap keping di helm, bahan gelang, ukuran kumis logam, cara menggantung pedang ke sabuk. Sabuk dan panjang tombak hanya dari satu catatan blog.

## Jangan diklaim sebagai fakta
- Setiap pemakai kalabubu pernah memenggal kepala, atau kalabubu menahan tebasan.
- Kumis logam melindungi muka atau dibuat untuk menakuti. Nama setempatnya tidak ditemukan.
- Lompat batu adalah latihan perang, kecuali disebut "menurut Museum Pusaka Nias".
- Semua zirah lama dari kulit buaya, atau semua prajurit Nias berpakaian begini.

## Catatan teknis
- Igir bahu rompi dihitung dari medan jaket, supaya lembarannya duduk di bahu lalu naik di ujungnya.
- Letak kalabubu dicari dengan menurunkannya sampai menyentuh badan, jaket, atau rompi. Karena itu `vest` harus jalan sebelum `carry`.
- Paha tidak boleh ikut `tubuh` yang disembunyikan, karena terlihat di bawah rompi.
