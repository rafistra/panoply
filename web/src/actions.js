// Fungsi dan data yang dipakai sebelum bagiannya dimuat, atau yang dibungkus oleh bagian lain. Didaftarkan tepat setelah didefinisikan.
// Baca saat dipakai, supaya pembungkusnya ikut terpanggil. Hanya pembungkus yang menyalin versi sebelumnya: const tulis0=aksi.tulis;aksi.tulis=()=>{tulis0();...}
export const aksi={};
