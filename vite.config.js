import {defineConfig} from 'vite';
export default defineConfig({
  root:'web',
  base:'./',                       // situs berada di subfolder pada GitHub Pages
  build:{outDir:'../situs',emptyOutDir:true,
    assetsDir:'',                  // CSS memakai alamat relatif gambar/ dan buku/, jadi harus sejajar dengan folder itu
    chunkSizeWarningLimit:3000,
    rolldownOptions:{output:{comments:{legal:true}}}},   // lisensi MIT three.js harus ikut terbawa
});
