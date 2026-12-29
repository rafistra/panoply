# Hospitaller, sekitar 1300 (Siprus)
Urutan jalan: `cloth.py medan jubah` -> `export_model.py gerak` -> `hard_parts.py` -> `data.py` -> `export_model.py`. Memakai skrip di ../teutonik.
- Merah bersalib putih untuk perang: 1259, Aleksander IV (erenow/Osprey). Sumber yang sama menyebut aturan itu dicabut 19 tahun kemudian tetapi saudara bersenjata tetap memakai merah tua. Wikipedia (Knights Hospitaller) memberi tahun 1248; ditulis 1259.
- Bentuk salib: SUMBER BERBEDA. Wikipedia Maltese cross: salib Latin polos pada masa Perang Salib, delapan ujung di koin Villaret 1305-1319, aturan 1489, bentuk modern 1560-an. Heraldica: abad ke-16. Erenow menyebut bentuk delapan ujung sudah terlihat awal abad ke-13. Dipilih salib lurus, ditandai ditafsirkan.
- Pembeda: poleyn di atas celana rantai (Daubernon 1277, Villard de Honnecourt c.1230), helm sugarloaf (paling banyak digambar 1295-1330).
- Perkiraan: panjang baju luar selutut (supaya poleyn tampak), ukuran salib, jumlah dan letak sabuk lutut, pola lubang helm, bantalan. Salib di dada lebih besar daripada 7-10 cm yang disebut erenow.
- Rantai, pedang, sarung, perisai dipinjam dari ksatria lama.
Pose (tahan, siap, tebas): ekspor lapisan dengan EKSPOR=1, `python3 rapi/pola_h.py`, `python3 rapi/paket3.py hospitaller tahan siap tebas`, periksa `python3 rapi/potong_h.py tahan siap tebas` (baris "tangan" = badan tertutup, abaikan).

## Versi hitam ±1250 (paket hospitaller1250)
- Kain hitam: aturan 1248 (baju luar lebar bersalib di dada, hanya di daerah berbahaya); warna ditafsirkan dari jubah ordo. Perisai merah bersalib putih dari Matthew Paris 1240-an (Boulton).
- Bentuk salib diperdebatkan: Nicolle berujung delapan sejak awal abad ke-13, sumber lain salib lurus. Dipilih lurus.
- Pose: rapi/eks_h.sh ID; rapi/pola_h.py ID; rapi/paket3.py ID tahan siap tebas; IDK=ID rapi/potong_h.py. Baru: salibRata, jahitBelah, peredam lipatan dada.
- Versi di situs: VH dan setV di src/ui.js.
