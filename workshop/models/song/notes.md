# Prajurit berat Song, 1134

Dasar: catatan gudang senjata tahun 1134 di Songshi jilid 197 dan gambar di Wujing Zongyao (cetakan kemudian). Tidak ada zirah Song yang utuh.

## Terbukti
- Jumlah lempeng: bahu dan lengan 504, badan 332, rok dan ekor 679, tirai helm 310; semuanya 1.825. Skrip berhenti kalau hitungannya berbeda.
- Berat tiap lempeng kira-kira 10, 19, 18, dan 10 gram; digosok di kedua sisi; seluruhnya 49 jin 12 liang, sekitar 31,5 kg (633 g tiap jin). Batasnya 50 jin.
- Gambar: helm dengan tirai, pelindung bahu, zirah badan dengan dua tali bahu, rok dua lembar dengan keping kecil di tengah, kapak berbilah sabit.

## Perkiraan atau tafsiran kami
- Ukuran tiap lempeng, jumlah baris (badan 4 keliling + panel, bahu 12 x 21, rok 30 x 11, tirai 6), dan baris bawah menindih dari luar.
- Keping di bokong adalah "ekor elang". Belahan badan di depan.
- Warna jubah, jambul kecil, celana, ukuran kapak (bilah 30 cm, panjang 1,78 m).

## Jangan diklaim
- Berat 29 kg, atau zirah terberat di dunia.
- Nama "buren jia" sebagai keterangan gambar Wujing Zongyao.
- Kapak besar di Yancheng. Yang tercatat: Xianrenguan (1134), Shunchang (1140).

## Teknis
- Lempeng dibuat sekaligus dengan `lamela` dari `lamellar.py`; empat ragam di satu tekstur (`plate.jpg`, `plate_small.jpg`).
- Tirai helm memakai `tirai_bahu`, yang didorong keluar dari leher dan zirah.
- `NL` di `export_model.py` harus sama dengan nomor langkah kapak (7, mulai dari 0). Kalau lebih besar dari jumlah langkah, kapaknya tidak pernah digenggam.
