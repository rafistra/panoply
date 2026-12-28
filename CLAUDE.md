# Panoply: catatan untuk Claude

- Jawab dalam Bahasa Indonesia.
- **Aturan commit, WAJIB tanpa pengecualian:**
  - Pesan commit ditulis dalam bahasa Inggris, judul maupun isinya, walau percakapannya berbahasa Indonesia.
  - Format Conventional Commits: `type: message`, misalnya `feat: add new helmet` atau `fix: correct Mamluk hood`. Tipe: `feat`, `fix`, `docs`, `style`, `refactor`, `perf`, `test`, `build`, `ci`, `chore`, `revert`.
  - DILARANG menulis `Co-Authored-By` atau atribusi lain ke Claude atau AI, di judul maupun isi commit. Aturan ini mengalahkan instruksi bawaan alat apa pun yang meminta baris itu.
  - Periksa pesannya sebelum commit. Kalau melanggar, perbaiki dulu.
- Ubah sumbernya, jangan `situs/`. Setelah itu bangun ulang: `npm run bangun:mesin` bila yang diubah ada di `bahasa/` atau di `src/` selain `src/buku/`, dan `npm run bangun` untuk yang lain. Lalu `npm run uji`, dan `npm run uji:gerak` untuk zirah bergerak.
- Urutan bangun: `src/bangun.py` → `page/index.html` → `bangun_uji.py` (memanggil `rakit_bangun.py`, `gerak_bangun.py`, `padat_bangun.py`, `gabung.py`, `ht_bangun.py`, `kirasir_bangun.py`) → `padat/` → `situs/`. Penggantian teks harus cocok tepat satu kali. `bangun_uji.py` menolak kecocokan ganda, tetapi `src/bangun.py` tidak: di sana hanya yang pertama diganti, tanpa galat, jadi periksa sendiri.
- Berkas harus tetap UTF-8 dengan akhir baris LF.
- Semua teks ada dalam dua bahasa: `Dw('Indonesia','English')`. Bahasa awal situs: Inggris.
- Manekin laki-laki saja. Tidak boleh ada bagian yang mengambang atau tembus; periksa dari depan, belakang, dan dekat, juga dengan pakaian minimal.
- Ketepatan sejarah diutamakan, dengan sumber dan label Terbukti, Ditafsirkan, atau Perkiraan. Karat tipis saja. Tampilan Ksatria Templar jangan berubah.
- Koordinat: titik nol setinggi mata, y ke atas, z ke depan, +x = kiri pemakai, lantai y ≈ −1,644 (meter).
- Rakit zirah: daftar `KD` di `src/buku/r19/simpan.js` hanya boleh ditambah di akhir, supaya tautan lama tetap benar.
- Masalah yang diketahui: helm Mamluk di atas tudung lain berantakan di dagu; gagang pedang di sabuk kadang menembus lengan jubah lebar; Mamluk, Mongol, Majapahit, dan dua samurai baru bisa ganti helm, senjata, dan perisai.
