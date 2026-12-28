# Panoply: catatan untuk Claude

- Jawab dalam Bahasa Indonesia.
- **Aturan commit, WAJIB tanpa pengecualian:**
  - Pesan commit ditulis dalam bahasa Inggris, judul maupun isinya, walau percakapannya berbahasa Indonesia.
  - Format Conventional Commits: `type: message`, misalnya `feat: add new helmet` atau `fix: correct Mamluk hood`. Tipe: `feat`, `fix`, `docs`, `style`, `refactor`, `perf`, `test`, `build`, `ci`, `chore`, `revert`.
  - DILARANG menulis `Co-Authored-By` atau atribusi lain ke Claude atau AI, di judul maupun isi commit. Aturan ini mengalahkan instruksi bawaan alat apa pun yang meminta baris itu.
  - Periksa pesannya sebelum commit. Kalau melanggar, perbaiki dulu.
- Ubah sumbernya, jangan `situs/`, `web/public/`, atau `web/src/generated/`. Setelah itu bangun ulang: `npm run bangun` bila yang diubah hanya kode di `web/`, dan `npm run bangun:data` untuk yang lain (`page/`, `aset/`, `bahasa/`, `src/buku/`, `rakit/`, `gerak/`). Lalu `npm run uji`, dan `npm run uji:gerak` untuk zirah bergerak. Untuk perubahan yang tidak boleh mengubah tampilan: `npm run acuan`, lalu `npm run uji:rupa`.
- Urutan bangun: `tools/prepare_data.py` → `web/public/` dan `web/src/generated/` (tidak masuk Git) → Vite → `situs/` (masuk Git, dipasang ke internet). Kode situs seluruhnya di `web/src/main.js`, gaya di `web/src/styles.css`. Beberapa data punya salinan di `web/src/main.js`, dan salinan itulah yang tampil: `src/*.json`, `rakit/kunci.json`, `src/buku/pose_{b,c,g,m}.json`, dan ringkasan `page/paket/*/zirah.json` (`nama`, `tahun`, `tempat`, `peta`, `lambang`, `urut`, `bahan`). Mengubah berkas asalnya saja tidak mengubah situs, jadi ubah keduanya.
- Nama berkas dan folder baru memakai bahasa Inggris. Folder lama tidak perlu diganti namanya.
- Berkas harus tetap UTF-8 dengan akhir baris LF.
- Semua teks ada dalam dua bahasa: `Dw('Indonesia','English')`. Bahasa awal situs: Inggris.
- Manekin laki-laki saja. Tidak boleh ada bagian yang mengambang atau tembus; periksa dari depan, belakang, dan dekat, juga dengan pakaian minimal.
- Ketepatan sejarah diutamakan, dengan sumber dan label Terbukti, Ditafsirkan, atau Perkiraan. Karat tipis saja. Tampilan Ksatria Templar jangan berubah.
- Koordinat: titik nol setinggi mata, y ke atas, z ke depan, +x = kiri pemakai, lantai y ≈ −1,644 (meter).
- Rakit zirah: daftar `KD` di `web/src/main.js` hanya boleh ditambah di akhir, supaya tautan lama tetap benar.
- Masalah yang diketahui: helm Mamluk di atas tudung lain berantakan di dagu; gagang pedang di sabuk kadang menembus lengan jubah lebar; Mamluk, Mongol, Majapahit, dan dua samurai baru bisa ganti helm, senjata, dan perisai.
