# Teutonik, sekitar 1300 (Prusia/Baltik)
Urutan jalan: `cloth.py medan jubah` -> `cloth.py mantel medanm cari` lalu `cloth.py mantel cari` (letak salib) -> `export_model.py gerak` -> `hard_parts.py` -> `data.py` -> `export_model.py`. Berkas antara di /tmp/tkh (boleh hilang, dibuat lagi oleh `medan`/`medanm`). `hard_parts.py` membaca gerak.npy.
- Terbukti: mantel putih saudara ksatria, salib hitam di mantel dan baju luar zirah, larangan cat emas/perak/warna duniawi pada perisai, pelana, kekang (aturan 11 dan 22, ORB). Aturan TIDAK menyebut helm atau jambul; teks menyebutnya dengan hati-hati.
- Ditafsirkan: salib di bahu kiri (Tannhäuser, Codex Manesse), helm mirip Dargen, perisai bersalib penuh, bentuk salib berujung sedikit melebar.
- Perkiraan: ukuran salib, panjang baju luar, kancing dan jumbai tali mantel, pola lubang napas, bantalan helm, gerak mencabut pedang.
- Disederhanakan: mantel tidak bergerak mengikuti lengan; mantel disimulasikan terhadap semua pose lengan sekaligus. Rantai, pedang, sarung, perisai dipinjam dari ksatria lama.
- Alat baru: my_movement.py (tangan kanan tidak lewat perut), check_clipping.py, shared.py (lambang_halus, teduh, rapikan_tepi, dorong_rantai, lengan_ke_tangan).
