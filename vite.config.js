import {defineConfig} from 'vite';
// CSS memakai alamat relatif buku/ dan gambar/, yang benar di situs/. Server pengembangan menyajikan CSS dari /src/, jadi alamatnya diluruskan
const alamatCss={name:'css-asset-paths',apply:'serve',configureServer(s){s.middlewares.use((q,_,lanjut)=>{q.url=q.url.replace(/^\/src\/(buku|gambar)\//,'/$1/');lanjut()})}};

export default defineConfig({
  plugins:[alamatCss],
  root:'web',
  base:'./',                       // situs berada di subfolder pada GitHub Pages
  build:{outDir:'../situs',emptyOutDir:true,
    assetsDir:'',                  // CSS memakai alamat relatif gambar/ dan buku/, jadi harus sejajar dengan folder itu
    chunkSizeWarningLimit:3000,
    rolldownOptions:{output:{comments:{legal:true}}}},   // lisensi MIT three.js harus ikut terbawa
});
