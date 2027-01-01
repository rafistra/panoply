# Perwira Tang, sekitar 664

Dasar: sepasang patung tanah liat berwarna dari makam Zheng Rentai di Zhaoling (National Museum of China 71,5 cm; Shaanxi History Museum 69 cm).

## Terbukti pada patung
- Helm berkubah polos pucat keemasan, pita merah bergaris sisik dengan bingkai gelap dan bilah tegak di tengah, tepi dahi meruncing di antara alis.
- Tirai leher krem dari bawah pita sampai bahu, terbuka di wajah.
- Dua panel dada terpisah: medan hijau, pinggir merah tua dan emas, masing-masing satu tombol emas. Tali bahu hitam dan tali silang.
- Kepala binatang di bahu (museum menyebutnya harimau) dengan lengan hijau keluar dari mulutnya.
- Rok zirah dua lembar, rumbai lipit gelap, rok lipit panjang empat warna, sepatu bot hitam.

## Perkiraan atau tafsiran kami
- Seluruh punggung: tidak ada foto dari belakang.
- Bahan tiap bagian. Garis merah bertanda hitam pada rok dibaca sebagai baris lempeng.
- Simpul tali, celana, jubah dalam, pedang hengdao (bentuk dari pedang Li Xian, 569), tombak 2,55 m. Motif bunga dan awan digambar sendiri.

## Jangan diklaim
- Mingguang berarti piringan cermin. Arti namanya diperdebatkan (Xia dan Zhang 2020 melawan Gong Jian).
- Zirah ini jenis shanwen. Lukisan makam Putri Changle (643) memperlihatkan zirah lain, jangan dicampur.
- Patung ini sama persis dengan perlengkapan perang.

## Teknis
- `lamellar.py`, `garments.py`, dan `ornament.py` di folder `models/` dipakai bersama zirah Tiongkok lain.
- Rok panjang memakai kisi sendiri (`FB`, `loB`) sampai lantai karena kisi `luar_atas.npz` tidak mencapai lantai.
- Jala bernama sama di dua berkas `.npy` saling menimpa di `export_model.py`, jadi kerah memakai awalan `kerah`.
- Kain yang tertutup zirah dipisah (`pisah`) menjadi grup `jubahdalam` dan `jubahbawah` lalu disembunyikan setelah zirah dipakai.
