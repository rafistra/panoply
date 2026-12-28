# Panoply: catatan untuk Claude

- Jawab dalam Bahasa Indonesia.
- **Aturan commit, WAJIB tanpa pengecualian:**
  - Pesan commit ditulis dalam bahasa Inggris, judul maupun isinya, walau percakapannya berbahasa Indonesia.
  - Format Conventional Commits: `type: message`, misalnya `feat: add new helmet` atau `fix: correct Mamluk hood`. Tipe: `feat`, `fix`, `docs`, `style`, `refactor`, `perf`, `test`, `build`, `ci`, `chore`, `revert`.
  - DILARANG menulis `Co-Authored-By` atau atribusi lain ke Claude atau AI, di judul maupun isi commit. Aturan ini mengalahkan instruksi bawaan alat apa pun yang meminta baris itu.
  - Periksa pesannya sebelum commit. Kalau melanggar, perbaiki dulu.
- Ubah sumbernya, jangan `situs/`, `web/public/`, atau `web/src/generated/`. Setelah itu `npm run bangun`; data disiapkan ulang sendiri bila sumbernya berubah (daftarnya di `tools/fingerprint.mjs`: tambahkan sumber baru di sana). Lalu `npm run uji`, dan `npm run uji:gerak` untuk zirah bergerak. Untuk perubahan yang tidak boleh mengubah tampilan: `npm run acuan`, lalu `npm run uji:rupa`.
- Urutan bangun: `tools/prepare_data.py` → `web/public/` dan `web/src/generated/` (tidak masuk Git) → Vite → `situs/` (masuk Git, dipasang ke internet). Kode situs di `web/src/`, gaya di `web/src/styles.css`, isi yang disunting tangan di `web/src/data/` (daftarnya di README). Data tiap zirah di `assets/site/paket/<id>/zirah.json`; ringkasannya dibuat otomatis untuk zirah yang terdaftar di `web/src/data/armours.json`. Tiap data hanya punya satu tempat, jangan menyalinnya ke kode.
- Kode situs terbagi menjadi modul di `web/src/` (`engine/`, `horse/`, `pose/`, `helmet/`, `swap/`, `ui/`, `builder/`, `motion/`). `web/src/main.js` hanya berisi impor, dan urutannya adalah urutan jalannya. Modul hanya boleh mengimpor modul yang lebih awal di sana. Untuk arah sebaliknya: variabel bersama ada di `web/src/state.js` (baca langsung, tulis lewat `u_nama(nilai)`), sedangkan nama dari modul yang lebih akhir dan fungsi yang dibungkus modul lain dipanggil lewat `aksi.nama` (`web/src/actions.js`), didaftarkan tepat setelah didefinisikan. Sesudah mengubah kode, jalankan juga `npm run uji:modul`.
- Nama berkas dan folder baru memakai bahasa Inggris. Yang lama tidak perlu diganti namanya. Nama subfolder di `assets/site/` adalah alamat di situs, jangan diganti.
- Bahan yang dibaca `npm run bangun` ada di `assets/` dan `translations/`. Skrip pembuat model ada di `workshop/`, dan bangunan tidak boleh membaca apa pun dari sana. Skrip itu memakai alamat lama `/home/claude/...` yang disusun `tools/setup-workshop.sh`: kalau memindah folder, ubah tautannya di sana, bukan skripnya.
- Berkas harus tetap UTF-8 dengan akhir baris LF.
- Semua teks ada dalam dua bahasa: `Dw('Indonesia','English')`. Bahasa awal situs: Inggris.
- Manekin laki-laki saja. Tidak boleh ada bagian yang mengambang atau tembus; periksa dari depan, belakang, dan dekat, juga dengan pakaian minimal.
- Ketepatan sejarah diutamakan, dengan sumber dan label Terbukti, Ditafsirkan, atau Perkiraan. Karat tipis saja. Tampilan Ksatria Templar jangan berubah.
- Koordinat: titik nol setinggi mata, y ke atas, z ke depan, +x = kiri pemakai, lantai y ≈ −1,644 (meter).
- Rakit zirah: daftar `KD` di `web/src/builder/share.js` hanya boleh ditambah di akhir, supaya tautan lama tetap benar.
- Masalah yang diketahui: helm Mamluk di atas tudung lain berantakan di dagu; gagang pedang di sabuk kadang menembus lengan jubah lebar; Mamluk, Mongol, Majapahit, dan dua samurai baru bisa ganti helm, senjata, dan perisai.
