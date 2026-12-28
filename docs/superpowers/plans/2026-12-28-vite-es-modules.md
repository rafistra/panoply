# Migrasi ke Vite dan Modul ES: Rencana Implementasi

> **Untuk pelaksana agen:** SUB-SKILL WAJIB: pakai superpowers:subagent-driven-development (disarankan) atau superpowers:executing-plans untuk mengerjakan rencana ini tugas demi tugas. Langkah memakai kotak centang (`- [ ]`).

**Tujuan:** Mengganti alur bangun yang menambal teks dengan modul ES dan Vite, tanpa mengubah satu piksel pun di situs.

**Arsitektur:** Hasil semua tambalan (kode di `situs/index.html`) dibekukan menjadi sumber baru di `web/`. Vite membangun kode, Python tinggal menyiapkan data model dan gambar. Setelah itu berkas kode tunggal dipecah menjadi modul dengan alat berbasis acorn, bukan dengan tangan.

**Teknologi:** Vite 8, Three.js 0.180.0 (npm), Playwright, pixelmatch, acorn, eslint-scope, Python 3.10+ dengan Pillow.

**Spesifikasi:** bagian "Dasar rencana" di bawah. Tidak ada dokumen terpisah.

## Dasar rencana

Permintaan: pertahankan Three.js dan situs statis, ganti alur bangun, kerjakan bertahap. Diukur pada 2026-12-28 di salinan proyek:

| Fakta | Nilai | Akibat untuk rencana |
|---|---|---|
| Penggantian teks di skrip bangun | sekitar 280 | Dibekukan sekali, tidak ditulis ulang satu per satu |
| Kode beku lewat Vite dibanding situs sekarang | 0 piksel beda di 8 halaman dan 4 skenario | Pendekatan terbukti |
| Waktu bangun kode dengan Vite | sekitar 1,5 detik (sekarang 45 detik) | Data dan kode dipisah |
| `page/lib/` dibanding `three@0.180.0` | Sama, selain alamat impor | Diganti paket npm |
| Nama tingkat atas dalam satu lingkup | 934, di 24 bagian | Dipecah dengan alat |
| Nama yang ditulis dari bagian lain | 64 (50 `let`, 14 fungsi), 245 titik | Perlu `state.js` dan `actions.js` |
| Nama yang dipakai sebelum bagiannya | 95, tidak ada di tingkat atas | Rujukan maju lewat `aksi` |
| Tangkapan layar yang diambil terlalu cepat | Kadang beda palsu | Uji menunggu diam dan mengulang |

Di luar lingkup: TypeScript, mengubah format model ke `.glb`, perubahan tampilan, dan perbaikan bug yang sudah dikenal. Masing-masing butuh rencana sendiri.

## Batasan umum

- Tampilan tidak berubah: `uji:rupa` harus 0 piksel beda terhadap acuan di setiap tugas.
- Tampilan Ksatria Templar jangan berubah.
- Berkas UTF-8 dengan akhir baris LF.
- Nama berkas dan folder baru berbahasa Inggris (lihat "Aturan nama berkas").
- Semua teks tetap dua bahasa lewat `Dw('Indonesia','English')`. Bahasa awal: Inggris.
- Daftar `KD` hanya boleh ditambah di akhir.
- `three` dipatok tepat `0.180.0`. Vite `^8.4.6`, jadi Node minimal `20.19` atau `22.12`.
- `base: './'`, karena situs berada di subfolder pada GitHub Pages.
- Pesan commit berbahasa Inggris, format `type: message`, tanpa `Co-Authored-By` atau atribusi AI.
- Kerjakan di cabang `refactor/vite`. Tidak ada push tanpa izin pemilik.
- Paling banyak dua peramban uji sekaligus (RAM bebas hanya sekitar 1,5 sampai 2,5 GB).

## Fokus tinjauan

Hal yang paling mungkin merugikan pengunjung dan mudah lolos. Semuanya dijaga uji di Tugas 1, kecuali nomor 5 di Tugas 4.

1. Tautan Rakit lama (`#rakit-templar-h09`) harus membuka susunan yang sama.
2. Situs dibuka dari subfolder (`/panoply/`), bukan dari akar.
3. Pengunjung lama dengan susunan tersimpan (`localStorage.panoply_rakit`) tetap mendapat susunannya.
4. Ganti bahasa di tengah halaman, lalu tombol kembali, tetap menampilkan halaman yang benar.
5. Salinan baru tanpa data (`web/public/` kosong): perintah harus menyiapkan data atau memberi pesan jelas, bukan situs kosong.

## Susunan berkas akhir

```
web/
  index.html            kerangka halaman, tanpa CSS dan JS di dalamnya
  src/main.js           titik masuk: mengimpor modul menurut urutan
  src/state.js          56 variabel bersama dan pengubahnya
  src/actions.js        objek `aksi`: fungsi yang dibungkus atau dipanggil sebelum modulnya
  src/<bagian>/*.js     modul hasil pemecahan (tabel di Tugas 7)
  src/data/             data yang disunting tangan
  src/generated/        JSON buatan tools/prepare_data.py (tidak masuk Git)
  src/styles.css
  public/               model, tekstur, gambar siap pakai (tidak masuk Git)
tools/                  pengganti alat/
  prepare_data.py       menyiapkan web/public/ dan web/src/generated/
tests/                  pengganti uji/
situs/                  hasil bangun, tetap masuk Git, tetap dipasang oleh pages.yml
```

### Aturan nama berkas

Semua berkas dan folder baru memakai bahasa Inggris. Berkas alat dan uji yang sudah ada diganti namanya di Tugas 1:

| Sekarang | Menjadi |
|---|---|
| `alat/layani.mjs` | `tools/serve.mjs` |
| `alat/bangun.mjs` | `tools/build.mjs` |
| `alat/siapkan-bengkel.sh` | `tools/setup-workshop.sh` |
| `uji/alat.mjs` | `tests/browser.mjs` |
| `uji/halaman.mjs` | `tests/pages.mjs` |
| `uji/gerak.mjs` | `tests/motion.mjs` |

Yang **tidak** diganti:
- Folder sumber model dan data: `page/`, `aset/`, `bahasa/`, `bengkel/`, `gerak/`, `rakit/`, `padat/`, `arsip/`, dan sisa `src/`. Skrip pembuat model memakai alamatnya secara langsung dan belum bisa diuji di Windows.
- `situs/` dan alamat di dalamnya (`gambar/`, `tekstur/`, `buku/`, dan seterusnya), karena dirujuk oleh kode, data, dan `pages.yml`.
- Nama perintah npm serta nama variabel dan fungsi di dalam kode. Keduanya bukan nama berkas.

---

## Tahap A: jaring pengaman

### Task 1: Uji perbandingan rupa

**Berkas:**
- Buat: `tools/reference.mjs`, `tests/visual.mjs`
- Ganti nama: enam berkas di "Aturan nama berkas"
- Ubah: `tools/serve.mjs:4` (tipe `.css`), `package.json`, `README.md`, `.gitignore` (`.reference/`)

**Antarmuka:**
- Menghasilkan: `node tools/reference.mjs [ref]` mengekstrak `situs/` dari ref Git ke `.reference/situs/`. Bawaan ref: tag lokal `visual-reference`.
- Menghasilkan: `node tests/visual.mjs <folderA> <folderB> [--semua] [--lebar 1280|390] [--bagian i/n]`. Keluar 0 bila semua 0 piksel beda, 1 bila tidak. `npm run uji:rupa` = `node tests/visual.mjs .reference/situs situs`.

- [ ] **Langkah 1:** Buat cabang `refactor/vite`, lalu tag acuan: `git tag visual-reference main`. Ganti nama enam berkas dengan `git mv`, lalu perbaiki impor di dalamnya, skrip di `package.json`, dan perintah di `README.md`. Jalankan `npm run uji` dan `npm run uji:gerak`. Harapan: 0 galat, semua baik. Commit `refactor: rename tool and test files to English`.
- [ ] **Langkah 2:** Tambahkan `'.css':'text/css; charset=utf-8'` ke `T` di `tools/serve.mjs`. Tanpa ini peramban menolak CSS terpisah dan seluruh halaman tampil tanpa gaya.
- [ ] **Langkah 3:** Tulis `tools/reference.mjs` dengan `git archive` lalu `tar`. Folder `.reference/` dikosongkan dulu.
- [ ] **Langkah 4:** Tulis `tests/visual.mjs` dengan aturan berikut:
  - Layani **folder induk** dan buka `/<nama folder>/`, supaya subfolder selalu teruji.
  - `reducedMotion:'reduce'`. Lebar 1280×800 memakai bahasa `id`, 390×844 memakai `en`.
  - Halaman siap bila `#tunggu` tersembunyi, `document.fonts.ready`, gambar non-`lazy` lengkap, dan **tiga tangkapan berturut-turut identik** berjarak 400 ms. Lebih dari 20 kali tanpa diam: gagal dengan pesan `tidak pernah diam`.
  - Bandingkan dengan pixelmatch `threshold: 0`. Kalau beda, tunggu 3 detik dan tangkap ulang keduanya, paling banyak dua kali. Beda yang bertahan disimpan ke `.reference/diff/<rute>.png`.
  - Galat halaman atau berkas 404 di B yang tidak ada di A berarti gagal.
  - Rute bawaan: `peta daftar inventaris bandingkan benda/celana urai/celana siapa/templar siapa/kirasir dalam/ksatria pose/samurai rakit/milan kuda/templar bergerak/templar`. `--semua` memakai daftar `R` di `tests/pages.mjs`; ekspor daftar itu dari satu tempat.
- [ ] **Langkah 5:** Tambahkan empat skenario yang selalu dijalankan:

| Nama | Tindakan | Harus benar di A dan B |
|---|---|---|
| `tautan` | Buka `#rakit-templar-h09` di konteks baru | `location.hash` tetap `#rakit-templar-h09` |
| `tersimpan` | Isi `panoply_rakit` dengan `"rakit-milan-h03"`, muat ulang, `pergi('rakit')` | hash menjadi `#rakit-milan-h03` |
| `bahasa` | Di `siapa/templar`, klik `[data-b=id]` | `document.documentElement.lang === 'id'` |
| `kembali` | `page.goBack()` setelah `bahasa` | hash `#rakit-milan-h03`, bahasa tetap `id` |

- [ ] **Langkah 6:** Buktikan ujinya stabil: jalankan `.reference/situs` melawan dirinya sendiri dua kali. Harapan: 0 beda, keluar 0. Rute yang tetap tidak stabil dikecualikan dengan nama dan alasannya di kode.
- [ ] **Langkah 7:** Buktikan ujinya peka: di salinan sementara, ubah `--ver:#8f2718` menjadi `--ver:#8f2719` pada CSS. Harapan: keluar 1.
- [ ] **Langkah 8:** Jalankan `--semua` sekali, dibagi `--bagian 1/2` dan `2/2` bersamaan. Harapan: 0 beda. Perkiraan 20 menit.
- [ ] **Langkah 9:** Commit `test: add visual comparison against a reference build`.

---

## Tahap B: pindah ke Vite

### Task 2: Bekukan kode dan bangun dengan Vite

**Berkas:**
- Buat: `tools/freeze.mjs` (sekali pakai), `vite.config.js`, `web/index.html`, `web/src/main.js`, `web/src/styles.css`
- Ubah: `package.json`, `.gitignore` (`web/public/`, `web/src/generated/`, `.trial/`)

**Antarmuka:**
- Memakai: `tests/visual.mjs` dari Tugas 1.
- Menghasilkan: `npm run dev` (Vite) dan `npx vite build --outDir ../.trial`.

- [ ] **Langkah 1:** Pasang `vite@^8.4.6` sebagai devDependency dan `three@0.180.0` (tepat) sebagai dependency.
- [ ] **Langkah 2:** Tulis `tools/freeze.mjs`, sumbernya `.reference/situs/index.html`:
  - Isi `<script type="module">` terakhir → `web/src/main.js`. Tiga impor `./lib/…` diganti `three`, `three/addons/controls/OrbitControls.js`, dan `three/addons/loaders/GLTFLoader.js`.
  - Semua `<style>` digabung menurut urutan → `web/src/styles.css`, dipasang lewat satu `<link>` tepat sebelum `</head>`.
  - `<script>` biasa yang pertama tetap di `web/index.html`.
  - Sisa `.reference/situs/` selain `index.html` dan `lib/` → `web/public/`, termasuk `.nojekyll`.
- [ ] **Langkah 3:** Tulis `vite.config.js`: `root:'web'`, `base:'./'`, `build:{outDir:'../situs', emptyOutDir:true, assetsDir:'', chunkSizeWarningLimit:3000}`. `assetsDir` harus kosong, karena CSS memakai alamat relatif `gambar/` dan `buku/`.
- [ ] **Langkah 4:** Bangun ke `.trial/`, lalu `node tests/visual.mjs .reference/situs .trial --semua` dalam dua bagian. Harapan: 0 beda. Peringatan `didn't resolve at build time` untuk `gambar/` dan `buku/` memang wajar.
- [ ] **Langkah 5:** Jalankan `npm run dev`, buka `#siapa/templar`, ubah satu teks di `main.js`. Harapan: halaman memuat ulang sendiri. Kembalikan teksnya.
- [ ] **Langkah 6:** Commit `build: freeze generated code and build it with Vite`.

### Task 3: Pisahkan penyiapan data dari penambalan kode

**Berkas:**
- Buat: `tools/prepare_data.py`, `bahasa/dictionary.py`, `tests/data.mjs`
- Ubah: `kirasir_isi.py` → `bahasa/cuirassier_text.py` (sisakan `EN2`, `URAI`, `USB`), `web/src/main.js`

**Antarmuka:**
- Menghasilkan: `python tools/prepare_data.py` menulis `web/public/` dan `web/src/generated/{merged-parts,empty-poses,initial-dictionary}.json`. Ditulis ke folder sementara dulu, baru ditukar setelah semua berhasil.
- Menghasilkan: `susun_kamus() -> tuple[dict, dict, list[str]]` di `bahasa/dictionary.py`: kamus lengkap, kamus awal, dan teks yang belum diterjemahkan.
- Menghasilkan: `node tests/data.mjs <folderA> <folderB>`: himpunan berkas sama dan isinya sama byte demi byte, kecuali `index.html`, `lib/`, dan urutan kunci `data/en.json`.

- [ ] **Langkah 1:** Tulis `tests/data.mjs`. Jalankan `.reference/situs` melawan folder kosong. Harapan: gagal dan menyebut berkas yang hilang.
- [ ] **Langkah 2:** Tulis `susun_kamus()` dari bagian "kamus" di `src/bahasa.py`, ditambah isi `bengkel/kirasir/en_kirasir.json` dan `EN2` yang sekarang dimasukkan `kirasir_bangun.py`. Daftar "belum diterjemahkan" dihitung **setelah** tambahan itu, sehingga turun dari 162 menjadi 14.
- [ ] **Langkah 3:** Tulis `tools/prepare_data.py`: pindahkan hanya langkah berkas dari `bangun_uji.py`, `gabung.py`, `ht_bangun.py`, `kirasir_bangun.py`, `rakit_bangun.py`, dan `gerak_bangun.py`. Tidak ada `tk()` dan tidak ada pembacaan `index.html`. Akhiri dengan `padat/gambar_glb.py` dan `padat/padat.mjs`. Semua daftar berkas diurutkan memakai alamat bergaya `/`, supaya Windows dan Linux menghasilkan urutan yang sama.
- [ ] **Langkah 4:** Di `main.js`, ganti tiga konstanta dengan impor dari `generated/`: `GBG`, isi `POLOSP`, dan nilai awal `KAMUS`. Sebelum mengganti, pastikan ketiganya sama isinya dengan nilai beku. `GBG` dan `POLOSP` bergantung pada data, jadi tidak boleh ada dua salinan.
- [ ] **Langkah 5:** Jalankan `python tools/prepare_data.py`, lalu `node tests/data.mjs .reference/situs web/public`. Harapan: sama.
- [ ] **Langkah 6:** Bangun ke `.trial/` dan jalankan `tests/visual.mjs`. Harapan: 0 beda.
- [ ] **Langkah 7:** Commit `build: split data preparation from code patching`.

### Task 4: Ganti perintah bangun dan hapus jalur lama

**Berkas:**
- Ubah: `tools/build.mjs`, `package.json`, `.gitignore` (`.build/` menggantikan `situs_baru/`), `README.md`, `CLAUDE.md`, `tools/setup-workshop.sh`, `situs/` (hasil bangun)
- Hapus: `bangun_uji.py`, `gabung.py`, `ht_bangun.py`, `kirasir_bangun.py`, `rakit_bangun.py`, `gerak_bangun.py`, `padat_bangun.py`, `tools/freeze.mjs`, `arsip/index_merah.html`, `page/index.html`, `page/data/en.json`, `page/lib/`, `src/*.js`, `src/*.py`, `src/kepala.html`, `src/susunan.css`, `src/buku/*.js`, `src/buku/*.css`, `src/buku/r19/`

**Antarmuka:**
- Menghasilkan perintah berikut:

| Perintah | Isi |
|---|---|
| `npm run dev` | Vite, untuk mengembangkan |
| `npm run bangun` | Bangun kode ke `situs/`. Data disiapkan dulu kalau `web/public/` belum ada |
| `npm run bangun:data` | Siapkan data, lalu bangun kode |
| `npm run layani` | Tetap: melayani `situs/` |

- [ ] **Langkah 1:** Tulis uji di `tests/build.mjs`: dengan `web/public/` dipindah sementara, `npm run bangun` harus menyiapkan data sendiri; kalau Python tidak ada, keluar bukan 0 dengan pesan yang memuat `Python 3 tidak ditemukan`, dan `situs/` tidak tersentuh. Jalankan. Harapan: gagal.
- [ ] **Langkah 2:** Tulis ulang `tools/build.mjs`. Pertahankan dua sifat lama: mencari `python3`, `python`, lalu `py`; dan membangun ke `.build/` sebelum menggantikan `situs/`. `npm run dev` memakai pemeriksaan data yang sama. Harapan: uji Langkah 1 lolos.
- [ ] **Langkah 3:** Pindahkan `src/ekspor.js` ke `main.js` di balik `import.meta.env.VITE_EKSPOR`, sebagai pengganti `EKSPOR=1`. Pastikan `eksporP` tidak ada di hasil bangun biasa.
- [ ] **Langkah 4:** Sebelum menghapus, cari pemakai tiap berkas di `bengkel/`, `gerak/`, `rakit/`, dan `bahasa/`. `src/*.json` belum dihapus, karena `gerak/*.mjs` dan `bahasa/kumpul.py` membacanya. `src/ekspor_r.js` tidak punya pemakai, jadi ikut dihapus.
- [ ] **Langkah 5:** Hapus daftar di atas, jalankan `npm run bangun:data`, lalu `npm run uji`, `npm run uji:gerak`, dan `uji:rupa --semua`. Harapan: 0 galat, 0 beda.
- [ ] **Langkah 6:** Perbarui `README.md` dan `CLAUDE.md`: tabel folder, perintah, urutan bangun, letak `KD` (`web/src/main.js`), dan syarat Node. Hapus catatan tentang penggantian teks, dan tambahkan aturan nama berkas berbahasa Inggris. `pages.yml` tidak berubah, karena `situs/` tetap dipasang dari Git.
- [ ] **Langkah 7:** Commit `build: replace text patching with Vite`.

**Titik berhenti yang aman.** Sampai di sini manfaat terbesarnya sudah didapat: tidak ada tambalan, dan perubahan langsung terlihat. Tahap C bisa ditunda.

---

## Tahap C: pecah menjadi modul

### Task 5: Keluarkan data dari kode

**Berkas:**
- Buat: `web/src/data/{armours,poses,motion,dressing,subtitles,wear,content,stories,sources,helmets}.js` atau `.json`
- Ubah: `web/src/main.js`, `bahasa/kumpul.py`, `gerak/*.mjs`, `gerak/data_potongan.py`, `bengkel/PANDUAN.md`
- Hapus: `src/*.json` yang sudah dipindahkan

**Antarmuka:**
- Menghasilkan: konstanta bernama sama (`PAKET`, `SG`, `DG`, `CARA`, `LUSUH`, `KARAT`, `KAINU`, `ISI`, `KISAH`, `HTT`, `BGR`) yang diimpor `main.js`.

- [ ] **Langkah 1:** Tulis pemeriksaan sekali pakai: evaluasi konstanta itu dari kode beku dan dari berkas baru, lalu `assert.deepStrictEqual`. Harapan: gagal karena berkas belum ada.
- [ ] **Langkah 2:** Pindahkan. **Nilai beku yang menang**, bukan `src/*.json`, karena skrip lama mengubah sebagian nilainya. Yang murni data menjadi JSON, yang memuat fungsi menjadi modul JS.
- [ ] **Langkah 3:** Arahkan pembaca lama `src/pose.json`, `src/gerak.json`, dan `src/paket.json` ke tempat baru.
- [ ] **Langkah 4:** Pemeriksaan Langkah 1 lolos, bangun, `uji:rupa` 0 beda.
- [ ] **Langkah 5:** Commit `refactor: move content and configuration out of the engine code`.

### Task 6: Buat keadaan bersama terlihat jelas

Modul ES tidak bisa menulis variabel milik modul lain. Tugas ini membereskannya selagi kode masih satu berkas, supaya Tugas 7 murni pemindahan.

**Berkas:**
- Buat: `tools/convert-state.mjs` (sekali pakai), `web/src/state.js`, `web/src/actions.js`
- Ubah: `web/src/main.js`

**Antarmuka:**
- Menghasilkan: `export let <nama>` dan `export const u_<nama>=v=><nama>=v` di `state.js` untuk 56 variabel (50 yang ditulis dari bagian lain, dan enam di Langkah 3). Awalan `u_` belum dipakai di kode.
- Menghasilkan: `export const aksi={}` di `actions.js`.

- [ ] **Langkah 1:** Tulis `tools/convert-state.mjs` dengan acorn dan eslint-scope. Dilarang memakai regex untuk mengganti nama, karena `t`, `D`, dan `Z` sering dibayangi variabel lokal. Aturannya:

| Asal | Menjadi |
|---|---|
| `x=e` | `u_x(e)` |
| `x+=e` | `u_x(x+e)` |
| `x??=e` | `x??u_x(e)` (berlaku juga untuk `\|\|=` dan `&&=`) |
| `++x` | `u_x(x+1)` |
| `x++` | `(u_x(x+1)-1)` |
| `let x=e` di tingkat atas | `u_x(e)` di tempat yang sama |
| `[a,b]=…` atau `{a}=…` | Alat berhenti dan menyebut barisnya; tangani dengan tangan |
| Baca `x` | Tidak berubah |

- [ ] **Langkah 2:** Uji alatnya dengan potongan kecil untuk tiap baris tabel, termasuk satu kasus nama yang dibayangi parameter fungsi: `let t=0;const f=t=>{t=2;return t}` tidak boleh berubah di dalam `f`.
- [ ] **Langkah 3:** Terapkan untuk 50 `let`: `D Z helmAsal org mode t tuju jarak zum dekat kotor daftarSumber IV alat Dt kz dariS slotKe kunciTulis tMau otomatis terpilih pernahKetuk kam duo benda zkB zkT zkSudah lompatK subK tkS tkT tkL susP topengBaru tanpa rute zB bkR siapaP kunciB_ rkY arL ttK rkMasuk rkS rkTab rkLp rkPesan`. Ditambah `iP didalam sebelum bab rkO grK`: hanya ditulis di bagiannya sendiri, tetapi dibaca bagian sebelumnya, jadi nilainya akan basi kalau lewat `aksi`.
- [ ] **Langkah 4:** Semua rujukan ke 14 fungsi yang ditulis ulang lewat `aksi.<nama>`: `gambarPeta gambarEropa bukaZirah tulis tampilPilih banding gambarB tataTk ukur gambar pergi tampil tulisF periksaF`. Pembungkusnya tetap berurutan seperti sekarang.
- [ ] **Langkah 5:** Nama lain yang dipakai sebelum bagiannya juga lewat `aksi`, didaftarkan tepat setelah didefinisikan. Alat mencetak daftarnya; sisa rujukan maju langsung harus 0.
- [ ] **Langkah 6:** Bangun, `uji`, `uji:gerak`, dan `uji:rupa --semua`. Harapan: 0 galat, 0 beda.
- [ ] **Langkah 7:** Commit `refactor: route shared state through explicit setters`.

### Task 7: Pecah kode menjadi modul

**Berkas:**
- Buat: `tools/split-modules.mjs` (sekali pakai), `tests/modules.mjs`, modul-modul di bawah
- Ubah: `web/src/main.js`, `package.json` (`uji:modul`), `CLAUDE.md` (letak `KD`)
- Hapus setelah selesai: `tools/convert-state.mjs`, `tools/split-modules.mjs`

| Modul (di `web/src/`) | Bagian asal di kode beku |
|---|---|
| `engine/base.js`, `engine/wear.js`, `engine/dressing.js` | awal; bekas pakai; memakai |
| `engine/stage.js`, `engine/explode.js`, `engine/helmet-view.js`, `engine/router.js` | ruang 3D; urai; lihat dari dalam; ukuran, gambar, rute |
| `horse/horse.js`, `horse/barding.js`, `horse/knight-horse.js` | kuda perang; zirah kuda; kuda ksatria berkuda |
| `pose/inspect.js`, `pose/pose.js`, `pose/stances.js` | ketuk bagian; pose; mesin pose umum |
| `helmet/options.js`, `swap/swap.js` | pilihan helm; tukar bagian |
| `ui/collection.js`, `ui/atlas.js`, `ui/lists.js`, `ui/mobile.js` | tampilan; tampilan atlas; daftar isi; ringan di HP |
| `builder/builder.js`, `builder/layers.js`, `builder/share.js`, `builder/challenges.js` | rakit zirah; lapisan badan; simpan; tantangan |
| `motion/motion.js` | zirah bergerak |

**Antarmuka:**
- Memakai: `state.js` dan `actions.js` dari Tugas 6.
- Menghasilkan: `npm run uji:modul`. Keluar 1 bila ada impor melingkar, atau modul mengimpor modul yang urutannya lebih belakang di `main.js`.

- [ ] **Langkah 1:** Tulis `tests/modules.mjs` dan contoh kecil dua modul yang saling mengimpor. Harapan: contoh itu ditolak.
- [ ] **Langkah 2:** Tulis `tools/split-modules.mjs`: potong di penanda `// ====`, hitung nama yang dipakai lewat eslint-scope, lalu tulis `import` dan `export` seperlunya. Isi tiap bagian tidak diubah.
- [ ] **Langkah 3:** `main.js` tinggal mengimpor modul menurut **urutan bagian aslinya**, bukan urutan tabel, karena 189 pernyataan tingkat atas bergantung pada urutan itu. Pernyataan `setAnimationLoop(gambar);dariAlamat();` tetap di tempatnya di `motion.js`, bagian terakhir; `foto` dan `self.__p` memang sesudahnya.
- [ ] **Langkah 4:** Jalankan `uji:modul`, bangun, `uji`, `uji:gerak`, dan `uji:rupa --semua`. Harapan: semua lolos, 0 beda.
- [ ] **Langkah 5:** Perbarui letak `KD` di `CLAUDE.md` menjadi `web/src/builder/share.js`.
- [ ] **Langkah 6:** Commit `refactor: split the engine into ES modules`.

---

## Cara mundur

Setiap tugas adalah satu commit di `refactor/vite` (Tugas 1 dua commit, karena penggantian nama dipisah), jadi bisa dibatalkan dengan `git revert`. `main` tidak berubah sampai pemilik menyetujui penggabungan. Kode lama tetap ada di riwayat Git dan di tag `visual-reference`.
