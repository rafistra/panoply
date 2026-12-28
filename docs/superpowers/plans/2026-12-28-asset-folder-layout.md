# Pengelompokan Folder Bahan: Rencana Implementasi

> **Untuk pelaksana agen:** SUB-SKILL WAJIB: pakai superpowers:executing-plans (disarankan) atau superpowers:subagent-driven-development untuk mengerjakan rencana ini tugas demi tugas. Langkah memakai kotak centang (`- [ ]`).

**Tujuan:** Mengelompokkan delapan folder bahan di akar proyek menjadi `assets/`, `translations/`, dan `workshop/`, tanpa mengubah satu byte pun di `situs/`.

**Arsitektur:** Pemisahnya satu pertanyaan: apakah berkas ini dibaca `npm run bangun`? Kalau ya, tempatnya `assets/` atau `translations/`. Kalau hanya dipakai untuk membuat model, tempatnya `workshop/`. Skrip pembuat model tidak ditulis ulang. `tools/setup-workshop.sh` menyusun alamat lama `/home/claude/...` dari tautan ke folder yang baru.

**Teknologi:** Git, Node 24, Python 3.10+ dengan Pillow, Bash di WSL (Ubuntu).

**Spesifikasi:** bagian "Dasar rencana" di bawah. Tidak ada dokumen terpisah.

## Dasar rencana

Permintaan: rencana mengelompokkan semua folder bahan, dan belum memindahkan apa pun. Rencana ini menggantikan keputusan "folder sumber tidak diganti namanya" di `2026-12-28-vite-es-modules.md`.

Diperiksa pada 2026-12-28 di `8f1b4b8`. Percobaan dilakukan di salinan sementara di luar proyek:

| Fakta | Nilai | Akibat untuk rencana |
|---|---|---|
| Berkas yang terlibat | 1.180, di 8 folder | Dipindah dengan `git mv`, supaya riwayatnya tersambung |
| `situs/` dari susunan baru dibanding sekarang | 507 berkas, 0 beda | Cukup dibandingkan per byte, tidak perlu `uji:rupa` |
| Berkas bengkel yang memakai alamat `/home/claude/` | 179 | Alamat lama dipertahankan lewat tautan |
| Alamat lama yang masih ditemukan lewat tautan baru | 1.164 dari 1.165. Satu sisanya `en_kirasir.json`, yang sengaja dipindah | Hanya 5 skrip pembuat model yang perlu diubah (2 di antaranya baru ketahuan di tinjauan akhir) |
| `page/bagian/` dan `aset/bagian_asli/` | 83 berkas kembar. Yang kedua punya tambahan `taji-ksatria.json` | Satu salinan saja |
| `aset/manekin_laki.json` dan `page/data/manekin_laki.json` | Kembar. Bengkel menulis yang kedua, bangunan membaca yang pertama | Pakai yang kedua |
| Skrip bengkel yang butuh `alat*.mjs` | 23, dan berkas itu tidak ada di repo | Sudah tidak jalan sebelum rencana ini, dan tidak diperbaiki di sini |

Percobaan itu juga menemukan dua jebakan, yang ditangani di Tugas 2 dan 3:

- `rakit/kemas19.py` menghapus lalu membuat ulang `hasil19/`. Lewat tautan, isinya terhapus lalu skripnya gagal.
- `pustaka.py bersih` menghapus bagian yang tidak dipakai resep. Setelah digabung, itu termasuk `taji-ksatria.json`, padahal bangunan membutuhkannya.

Di luar lingkup:

- `rakit/hasil19_*.webp` dan `rakit/hasil/badan.json`. Isinya sama dengan berkas di `hasil19/`, tetapi yang pertama adalah masukan `kemas19.py` dan yang kedua dibaca skrip gerak. Keduanya bukan sisa.
- Sekitar 60 gambar di `aset/gambar/` yang tidak masuk situs.
- Mengeluarkan `situs/` dari Git, dan memperbaiki 23 skrip di atas.

## Batasan umum

- `situs/` harus sama persis di setiap tugas: `git status --porcelain situs` kosong setelah `npm run bangun`.
- Tampilan Ksatria Templar jangan berubah.
- Berkas UTF-8 dengan akhir baris LF.
- Nama folder baru berbahasa Inggris. Nama berkas, dan nama subfolder di `assets/site/`, tetap.
- Pesan commit berbahasa Inggris, format `type: message`, tanpa `Co-Authored-By` atau atribusi AI.
- Kerjakan di cabang `refactor/folder-layout`. Tidak ada push atau penggabungan tanpa izin pemilik.
- Paling banyak dua peramban uji sekaligus.

## Fokus tinjauan

1. Salah ketik di daftar sumber `tools/fingerprint.mjs`: sekarang dilewati diam-diam, sehingga perubahan bahan tidak ikut terbangun. Seharusnya gagal (Tugas 1).
2. `pustaka.py bersih` tidak boleh menghapus `taji-ksatria.json` (Tugas 2).
3. `kemas19.py` lewat tautan harus menulis ke `assets/assembly/` (Tugas 3).
4. `setup-workshop.sh` dijalankan ulang, atau di atas pemasangan lama yang tautannya sudah putus (Tugas 1 dan 3).
5. Berkas antara (`*.npy`, `*.npz`, `*0.json`, `sim_*.pkl`) tetap diabaikan Git di alamat baru, sedangkan `z_hospitaller1250.json` tetap masuk (Tugas 3 dan 4).

## Susunan akhir

```
assets/                dibaca npm run bangun
  site/                ← page/ tanpa bagian/ dan lib/. Nama subfoldernya = alamat di situs
  parts/               ← aset/bagian_asli/
  images/              ← aset/gambar/
  fonts/               ← aset/huruf/
  book/                ← src/buku/
  assembly/            ← rakit/hasil19/
  motion/              ← gerak/hasil/situs/
translations/          ← bahasa/, dan bengkel/kirasir/en_kirasir.json
workshop/              pembuat model, tidak dibaca npm run bangun
  models/              ← bengkel/. page/lib/ menjadi models/halaman/lib/
  assembly/            ← rakit/ selain hasil19/
  motion/              ← gerak/ selain hasil/situs/
tools/compress/        ← padat/
web/  tools/  tests/  docs/  situs/     tetap
```

Subfolder `assets/site/` (`paket/`, `data/`, `pose/`, dan seterusnya) tidak diterjemahkan. Bangunan menyalinnya apa adanya, jadi namanya adalah alamat yang diminta kode situs.

---

### Task 1: Jaring pengaman

**Berkas:**
- Ubah: `tools/fingerprint.mjs`, `tests/build.mjs`, `tools/setup-workshop.sh`
- Buat: `tests/workshop.mjs` (sekali pakai, dihapus di Tugas 4)

**Antarmuka:**
- Menghasilkan: `export const SUMBER: string[]` dari `tools/fingerprint.mjs`.
- Menghasilkan: `setup-workshop.sh` menerima `LAMA=<folder>` (pengganti `/home/claude`) dan `TANPA_C=1` (tidak menyusun pustaka C).
- Menghasilkan: `node tests/workshop.mjs`, keluar 0 bila semua alamat lama masih benar. Di dalamnya ada `PINDAH` (alamat lama yang sengaja hilang) dan `UBAH` (isi yang sengaja berubah). Tugas berikutnya menambah keduanya.

- [x] **Langkah 1:** Di `tests/build.mjs`, impor `SUMBER` dan tambahkan sebelum blok `try` pertama:

```js
const hilang=SUMBER.filter(f=>!fs.existsSync(P(f)));cek('semua sumber di fingerprint.mjs ada',!hilang.length,hilang);
```

- [x] **Langkah 2:** Ekspor `SUMBER`. Ganti sementara `'padat'` menjadi `'padatt'`, lalu jalankan `npm run uji:bangun`. Harapan: `SALAH semua sumber di fingerprint.mjs ada [ 'padatt' ]`. Kembalikan. Harapan: `semua baik`.
- [x] **Langkah 3:** Tulis `tests/workshop.mjs`:
  - Ambil daftar berkas dan hash blob dari `git ls-tree -r 8f1b4b8 -- page src bahasa bengkel rakit gerak padat aset`.
  - Buat folder sementara di dalam WSL (`wsl.exe`; di Linux langsung `bash`), jalankan `setup-workshop.sh` dua kali dengan `LAMA` dan `TANPA_C=1`, lalu hapus folder itu di akhir.
  - Tiap berkas dicari di `$LAMA/zirah/<alamat lama>`. `aset/bagian_asli/` dicari di `$LAMA/bagian_asli/`, dan `aset/gambar/` di `$LAMA/pb/u/`. Isi `aset/` lainnya dilewati, karena tidak pernah ditautkan.
  - Hash dihitung dengan `python3 -I`: `sha1(b'blob %d\0' % len(d) + d)`. Tidak perlu paket Python tambahan.
  - Pernyataan uji:

```js
cek('skrip tautan bisa dijalankan dua kali',kode===0);
cek('berkas yang diperiksa',jumlah===1165);
cek('alamat lama masih ada',hilang.every(f=>PINDAH.includes(f)),hilang);
cek('isinya sama',beda.every(f=>UBAH.includes(f)),beda);
```

- [x] **Langkah 4:** Jalankan. Harapan: gagal, karena skrip lama tidak mengenal `LAMA`.
- [x] **Langkah 5:** Tulis ulang `setup-workshop.sh` dengan fungsi `taut` dan `isi` seperti di Tugas 4, tetapi masih menunjuk ke folder sekarang. Baris pembersih "bekas pemasangan lama" belum ditulis, karena pada tahap ini `page`, `rakit`, dan `gerak` masih satu tautan utuh.
- [x] **Langkah 6:** Jalankan `node tests/workshop.mjs`. Harapan: 1.165 diperiksa, 0 hilang, 0 beda.
- [x] **Langkah 7:** Commit: `test: guard build sources and workshop paths`

---

### Task 2: Hapus berkas kembar

**Berkas:**
- Hapus: `page/bagian/` (83 berkas), `aset/manekin_laki.json`
- Ubah: `tools/prepare_data.py`, `bengkel/pustaka.py`, `tools/setup-workshop.sh`

**Antarmuka:**
- Memakai: `node tests/workshop.mjs` dari Tugas 1.
- Menghasilkan: `aset/bagian_asli/` sebagai satu-satunya tempat bentuk bagian, dan `page/data/manekin_laki.json` sebagai satu-satunya resep manekin ksatria.

- [x] **Langkah 1:** Pastikan keduanya masih kembar. `diff -rq page/bagian aset/bagian_asli` hanya boleh menyebut `taji-ksatria.json`, dan `cmp aset/manekin_laki.json page/data/manekin_laki.json` harus diam. Kalau tidak, berhenti dan tanyakan pemilik versi mana yang benar.
- [x] **Langkah 2:** `git rm -r page/bagian aset/manekin_laki.json`. Jalankan `node tests/workshop.mjs`. Harapan: gagal, 83 alamat `page/bagian/` hilang.
- [x] **Langkah 3:** Di `setup-workshop.sh`, `page` menjadi folder berisi tautan (`isi`), ditambah `page/bagian` → `aset/bagian_asli`. Tambahkan juga baris pembersih untuk `page`.
- [x] **Langkah 4:** Di `prepare_data.py`, `taji()` membaca `page/data/manekin_laki.json`.
- [x] **Langkah 5:** Di `pustaka.py`, lindungi bagian yang dipasang oleh bangunan:

```python
TETAP={'rangka','taji-ksatria'}   # taji dipasang tools/prepare_data.py, jadi tidak ada di resep mana pun
```

  Pada perintah `bersih`, syarat `n!='rangka' and not P[n]` menjadi `n not in TETAP and not P[n]`. Periksa tanpa menjalankan `bersih`: bagian yang tidak dipakai resep harus tepat `rangka` dan `taji-ksatria`.
- [x] **Langkah 6:** Tambahkan `bengkel/pustaka.py` ke `UBAH`. Jalankan `node tests/workshop.mjs`. Harapan: `semua baik`.
- [x] **Langkah 7:** Jalankan `npm run bangun`, lalu `git status --porcelain situs`. Harapan: kosong.
- [x] **Langkah 8:** Sesuaikan README (baris `page/` dan `aset/`) dan `bengkel/PANDUAN.md` (bagian "Pustaka bagian").
- [x] **Langkah 9:** Commit: `refactor: keep a single copy of shared model parts`

---

### Task 3: Kumpulkan bahan situs

**Berkas:**
- Pindah: ke `assets/`, `translations/`, dan `tools/compress/`, menurut "Susunan akhir"
- Ubah: `tools/prepare_data.py`, `tools/fingerprint.mjs`, `translations/dictionary.py`, `translations/kumpul.py`, `rakit/kemas19.py`, `bengkel/kirasir/data.py`, `tools/setup-workshop.sh`, `tests/build.mjs`, `tests/workshop.mjs`, `.gitignore`, `README.md`, `CLAUDE.md`, `ASET.md`

**Antarmuka:**
- Memakai: folder tanpa kembaran dari Tugas 2.
- Menghasilkan: `SUMBER=['assets','translations','tools/compress','web/src/data/armours.json','tools/prepare_data.py']`

- [x] **Langkah 1:** Pindahkan dengan `git mv`. Lepaskan dulu isinya, baru induknya:

| Dari | Ke |
|---|---|
| `page/lib` | `bengkel/halaman/lib` |
| `page` | `assets/site` |
| `aset/bagian_asli`, `aset/gambar`, `aset/huruf` | `assets/parts`, `assets/images`, `assets/fonts` |
| `src/buku` | `assets/book` |
| `rakit/hasil19` | `assets/assembly` |
| `gerak/hasil/situs` | `assets/motion` |
| `bengkel/kirasir/en_kirasir.json` | `bahasa/en_kirasir.json` |
| `bahasa` | `translations` |
| `padat` | `tools/compress` |

  `aset/` dan `src/` harus kosong setelahnya. Kalau tidak, lihat isinya dulu sebelum menghapus.
- [x] **Langkah 2:** Jalankan `npm run uji:bangun`. Harapan: gagal, sumber di `fingerprint.mjs` tidak ada.
- [x] **Langkah 3:** Ganti alamat di `prepare_data.py`, `dictionary.py`, dan `kumpul.py` menurut tabel, dan `SUMBER` seperti di atas. Di `dasar()`, `'index.html'` dan `'lib'` dikeluarkan dari daftar abai karena sudah tidak ada di sana. `'banding.json'` tetap. Di `tests/build.mjs`, folder contoh `page` menjadi `assets/site` (buat dengan `{recursive:true}`).
- [x] **Langkah 4:** Di `kemas19.py` baris 4, `os.makedirs(H19)` menjadi `os.makedirs(H19,exist_ok=True)`. Di `bengkel/kirasir/data.py` baris 106, `bengkel/kirasir/en_kirasir.json` menjadi `bahasa/en_kirasir.json`.
- [x] **Langkah 5:** Di `setup-workshop.sh`, `rakit`, `gerak`, dan `gerak/hasil` menjadi folder berisi tautan, dengan `hasil19` dan `situs` menunjuk ke `assets/`. Arahkan juga `page`, `page/bagian`, `page/lib`, `src/buku`, `bahasa`, `padat`, `bagian_asli`, dan `pb/u` ke tempat barunya. Pembersih sekarang mencakup `page src rakit gerak`.
- [x] **Langkah 6:** Di `tests/workshop.mjs`:
  - `PINDAH`: `bengkel/kirasir/en_kirasir.json`.
  - `UBAH`: `bahasa/dictionary.py`, `bahasa/kumpul.py`, `rakit/kemas19.py`, `bengkel/kirasir/data.py`.
  - Sebelum skrip tautan jalan, buat tautan putus bernama `page`, `src`, `rakit`, `gerak`, dan `bengkel` di `$LAMA/zirah/`, sebagai tiruan pemasangan lama.
  - Tambahkan uji bahwa berkas yang ditulis lewat `$LAMA/zirah/rakit/hasil19/` muncul di `assets/assembly/`. Hapus lagi berkas ujinya.
- [x] **Langkah 7:** Jalankan `node tests/workshop.mjs`. Harapan: `semua baik`.
- [x] **Langkah 8:** Di `.gitignore`, `gerak/hasil/situs/*0.json` menjadi `assets/motion/*0.json`, dan pengecualiannya menjadi `!assets/motion/z_hospitaller1250.json`. Periksa dengan `git check-ignore`: `assets/motion/z_templar0.json` diabaikan, `assets/motion/z_hospitaller1250.json` tidak.
- [x] **Langkah 9:** Jalankan `npm run uji:bangun`, lalu `npm run bangun` dan `git status --porcelain situs`. Harapan: `semua baik`, dan kosong.
- [x] **Langkah 10:** Sesuaikan dokumen: tabel folder dan `page/paket/` di README, alamat data zirah di CLAUDE.md, dan alamat di ASET.md yang pindah di tugas ini.
- [x] **Langkah 11:** Commit: `refactor: group build inputs under assets`

---

### Task 4: Kumpulkan bengkel

**Berkas:**
- Pindah: `bengkel` → `workshop/models`, `rakit` → `workshop/assembly`, `gerak` → `workshop/motion`
- Ubah: `tools/setup-workshop.sh`, `.gitignore`, `README.md`, `CLAUDE.md`, `ASET.md`, `workshop/models/PANDUAN.md`
- Hapus: `tests/workshop.mjs`

**Antarmuka:**
- Memakai: semua hasil tugas sebelumnya. `prepare_data.py` dan `fingerprint.mjs` tidak berubah di tugas ini. Itulah bukti bahwa bangunan tidak bergantung pada bengkel.

- [x] **Langkah 1:** Pindahkan ketiganya dengan `git mv`. Berkas yang diabaikan Git, seperti `bengkel/kuda/libtutup.so`, harus ikut pindah.
- [x] **Langkah 2:** Jalankan `node tests/workshop.mjs`. Harapan: gagal, `tidak ada: ...` untuk folder yang sudah pindah.
- [x] **Langkah 3:** Tulis `tools/setup-workshop.sh` seperti di bawah. Tinjauan akhir menambah beberapa penanganan, jadi versi yang berlaku adalah berkasnya sendiri. Skrip ini sudah dicoba di WSL, dijalankan dua kali dan di atas tautan putus. Bagian `gcc` belum dicoba, karena `gcc` tidak terpasang di sana:

```bash
#!/bin/bash
# Untuk Linux atau WSL. Skrip di workshop/ masih memakai alamat lama /home/claude/...; skrip ini menyusun alamat itu dari tautan ke folder yang sekarang.
# LAMA=<folder> menaruhnya di tempat lain, TANPA_C=1 melewati penyusunan pustaka C.
set -e; A="$(cd "$(dirname "$0")/.." && pwd)"; L="${LAMA:-/home/claude}"; Z="$L/zirah"
mkdir -p "$L" 2>/dev/null || { sudo mkdir -p "$L"; sudo chown "$USER" "$L"; }
# bekas pemasangan lama: dulu keempatnya satu tautan utuh
for d in page src rakit gerak; do if [ -L "$Z/$d" ]; then rm "$Z/$d"; fi; done
taut(){ [ -e "$1" ] || { echo "tidak ada: $1"; exit 1; }; [ -L "$2" ] && rm "$2"; [ -e "$2" ] && { echo "bukan tautan, tidak diganti: $2"; exit 1; }; mkdir -p "$(dirname "$2")"; ln -s "$1" "$2"; }
# isi folder ditautkan satu per satu, karena sebagian isinya sekarang tinggal di folder lain
isi(){ mkdir -p "$2"; for f in "$1"/*; do n="$(basename "$f")"; case " $3 " in *" $n "*) ;; *) taut "$f" "$2/$n";; esac; done; }
if [ -z "$TANPA_C" ] && command -v gcc >/dev/null; then
  gcc -O3 -march=native -ffast-math -shared -fPIC -o "$A/workshop/motion/gb.so" "$A/workshop/motion/gb.c" -lm
  gcc -O3 -march=native -ffast-math -shared -fPIC -o "$A/workshop/assembly/bidang.so" "$A/workshop/assembly/bidang.c" -lm
fi
isi "$A/assets/site" "$Z/page"; taut "$A/assets/parts" "$Z/page/bagian"; taut "$A/workshop/models/halaman/lib" "$Z/page/lib"; taut "$A/assets/book" "$Z/src/buku"
isi "$A/workshop/assembly" "$Z/rakit"; taut "$A/assets/assembly" "$Z/rakit/hasil19"
isi "$A/workshop/motion" "$Z/gerak" hasil; isi "$A/workshop/motion/hasil" "$Z/gerak/hasil"; taut "$A/assets/motion" "$Z/gerak/hasil/situs"
taut "$A/workshop/models" "$Z/bengkel"; taut "$A/translations" "$Z/bahasa"; taut "$A/tools/compress" "$Z/padat"; taut "$A/web" "$Z/web"
for f in "$A"/workshop/models/dasar/*.py; do taut "$f" "$Z/$(basename "$f")"; done
taut "$A/workshop/models/helm" "$L/helm"; taut "$A/situs" "$L/uji_b"; taut "$A/situs" "$L/utama"; taut "$A/assets/parts" "$L/bagian_asli"; taut "$A/assets/images" "$L/pb/u"
echo "siap. Paket Python: numpy scipy trimesh opencv-python-headless Pillow numba"
```

- [x] **Langkah 4:** Jalankan `node tests/workshop.mjs`. Harapan: `semua baik`.
- [x] **Langkah 5:** Pindahkan pola `.gitignore` yang tersisa ke `workshop/motion/`, `workshop/assembly/`, dan `workshop/models/**`. Periksa `workshop/models/kuda/x.npy` dan `workshop/motion/sim_x.pkl` dengan `git check-ignore`. Harapan: keduanya diabaikan.
- [x] **Langkah 6:** Sesuaikan dokumen:
  - README dan ASET.md: alamat baru.
  - CLAUDE.md: ganti "Folder lama tidak perlu diganti namanya" dengan aturan pemisah `assets/` dan `workshop/`, dan sebutkan bahwa nama subfolder `assets/site/` adalah alamat di situs.
  - PANDUAN.md: di bagian atas, jelaskan bahwa alamat di dalamnya adalah alamat lama buatan `setup-workshop.sh`, disertai tabel padanannya.
  - PANDUAN.md: berkas baru yang dibuat langsung di `/home/claude/zirah/rakit/`, `gerak/`, atau `page/` hanya ada di WSL, jadi harus disalin ke repo. Berkas di dalam subfoldernya langsung masuk repo.
- [x] **Langkah 7:** Pastikan tidak ada alamat lama yang tertinggal. Harapan: tidak ada hasil.

```bash
git grep -nE "(^|[^a-zA-Z/_.-])(page|aset|bahasa|padat|src/buku|bengkel)/" -- tools tests translations README.md CLAUDE.md ASET.md .gitignore
```

- [x] **Langkah 8:** Jalankan `npm run bangun`, lalu `git status --porcelain situs`. Harapan: kosong. Setelah itu `npm run uji:bangun`, `npm run uji:modul`, `npm run uji`, dan `npm run uji:gerak`. Harapan: semua lolos.
- [x] **Langkah 9:** Hapus `tests/workshop.mjs`. Uji itu membandingkan dengan `8f1b4b8`, jadi akan gagal begitu ada model yang diubah.
- [x] **Langkah 10:** Commit: `refactor: group model sources under workshop`

---

## Yang tidak dibuktikan rencana ini

Uji tautan memastikan tiap skrip bengkel menemukan berkas yang sama di alamat lama. Dari skrip itu hanya `urai.py` yang dijalankan. Lainnya tidak, karena paket Python-nya belum terpasang di WSL dan sebagian bahannya memang tidak ada di repo.

## Cara mundur

Setiap tugas adalah satu commit di `refactor/folder-layout` dan bisa menjadi titik berhenti. Batalkan dari yang terakhir dengan `git revert`. `main` tidak berubah sampai pemilik menyetujui penggabungan. Kalau `setup-workshop.sh` yang baru sudah pernah dijalankan, hapus dulu `page`, `src`, `rakit`, dan `gerak` di `/home/claude/zirah/` sebelum memakai skrip yang lama. Isinya hanya tautan, kecuali berkas baru yang belum disalin ke repo.
