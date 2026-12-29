import {defineConfig} from 'vite';
// CSS memakai alamat relatif pages/, fonts/, dan images/, yang benar di dist/. Server pengembangan menyajikan CSS dari /src/, jadi alamatnya diluruskan
const alamatCss={name:'css-asset-paths',apply:'serve',configureServer(s){s.middlewares.use((q,_,lanjut)=>{q.url=q.url.replace(/^\/src\/(pages|fonts|images)\//,'/$1/');lanjut()})}};

export default defineConfig({
  plugins:[alamatCss],
  root:'web',
  base:'./',                       // situs berada di subfolder pada GitHub Pages
  build:{outDir:'../dist',emptyOutDir:true,
    assetsDir:'',                  // CSS memakai alamat relatif images/, pages/, dan fonts/, jadi harus sejajar dengan folder itu
    chunkSizeWarningLimit:3000,
    rolldownOptions:{output:{comments:{legal:true}}}},   // lisensi MIT three.js harus ikut terbawa
});
