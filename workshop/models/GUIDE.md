# Panduan membuat paket zirah

Situs "Belajar Zirah" (bahasa Indonesia, untuk orang awam) menampilkan manekin laki-laki yang dipakaikan zirah langkah demi langkah dalam 3D (Three.js). Setiap zirah = satu folder `page/armours/<id>/` berisi `model.json` + `armour.json` + tekstur. Kamu membuat satu atau dua paket. Akar proyek: `/home/claude/zirah`.

## Alamat di panduan ini
Skrip dan panduan ini memakai alamat lama. `bash tools/setup-workshop.sh` menyusunnya di Linux atau WSL dari tautan ke repo:

| Di `/home/claude/zirah/` | Di repo |
|---|---|
| `page/` | `assets/site/` |
| `page/parts/` | `assets/parts/` |
| `page/lib/` | `workshop/models/pages/lib/` |
| `src/buku/` | `assets/book/` |
| `bengkel/` | `workshop/models/` |
| `rakit/`, dan `rakit/hasil19/` | `workshop/assembly/`, dan `assets/assembly/` |
| `gerak/`, dan `gerak/results/situs/` | `workshop/motion/`, dan `assets/motion/` |
| `bahasa/` | `translations/` |
| `padat/` | `tools/compress/` |

`page/`, `rakit/`, `gerak/`, dan `gerak/results/` adalah folder biasa yang isinya ditautkan satu per satu. Berkas atau folder baru yang dibuat langsung di dalamnya hanya ada di WSL, jadi salin sendiri ke repo, lalu jalankan lagi skripnya: salinan di WSL diganti tautan kalau isinya sudah sama. Yang dibuat di subfoldernya langsung masuk repo.

## Aturan utama
1. **Seakurat mungkin.** Riset dulu (WebSearch/WebFetch; koleksi museum, literatur, reenactor serius), tetapkan satu contoh dan tahun, catat ukuran nyata (tinggi, lebar, berat, jumlah lempeng) dan urutan pakai. Bentuk harus bisa dikenali ahli. Apa yang tidak punya bukti ditandai, bukan ditebak diam-diam: `terbukti` (ada benda/gambar sezaman), `ditafsirkan` (sumber berbeda atau tak lengkap), `perkiraan` (diisi pembuat model). Simpan catatan di `bengkel/<id>/notes.md`. Paling banyak kira-kira 20 panggilan web.
2. **Tidak ada yang mengambang dan tidak ada yang tembus.** Pemilik situs sudah tiga kali mengeluhkan bagian mengambang. Tiap bagian harus menempel atau tergantung pada tali yang terlihat. Lapisan dalam tidak boleh menyembul keluar lapisan luar, juga saat lengan bergerak. Senjata benar-benar digenggam.
3. **Kelihatan bagus dari dekat.** Tepi punya tebal, ada rol tepi, paku, tali, gesper, lipatan kain. Bandingkan render dengan foto rujukan, perbaiki berulang sampai proporsinya benar.
4. **Jangan menyentuh berkas bersama** (`src/`, `page/index.html`, `page/data/`, `page/images/`, `bengkel/*.py|mjs|md`, skrip lama di akar, paket orang lain). Tulis hanya di `bengkel/<id>/` dan `page/armours/<id>/`. Kalau alat bersama punya galat, salin dan perbaiki di foldermu lalu laporkan. Jangan menerbitkan apa pun, jangan memakai alat artifact atau memori.
5. Mesin hanya 2 inti, 7 GB, dipakai beberapa pembuat sekaligus. Bungkus pekerjaan kisi (`medan_badan`, `Grid`, `Benda`, `bertanda`) dengan `with antre():`. Pisahkan skrip: `cloth.py` (lapisan lunak, simpan .npy), `hard_parts.py`, `export_model.py`, supaya ubahan kecil tidak mengulang semuanya. Setiap perintah < 10 menit. Jalankan di latar depan.
6. Tidak menyalin lambang/karya berhak cipta. Tidak memakai foto dari web sebagai tekstur; tekstur dibuat prosedural.

## Ruang dan badan
Meter, Y ke atas, titik nol di antara mata, +Z depan, **+X = kiri pemakai**. Puncak kepala kira-kira y .13, dagu -.11, leher -.13…-.20, bahu (sendi) (±.186,-.275,-.033), siku (±.252,-.518,-.035), pergelangan (±.316,-.756,.069), pinggang -.563 (`yW`), pinggul -.725 (`yH`), selangkangan -.80 (`yC`), lutut -1.139 (`yK`), mata kaki -1.573 (`yA`), lantai -1.644 (`yF`). Tinggi orangnya kira-kira 1,78 m. Pose diam: lengan turun sedikit serong. `J` sendi kiri, `P` sendi jari kiri.
Tulang (`ix`, `nama`): badan, lengan_, siku_, hasta_, tangan_, jari11_…jari53_ + `ki` (kiri pemakai) / `ka`. Badan, kepala dan kaki tidak bergerak; hanya lengan dan jari.

## Alat: `bengkel/modelkit.py` (baca berkasnya, komentarnya menjelaskan)
```python
import sys; sys.path.insert(0,'/home/claude/zirah/bengkel'); from modelkit import *
```
- Kain dan lapisan lunak (baju, rantai, celana, bot, mantel) dibuat sebagai cangkang di medan jarak: `m=medan_badan(.004)`; `m.g.tutup(d,r)` menjembatani cekungan seperti kain; `m.g.S(f,sm)` menghaluskan; `jala(m.g,'nama__bahan',mx(luar,-(luar+tebal),batas...),jumlah_segitiga)` → `lapis[...]`. Contoh lengkap yang bekerja baik: **`/home/claude/zirah/mam_cloth1.py`** (linen, celana, bot, rantai, mantel berisi, `pisah()` untuk memberi jarak antarlapis, `tekan()`), `full.py` (gambeson, baju rantai, jubah, sabuk), `mam_cloth2.py` (topi, tirai rantai helm), `sam_cloth*.py` (hitatare, bot, lengan zirah). Fungsi `lipat`, belahan, kerah, dan `kel()` (batas pergelangan) ada di sana. Baca dulu sebelum menulis kainmu sendiri.
- Bagian kaku: `k=Kaku()`; `k.lembar(nm,S,us,vs,off,teb,rujuk,uv)` lembar tebal mengikuti permukaan parametrik; `k.loft(nm,y,x,w,t,...)` bilah/gagang/tongkat; `putar_bubut(r,y,...)` helm/mangkuk/perisai; `k.pipa` rol tepi dan tali bulat; `Sj.pita` tali pipih; `k.bola` paku; `pindah`, `cermin`. Benda kaku yang harus menempel di atas kain: buat `B=Benda([jala...])` lalu pakai `B.at`, `B.grad`, `B.rebah`. Contoh: `mam_armour.py` (zirah lempeng mengikuti mantel, bahu, sabuk, pencarian letak sarung), `sam_armour.py`, `weapons.py` (pedang, sarung, perisai heater), `/home/claude/helm/helmet.py` (helm).
- Model lama yang boleh dipakai ulang: `buka_glb('mannequin_male'|'mannequin_mamluk'|'mannequin_samurai')` → jala, bobot, extras, json. `helm_lama()` = great helm. Bagian ksatria yang ada dicatat di `bengkel/tests/create.py` (contoh paket paling pendek yang jalan).
- Genggaman/pose: `G=rancang(r)` (r = jari-jari gagang + tebal sarung tangan), `setg(G)`, `ik('ka'|'ki',titik_genggam,poros,kutub_siku[,arah])` → (pose, siku, pergelangan); gabungkan dengan `G['ka']`/`G['ki']`. `pegang(sd,G)` memberi letak benda di tulang tangan (Y benda = kelingking→telunjuk). Set `at=B.at` di modul bila ingin siku menghindari badan: `import modelkit; modelkit.at=B.at`. Contoh pemakaian: `mam_export.py`, `sam_export.py`. `gerak_ksatria(...)` meminjam gerak cabut pedang + perisai yang sudah jadi (hanya cocok bila sarung, pedang, perisainya sama letaknya).
- `ekspor(id, jala, bobot, helm_tahap, gerak, benda)`; batas 260.000 segitiga termasuk manekin (±34.000), tiap jala < 65.536 titik.
- Bobot: kain berlengan `'lengan'`, sarung tangan `'tangan'`, tak bergerak tak perlu bobot, pelat lengan atas `'lengan_ki'`, pelat hasta: matriks sendiri atau `'hasta_ki'`.

## Ukiran dan benda lepas
Berkas ini tidak butuh manekin atau alamat lama, jadi jalan juga di Windows (`py`), cukup dengan numpy dan Pillow.
- `relief.py`: gambar ukiran dalam milimeter, lalu jadikan peta gambar. `P=Panel(lebar,tinggi,piksel_per_mm)`; `P.kelompok([goresan,...])` untuk bagian yang menyatu, misalnya badan dan kaki hewan (goresan = `[(x,y,setengah lebar),...]`); kelompok berikutnya lewat di atasnya dengan celah gelap. `P.gores` bingkai, `P.isi` bidang, `P.anyam(anyaman(...),w)` simpul (pakai nx dan ny genap dengan `geser=1` supaya tidak ada utas buntu), `P.lubang` tembus.
- `peta(P,'<folder>/<nama>')` menulis `_c.png`, `_n.png`, `_r.png`. Untuk paket zirah, pakai sebagai `peta`, `normal`, dan `orm` pada bahan `ubin`; jalanya harus punya UV.
- `rigid.py`: bagian benda kaku dari `modelkit.py` saja (`Kaku`, `lembar`, `putar_bubut`, ...). Isinya dibaca dari `modelkit.py`, jadi jangan ubah komentar pembatas bagian di sana. `Kaku.bola` tetap butuh trimesh.
- `glb.py`: `tulis_glb(berkas,hasil,bahan)` menyimpan satu benda lepas beserta petanya, untuk dilihat atau dikirim. Paket zirah tetap lewat `ekspor()`.
- Contoh: `tests/relief_sample.py <folder>`. Sesudah mengubah alat ini: `python3 workshop/models/tests/test_relief.py` dari akar repo.
- Motif dari foto barang toko jangan dimasukkan ke repo. Pakai motif dari temuan museum atau rancangan sendiri.

## Nama jala: `grup__bahan`
Grup = benda yang datang bersama. Bagian helm (muncul di fitur Bongkar helm): `kabuto_<x>__<bahan>`, semuanya masuk grup `helm`, tiap x punya `helm_tahap['kabuto_x']=(tahap 1.., [geser x,y,z], mulai, selesai)`; tahap = urutan dibongkar.
Bahan bawaan: kain kerah tali bulu kulit besi(hitam lak) emas baja(polos terang) linen lapis(gambeson merah) tiraz kuninglah kuning rantai hitam merah tanduk tali_kulit sutra putih bambu bulu_panah rotan. **Lebih baik definisikan bahanmu sendiri** di `armour.json` → `bahan`:
```json
{"wol":{"jenis":"anyam","tekstur":"weave","ubin":0.06,"kuat":0.5,"warna":"#8a2f24","kasar":0.95,"dua":true},
 "baja":{"jenis":"anyam","tekstur":"steel","ubin":0.16,"kuat":0.3,"warna":"#b4b7bd","logam":1,"kasar":0.32},
 "kuningan":{"jenis":"polos","warna":"#b08a4a","logam":1,"kasar":0.35},
 "lamelar":{"jenis":"ubin","peta":"lamellar.jpg","normal":"lamellar_n.png","orm":"lamellar_r.jpg","kuat":1.2,"logam":0.9,"kasar":1},
 "jubah":{"jenis":"anyam","tekstur":"weave","warna":"#f1ebdd","kasar":0.95,"dua":true,"tanda":[{"gambar":"salib.png","kotak":[-0.08,0.08,-0.46,-0.30],"sisi":1}]}}
```
`anyam` = tekstur diproyeksikan 3 arah (tanpa UV; pilihan `tekstur`: weave, cloth, gambeson, mail [ubin .036, kuat 1.25, logam .9, kasar .42], steel, fur). `ubin` = memakai UV jala (peta/normal/orm; orm: G=kasar, B=logam). `polos` = warna rata. `tanda` = gambar PNG beralfa dicap ke kain dari depan (sisi 1) atau belakang (-1) pada kotak [x0,x1,y0,y1]. `warnaTitik:true` memakai warna per titik. Kunci `grup__bahan` mengalahkan `bahan`. Contoh membuat tekstur lempeng: `mam_textures.py`, `sam_textures.py`. Tekstur ≤ 1024 px, disimpan di foldermu.

## `armour.json`
```json
{"id":"mongol","nama":"Penunggang kuda Mongol","tahun":1300,"tempat":"Mongolia dan Persia, sekitar 1280",
 "peta":{"w":"asia_tengah","x":"Satu kalimat untuk kartu di peta: tempat, waktu, cirinya."},
 "lambang":"mongol helm lamelar busur (kata kunci pencarian)",
 "pembuka":"Satu kalimat pembuka sebelum langkah 1.",
 "urut":["linen","bot","mantel","zirah","topi","helm","cabut","perisai"], "ikut":{"sarung":"zirah"}, "tunda":["perisai"],
 "datang":{"mantel":[0,0.05,0.12,1.16]}, "sembunyi":{"linen":[3.05,99]}, "dekat":[[4.02,6.02]], "ruang":[[0,0.38,0.14],[5,0.42,0.28]], "lambat":[6.99,8],
 "langkah":[{"nama":"Baju linen","petak":0,"teks":"Apa ini, satu kalimat (≤125 huruf).","kenapa":"Kenapa bentuknya begitu / gunanya (≤170).","tombol":"Pasang baju linen","keyakinan":"ditafsirkan"}],
 "bongkar":[{"nama":"Helm utuh","teks":"Geser untuk melihat susunan helm ini dari luar ke dalam."},{"nama":"…","teks":"…","keyakinan":"terbukti"}],
 "bagian":[{"id":"jambul","nama":"Jambul","teks":"Kenapa begini (≤210).","keyakinan":"terbukti","kena":[["^kabuto_jambul"]]},{"id":"gesper","nama":"…","teks":"…","keyakinan":"…","kena":[["^zirah__emas",{"y":[-0.6,-0.3],"ax":[0,0.1],"z":[0,1]}]]}],
 "tur":{"t":6,"henti":[["jambul","Kenapa …?",[0,0.2,0.05],0.45,0.1,0.8]]},
 "inventaris":[{"id":"mongol_helm","kat":"helm","nama":"…","sebutan":"nama asli atau kosong","jala":"helm","langkah":6,"bahan":"Besi, kulit","teks":"(≤170)","keyakinan":"…","az":0.5,"el":0.1}],
 "banding":{"semua":{"isi":"(≤110)","kenapa":"(≤150)","t":8},"helm":{},"badan":{},"perisai":{},"kaki":{},"senjata":{}},
 "sumber":[{"klaim":"Fakta yang diambil, dengan kata-katamu sendiri.","judul":"Museum …","url":"https://…"}]}
```
- `sub` (boleh kosong): keterangan tempat yang singkat untuk kartu, misalnya "Italia Utara". Tanpa `sub`, `tempat` yang dipakai.
- Zirah baru tampil setelah id-nya ada di `web/src/data/armours.json`, di daftar `GD` di `web/src/ui/lists.js`, dan punya isi di `ISI` di `web/src/data/content.js`.
- Situs memakai `armour.json` apa adanya. Sebagian isinya (`sub`, `sembunyi`, serta `bahan` di milan, kirasir, teutonik, hospitaller, dan hospitaller1250) sudah disunting setelah dibuat `data.py`, jadi menjalankan `data.py` lagi menghapus suntingan itu. `data.py` milik templar1170 dan templar1300 menyalin `bahan` dari hospitaller, jadi warna bajanya juga ikut berubah. Bandingkan dengan `git diff` dulu.
- `urut[i]` dipasang pada langkah i+1; jumlahnya = `langkah`. Entri tanpa jala boleh (mis. `cabut` = gerakan). 8 sampai 13 langkah. Urutannya sesuai urutan pakai sebenarnya. `ikut`: grup lain yang datang bersama. `tunda`: muncul di 40% akhir langkah itu (perisai sesudah lengan siap, tali sesudah pelat).
- `datang`: arah datang [x,y,z, pembesaran awal]. Dari samping .3, dari atas .3–.55, kain lewat kepala [0,.55,0,1.12].
- `sembunyi`: grup atau `tangan`/`manekin` tidak digambar pada rentang t (lapisan yang sudah tertutup penuh, supaya tidak menembus saat siku menekuk).
- `ruang`: [t, setengah lebar, tinggi puncak] bingkai kamera, ikutkan senjata panjang. `dekat`: rentang langkah kepala, kamera mendekat. `atas_dekat` (boleh kosong, bawaan 0,36): puncak bingkai saat dekat, untuk hiasan helm yang tinggi. `lambat`: rentang gerakan mencabut senjata.
- `gerak` (di ekspor): daftar jalur, tiap jalur daftar `{'t','pose','lin'?}` urut t; `benda`: grup → `[{'t','tulang'?,'q','p','lin'?}]` (tanpa `tulang` = koordinat badan; dengan `tulang` = relatif ke tulang, lihat `pegang`). Lengan yang memegang perisai/senjata di langkah akhir harus alami dan tidak menembus.
- `petak` langkah = nomor urut (mulai 0) di `inventaris` untuk gambar kecilnya. Maks 15 inventaris; id diawali `<id>_`. `pasang:true` untuk benda sepasang (dibelah kiri/kanan), `gulir` radian memiringkan benda panjang di ubin (±.75).
- `tur`: [id bagian, pertanyaan, titik sasaran, azimut rad, elevasi rad, jarak m, teks khusus opsional], 3 sampai 5 henti di helm/kepala atau zirah.
- Sudut di JSON radian. `banding.t` = langkah yang ditampilkan untuk topik itu.

## Bahan dan lambang bersama
Sebelum menulis resep bahan sendiri, lihat `web/src/data/materials.json`. Isinya kain, besi, dan lambang yang sudah jadi.
- **Bahan:** `"wol": {"pakai": "wol_merah"}`. Yang ditulis di zirah mengalahkan isi pustaka, misalnya `{"pakai": "baja", "warna": "#a3a6ab", "kasar": 0.45}`. `warnaTitik` tetap ditulis di zirah, karena bergantung pada modelnya.
- **Lambang di kain:** `"wol": {"pakai": "wol_merah", "tanda": [{"lambang": "hospitaller"}]}`. Lambangnya digambar di kain, jadi tidak perlu jala `__lambang`. Letaknya bisa diganti dengan `kotak` `[x0, x1, y0, y1]` dalam meter, dan `"sisi": -1` untuk punggung. Hanya untuk bahan `anyam`.
- **Lambang di perisai:** `"muka": {"jenis": "ubin", "muka": "hospitaller", "ukuran": [0.58, 0.72], "kasar": 0.62}`. `ukuran` adalah lebar dan tinggi papan dalam meter, dan UV mukanya harus datar penuh 0..1. Catnya yang aus digambar sendiri, jadi tidak perlu `shield.jpg`. Untuk dipakai di Rakit, daftarkan perisainya di `CATW` di `web/src/builder/finishes.js`.
- **Menambah isi:** tulis nama dalam dua bahasa. Bahan dengan `"rakit": "kain"` atau `"logam"` muncul di halaman Rakit, dan kuncinya harus ditambahkan di akhir `KDW` di `web/src/builder/share.js`. Lambang baru ditambahkan di akhir `KDB`: `bentuk` untuk kain, `perisai` untuk perisai, atau keduanya. Lambang harus punya sumber, yaitu zirah yang disebut di `zirah`.

## Bahasa
Indonesia sederhana dan akrab, kalimat pendek, untuk orang awam. Jelaskan istilah asing saat pertama muncul. Fakta dari sumber, ditulis ulang, tidak disalin. Tanpa tanda pisah panjang, tanpa jargon pembuatan model ("jala", "mesh"), tanpa berlebihan. Kalau suatu bagian perkiraan, katakan di teksnya. Sebut contoh aslinya (museum, temuan) bila ada.

## Memeriksa (wajib, berulang)
1. `node /home/claude/zirah/bengkel/view.mjs <id> -o x.png -k 4 -N 520 "t,az,el,y,h[,x]" ...` lalu buka gambarnya dengan Read. Periksa tiap langkah dari depan, samping, belakang; kepala dari dekat; tangan yang menggenggam dari dekat; pertengahan gerakan (t pecahan). `--hanya regex` melihat satu grup, `--bongkar` membongkar helm (t = tahap), `--kecil` ubin inventaris.
2. `cek_apung('<id>',t)` di langkah akhir dan pertengahan: semua potongan ≤ 4 mm dari potongan lain.
3. `python3 /home/claude/zirah/bengkel/check_armour.py <id>` sampai `LENGKAP`.
4. Bandingkan dengan rujukan: tulis di catatan apa yang sesuai dan apa yang disederhanakan.

## Laporan akhir (ringkas, < 350 kata)
Id paket, contoh rujukan dan tahun, apa yang terbukti/ditafsirkan/perkiraan, hasil cek_apung dan check_armour.py, hal yang masih kurang, sudut `lihat` terbaik untuk gambar badan utuh. Jujur soal kekurangan.

## Pustaka bagian (Templar, Hospitaller, Teutonik, Ksatria berkuda)
- `page/parts/*.json` = bentuk; `model.json` = resep `isi:[[nama jala, bagian, jala di bagian]]` + gerak + benda. Warna/lambang di armour.json; lusuh di `web/src/data/wear.json`.
- `ekspor()` tetap menulis model utuh; sesudahnya `python3 bengkel/parts_library.py pecah <id>` menjadikannya resep dan memakai bagian yang sudah ada. `buka_glb()` membaca keduanya.
- Perintah lain: `daftar`, `baru <id> dari <id> jenis=bagian`, `ganti <bagian> dari <id>`, `bersih`. Nama bagian bersama: `bengkel/part_names.json`.
- Zirah yang belum dipecah tetap jalan sebagai model utuh. Syarat ikut pustaka: rangka badan sama (dicek otomatis).
- Pemeriksaan: `node bengkel/capture.mjs <folder>` sebelum dan sesudah, lalu `python3 bengkel/compare_capture.py lama baru`.

## Zirah Jepang: alat bersama di `japan/`
Dua belas zirah Jepang (`tanko`, `keiko`, `menko`, `domaru`, `haramaki`, `haraate`, `mogami`, `tatami`, `nanban`, `niodo`, `shinsengumi`, `ashigaru`) memakai alat yang sama. `toolkit.py` di tiap folder memuat berkas yang diperlukan dari sini.
- `toolkit.py`: badan (`Badan`), rok (`rok`), pelindung bahu (`sode`), tali bahu (`TaliBahu`), dan `siap_kain` yang merapikan pakaian sebelum ekspor.
- `domaru_kit.py`: pakaian dasar (`kain_dasar`) dan permukaan kaki. `kofun_kit.py`: sisik tegak (`lamel`), celana longgar, dan pedang lurus.
- `clothing.py`: lengan baju, lipit, rambut, dan `rata_bawah` untuk zirah yang bajunya tampil sebelum celana dipakai. `helmet.py`, `mask.py`, `weapons.py`, `textures.py`, `materials.py`: sesuai namanya.
- `export.py`: bagian ekspor yang dipakai bersama.
- `data_kit.py`: menyusun `armour.json`. Teks ditulis berpasangan `"Indonesia|English"`. Sisi Inggrisnya keluar di `translations.txt` folder zirah; pindahkan baris baru ke `translations/additions.txt`.

Pelajaran: periksa langkah pertama dari belakang, karena kulit mudah menembus celana di bokong. Ganti nama jala sesudah `siap_kain`. Jangan memakai kata Indonesia yang sudah punya arti Inggris lain di `translations/`.

## Zirah Eropa Timur dan Kaukasus
39 zirah dari Iliria sampai SN-42 memakai alat bersama di `workshop/models/eastern/`.
- `<id>/build.py` membuat bentuknya, `<id>/data.py` berisi semua teks dua bahasa dan sumbernya, `<id>/notes.md` berisi risetnya.
- `eastern/run.sh <id> ringkas` membangun satu zirah lalu memotretnya. `eastern/many.sh` mengerjakan beberapa sekaligus.
- `eastern/text.py` menyusun `armour.json`, `content.js`, `stories.json`, `exploded.json`, dan `translations/` dari `data.py`. Jangan menyunting hasilnya dengan tangan: ubah `data.py`, lalu jalankan lagi.
- `eastern/standalone.py` berisi jawaban yang ditulis ulang supaya bisa dibaca tanpa pertanyaannya. `eastern/parts.py` berisi nama dan teks tiap bahan untuk halaman Urai bagian.
- Gambar situs: `node workshop/models/eastern/pictures.mjs <folder> <id>`, lalu `python3 workshop/models/eastern/pictures.py <folder> <id>`. Keduanya memakai `dist/`, jadi bangun dulu.

## Zirah Afrika
23 zirah dari Nubia sampai Maasai memakai alat Eropa Timur di atas, ditambah `workshop/models/africa/kit.py` (kain lilit, celemek, umbai, sorban, bulu, perisai kulit, senapan, jimat, dan pedang kaskara). Perintahnya sama: `eastern/run.sh <id> ringkas` dan `eastern/text.py <id>`.

- Catatan sumber tiap zirah ada di `<id>/notes.md`. Gambar peta Afrika dan latarnya dibuat `maps/africa_map.py` dan `maps/africa_backgrounds.py`.
- `africa/kit.py` menyalakan `Zirah.mulut`: ujung lengan baju yang lebar terbuka, dan rok memberi jarak pada lengan supaya keduanya tidak menempel.
- Kain yang melewati bahu harus memakai titik `(x, y, z)`, bukan `(derajat, y)`, karena permukaan bahu hampir datar.
- Ukiran yang lebih halus dari jala masuk ke peta normal, contohnya `pelat_timbul` di `kartago/build.py`.
- Ujung tali badan tidak ikut menyusut saat dihaluskan, jadi potongan depan dan belakang bertemu di bahu. Rambut tebal memakai `rambut_gumpal`. Benda yang tergantung di atas rok memakai `luar=` pada `gantung`.
- `ruang` dihitung sendiri oleh `eastern/text.py` dari tinggi topi dan senjata. Tombak yang puncaknya di atas 2 m tampak utuh di langkahnya sendiri, lalu kamera mendekat lagi. Isi `ruang` di `data.py` hanya kalau perlu lain.
- Id `kongo` adalah bangsawan pemanah dari pedalaman Angola, bukan Kerajaan Kongo.

## Zirah Yunani: alat tambahan di `greek/`

40 zirah dari Akrotiri sampai Kolokotronis memakai alat `eastern/` ditambah `workshop/models/greek/kit.py`. Cara membangun, memotret, dan menyusun teksnya sama dengan bagian Eropa Timur. Dendra termasuk wilayah Yunani, tetapi modelnya lebih lama dan tidak memakai alat ini.

- Tiap folder berisi `notes.md` (hasil riset: sumber, ukuran, dan label tiap bagian), `data.py` (teks situs), `build.py` (model), dan `parts.json` (hasil bangun yang dibaca `eastern/text.py`).
- Helm: `helm_korintus`, `garis_khalkidia`, `helm_pilos`, `helm_babi` (taring babi), `jambul_sikat`, `jambul_tinggi`, `ekor_puncak`. Pakai `H.pusat(o)` untuk puncak helm, bukan koordinat hitungan sendiri, supaya jambul tidak mengambang.
- Zirah dada: `otot_perunggu`, `lonceng`, `linotoraks`, `pteruges`, `epomis`. Tali pedang: `telamon`, yang memakai satu tali utuh lewat bahu (`tali_penuh`).
- Perisai: `aspis`, `perisai_makedonia`, dan bentuk `delapan`, `menara`, `dipylon_`, `lonjong`, `pelte_` untuk `perisai_bentuk`.
- Gambar timbul: `peta_tinggi` mengubah gambar abu-abu menjadi tinggi, lalu `timbul`, `cakram_timbul`, atau `relief_di` memasangnya.
- Fungsi yang mengubah bentuk bagian lentur harus mengubah `Z.kunci` juga. Kalau tidak, bobot lama dari simpanan terpakai lagi dan jumlah titiknya tidak cocok.
- Nama tahap helm di `data.py` (`tahap=dict(...)`) harus sama dengan nama di `H.tahap(...)`. `eastern/text.py` melaporkan tahap yang belum punya teks.
- Latar `greece` dan `aegean` dibuat dengan `workshop/models/maps/greek_backgrounds.py`.

## Zirah Eropa Barat dan Utara: alat tambahan di `europe/`

40 zirah dari Nuraghe sampai farina 1915 memakai alat `eastern/` dan `greek/kit.py`, ditambah satu berkas dari `workshop/models/europe/` sesuai masanya: `bronze.py` (Zaman Perunggu), `iron.py` (Zaman Besi), `early.py` (550 sampai 1066), `medieval.py` (1280 sampai 1390), `plate.py` (pelat penuh), `infantry.py` (pejalan kaki 1480 sampai 1545), `pike_shot.py` (1560 sampai 1690), dan `modern.py` (1746 sampai 1917).

- Membangun dan memotret: `workshop/models/europe/build.sh <id> [susunan foto]`. Perintah ini mengantre, paling banyak tiga bersamaan, supaya memori tidak habis. `LEWAT=1` hanya memotret, `T=<n>` memotret langkah ke-n. Foto ada di `~/.cache/panoply-eropa-tmp/foto/`.
- Teks: `eastern/text.py --periksa <id>` memeriksa tanpa menulis. Saat menulis, sebut semua id sekaligus; kalau hanya sebagian, zirah lain yang belum masuk Git ikut hilang dari daftar. Urutan isi `assets/site/data/exploded.json` bisa berubah tanpa ada isi yang berubah.
- Terjemahan berlaku untuk seluruh situs: satu kalimat Indonesia hanya punya satu padanan Inggris. Kalau artinya berbeda, pakai kata Indonesia yang berbeda, misalnya "Pet helm" untuk `Helmet peak` karena "Pelindung dahi" sudah berarti `Brow guard`.
- `Z.baju` memotong kain yang lebih rendah dari `hem` dikurangi 7 cm. Isi `hem` dengan titik terendah, lalu naikkan bagian lain lewat `hem_prof`.
- Lapisan kain berikutnya memulihkan bentuk kain sebelumnya dari simpanan, jadi ubah bentuk kain hanya sesudah `Z.baju` yang terakhir.
- `Z.celana` mengikuti lekuk di bawah perut, sehingga celana terang tampak bernoda gelap di depan. Ratakan dengan `datar_depan` di `modern.py`.
- Kain dan rantai yang meregang di ketiak dirapikan dengan `haluskan_ketiak` di `modern.py`. Di `medieval.py` ada `tambal='angkat'` untuk kain tipis, `tambal='bagi'` untuk kain tebal berjahit, dan `sembunyi_ketiak` untuk kain di bawahnya.
- `photo.mjs` membaca `armour.json` bila ada, bukan `parts.json`. Sesudah menambah grup baru, jalankan `text.py` dulu supaya foto memakai daftar `sembunyi` yang baru.
- Batas satu model 260.000 segitiga. `kirasir1815`, `gustavadolf`, `landsknecht`, `suttonhoo`, `clifford`, dan `maximilian` sudah hampir penuh.
- Latar `downs`, `skerries`, `sierra`, `lowland`, `towers`, dan `trench` dibuat dengan `workshop/models/maps/europe_backgrounds.py`.
- Id `farina` adalah pasukan pemotong kawat Italia 1915 (Compagnie della Morte). `porcuna` adalah prajurit Iberia dari Cerrillo Blanco.
