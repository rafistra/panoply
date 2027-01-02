# Panoply

Situs untuk belajar zirah bersejarah dalam 3D. Dua bahasa (Inggris dan Indonesia), dengan sumber dan label Terbukti, Ditafsirkan, atau Perkiraan.

## Membuka situs di komputer sendiri

Perlu [Node.js](https://nodejs.org) versi 20 (20.19 ke atas) atau 22.12 ke atas.

```
npm install
npm run serve
```

Buka http://localhost:8080. Membuka `dist/index.html` langsung dengan klik dua kali tidak akan jalan, karena modelnya diambil lewat server.

## Mengubah situs

Perlu juga [Python](https://python.org) 3.10 ke atas dan `pip install -r requirements.txt`.

1. Ubah sumbernya (lihat tabel di bawah), bukan isi `dist/`.
2. `npm run dev` membuka situs yang memuat ulang sendiri setiap kali kode disimpan.
3. `npm run build` menyusun `dist/`. Kalau model, gambar, data, atau terjemahannya berubah (juga sesudah `git pull`), datanya disiapkan ulang dulu, sekitar satu menit. `npm run build:data` memaksanya.
4. `npm run test` membuka 231 halaman di ukuran laptop dan HP. `npm run test:motion` memeriksa zirah bergerak, dan `npm run test:explore` memeriksa halaman Jelajahi. Ketiganya memakai Chrome atau Edge yang sudah terpasang.
5. Untuk memastikan tampilan tidak berubah: `npm run reference` sekali, lalu `npm run test:visual`. Acuannya diambil dari tag Git `visual-reference`; versi lain bisa dipilih dengan `npm run reference -- <commit>`.

`npm run dev` memeriksa data dengan cara yang sama, tetapi hanya saat dimulai. `npm run test:build` memeriksa perintah bangunnya sendiri, dan `npm run test:modules` memeriksa susunan modul kodenya. `npm run test:materials` memeriksa pustaka bahan dan lambang beserta tautannya di Rakit.

| Folder | Isi |
|---|---|
| `dist/` | Hasil jadi yang dipasang ke internet. Dibuat ulang oleh `npm run build`. |
| `web/index.html`, `web/src/` | Kode situs: mesin 3D, tampilan, Rakit zirah, zirah bergerak. Isinya di `web/src/data/` |
| `web/public/`, `web/src/generated/` | Data siap pakai buatan `npm run build:data`. Tidak masuk Git, jangan diubah langsung. |
| `tools/`, `tests/` | Skrip bangun dan uji. `tools/compress/` memadatkan berkas model |
| `assets/` | Bahan yang dibaca `npm run build`: model, tekstur, gambar, huruf. Rinciannya di bawah |
| `translations/` | Terjemahan Inggris. Di berkas `.txt`, satu baris satu teks: `teks Indonesia\|English`. Teks baru ditambahkan di `additions.txt`. `unchanged.txt` berisi teks yang sama di kedua bahasa |
| `workshop/` | Pembuat model, tidak dibaca `npm run build`: `models/` untuk model 3D tiap zirah dan panduannya (`GUIDE.md`), `assembly/` untuk data 19 slot, `motion/` untuk gerak |

Isi `assets/`:

| Folder | Isi |
|---|---|
| `site/` | Resep model, tekstur, dan data tiap zirah. Disalin apa adanya, jadi nama subfoldernya adalah alamat di situs |
| `parts/` | Bentuk tiap bagian model |
| `images/`, `fonts/` | Gambar halaman dan huruf |
| `book/` | Kain tiap pose, helm, gambar kecil inventaris, dan gambar rujukan pose |
| `assembly/`, `motion/` | Data 19 slot Rakit zirah, dan data gerak |

Isi situs yang disunting tangan ada di `web/src/data/`, dan sisanya di data tiap zirah:

| Berkas | Isi |
|---|---|
| `content.js` | Tanya jawab, titik ketuk, dan keterangan di halaman tiap zirah |
| `explore.json` | Halaman Jelajahi: lapisan yang dibuat tembus, dan titik bernomor tiap bagian. Zirah tanpa data di sini tidak punya halaman itu. Bagian `diam` ditulis oleh `npm run still`, yang memotret model 3D menjadi gambar yang tampil selama halamannya memuat (`assets/site/images/explore_<id>.webp`). Jalankan lagi bila model zirahnya berubah |
| `stories.json` | Kisah pendek beserta sumbernya |
| `poses.json`, `sources.json` | Pose bertempur, dan sumber yang dirujuknya |
| `horse-parts.json`, `helmets.json` | Bagian kuda, dan pilihan helm Teutonik dan Kirasir |
| `dressing.json`, `wear.json` | Cara tiap lapisan dipakai, dan seberapa lusuh tiap zirah |
| `materials.json` | Pustaka bahan (kain dan besi) dan lambang, dipakai bersama oleh data zirah dan halaman Rakit. Cara memakainya ada di `workshop/models/GUIDE.md` |
| `armours.json` | Daftar zirah yang datanya di `assets/site/armours/` |
| `assets/site/armours/<id>/armour.json` | Nama, tahun, tempat, bahan, langkah, bagian, dan sumber zirah itu |

Teks tombol dan menu ada di kodenya, dan data Rakit zirah di `web/src/builder/`.

Kode situs di `web/src/`:

| Folder | Isi |
|---|---|
| `main.js` | Titik masuk: mengimpor semua modul menurut urutan jalannya |
| `engine/` | Mesin 3D, bahan, gerakan memakai, kamera, halaman, dan bahasa |
| `ui/` | Tampilan halaman, daftar, peta, dan penyesuaian untuk HP |
| `horse/`, `pose/`, `helmet/`, `swap/` | Kuda, pose bertempur, pilihan helm, dan tukar bagian |
| `builder/` | Rakit zirah: bagian, lapisan, tautan bagikan, dan tantangan |
| `motion/` | Zirah bergerak |
| `state.js`, `actions.js` | Variabel dan fungsi yang dipakai bersama antarmodul |

## Memasang ke GitHub

```
git init -b main
git add .
git commit -m "feat: initial Panoply import"
git remote add origin https://github.com/NAMA/panoply.git
git push -u origin main
```

Pakai `git push` dari komputer. Unggah lewat halaman web GitHub tidak cocok, karena berkasnya ratusan.

GitHub Pages: buka Settings, Pages, lalu pilih Source: **GitHub Actions**. Alurnya sudah ada di `.github/workflows/pages.yml` dan memasang isi `dist/` setiap kali ada push ke `main`. Pada akun gratis, Pages hanya bisa dipakai untuk repositori publik.

## Membuat model baru

Skrip di `workshop/` dibuat di Linux dan masih memakai alamat folder lama (`/home/claude/...`). Di Windows, pakai WSL lalu jalankan `bash tools/setup-workshop.sh`, yang menyusun alamat itu dari tautan. Padanannya ada di awal `workshop/models/GUIDE.md`. Tautannya sudah diuji, tetapi kebanyakan skripnya belum dijalankan di luar lingkungan asalnya. Tanpa WSL, skrip `workshop/models/tadakatsu/` jalan lewat `workshop/models/run.py`; caranya ada di `notes.md` folder itu. Berkas bantu besar (medan jarak badan) tidak ada di repositori ini. Simpan `panoply-bahan-mentah.zip` di komputer, lalu ekstrak isinya ke `/home/claude/zirah/` setelah menjalankan skrip di atas.
