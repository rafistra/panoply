# Husar Bersayap, Polandia-Lituania, sekitar 1640

Model ini mengikuti pelat dada husar di VHU Praha (480 × 360 mm, 6.676 g), uraian Zdzisław Żygulski Jr., dan foto zirah di Museum Tentara Polandia, Warsawa. Sayapnya ditafsirkan dari bacaan, bukan dari benda yang tersisa.

Menjalankan dari akar repo: `.venv/Scripts/python -X utf8 workshop/models/run.py workshop/models/husar/<skrip>.py`. Urutannya: `textures`, `cloth`, `body`, `arms`, `head`, `carry`, `wings`, `data`, `export_model`. Berkas `medan.npz` disalin dari folder `tadakatsu` (tidak masuk Git). `fluting.py` di sini memuat `gotik/fluting.py`, jadi folder itu harus ada. Pemeriksaan: `check_floating.py`, lalu `workshop/models/check_armour.py husar`.

## Yang diikuti
- Pelat dada bergaris tengah dengan empat bilah bergerigi, kuningan di leher, lubang lengan, dan tepi bawah, serta mawar kuningan.
- Salib ksatria di kanan pemakai dan Bunda Maria di kiri pemakai.
- Pelindung leher dua pelat di atas pelat dada, berengsel di kiri dan dikancing di kanan.
- Karwasz dengan gelang dua potong, bahu dengan sayap ketiak, tanpa zirah paha.
- Helm setengah bola dengan pet, hidung geser berujung daun, mur kupu-kupu, pipi berlubang hati, dan ekor berbilah.
- Bilah sayap lurus berlapis beludru, sebaris bulu, dan batang besi ke pemegang di punggung.

Alamat semua sumber ada di `data.py`.

## Perkiraan kami
Pakaian dan warnanya, sepatu bot, panjang bilah sayap, jumlah bulu (27 tiap sayap), letak kulit macan, ukuran pelindung bahu dan lengan, gantungan sarung pedang, dan lapisan dalam helm.

## Jangan diklaim sebagai fakta
- Suara sayap menakuti kuda, sayap menahan laso Tatar, atau sayap melindungi dari tebasan.
- Semua husar memakai dua sayap, atau sayap tidak pernah dipakai bertempur.
- Husar tidak terkalahkan selama 126 tahun.
- Merah dan putih adalah seragam semua husar.

## Catatan teknis
- Kulit macan dibuat dari medan jarak gabungan (pakaian dan titik pelat). Medannya dibagi gradiennya supaya tebal lembarannya rata. Karena itu `carry` harus jalan sebelum `wings`.
- `mutiara_` di `fluting.py` membuat butir kuningan bersegi enam, jauh lebih ringan daripada `paku`.
- Warna bulu disimpan per titik, dalam nilai linear.
