# Catatan riset: Honda Tadakatsu (1548–1610), sekitar 1600

Zirah lengkap, ID `tadakatsu`, 12 langkah. Tahun zirah tidak tertulis di sumber (hanya "zaman Momoyama"); 1600 = angka patokan situs.

Rujukan utama: 黒糸威胴丸具足〈鹿角脇立兜・小具足付〉, Properti Budaya Penting no. 02409, ditetapkan 11 Juni 1977, Prefektur Aichi. Milik pribadi, dititipkan di museum Ieyasu, Okazaki (menurut Wikimedia Commons).

## Ukuran (basis data Badan Kebudayaan Jepang; satuan tidak ditulis, dibaca sebagai cm)
| Bagian | Ukuran |
|---|---|
| Badan | tinggi 39,0; keliling 122,5 |
| Kusazuri | tinggi 23,0 |
| Mangkuk helm | tinggi 17,8; depan-belakang 24,5; kiri-kanan 22,0 |
| Kote | panjang 71,0 |
| Haidate | tinggi 51,5; lebar 51,0 |
| Suneate | tinggi 29,0; lebar 35,0 |
| Topeng | lebar 16,0 |

Label di halaman itu tampaknya keliru: 24,5 × 22,0 ditulis "diameter badan", dan 51,0 serta 35,0 ditulis "lebar badan". Keliling elips 24,5 × 22,0 hanya sekitar 73, padahal keliling badan 122,5, jadi angka itu milik mangkuk helm. 51,0 dan 35,0 berada tepat sesudah haidate dan suneate. Pembagian ini tafsiran kita.

## Susunan (sumber yang sama)
- Helm: besi lak hitam, 12 bidang berusuk; mabizashi besi; shikoro 4 tingkat pelat besi, luarnya kulit hitam berkerut, tali hitam sugake; lapisan dalam rami biru muda.
- Maedate: shigami (muka singa menggigit) bertanduk dua dari kayu lak hitam, mata dan gigi pelat logam.
- Wakidate: sepasang tanduk rusa besar, lak kering (kanshitsu) berlak hitam, berongga dan disarungkan, dikunci pasak. Bukan tanduk asli. Sumber lain menyebut kertas washi berlapis lak.
- Topeng: besi tempa warna karat, lubang keringat berbentuk ruas bambu, pelindung leher 4 tingkat, tali hitam rapat (kebiki).
- Badan: dua bagian berengsel besi, bilah pelat besi (kiritsuke) lak hitam, tali hitam jarang (sugake); atas depan 3 tingkat, atas belakang 4, bawah 5. Kusazuri kulit, 7 panel x 5 tingkat. Sisi bukaan tidak ditulis.
- Kote: kain rami warna kesemek, kanmuri-ita, bilah shino-ikada, pelat karuta, rantai, pelat siku bentuk krisan. Haidate: kain sama, pelat lutut bentuk krisan. Suneate: rami biru tua, tepi kulit nila; bilahnya tidak dirinci. Wakibiki (pelindung ketiak) rantai.
- Tasbih besar: kayu berlapis daun emas, manik bentuk sempoa: 2 induk, 58 biasa, 8 penanda, 2 tetes; rumbai merah.
- Pelindung bahu besar (sode) tidak disebut dan tidak tampak di foto: jangan dibuat.

## Dari gambar
- Foto 1915 (domain publik): https://commons.wikimedia.org/wiki/File:Armor_of_Honda_Tadakatsu.jpg . Tasbih dari bahu kanan pemakai ke pinggul kiri. Tanduk: batang tegak, satu cabang ke dalam di atas, dua cabang ke luar. Skala dari tinggi badan 39,0 dan kusazuri 23,0: tanduk kira-kira 45 cm tinggi dan 45 cm bentang (perkiraan, perspektif belum dikoreksi). Hanya tampak depan.
- Potret abad ke-17, kuil Ryogen-ji: https://commons.wikimedia.org/wiki/File:Portrait-Honda-Tadakatsu.jpg . Duduk di bangku lipat, tongkat komando (saihai) di tangan kanan, pedang di kiri, tasbih di bahu kanan, tanpa topeng. Versi keluarga Honda ikut ditetapkan bersama zirahnya. Punggungnya tidak ada rujukan.

## Tombak Tonbokiri
- Catatan Prefektur Shizuoka: bilah 1 shaku 4 sun 4 bu (sekitar 43,6 cm), lebar 1 sun 2 bu (3,6 cm), tebal 3 bu 5 rin (1,06 cm), karya Fujiwara Masazane, zaman Muromachi. Dititipkan di Museum Seni Sano, Mishima.
- Wikipedia Jepang, tanpa rujukan di teksnya: bentuk daun bambu besar, pangkal 55,6 cm, berat 498 g, alur berukir huruf Sanskerta dan pedang sanko. Rincian dan sisi ukirannya belum terverifikasi.
- Gagang asli tidak tersisa. Panjangnya berbeda-beda: sekitar 2 jo (6 m) di Hankanpu; 1 jo 3 shaku (3,94 m) di sejarah kota Okazaki; hiasannya kerang mutiara atau lak hitam.
- Bilah lurus bernama sama pernah ada di keluarga Honda, sekarang tidak diketahui tempatnya. Jangan tertukar.

## Jangan diklaim sebagai fakta
Capung yang terbelah (asal nama, legenda); rusa penunjuk jalan; tasbih untuk mendoakan musuh ("konon"); zirah "ringan" (tidak ada berat tercatat); badan dari kulit nerikawa (blog; catatan resmi menulis besi). "57 pertempuran tanpa luka" berasal dari catatan kemudian.

## Helm: cara membuat dan apa yang perkiraan
`py -m venv .venv`, pasang numpy scipy opencv-python scikit-image trimesh fast-simplification pillow, lalu dari `workshop/models/`: `../../.venv/Scripts/python tadakatsu/head.py <hasil.glb>` dan `tadakatsu/check.py`.
- Terbukti: ukuran mangkuk, 12 bidang, mabizashi, shikoro 4 tingkat berkulit hitam, singa bertanduk dua dengan mata dan gigi logam, tanduk lak berpasak, lapisan rami biru muda.
- Diukur dari foto 1915: garis tengah dan lebar tiap cabang tanduk (0,88 mm per piksel, dari tinggi badan 39,0 cm), jalur tanduk tipis singa, bentuk fukigaeshi, garis bibir mabizashi. Ketelitiannya kira-kira 10%, karena jarak kamera tidak diketahui.
- Perkiraan: seluruh kedalaman tanduk (foto hanya dari depan), raut muka singa, warna emas mata dan gigi, pasak kuningan, bintil dan alur tanduk yang disederhanakan, tutup puncak mangkuk, jumlah tali shikoro.
- Tali dagu ditambahkan mengikuti cara pakai umum; letaknya perkiraan.
- Di foto puncak mangkuk tampak lebih rendah daripada di model; model mengikuti ukuran tertulis 17,8 cm.

## Zirah lengkap: cara membuat
Dari akar repo, di Windows maupun Linux: `.venv/Scripts/python -X utf8 workshop/models/run.py workshop/models/tadakatsu/<skrip>.py`. Urutannya: `cloth`, `mask`, `textures`, lalu `legs`, `kote`, `shoulders`, `body`, `carry`, `export_model`, `data`. Hasil antara ada di `.workshop/` (tidak masuk Git). Periksa dengan `check.py`, `check_floating.py <t ...>`, dan `../check_armour.py tadakatsu`.
- Badan, baju, hakama, tabi, dan sandal meminjam bentuk Masamune; `run.py` mengambil manekin dari paket yang sudah ada (`base/stored_body.py`), jadi berkas bantu besar tidak diperlukan.
- `exploded.json` untuk halaman urai disunting langsung, karena `workshop/motion/exploded.py` tidak jalan (`KeyError` di `evidence.py`, sudah begitu sebelum zirah ini).

## Zirah lengkap: apa yang bukan bukti
- Keliling badan model 98,6 cm, catatan 122,5 cm: model mengikuti badan manekin.
- Punggung tidak punya foto rujukan; susunannya mengikuti catatan tertulis (atas belakang 4 tingkat, bawah 5).
- Panjang gagang 3,94 m ditafsirkan (catatan lain 6 m). Letak kerang mutiara perkiraan. Ukiran bilah tidak dibuat, karena rinciannya belum terverifikasi.
- Perkiraan: pedang (contoh umum sekitar 1600), pakaian dalam, sandal, simpul-simpul, ukuran tiap manik, jumlah bilah suneate, tata letak pelat kote.
- Engsel di kiri dan bukaan di kanan mengikuti kebiasaan; sisinya tidak tertulis di sumber.

## Hasil pemeriksaan
274.282 segitiga, paket 6,5 MB. `check_armour.py`: LENGKAP. `cek_apung` di t 4,3, 11, 11,6, dan 12: satu bintil tanduk terukur 4,6 mm (batas 4) karena titik contohnya jarang; dilihat dari dekat ia menempel, dan `check.py` yang lebih rapat menyatakan helm menyatu. Lengan baru terangkat di t 5,1, sesudah badan zirah mulai dipasang: kalau lebih awal, baju di ketiak ditembus manekin.
Bobot tulang baju (`shitagi`) diambil dari kulit manekin di bawahnya (`seperti_kulit`), dan pangkal lengan bajunya ikut badan baju (`panjangkan`), supaya kulit tidak terlihat di ketiak dan leher saat memegang tombak.
Belum ada: sikap bertempur (pose) dan pilihan di Rakit zirah.
Sudut gambar badan utuh: `11,22,3,-.53,2.45`.
