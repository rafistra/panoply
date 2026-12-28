# Dua bahasa: Inggris bawaan, Indonesia pilihan. Dipanggil di akhir bangun.py.
import json,re,sys,os
sys.path.insert(0,'bahasa')
# ---- teks tetap di halaman: (Indonesia, Inggris)
STATIS=[l.split('|') for l in '''Cari zirah|Search armour
Cari zirah, faksi, atau tokoh|Search armour, faction or person
Menu utama|Main menu
Peta|Map
Daftar|List
Bandingkan|Compare
Inventaris|Inventory
Zirah mana yang mau kamu buka?|Which armour will you open?
Memuat…|Loading…
Sekitar|Around
Tahun|Year
Dunia|World
Eropa|Europe
Ordo Templar|Knights Templar
Ordo ksatria, sekitar 1119 sampai 1312. Pilih kedudukannya.|A knightly order, about 1119 to 1312. Choose a rank.
Ksatria|Knight
Sersan|Sergeant
Berjubah putih|White mantle
Berjubah hitam|Black mantle
Turkopol|Turcopole
Pemanah bayaran|Paid archer
Lihat susunan ordo|See all ranks
Kavaleri ringan bayaran|Paid light cavalry
Busur|Bow
Tabung panah|Quiver
Rantai pendek|Short mail
Bot tinggi|High boots
Yang berbeda adalah helm, warna pakaian, dan tangan yang dibiarkan terbuka.|What differs is the helmet, the colour of the clothes and the bare hands.
Direkrut dan dibayar di Timur, bukan saudara ordo. Zirahnya ringan karena ia mengintai dan memanah.|Recruited and paid in the East, not a brother of the order. His armour is light because he scouts and shoots.
Dipakai oleh keduanya|Worn by both
Pilih masanya|Choose a period
Tukar bagian|Swap parts
Biara|Monastery
Baju rantai|Mail hauberk
Celana rantai|Mail chausses
Topi kain|Arming cap
Pedang|Sword
Pakaikan ksatria|Dress the knight
Pakaikan sersan|Dress the sergeant
Zirah hitam Date Masamune dengan bulan sabit emas besar di helmnya|Date Masamune's black armour with a large gold crescent on its helmet
Zirah tokoh|Famous armour
Zirah hitam lima pelat milik penguasa Sendai. Yang dipakainya sendiri masih tersimpan sampai sekarang.|Black five-plate armour of the lord of Sendai. The one he wore himself still survives today.
Klan|Clan
Hidup|Lived
Zirah asli|Original
Museum Kota Sendai|Sendai City Museum
Saat kecil ia kehilangan penglihatan mata kanannya karena cacar, dan kelak dijuluki Naga Bermata Satu. Bulan sabit di helmnya tidak simetris, satu ujungnya lebih pendek dari ujung yang lain.|As a child he lost the sight in his right eye to smallpox, and was later called the One-Eyed Dragon. The crescent on his helmet is uneven, with one tip shorter than the other.
Beberapa bagian model ini tafsiran.|Some parts of this model are interpretation.
Lihat sumber|See sources
Kisahnya|His story
Zirahnya|His armour
Pakaikan zirah|Dress him
Saring wilayah|Filter by region
Zirah|Armour
Jenis peralatan|Type of equipment
Ruang 3D|3D room
Kembali|Back
Pasang otomatis|Dress automatically
Helm|Helmet
Urai bagian|Take apart
Tur helm|Helmet tour
Bongkar helm|Take the helmet apart
Lihat dari dalam helm|Look from inside the helmet
Lihat posenya|See the poses
Lihat kuda perangnya|See his warhorse
Lihat kuda perang Templar|See the Templar warhorse
Lihat turkopol di atas kuda|See the turcopole on horseback
Putar pelan|Rotate slowly
Berhenti berputar|Stop rotating
Sumber|Sources
Zirah kiri|Left armour
Zirah kanan|Right armour
Ketuk zirahnya untuk tahu alasannya|Tap the armour to learn why
Peralatan, urut dari yang dipakai pertama|Equipment, in dressing order
Bongkar|Take apart slider
Zirah yang dipakaikan|Armour being worn
Bagian yang dibandingkan|Parts compared
Terbukti|Proven
berarti ada benda atau gambar sezaman yang mendukung.|means an object or image from the time supports it.
Ditafsirkan|Interpreted
berarti sumbernya berbeda pendapat atau tidak lengkap.|means the sources disagree or are incomplete.
Perkiraan|Estimate
berarti diisi oleh pembuat model, atau belum ada sumber khusus yang ditemukan.|means the modeller filled it in, or no specific source has been found yet.
Tutup|Close
Manekin 3D. Geser untuk memutar, ketuk satu bagian untuk membaca alasannya.|3D mannequin. Drag to rotate, tap a part to read why it is there.
Halaman ini perlu WebGL untuk menampilkan model 3D, dan peramban ini tidak menyediakannya. Coba peramban lain atau nyalakan akselerasi perangkat keras.|This page needs WebGL to show 3D models, and this browser does not provide it. Try another browser or turn on hardware acceleration.'''.split('\n')]
# ---- teks di awal halaman, dipakai sebelum kamus besar dimuat
AWAL=dict(l.split('|') for l in '''Ksatria Templar|Templar knight
Eropa, Ordo Templar|Europe, Knights Templar
Baju luar putih, helm tertutup berpuncak datar, dan perisai hitam putih.|A white surcoat, a flat-topped closed helm and a black and white shield.
Ksatria Templar, awal|Templar knight, early
Ksatria Templar, akhir|Templar knight, late
Ksatria Templar di biara|Templar knight in the monastery
Sersan Templar|Templar sergeant
Turkopol Templar|Templar turcopole
Suriah dan Palestina, Ordo Templar|Syria and Palestine, Knights Templar
Bukan bangsawan, berpakaian hitam dengan topi besi.|Not noble, dressed in black with an iron hat.
Ksatria berkuda|Mounted knight
Eropa Barat dan Tengah|Western and Central Europe
Mengandalkan serbuan tombak yang rapat.|He relied on a tight lance charge.
Mamluk berkuda|Mounted Mamluk
Mesir dan Suriah|Egypt and Syria
Memanah dari atas kuda, lalu beralih ke pedang.|He shot from horseback, then switched to the sword.
Samurai ō-yoroi|Samurai in ō-yoroi
Jepang, zaman Kamakura|Japan, Kamakura period
Pemanah berkuda dengan perisai di bahu.|A mounted archer with shields on his shoulders.
Eropa|Europe
Mesir|Egypt
Mongol|Mongols
Kekaisaran Mongol|Mongol Empire
Nusantara|Indonesia
Jepang|Japan
Ordo Templar|Templars
Ordo Teutonik|Teutonic Order
Pemanah silang|Crossbowman
Pelat Milan|Milanese plate
Normandia dan Inggris|Normandy and England
Raja Inggris|King of England
Eropa, Ordo Teutonik|Europe, Teutonic Order
Eropa, Ordo Hospitaller|Europe, Knights Hospitaller
Eropa, prajurit pejalan kaki|Europe, foot soldier
Italia Utara|Northern Italy
Mongolia dan Persia|Mongolia and Persia
Jawa Timur|East Java
Jepang, klan Date|Japan, Date clan
Richard si Hati Singa|Richard the Lionheart'''.split('\n'))
# ---- teks di kode: 'X' menjadi Dw('X','E')
KODE=[l.split('|') for l in '''Buka Eropa|Open Europe
Lihat daftar|View list
Buka tokoh|Open profile
Bandingkan|Compare
Pakaikan zirah|Dress him
Ksatria dalam empat versi, sersan, dan turkopol bayaran.|Four versions of the knight, a sergeant and a paid turcopole.
Buka Ordo Templar|Open the Templars
Susunan ordo|See all ranks
Pakaikan ksatria|Dress the knight
Pakaikan sersan|Dress the sergeant
Pakaikan turkopol|Dress the turcopole
Zirahnya|His armour
Kisahnya|His story
Semua|All
Tampilkan semua|Show all
Tidak ada yang cocok|No match
Coba nama lain, misalnya Templar, samurai, atau Majapahit.|Try another name, such as Templar, samurai or Majapahit.
Tokoh|Famous
Putar dalam 3D|Rotate in 3D
Siap dipakaikan|Ready to dress
Zirah gagal dimuat. Muat ulang halaman ini.|The armour failed to load. Reload this page.
Lainnya|More
Tur dari dekat|Close-up tour
Tur helm|Helmet tour
Bongkar helm|Take the helmet apart
Berhenti|Stop
Pasang otomatis|Dress automatically
Bagian yang diketuk|Tapped part
Tutup penjelasan|Close
Apa ini?|What is this?
Kenapa begini?|Why like this?
Lepas|Remove
Lihat dari dekat|See it up close
Lihat helmnya dari dekat|See the helmet up close
Helm utuh|Whole helmet
Dirakit dari apa?|What is it made of?
Rakit|Reset
Lanjut: |Next: 
Selesai|Done
Kembali|Back
Bandingkan zirahnya|Compare the armour
Bandingkan helmnya|Compare the helmets
Urai bagiannya|Take it apart
Saat dipakai|When worn
Benda sebelumnya|Previous item
Benda berikutnya|Next item
Geser untuk melihat bagian-bagian terkecilnya.|Drag to see its smallest parts.
 Yang ditampilkan hanya sisi kiri.| Only the left side is shown.
Berhenti berputar|Stop rotating
Putar pelan|Rotate slowly
Memuat kedua zirah…|Loading both armours…
Kenapa berbeda?|Why do they differ?
Inventaris|Inventory
Memuat benda…|Loading item…
Urai bagian|Take apart
Memisahkan bagian…|Separating the parts…
Belum ada sumber khusus untuk kalimat ini. Isinya perkiraan dari pembuat model.|There is no specific source for this sentence yet. It is the modeller's estimate.
Sumber zirah ini secara umum|General sources for this armour
Memuat zirah…|Loading armour…
Memuat helm…|Loading helmet…
Geser layar untuk menoleh|Drag the screen to look around
Tanpa helm|Without the helm
Dari balik celah mata|Through the eye slits
Pakai helm|Put the helm on
Lepas helm|Take the helm off
Dari dalam helm|Inside the helm
Pandangan yang sama tanpa helm. Pakai lagi untuk merasakan bedanya.|The same view without the helm. Put it back on to feel the difference.'''.split('\n')]
MESIN='''// ---- bahasa: Inggris bawaan, Indonesia pilihan ----
let BHS='en';try{if(localStorage.getItem('bahasa')==='id')BHS='id'}catch{}
const Dw=(a,b)=>BHS==='en'?b:a,KAMUS=/*AWAL*/,STATIS=/*STATIS*/,terdaftar=new Map();let muatK=null;
const muatKamus=()=>muatK??=fetch('data/en.json').then(r=>{if(!r.ok)throw r.status;return r.json()}).then(o=>{Object.assign(KAMUS,o)}).catch(e=>{muatK=null;console.error('kamus',e)});
const KUNCI_T=new Set(/*KUNCI*/),LEWAT_T=new Set(/*LEWAT*/);
function daftarkan(nama,akar){const L=[],c=(o,ok,k)=>{for(const q of Array.isArray(o)?o.keys():Object.keys(o)){const v=o[q],kk=Array.isArray(o)?k:q;if(typeof v==='string'){if(ok||KUNCI_T.has(kk))L.push([o,q,v])}else if(v&&typeof v==='object'){if(LEWAT_T.has(kk))continue;if(kk==='henti'&&!Array.isArray(o)){for(const h of v)for(const i of [1,6])if(typeof h[i]==='string')L.push([h,i,h[i]])}else if(kk==='kategori'&&!Array.isArray(o)){for(const h of v)L.push([h,1,h[1]])}else c(v,ok||KUNCI_T.has(kk),kk)}}};
  c(akar,false,'');const isi=L.filter(([o,q])=>!LEWAT_T.has(String(q))&&q!=='id');terdaftar.set(nama,isi);for(const x of isi)terapB(x);return akar}
const terapB=([o,k,id])=>{o[k]=BHS==='en'?KAMUS[id]??id:id};
function statis(){const P=new Map(STATIS.map(([a,b])=>BHS==='en'?[a,b]:[b,a])),g=document.createTreeWalker(document.body,NodeFilter.SHOW_TEXT);for(let n;n=g.nextNode();){const s=n.data.trim();if(s&&P.has(s)&&n.parentNode.localName!=='script')n.data=n.data.replace(s,P.get(s))}
  for(const e of document.querySelectorAll('[aria-label],[placeholder],[alt],[title]'))for(const a of ['aria-label','placeholder','alt','title']){const s=e.getAttribute(a);if(s&&P.has(s))e.setAttribute(a,P.get(s))}
  document.documentElement.lang=BHS;for(const b of document.querySelectorAll('.bhs button'))b.ariaPressed=String(b.dataset.b===BHS);$('m_bhs').textContent=Dw('Switch to English','Ganti ke bahasa Indonesia');$('m_bhs').lang=Dw('en','id')}
let pinB=false;async function gantiBahasa(l){if(l===BHS)return;if(l==='en')await muatKamus();BHS=l;try{localStorage.setItem('bahasa',l)}catch{}
  for(const L of terdaftar.values())L.forEach(terapB);statis();for(const k in jadiD)delete jadiD[k];for(const i of ['rz','n0','n1','zs'])$(i).replaceChildren();pilihan($('zs'));kunciTulis='';slotKe=-1;$('menu').hidden=true;
  const r=rute,s=sebelum;rute=s;pinB=true;try{tampil(r)}finally{pinB=false}}
document.addEventListener('click',e=>{const b=e.target.closest('.bhs button');if(b)gantiBahasa(b.dataset.b);else if(e.target.id==='m_bhs')gantiBahasa(Dw('id','en'))});
'''
BHS='<div class="bhs" role="group" aria-label="Language / Bahasa"><button type="button" data-b="en" aria-pressed="true" aria-label="English" lang="en">EN</button><button type="button" data-b="id" aria-pressed="false" aria-label="Bahasa Indonesia" lang="id">ID</button></div>'
CSS='.bhs{display:flex;flex:none;border-radius:12px;overflow:hidden;background:#fff}.bhs button{min-width:42px;height:50px;padding:0 9px;font-weight:800;color:var(--redup)}.bhs button[aria-pressed=true]{background:var(--tua);color:#fff}.alat2{display:flex;gap:8px;flex:none}#pp header{flex-direction:column;gap:12px;align-items:stretch;padding-left:20px}.baris1{display:flex;justify-content:space-between;align-items:center;gap:10px}.nama{font-size:24px;font-weight:800;letter-spacing:-.01em}@media(max-width:899px){#pp h1{max-width:none}.brs{height:auto!important;min-height:86px;padding-block:8px}}'
Q=lambda s:"'"+s.replace('\\','\\\\').replace("'","\\'")+"'"
def terjemahkan(html):
    import kumpul
    i=html.index('<script type="module">'); kep,js=html[:i],html[i:]
    def tk(s,a,b,n=1):
        assert s.count(a)>=1,('bahasa: tidak ada',a[:90]); return s.replace(a,b) if n==0 else s.replace(a,b,n)
    # teks tetap
    ing=[b for _,b in STATIS]; ind=[a for a,_ in STATIS]; assert len(set(ing))==len(ing) and len(set(ind))==len(ind),[x for x in ing if ing.count(x)>1]
    badan=kep.index('<body'); kepala,isi=kep[:badan],kep[badan:]
    for a,b in STATIS:
        n=0
        for buka,tutup in (('>','<'),('"','"'),("'","'"),('> ',' <')):
            pass
        pola=re.compile(r'(?<=>)(\s*)'+re.escape(a)+r'(\s*)(?=<)'); isi,n1=pola.subn(lambda m:m[1]+b+m[2],isi)
        pola=re.compile(r'((?:aria-label|placeholder|alt|title)=")'+re.escape(a)+'"'); isi,n2=pola.subn(lambda m:m[1]+b.replace('"','&quot;')+'"',isi)
        isi=isi.replace("textContent='"+a,"textContent='"+b)
        if not n1+n2 and a not in('Zirahnya','Pakaikan sersan','Berhenti berputar') and "'"+b not in isi: print('statis tak terpakai:',a[:60])
    kepala=tk(kepala,'<html lang="id">','<html lang="en">'); kepala=tk(kepala,'.ikon{flex:none',CSS+'.ikon{flex:none')
    kepala=re.sub(r'(<meta name="claude:search" content=")[^"]*"',lambda m:m[1]+'Panoply, a site for learning about armour from a world map, in English and Indonesian: Templar knights of about 1170, 1250 and 1300 and in monastery dress, Templar sergeant, Templar turcopole (light cavalry), the ranks of the order from Grand Master to squire, mounted European knight, samurai in ō-yoroi, Mamluk horseman (called a Saracen in Europe), Teutonic, Hospitaller and Norman knights, crossbowman, Milanese plate armour, Mongol horseman, Majapahit warrior, King Richard the Lionheart of England, and Date Masamune, from about 1050 to 1600. A 3D mannequin is dressed step by step and can be rotated. There are helmet tours, take-apart views of every item, a view from inside a helm, comparisons of two armours, search, and an equipment inventory. Tap any part to read why it is there, with evidence level and sources."',kepala)
    isi=tk(isi,'</nav></header>\n<main>','</nav>'+BHS+'</header>\n<main>')
    isi=re.sub(r'(<div id="pp"><header><h1>[^<]*</h1>)(<a class="ikon".*?</a>)(</header>)',lambda m:'<div id="pp"><header><div class="baris1"><b class="nama">Panoply</b><div class="alat2">'+BHS+m[2]+'</div></div>'+m[1].split('<header>')[1]+m[3],isi,1); assert isi.count('class="bhs"')==2
    isi=tk(isi,'<button id="m_sumber">Sources</button>','<button id="m_sumber">Sources</button><button id="m_bhs" lang="id">Ganti ke bahasa Indonesia</button>')
    kepala=tk(kepala,'</style>','@media(max-width:899px) and (max-height:740px){#pp header{gap:4px;padding-top:10px}#pp h1{font-size:20px}.bhs button,#pp .ikon{height:42px}#pp .ikon{width:42px}}@media(max-width:949px) and (max-height:500px) and (orientation:landscape){#pp header h1{position:absolute;width:1px;height:1px;overflow:hidden;clip-path:inset(50%)}#pp .wadah{margin-top:52px}}</style>')
    isi=tk(isi,'>Belajar Zirah<','>Panoply<'); kepala=re.sub(r'<title>[^<]*',"<title>Panoply",kepala)
    # kode
    for a,b in KODE:
        x="'"+a+"'"; assert x in js,('kode tidak ada',a); js=js.replace(x,'Dw('+Q(a)+','+Q(b)+')')
    P=[("kapital(y)+', lihat sumber'","kapital(namaY(y))+Dw(', lihat sumber',', see sources')"),
     ("el('button','yakin',kapital(y))","el('button','yakin',kapital(namaY(y)))"),
     ("const lencana=y=>","const namaY=y=>BHS==='en'?{terbukti:'proven',ditafsirkan:'interpreted',perkiraan:'estimate'}[y]??y:y;const lencana=y=>"),
     ("pendek=k=>KET[k].n.","pendek=k=>BHS==='en'?{norman:'Norman',richard:'Richard I',templar:'Templar',templar1170:'Templar, early',templar1300:'Templar, late',templar1283:'Templar in the monastery',sersan:'Templar sergeant',turkopol:'Templar turcopole',teutonik:'Teutonic',ksatria:'Knight',hospitaller:'Hospitaller',hospitaller1250:'Hospitaller, early',mongol:'Mongol',majapahit:'Majapahit',mamluk:'Mamluk',samurai:'Samurai'}[k]??KET[k].n:KET[k].n."),
     ("`${KET[k].t}, sekitar ${KET[k].th}. ${KET[k].x}`","`${KET[k].t}, ${Dw('sekitar','around')} ${KET[k].th}. ${KET[k].x}`"),
     ("'Ke tahun '+y","Dw('Ke tahun ','Go to ')+y"),
     ("`Belum ada zirah dari sekitar ${tahun}`","Dw(`Belum ada zirah dari sekitar ${tahun}`,`No armour from around ${tahun} yet`)"),
     ("`Yang terdekat dari sekitar ${L.join(' dan ')}.`","Dw(`Yang terdekat dari sekitar ${L.join(' dan ')}.`,`The nearest are from around ${L.join(' and ')}.`)"),
     ("`${WIL[w][0]}, ${l.length} zirah`","Dw(`${WIL[w][0]}, ${l.length} zirah`,`${WIL[w][0]}, ${l.length} sets`)"),
     ("`${L.length} zirah dari sekitar ${tahun}. Pilih salah satu.`","Dw(`${L.length} zirah dari sekitar ${tahun}. Pilih salah satu.`,`${L.length} armours from around ${tahun}. Choose one.`)"),
     ("r?`${L.length} zirah dari sekitar ${tahun}`:`${k.t}, sekitar ${k.th}`","r?Dw(`${L.length} zirah dari sekitar ${tahun}`,`${L.length} armours from around ${tahun}`):`${k.t}, ${Dw('sekitar','around')} ${k.th}`"),
     ("'Sekitar '+y","Dw('Sekitar ','Around ')+y"),
     ("el('span','',L.length+' zirah')","el('span','',L.length+Dw(' zirah',L.length>1?' armours':' armour'))"),
     ("foto('templar','Ksatria',","foto('templar',Dw('Ksatria','Knight'),"),("foto('templar1170','Ksatria',","foto('templar1170',Dw('Ksatria','Knight'),"),("foto('sersan','Sersan',","foto('sersan',Dw('Sersan','Sergeant'),"),
     ("`${PAKET.find(q=>q.id===L[0])?.urut.length??13} langkah pemasangan`","(PAKET.find(q=>q.id===L[0])?.urut.length??13)+Dw(' langkah pemasangan',' dressing steps')"),
     ("$('dj').textContent=L.length+' zirah'","$('dj').textContent=L.length+Dw(' zirah',L.length===1?' armour':' armours')"),
     ("rata(`${KET[k].n} ${KET[k].t} ${KET[k].c} ${WIL[KET[k].w].join(' ')} ${KET[k].th}`)","CARI[k]"),
     ("({ksatria:'Ksatria',samurai:'Samurai',mamluk:'Mamluk'})[k]","({ksatria:Dw('Ksatria','Knight'),samurai:'Samurai',mamluk:'Mamluk'})[k]"),
     ("`Semua zirah (${IV.alat.length})`","Dw(`Semua zirah (${IV.alat.length})`,`All armour (${IV.alat.length})`)"),
     ("?'Helm':Dw('Lainnya'","?Dw('Helm','Helmet'):Dw('Lainnya'"),
     ("`Langkah ${i} dari ${n}`:`${n} langkah`","Dw(`Langkah ${i} dari ${n}`,`Step ${i} of ${n}`):Dw(`${n} langkah`,`${n} steps`)"),
     ("`Bandingkan dengan ${kecil(pendek(lwn(kz)))}`","Dw(`Bandingkan dengan ${kecil(pendek(lwn(kz)))}`,`Compare with ${kecil(pendek(lwn(kz)))}`)"),
     ("`${n} bagian`","Dw(`${n} bagian`,`${n} parts`)"),
     ("'Ke '+D.bagian","Dw('Ke ','Go to ')+D.bagian"),
     (".toFixed(1).replace('.',',')",".toFixed(1).replace('.',Dw(',','.'))"),
     ("const kecil=x=>x[0].toLowerCase()+x.slice(1)","const kecil=x=>BHS==='en'&&/^(Templar|Teutonic|Hospitaller|Mongol|Norman|Mamluk|Milanese|Richard|Date |Majapahit|Samurai)/.test(x)?x:x[0].toLowerCase()+x.slice(1)"),
     ("KET[k].n.split(' ō')[0]","KET[k].n.replace(/( in)? ō-yoroi$/,'')"),
     ("ukuran:a.ukur===false?'':`Di model ini ${S[0]} × ${S[1]} cm${a.pasang?' tiap buah':''}`","get ukuran(){return a.ukur===false?'':Dw(`Di model ini ${S[0]} × ${S[1]} cm${a.pasang?' tiap buah':''}`,`In this model ${S[0]} × ${S[1]} cm${a.pasang?' each':''}`)+'.'}"),
     ("`Celahnya setinggi ${Math.round(p.tinggi_mm)} mm, jadi yang terlihat hanya sekitar ${p.sudut}° dari atas ke bawah. Tanah di dekat kaki baru terlihat kalau menunduk.`","Dw(`Celahnya setinggi ${Math.round(p.tinggi_mm)} mm, jadi yang terlihat hanya sekitar ${p.sudut}° dari atas ke bawah. Tanah di dekat kaki baru terlihat kalau menunduk.`,`The slit is ${Math.round(p.tinggi_mm)} mm high, so only about ${p.sudut}° is visible from top to bottom. To see the ground near your feet you have to look down.`)"),
     ("`Bagian ${i} dari ${n}`","Dw(`Bagian ${i} dari ${n}`,`Part ${i} of ${n}`)"),
     # memuat data dan ganti bahasa
     ("return JSON.parse(await new Blob(bg).text())}","const o=JSON.parse(await new Blob(bg).text());if(!/^(situs|inventaris|urai|\\w+-1\\d{3})\\.json$|zirah\\.json$/.test(f))return o;if(BHS==='en')await muatKamus();return daftarkan(f,o)}"),
     ("async function bukaTur(k){const ini=rute;","async function bukaTur(k){const ini=rute,hh=pinB?henti:0;"),
     ("henti=0;ukur();keHenti(0,true)}","henti=hh;ukur();keHenti(hh,true)}"),
     ("async function bukaUrai(id){const ini=rute,","async function bukaUrai(id){const tp=pinB?t:null,ini=rute,"),
     ("t=0;$('t').max=benda.n;","t=tp??0;$('t').max=benda.n;"),("menuju(benda.n)}\n  catch","menuju(tp??benda.n)}\n  catch"),
     ("sebelum.endsWith('/'+k)","sebelum.endsWith('/'+k)||pinB"),
     ("pilihan($('zs'));\nif(!self.__uji)","daftarkan('KET',{KET:Object.values(KET).map(o=>o)});daftarkan('WIL',{isi:WIL});daftarkan('GE',{isi:Object.values(GE)});statis();\npilihan($('zs'));\nif(!self.__uji)")]
    for a,b in P: js=tk(js,a,b,0)
    # ambil() memakai Y sebelum didefinisikan hanya kalau dipanggil, jadi mesin bahasa ditaruh paling awal
    a="const $=i=>document.getElementById(i),V3=THREE.Vector3;"
    # teks pencarian memuat kedua bahasa
    js=tk(js,"let cari='',saring='';","let cari='',saring='';const CARI=Object.fromEntries(Object.entries(KET).map(([k,o])=>{const L=[o.n,o.t,...WIL[o.w]];return[k,L]}));")
    js=tk(js,"const rata=x=>x.toLowerCase()","const rata=x=>x.toLowerCase()") if "const rata=x=>x.toLowerCase()" in js else js
    m=re.search(r"rata=x=>x\.toLowerCase\(\)[^;]*;",js); js=js[:m.end()]+"for(const k in CARI)CARI[k]=rata([...CARI[k],...CARI[k].map(s=>KAMUS[s]??''),KET[k].c,KET[k].th].join(' '));\n"+js[m.end():]
    # kamus
    L=[s for s,_ in kumpul.L]; Ei={}
    lama=json.load(open('bahasa/id.json'))
    for k in range(1,8):
        for b in open(f'bahasa/en_{k}.txt'):
            n,t=b.rstrip('\n').split('|',1); Ei[lama[int(n)]]=t
    for x in ('bahasa/tambah.txt',):
        if os.path.exists(x):
            for b in open(x):
                a_,t=b.rstrip('\n').split('|',1); Ei[a_]=t
    Ei.update(AWAL)
    sama=set(open('bahasa/sama.txt').read().split('\n')); belum=[s for s in L if s and s not in Ei and s not in sama and not s.endswith('.jpg')]
    print('belum diterjemahkan:',len(belum),belum[:int(__import__("os").environ.get("BN","12"))])
    json.dump({s:Ei[s] for s in L if s in Ei and s!=Ei[s]},open('page/data/en.json','w',newline='\n'),ensure_ascii=False,separators=(',',':'))
    aw={**{s:Ei[s] for p in json.load(open('bahasa/paket_awal.json')) for s in p if s in Ei},**AWAL}
    mes=MESIN.replace('/*AWAL*/',json.dumps(aw,ensure_ascii=False)).replace('/*STATIS*/',json.dumps(STATIS,ensure_ascii=False)).replace('/*KUNCI*/',json.dumps(sorted(kumpul.KUNCI))).replace('/*LEWAT*/',json.dumps(sorted(kumpul.LEWAT)))
    js=tk(js,a,a+'\n'+mes)
    return kepala+isi+js
