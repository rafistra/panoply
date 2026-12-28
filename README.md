# Panoply

Situs untuk belajar zirah bersejarah dalam 3D. Dua bahasa (Inggris dan Indonesia), dengan sumber dan label Terbukti, Ditafsirkan, atau Perkiraan.

## Membuka situs di komputer sendiri

Perlu [Node.js](https://nodejs.org) 20 ke atas.

```
npm install
npm run layani
```

Buka http://localhost:8080. Membuka `situs/index.html` langsung dengan klik dua kali tidak akan jalan, karena modelnya diambil lewat server.

## Mengubah situs

Perlu juga [Python](https://python.org) 3.10 ke atas dan `pip install -r requirements.txt`.

1. Ubah sumbernya (lihat tabel di bawah), bukan isi `situs/`.
2. `npm run bangun`, atau `npm run bangun:mesin` bila yang diubah ada di `src/` (di luar `src/buku/`) atau `bahasa/`.
3. `npm run uji` membuka 51 halaman di ukuran laptop dan HP. `npm run uji:gerak` memeriksa zirah bergerak. Keduanya memakai Chrome atau Edge yang sudah terpasang.

| Folder | Isi |
|---|---|
| `situs/` | Hasil jadi yang dipasang ke internet. Dibuat ulang oleh `npm run bangun`. |
| `src/buku/` | Tampilan: teks, tata letak, Rakit zirah (`r19/`), zirah bergerak (`bergerak.js`) |
| `src/` | Mesin 3D, cara memakai zirah, pose, bahan |
| `bahasa/` | Terjemahan Inggris |
| `page/` | Model, tekstur, dan data tiap zirah sebelum dipadatkan |
| `aset/` | Bagian model bersama, gambar halaman, huruf |
| `rakit/`, `gerak/` | Data 19 slot dan gerak, beserta skrip pembuatnya |
| `bengkel/` | Skrip Python pembuat model 3D tiap zirah, dan panduannya (`PANDUAN.md`) |
| `padat/` | Pemadat berkas model |

`bangun_uji.py` menyusun `situs/index.html` dengan mengganti potongan teks yang harus cocok persis. Kalau muncul `AssertionError`, potongan yang dicari sudah berubah di sumbernya.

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
