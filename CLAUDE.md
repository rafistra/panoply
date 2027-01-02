# Panoply: catatan untuk Claude

- Jawab dalam Bahasa Indonesia.
- **Aturan commit, WAJIB tanpa pengecualian:**
  - Pesan commit ditulis dalam bahasa Inggris, judul maupun isinya, walau percakapannya berbahasa Indonesia.
  - Format Conventional Commits: `type: message`, misalnya `feat: add new helmet` atau `fix: correct Mamluk hood`. Tipe: `feat`, `fix`, `docs`, `style`, `refactor`, `perf`, `test`, `build`, `ci`, `chore`, `revert`.
  - DILARANG menulis `Co-Authored-By` atau atribusi lain ke Claude atau AI, di judul maupun isi commit. Aturan ini mengalahkan instruksi bawaan alat apa pun yang meminta baris itu.
  - Periksa pesannya sebelum commit. Kalau melanggar, perbaiki dulu.
- Ubah sumbernya, jangan `dist/`, `web/public/`, atau `web/src/generated/`. Setelah itu `npm run build`; data disiapkan ulang sendiri bila sumbernya berubah (daftarnya di `tools/fingerprint.mjs`: tambahkan sumber baru di sana). Lalu `npm run test`, dan `npm run test:motion` untuk zirah bergerak. Untuk perubahan yang tidak boleh mengubah tampilan: `npm run reference`, lalu `npm run test:visual`.
- Urutan bangun: `tools/prepare_data.py` → `web/public/` dan `web/src/generated/` (tidak masuk Git) → Vite → `dist/` (masuk Git, dipasang ke internet). Kode situs di `web/src/`, gaya di `web/src/styles.css`, isi yang disunting tangan di `web/src/data/` (daftarnya di README). Data tiap zirah di `assets/site/armours/<id>/armour.json`; ringkasannya dibuat otomatis untuk zirah yang terdaftar di `web/src/data/armours.json`. Kain, besi, dan lambang yang dipakai bersama ada di `web/src/data/materials.json`; zirah memakainya dengan `"pakai"`. Sesudah mengubahnya, jalankan `npm run test:materials`. Tiap data hanya punya satu tempat, jangan menyalinnya ke kode.
- Kode situs terbagi menjadi modul di `web/src/` (`engine/`, `horse/`, `pose/`, `helmet/`, `swap/`, `ui/`, `builder/`, `motion/`). `web/src/main.js` hanya berisi impor, dan urutannya adalah urutan jalannya. Modul hanya boleh mengimpor modul yang lebih awal di sana. Untuk arah sebaliknya: variabel bersama ada di `web/src/state.js` (baca langsung, tulis lewat `u_nama(nilai)`), sedangkan nama dari modul yang lebih akhir dan fungsi yang dibungkus modul lain dipanggil lewat `aksi.nama` (`web/src/actions.js`), didaftarkan tepat setelah didefinisikan. Sesudah mengubah kode, jalankan juga `npm run test:modules`.
- Nama berkas, folder, dan perintah npm memakai bahasa Inggris. Pengecualian: ID zirah (`kirasir`, `panah`, `turkopol`, ...), karena dipakai di alamat halaman dan tautan bagikan. Nama subfolder di `assets/site/` adalah alamat di situs, jadi kalau diganti, rujukannya di `web/src/` ikut diganti. ID helm di kode tetap; nama berkasnya ada di peta `f` di `web/src/data/helmets.json`.
- Bahan yang dibaca `npm run build` ada di `assets/` dan `translations/`. Skrip pembuat model ada di `workshop/`, dan bangunan tidak boleh membaca apa pun dari sana. Skrip itu memakai alamat lama `/home/claude/...` yang disusun `tools/setup-workshop.sh`: kalau memindah folder, ubah tautannya di sana, bukan skripnya.
- Berkas harus tetap UTF-8 dengan akhir baris LF.
- Semua teks ada dalam dua bahasa: `Dw('Indonesia','English')`. Bahasa awal situs: Inggris.
- Manekin laki-laki saja. Tidak boleh ada bagian yang mengambang atau tembus; periksa dari depan, belakang, dan dekat, juga dengan pakaian minimal.
- Ketepatan sejarah diutamakan, dengan sumber dan label Terbukti, Ditafsirkan, atau Perkiraan. Karat tipis saja. Tampilan Ksatria Templar jangan berubah.
- Koordinat: titik nol setinggi mata, y ke atas, z ke depan, +x = kiri pemakai, lantai y ≈ −1,644 (meter).
- Rakit zirah: daftar `KD`, `KDW`, dan `KDB` di `web/src/builder/share.js` hanya boleh ditambah di akhir, supaya tautan lama tetap benar.
- Masalah yang diketahui: helm Mamluk di atas tudung lain berantakan di dagu; gagang pedang di sabuk kadang menembus lengan jubah lebar; Mamluk, Mongol, Majapahit, dan dua samurai baru bisa ganti helm, senjata, dan perisai.
