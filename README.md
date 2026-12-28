# Panoply

Situs untuk belajar zirah bersejarah dalam 3D. Dua bahasa (Inggris dan Indonesia), dengan sumber dan label Terbukti, Ditafsirkan, atau Perkiraan.

## Membuka situs di komputer sendiri

Perlu [Node.js](https://nodejs.org) versi 20 (20.19 ke atas) atau 22.12 ke atas.

```
npm install
npm run layani
```

Buka http://localhost:8080. Membuka `situs/index.html` langsung dengan klik dua kali tidak akan jalan, karena modelnya diambil lewat server.

## Mengubah situs

Perlu juga [Python](https://python.org) 3.10 ke atas dan `pip install -r requirements.txt`.

1. Ubah sumbernya (lihat tabel di bawah), bukan isi `situs/`.
2. `npm run dev` membuka situs yang memuat ulang sendiri setiap kali kode disimpan.
3. `npm run bangun` menyusun `situs/`. Kalau model, gambar, data, atau terjemahannya berubah (juga sesudah `git pull`), datanya disiapkan ulang dulu, sekitar satu menit. `npm run bangun:data` memaksanya.
4. `npm run uji` membuka 51 halaman di ukuran laptop dan HP. `npm run uji:gerak` memeriksa zirah bergerak. Keduanya memakai Chrome atau Edge yang sudah terpasang.
5. Untuk memastikan tampilan tidak berubah: `npm run acuan` sekali, lalu `npm run uji:rupa`. Acuannya diambil dari tag Git `visual-reference`; versi lain bisa dipilih dengan `npm run acuan -- <commit>`.

`npm run dev` memeriksa data dengan cara yang sama, tetapi hanya saat dimulai. `npm run uji:bangun` memeriksa perintah bangunnya sendiri.

| Folder | Isi |
|---|---|
| `situs/` | Hasil jadi yang dipasang ke internet. Dibuat ulang oleh `npm run bangun`. |
| `web/index.html`, `web/src/` | Kode situs: mesin 3D, tampilan, teks, Rakit zirah, zirah bergerak |
| `web/public/`, `web/src/generated/` | Data siap pakai buatan `npm run bangun:data`. Tidak masuk Git, jangan diubah langsung. |
| `tools/`, `tests/` | Skrip bangun dan uji |
| `src/` | Bahan untuk data situs (gambar, pose, helm di `src/buku/`) dan untuk skrip pembuat model (`src/*.json`) |
| `bahasa/` | Terjemahan Inggris |
| `page/` | Model, tekstur, dan data tiap zirah sebelum dipadatkan |
| `aset/` | Bagian model bersama, gambar halaman, huruf |
| `rakit/`, `gerak/` | Data 19 slot dan gerak, beserta skrip pembuatnya |
| `bengkel/` | Skrip Python pembuat model 3D tiap zirah, dan panduannya (`PANDUAN.md`) |
| `padat/` | Pemadat berkas model |

Sebagian data masih punya dua salinan, dan yang tampil di situs adalah salinan di `web/src/main.js`. Kalau mengubah salah satunya, ubah juga di sana:

- `src/*.json`, `rakit/kunci.json`, dan `src/buku/pose_{b,c,g,m}.json`: seluruh isinya.
- `page/paket/*/zirah.json`: hanya ringkasannya (`nama`, `tahun`, `tempat`, `peta`, `lambang`, `urut`, `bahan`, dan sejenisnya). Sisanya dibaca langsung.

## Memasang ke GitHub

```
git init -b main
git add .
git commit -m "feat: initial Panoply import"
git remote add origin https://github.com/NAMA/panoply.git
git push -u origin main
```

Pakai `git push` dari komputer. Unggah lewat halaman web GitHub tidak cocok, karena berkasnya ratusan.

GitHub Pages: buka Settings, Pages, lalu pilih Source: **GitHub Actions**. Alurnya sudah ada di `.github/workflows/pages.yml` dan memasang isi `situs/` setiap kali ada push ke `main`. Pada akun gratis, Pages hanya bisa dipakai untuk repositori publik.

## Membuat model baru

Skrip di `bengkel/`, `rakit/`, dan `gerak/` dibuat di Linux dan masih memakai alamat folder lama. Di Windows, pakai WSL lalu jalankan `bash tools/setup-workshop.sh`. Bagian ini belum diuji di luar lingkungan asalnya. Berkas bantu besar (medan jarak badan) tidak ada di repositori ini. Simpan `panoply-bahan-mentah.zip` di komputer, lalu ekstrak isinya ke `/home/claude/zirah/` setelah menjalankan skrip di atas.
