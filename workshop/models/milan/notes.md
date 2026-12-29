# Zirah pelat Milan, sekitar 1450

Rujukan utama: zirah "Avant" (Giovanni Corio dkk., Milan sekitar 1440-1445, koleksi R. L. Scott, Glasgow Museums; asal Churburg). Pelengkap: zirah Friedrich I dari Pfalz karya Tomaso Missaglia (KHM Wina, sekitar 1450, 31,04 kg), armet dengan wrapper (Met 20.150.1: 3,6 + 1,8 kg), pollaxe sekitar 1450 (Met 26720: 208 cm, 2,47 kg), naskah "How a man schall be armyd" (lewat ffoulkes, Project Gutenberg 60767).

## Urutan pakai
Naskah: doblet + gusset, hose, sepatu, sabaton, greave, cuisse, rok rantai, tonlet, dada, lengan bawah, lengan atas, sarung tangan, (belati, pedang, mantel), helm, senjata. Model: sama; lengan bawah dan atas disatukan, pauldron sesudah lengan, sarung tangan SEBELUM helm (sesuai naskah).

## Terbukti / ditafsirkan / perkiraan
- Terbukti: dada + plackart dengan satu tali tengah, bahu dan siku kiri lebih besar, bahu kanan dipotong, gardbrace, engsel kiri dan gesper kanan, paha belakang terbuka, armet berpipi engsel + wrapper + rondel, kaki berantai, kepala pollaxe rakitan.
- Ditafsirkan: susunan pelat ujung sabaton, kerah rantai, gauntlet mitten (gauntlet kiri Avant buatan abad ke-20), tasset (diambil dari zirah Italia sezaman lain), helm (Avant kini memakai barbut yang bukan aslinya; di sini armet).
- Perkiraan: lapik helm, warna doblet dan hose, jumlah tali hose, letak gesper kecil.

## Disederhanakan
Tanpa tulisan "avant" dan tanda tukang di pelat; tanpa sabuk belati/pedang dan mantel dari naskah; engsel hanya dua daun + pasak; tidak ada bantalan lutut. Tinggi kapak 1,97 m (contoh Met 2,08 m).

## Skrip
cloth.py a, cloth.py b (perlu /tmp/milan/medan.npz, dibuat sendiri bila hilang) -> legs -> body -> arms -> shoulders -> hands -> helmet -> axe -> export_model -> data. `all.sh "daftar"` menjalankan berurutan. Ukuran bergantung ke lapisan bawah: ubah kain -> ulang kaki, badan, bahu; ubah lengan -> ulang bahu, tangan. `check_assembly.py t...` memeriksa kelompok potongan yang tidak tersambung ke badan di tiap langkah. test_view.py MENIMPA paket dengan versi uji: jangan dijalankan lagi.
Pelat yang menghadap ke bawah diberi warna titik netral (export_model.py), karena lampu lantai biru situs membuatnya tampak seperti kain biru.
