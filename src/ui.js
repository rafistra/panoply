// ==== tampilan ====
const kapital=x=>x[0].toUpperCase()+x.slice(1),lebar=()=>innerWidth>=900,el=(n,c,x)=>{const e=document.createElement(n);if(c)e.className=c;if(x!=null)e.textContent=x;return e};
const letak=p=>`${p%5*25}% ${(p/5|0)*50}%`;
let S=null;const situs=async()=>{S??=await ambil('situs.json');for(const p of self.__paketUji??[])S.zirah[p.id]=p;return S};
const lencana=y=>{const c=el('button','yakin',kapital(y));c.dataset.y=y;c.setAttribute('aria-label',kapital(y)+', lihat sumber');c.onclick=bukaSumber;return c};
function tombol(...L){$('tbb').replaceChildren(...L.filter(Boolean).map(([x,gaya,aksi,sedang])=>{const b=el('button','tb '+gaya,x);if(sedang)b.disabled=true;b.onclick=aksi;return b}))}
let daftarSumber=[];function bukaSumber(){$('ls').replaceChildren(...daftarSumber.map(s=>{const li=el('li'),a=el('a','',s.judul);a.href=s.url;a.target='_blank';a.rel='noopener';li.append(s.klaim+' ',a);return li}));$('sumber').showModal();$('sumber').scrollTop=0}
$('tutupd').onclick=()=>$('sumber').close();$('sumber').onclick=e=>{if(e.target===$('sumber'))$('sumber').close()};

// ---- koleksi: satu daftar untuk semua layar ----
const KET={
  templar:{n:'Ksatria Templar',w:'eropa',th:1250,t:'Eropa, Ordo Templar',x:'Baju luar putih, helm tertutup berpuncak datar, dan perisai hitam putih.',c:'helm great helm matthew paris'},
  sersan:{n:'Sersan Templar',w:'eropa',th:1250,t:'Eropa, Ordo Templar',x:'Bukan bangsawan, berpakaian hitam dengan topi besi.',c:'topi besi'},
  ksatria:{n:'Ksatria berkuda',w:'eropa',th:1300,t:'Eropa Barat dan Tengah',x:'Mengandalkan serbuan tombak yang rapat.',c:'great helm perisai'},
  mamluk:{n:'Mamluk berkuda',w:'mesir',th:1300,t:'Mesir dan Suriah',x:'Memanah dari atas kuda, lalu beralih ke pedang.',c:'saracen jawshan busur'},
  samurai:{n:'Samurai ō-yoroi',w:'jepang',th:1300,t:'Jepang, zaman Kamakura',x:'Pemanah berkuda dengan perisai di bahu.',c:'kabuto oyoroi busur'}};
for(const p of PAKET)KET[p.id]={n:p.nama,w:p.peta.w,th:p.tahun,t:p.sub??p.tempat,x:p.peta.x,utuh:1,c:p.lambang??''};
const WIL={eropa:['Eropa','Eropa'],mesir:['Mesir','Mesir dan Suriah'],mongol:['Mongol','Kekaisaran Mongol'],nusantara:['Nusantara','Nusantara'],jepang:['Jepang','Jepang']},URUTZ=['norman','templar1170','richard','templar','templar1283','templar1300','sersan','turkopol','teutonik','hospitaller1250','hospitaller','ksatria','panah','milan','mamluk','mongol','majapahit','samurai','masamune',...PAKET.map(p=>p.id)].filter((k,i,L)=>KET[k]&&L.indexOf(k)===i);
const VT=[['templar1170','1170'],['templar','1250'],['templar1300','1300'],['templar1283','Biara']],VH=[['hospitaller1250','1250'],['hospitaller','1300']],setV=k=>[VT,VH].find(L=>L.some(([v])=>v===k)),LAWAN={hospitaller1250:'hospitaller',templar1170:'templar',templar1300:'templar',templar1283:'templar',templar:'sersan',sersan:'templar',turkopol:'sersan',ksatria:'mamluk',mamluk:'ksatria',samurai:'templar',teutonik:'templar',hospitaller:'templar',panah:'ksatria',norman:'ksatria',richard:'templar',milan:'ksatria',mongol:'mamluk',majapahit:'mongol',masamune:'samurai'},lwn=k=>KET[LAWAN[k]]?LAWAN[k]:'templar',pasangan=k=>[lwn(k),k].sort((a,b)=>URUTZ.indexOf(a)-URUTZ.indexOf(b)).join();
const fig=k=>`gambar/${{templar:'f_tk',sersan:'f_ts',ksatria:'f_k0',samurai:'f_s2',mamluk:'f_m0'}[k]??'f_'+k}.webp`,ke3=k=>k==='masamune'?'tokoh':'zirah/'+k,pendek=k=>KET[k].n.replace(' si Hati Singa',' I').replace(/^(Ksatria (?!berkuda)|Prajurit |Zirah )/,'').replace(/^pelat/,'Pelat').replace('Penunggang kuda ','').replace(/ (berkuda|ō-yoroi)$/,'').replace(/^Ksatria$/,'Berkuda');
const MUKA=/*POTRET*/{},muka=(k,z=1)=>{const [g,w,l,t]=MUKA[k]??['h_'+k,100,0,0],i=el('img');i.src=`gambar/${g}.webp`;i.alt='';i.style.cssText=`width:${w*z}%;left:${l*z+(1-z)*50*(w===100)}%;top:${t}%`;return i},bulat=k=>{const s=el('span','muka');s.append(muka(k,MUKA[k]?.87:1));return s};
// ---- peta dan tahun ----
const kalimatZ=k=>KET[k].utuh?KET[k].x:`${KET[k].t}, sekitar ${KET[k].th}. ${KET[k].x}`;
let W0='eropa',P='templar',tahun=1300;const ada=k=>Math.abs(KET[k].th-tahun)<=50,isiW=w=>URUTZ.filter(k=>KET[k].w===w&&ada(k)),TH=[...new Set(URUTZ.map(k=>KET[k].th))].sort((a,b)=>a-b);
const tautan=(x,gaya,ke,duo)=>{const a=el('a','tb '+gaya,x);a.href='#'+ke;a.dataset.ke=ke;if(duo)a.dataset.duo=duo;return a};
function kosong(d){const L=[...TH].sort((a,b)=>Math.abs(a-tahun)-Math.abs(b-tahun)).slice(0,2).sort((a,b)=>a-b),b=el('div','baris');L.forEach(y=>{const t=el('button','tb '+(y===L.reduce((p,q)=>Math.abs(q-tahun)<Math.abs(p-tahun)?q:p)?'mr':'gr'),'Ke tahun '+y);t.onclick=()=>keTahun(y);b.append(t)});d.replaceChildren(el('h2','',`Belum ada zirah dari sekitar ${tahun}`),el('p','',`Yang terdekat dari sekitar ${L.join(' dan ')}.`),b)}
function gambarPeta(){$('y1').textContent=tahun;$('r1').value=$('r2').value=tahun;
  if(!isiW(W0).length)W0=Object.keys(WIL).find(w=>isiW(w).length)??W0;const L=isiW(W0);if(!L.includes(P))P=L[0]??P;
  for(const w in WIL){const l=isiW(w),nama=l.length>1?`${WIL[w][0]}, ${l.length} zirah`:l.length?pendek(l[0]):WIL[w][0];
    for(const [q,b] of [['w_',bulat],['f_',k=>{const i=el('img');i.src=fig(k);i.alt='';return i}]]){const e=$(q+w);e.hidden=!l.length;if(!l.length)continue;const s=el('span',l.length>1?'ramai':'');s.append(...[...l.slice(0,3)].map(b));e.replaceChildren(s,el('span','cap',nama));e.ariaPressed=String(w===W0);e.setAttribute('aria-label',l.length>1?nama:`${KET[l[0]].n}, ${WIL[w][1]}`)}}
  const K=$('kartu'),d=el('div');K.classList.toggle('kosong',!L.length);if(!L.length){kosong(d);K.replaceChildren(d);kosong($('kl'));return}
  const r=L.length>1,k=KET[P],kalimat=r?`${L.length} zirah dari sekitar ${tahun}. Pilih salah satu.`:kalimatZ(P),g=el('img'),j=el('div');g.src=fig(P);g.alt='';
  j.append(el('h2','',r?WIL[W0][0]:pendek(P)),el('p','',r?`${L.length} zirah dari sekitar ${tahun}`:`${k.t}, sekitar ${k.th}`));
  const T=()=>r?[tautan(W0==='eropa'?'Buka Eropa':'Lihat daftar','mr',W0==='eropa'?'eropa':'daftar')]:P==='masamune'?[tautan('Buka tokoh','mr','tokoh'),tautan('Bandingkan','gr','bandingkan',pasangan(P))]:[tautan('Pakaikan zirah','mr','zirah/'+P),tautan('Bandingkan','gr','bandingkan',pasangan(P))];
  d.append(j,...T(),...(r&&W0==='eropa'?[tautan('Lihat daftar','gr','daftar')]:[]));K.replaceChildren(g,d);
  const b=el('div','baris');b.append(...T());const m=el('div','deret');if(r){const T=L.filter(k=>GE.templar[1].includes(k)),ordo=W0==='eropa'&&T.length>1;m.append(...L.filter(k=>!ordo||k===T[0]||!T.includes(k)).map(k=>{const a=el('a'),o=ordo&&k===T[0],t=o?'ordo-templar':ke3(k);a.href='#'+t;a.dataset.ke=t;a.append(bulat(k),o?`${GE.templar[0]} (${T.length})`:pendek(k));if(o)a.id='kl_ordo';return a}))}
  $('kl').replaceChildren(el('h2','',r?WIL[W0][0]:k.n),el('p','',kalimat),r?m:b)}
function keTahun(y){tahun=y;gambarPeta()}
for(const i of ['r1','r2'])$(i).oninput=e=>keTahun(+e.target.value);for(const e of document.querySelectorAll('.tanda'))e.append(...TH.map(y=>{const i=el('i');i.style.left=(y-1000)/6+'%';return i}));
for(const w in WIL)for(const q of ['w_','f_'])$(q+w).onclick=()=>{W0=w;P=isiW(w)[0];gambarPeta()};

// ---- eropa, ordo, tokoh ----
const GE={norman:['Norman',['norman'],112,120],richard:['Richard I',['richard'],112,120],templar:['Ordo Templar',['templar','sersan','templar1170','templar1300','templar1283','turkopol'],84,176],ksatria:['Ksatria berkuda',['ksatria'],176,112],teutonik:['Ordo Teutonik',['teutonik'],270,84],panah:['Pemanah silang',['panah'],170,218],milan:['Pelat Milan',['milan'],170,180],hospitaller:['Hospitaller',['hospitaller','hospitaller1250'],306,232]};
let pe='templar';function gambarEropa(){const A=URUTZ.filter(k=>KET[k].w==='eropa'),Y=[...new Set(A.map(k=>KET[k].th))];if(!A.some(ada))tahun=1300;const G=Object.keys(GE).filter(g=>GE[g][1].some(k=>KET[k]&&ada(k)));if(!G.includes(pe))pe=G[0];
  $('ey').replaceChildren(...Y.map(y=>new Option('Sekitar '+y,y)));$('ey').value=Y.reduce((p,q)=>Math.abs(q-tahun)<Math.abs(p-tahun)?q:p);
  $('ep').replaceChildren(...G.map(g=>{const b=el('button','pin'),[n,L,x,y]=GE[g],s=el('span');s.append(bulat(L.find(k=>KET[k]&&ada(k))??L[0]));b.id='e_'+g;b.style.cssText=`left:${x/3.9}%;top:${y/4.4}%`;b.append(s,el('span','cap',n));b.ariaPressed=String(g===pe);b.onclick=()=>{pe=g;gambarEropa();$('e_'+g).focus()};return b}));
  const [n,L]=GE[pe],T=L.length>1,k=KET[L[0]],a=el('div','jd2');a.append(el('h1','',T?n:k.n),el('span','',L.length+' zirah'));
  const hs=pe==='hospitaller'&&T,p=el('p','',hs?Dw('Kain hitam sekitar 1250, lalu merah untuk perang sejak 1259.','Black cloth about 1250, then red for war from 1259.'):T?'Ksatria dalam empat versi, sersan, dan turkopol bayaran.':kalimatZ(L[0])),foto=(k,n,s)=>{const f=el('a','foto');f.href='#zirah/'+k;f.dataset.ke='zirah/'+k;const i=el('img');i.src=k==='templar1170'?'gambar/k_templar1170.webp':fig(k);i.alt='';i.style.cssText=s;f.append(i,el('b','',n));return f},d=el('div',T?'dua':'');
  d.append(...(hs?[foto('hospitaller1250',Dw('Sekitar 1250','About 1250'),'left:0;top:4%;width:100%;height:100%;max-width:none;object-fit:cover;object-position:50% 0;transform:none'),foto('hospitaller',Dw('Sekitar 1300','About 1300'),'left:0;top:4%;width:100%;height:100%;max-width:none;object-fit:cover;object-position:50% 0;transform:none')]:T?[ada('templar')?foto('templar','Ksatria','height:172%;left:-6%;top:5%'):foto('templar1170','Ksatria','height:165%;left:2%;top:0'),foto('sersan','Sersan','height:160%;left:6%;top:6%')]:[foto(L[0],`${PAKET.find(q=>q.id===L[0])?.urut.length??13} langkah pemasangan`,'left:0;top:4%;width:100%;height:100%;max-width:none;object-fit:cover;object-position:50% 0;transform:none')]));$('el').classList.toggle('satu',!T);
  $('el').replaceChildren(a,p,d,hs?(()=>{const b=el('div','baris duaT');b.append(tautan(Dw('Pakaikan 1250','Dress 1250'),'gr','zirah/hospitaller1250'),tautan(Dw('Pakaikan 1300','Dress 1300'),'mr','zirah/hospitaller'));return b})():T?(()=>{const b=el('div','baris duaT');b.append(tautan('Susunan ordo','gr','susunan'),tautan('Buka Ordo Templar','mr','ordo-templar'));return b})():tautan('Pakaikan zirah','mr','zirah/'+L[0]))}
$('ey').onchange=e=>{tahun=+e.target.value;gambarEropa()};
let versiT='templar',kT='templar';function gambarOrdo(){for(const q of ['templar','sersan','turkopol'])$('o_'+q).ariaPressed=String(q===kT);const k=kT==='templar'?versiT:kT;$('o_pakai').textContent=kT==='templar'?'Pakaikan ksatria':kT==='sersan'?'Pakaikan sersan':'Pakaikan turkopol';$('o_pakai').href='#'+($('o_pakai').dataset.ke='zirah/'+k);$('o_banding').dataset.duo=k==='templar'||k==='sersan'?'templar,sersan':pasangan(k);
  $('o_masa').hidden=kT!=='templar';$('o_sama').hidden=kT!=='sersan';$('o_turk').hidden=kT!=='turkopol';$('o_x').textContent=KET[versiT].x;$('o_templar').querySelector('img').src=versiT==='templar1170'?'gambar/k_templar1170.webp':fig(versiT);for(const [v] of VT)$('v_'+v).ariaPressed=String(v===versiT)}
for(const k of ['templar','sersan','turkopol'])$('o_'+k).onclick=()=>{kT=k;gambarOrdo()};for(const [v] of VT)$('v_'+v).onclick=()=>{versiT=v;gambarOrdo()};
// pemilih versi di ruang 3D: pindah masa tanpa kehilangan kemajuan memakai
for(const [v,n] of [...VT,...VH]){const b=el('button','',n);b.dataset.v=v;b.onclick=()=>{if(v===kz)return;if(org&&mode==='pakai'&&t>=maks()-.02)tMau=ZIRAH[v].URUT.length;if(VT.some(([q])=>q===v))versiT=v;pergi('zirah/'+v)};$('versi').append(b)}
function tandaiVersi(){$('zsus').hidden=$('m_sus').hidden=!(mode==='pakai'&&GE.templar[1].includes(kz));const vs=setV(kz),p=mode==='pakai'&&!!vs;$('versi').hidden=!p;if(p)for(const b of $('versi').children)b.ariaPressed=String(b.dataset.v===kz)}
$('tkb').onclick=()=>{const k=$('tkh').hidden;$('tkh').hidden=!k;$('tz').hidden=k;$('tkb').textContent=k?'Zirahnya':'Kisahnya'};$('tsb').onclick=async()=>{daftarSumber=(await situs()).tokoh.sumber;bukaSumber()};

// ---- daftar dan pencarian ----
let cari='',saring='';const rata=x=>x.toLowerCase().replace(/ō/g,'o').normalize('NFD').replace(/[\u0300-\u036f]/g,'');
function gambarDaftar(){const c=rata(cari.trim()).split(/\s+/),L=URUTZ.filter(k=>(!saring||KET[k].w===saring)&&c.every(q=>rata(`${KET[k].n} ${KET[k].t} ${KET[k].c} ${WIL[KET[k].w].join(' ')} ${KET[k].th}`).includes(q)));$('dj').textContent=L.length+' zirah';
  $('ds').replaceChildren(...[['','Semua'],...Object.entries(WIL).filter(([w])=>URUTZ.some(k=>KET[k].w===w)).map(([w,n])=>[w,n[0]])].map(([k,n])=>{const b=el('button','',n);b.ariaPressed=String(k===saring);b.id='s_'+(k||'semua');b.onclick=()=>{saring=k;gambarDaftar();$(b.id).focus()};return b}));
  if(!L.length){const d=el('div','nihil'),b=el('button','tb mr','Tampilkan semua');b.onclick=()=>{cari=saring=$('c1').value=$('c2').value='';gambarDaftar()};d.append(el('h2','','Tidak ada yang cocok'),el('p','','Coba nama lain, misalnya Templar, samurai, atau Majapahit.'),b);$('dl').replaceChildren(d);return}
  $('dl').replaceChildren(...L.map(k=>{const a=el('a','brs'),q=el('span','kotak'),t=el('span');q.append(muka(k,MUKA[k]?.82:1));t.append(el('b','',KET[k].n),`${KET[k].t}, ${KET[k].th}`);a.href='#'+ke3(k);a.dataset.ke=ke3(k);a.append(q,t);if(k==='masamune'||k==='richard')a.append(el('span','cap','Tokoh'));a.insertAdjacentHTML('beforeend','<svg class="i" viewBox="0 0 24 24" aria-hidden="true"><path d="M9 5l7 7-7 7"/></svg>');return a}))}
for(const i of ['c1','c2'])$(i).oninput=e=>{cari=e.target.value;$(i==='c1'?'c2':'c1').value=cari;if(rute!=='daftar')pergi('daftar');else gambarDaftar()};

// ---- inventaris ----
let IV=null,alat=null,kat='zirah',milik='';const NZ=k=>({ksatria:'Ksatria',samurai:'Samurai',mamluk:'Mamluk'})[k]??KET[k]?.n??k;
const pilihan=(s,awal)=>{s.replaceChildren(...(awal?[new Option(awal,'')]:[]),...Object.keys(WIL).map(w=>{const g=el('optgroup');g.label=WIL[w][0];g.append(...URUTZ.filter(k=>KET[k].w===w).map(k=>new Option(KET[k].n.split(' ō')[0],k)));return g}).filter(g=>g.children.length))};
async function gambarRak(){IV??=await ambil('inventaris.json');const punya=milik?IV.alat.filter(a=>a.zirah===milik):IV.alat;if(!$('rz').options.length)pilihan($('rz'),`Semua zirah (${IV.alat.length})`);$('rz').value=milik;
  if(!alat||milik&&alat.zirah!==milik)alat=punya.find(a=>a.kat===kat)??punya[0]??IV.alat.find(a=>a.id==='jawshan');kat=alat.kat;const isi=punya.filter(a=>a.kat===kat);
  $('rk').replaceChildren(...IV.kategori.map(([k,n])=>{const b=el('button','',n);b.id='k_'+k;b.ariaPressed=String(k===kat);b.disabled=!punya.some(a=>a.kat===k);b.onclick=()=>{alat=punya.find(a=>a.kat===k);gambarRak();$('kisi').scrollTop=0;$(b.id).focus()};return b}));
  $('kisi').replaceChildren(...isi.map(a=>{const b=el('button'),i=el('span','at at-'+a.zirah);i.style.backgroundPosition=letak(a.petak);b.id='a_'+a.id;b.setAttribute('aria-label',`${a.nama}, ${NZ(a.zirah)}`);b.title=`${a.nama}, ${NZ(a.zirah)}`;b.ariaPressed=String(a===alat);b.append(i);b.onclick=()=>{const s=$('kisi').scrollTop;alat=a;gambarRak().then(()=>{$('kisi').scrollTop=s;$('a_'+a.id).focus({preventScroll:true})})};return b}));
  const g=el('span','at at-'+alat.zirah);g.style.backgroundPosition=letak(alat.petak);const d=el('div'),n=el('div','',`${NZ(alat.zirah)}, ${alat.bahan[0].toLowerCase()+alat.bahan.slice(1)}`);n.style.cssText='font-weight:600;color:var(--redup);margin-top:3px';d.append(el('h2','',alat.nama),n,el('p','',alat.teks),tautan('Putar dalam 3D','mr','benda/'+alat.id));$('rinci').replaceChildren(g,d)}
$('rz').onchange=e=>{milik=e.target.value;$('kisi').scrollTop=0;gambarRak()};

// ==== ruang 3D ====
let Dt=null,kz='templar',why=false,henti=0,tundaMuat=null;
const area=()=>{const r=$('panggung').getBoundingClientRect();return{l:r.left,t:r.top,w:Math.max(80,r.width),h:Math.max(80,r.height)}};
// data gabungan: teks singkat dari situs.json, sisanya dari data zirah
const jadiD={};function dataZ(k,o){return jadiD[k]??=(()=>{const s=S.zirah[k]??o.data,g=s.ganti??[];return{...s,atlas:s.atlas??k,langkah:[{nama:'Siap dipakaikan',teks:s.pembuka},...s.langkah],bongkar:o.data.bongkar??[],bagian:[...(s.tambah??[]),...o.data.bagian.map(b=>({...b,...g.find(x=>x.id===b.id)}))],sumber:ZIRAH[k].paket?o.data.sumber:[...(s.sumber??[]),...o.data.sumber]}})()}
function muatan(x){$('msg').textContent=x}
async function siapkan(k,ini){await situs();const d=ZIRAH[k].dasar??k,o=await muat(d);if(ini!==rute)return null;hemat(d);return o}
// HP punya memori terbatas: hanya tiga zirah terakhir yang disimpan, sisanya dilepas dan dimuat lagi bila dibuka
let baru=[];function hemat(d){baru=[d,...baru.filter(k=>k!==d)];for(const k of baru.slice(3)){if(k==='ksatria')continue;baru=baru.filter(x=>x!==k);const p=orang[k];delete orang[k];p?.then(o=>{if(o===org)org=null;const buang=g=>{scene.remove(g);g.traverse(n=>{if(!n.isMesh)return;n.geometry.dispose();n.skeleton?.dispose();for(const m of [n.material].flat())m.dispose()})};buang(o.g);
  for(const i in jadi)if(jadi[i].zirah===k){if(benda===jadi[i])benda=null;buang(jadi[i].G);delete jadi[i]}for(const f in kas)if(f.startsWith(`../paket/${k}/`)){kas[f].dispose();delete kas[f]}},()=>{})}}
function tunggu3D(k){$('tg').src=fig(k);muatan('Memuat zirah…');$('tunggu').hidden=false}
function gagal(e){$('tunggu').hidden=false;$('tg').removeAttribute('src');muatan('Zirah gagal dimuat. Muat ulang halaman ini.');console.error(e)}
function aturMode(m){mode=m;document.body.dataset.mode=m;const p=m==='pakai',b=m==='banding';
  $('bar').hidden=$('lembar').hidden=b;$('duo').hidden=$('bd').hidden=$('belah').hidden=!b;$('slot').hidden=!p;$('geser').hidden=m!=='bongkar';$('auto').hidden=$('mn').hidden=!p;$('auto2').style.display=p?'':'none';$('pilihz').style.display=p?'':'none';$('titikan').hidden=m!=='tur';$('lantai').hidden=!(p||m==='bongkar'&&false);
  $('lembar').className='putih'+(m==='tur'?' tinggi':m==='bongkar'||m==='alat'||m==='dalam'?' sedang':'');$('menu').hidden=true;$('mn').ariaExpanded='false';if(!p)$('petunjuk').hidden=true;if(!terpilih)$('titik').hidden=true;$('bulat').hidden=m!=='tur';tandaiVersi()}
function sembunyi(){for(const k in orang)orang[k].then?.(o=>o.g.visible=false);if(benda){benda.G.visible=false;benda=null}org=null;kontrol.enabled=true}
// ---- memakaikan ----
let tT={},dariS=false;
async function bukaZirah(k,m){const ini=rute,sama=org&&kz===k&&(mode==='pakai'||mode==='bongkar'),ulang=tT[k]!=null&&/^(tur|bongkar|dalam)\//.test(sebelum)&&sebelum.endsWith('/'+k);hapusPilih();tuju=null;kz=k;if(!sama){tunggu3D(k);org=null}
  aturMode('pakai');$('jr').textContent=KET[k].n.split(' ō')[0];kembaliKe(m==='bongkar'?'zirah/'+k:k==='masamune'?'tokoh':lebar()?'peta':k==='sersan'||k==='turkopol'||VT.some(([v])=>v===k)?sebelum==='susunan'||dariS&&sebelum!=='ordo-templar'?(dariS=true,'susunan'):'ordo-templar':KET[k].w==='eropa'?'eropa':'peta');
  try{const o=await siapkan(k,ini);if(!o)return;for(const q in orang)(await orang[q]).g.visible=false;if(rute!==ini)return;org=o;Z=ZIRAH[k];Dt=D=dataZ(k,o);dandan(o,k);daftarSumber=D.sumber;o.g.visible=true;$('tunggu').hidden=true;
    for(const [i,q] of [['tur',D.tur],['bongkar',Z.helm!==false],['dalam',Z.dalam]])$('m_'+i).hidden=!q;$('zs').value=k;$('mn').lastChild.data=D.tur&&Z.helm!==false?'Helm':'Lainnya';$('m_tur').textContent=Z.helm===false?'Tur dari dekat':'Tur helm';$('zt').textContent=D.tempat;isiSlot();dekat=null;aturMode(m);
    if(m==='bongkar'){t=0;$('jr').textContent='Bongkar helm';$('t').max=maks();zum=0}else{t=ulang?tT[k]:0;zum=zumT()}
    if(!sama)camera.position.copy(kontrol.target).add(new V3(.42,.10,.95).setLength(jarak));ukur();terap();arahkan();if(m==='bongkar')menuju(maks());else if(!ulang)menuju(1)}
  catch(e){delete orang[ZIRAH[k].dasar??k];if(rute===ini)gagal(e)}}
function isiSlot(){$('slot').replaceChildren(...D.langkah.slice(1).map((l,i)=>{const b=el('button'),a=el('span','at at-'+D.atlas);a.style.backgroundPosition=letak(l.petak);b.append(a);b.setAttribute('aria-label',`${i+1}. ${l.nama}`);b.title=l.nama;b.onclick=()=>{hapusPilih();why=false;menuju(i+1)};return b}));slotKe=-1}
let slotKe=-1;
function tandaiSlot(i){if(slotKe===i)return;slotKe=i;const B=[...$('slot').children];B.forEach((b,j)=>{b.classList.toggle('ada',j<i);j===i-1?b.setAttribute('aria-current','step'):b.removeAttribute('aria-current')});const b=B[Math.max(0,i-1)];if(b&&!lebar())$('slot').scrollTo({left:b.offsetLeft-$('slot').clientWidth/2+34,behavior:tenang?'auto':'smooth'})}
const kecil=x=>x[0].toLowerCase()+x.slice(1);
function isiTeks(x,y){$('isi').replaceChildren(x+(y?' ':''),...(y?[lencana(y)]:[]))}
let kunciTulis='';
function tulis(){if(!org||mode==='banding'||mode==='layar')return;
  const n=mode==='tur'||mode==='alat'?0:maks(),i=mode==='pakai'||mode==='bongkar'?Math.min(n,Math.max(0,Math.ceil(t-.03))):0;if(mode==='bongkar')$('t').value=t;if(mode==='pakai')tandaiSlot(i);
  const jalan=tuju!==null&&mode==='pakai'&&otomatis,k=[mode,kz,i,terpilih?.b.id,why,henti,alat?.id,tanpa,jalan,benda?.ukuran].join('|');if(k===kunciTulis)return;kunciTulis=k;
  $('auto').textContent=$('auto2').textContent=jalan?'Berhenti':'Pasang otomatis';$('kotakwhy')?.remove();$('why').hidden=true;$('isi').scrollTop=0;
  if(terpilih){const b=terpilih.b;$('no').textContent=mode==='tur'?'':'Bagian yang diketuk';$('jd').textContent=b.nama;isiTeks(b.teks,b.keyakinan);tombol(['Tutup penjelasan','gr',()=>hapusPilih()]);return}
  if(mode==='pakai'){const L=D.langkah[i];$('no').textContent=i?`Langkah ${i} dari ${n}`:`${n} langkah`;$('jd').textContent=L.nama;isiTeks(why?L.kenapa:L.teks,i&&(why||!lebar())?L.keyakinan:i?L.keyakinan:null);
    $('why').hidden=!i||lebar();$('why').textContent=why?'Apa ini?':'Kenapa begini?';if(i&&lebar()){const w=el('div');w.id='kotakwhy';w.append(el('b','','Kenapa begini?'),L.kenapa);$('isi').append(w)}
    const N=D.langkah[i+1];tombol(i&&['Lepas','gr kecil',()=>{why=false;menuju(i-1)}],N?[N.tombol,'mr',()=>{why=false;menuju(i+1)}]:D.tur?[Z.helm===false?'Lihat dari dekat':'Lihat helmnya dari dekat','mr',()=>pergi('tur/'+kz)]:[`Bandingkan dengan ${kecil(pendek(lwn(kz)))}`,'mr',()=>{duo=pasangan(kz).split(',');pergi('bandingkan')}]);return}
  if(mode==='bongkar'){const L=D.bongkar[i];$('no').textContent=i?`Bagian ${i} dari ${n}`:'Helm utuh';$('jd').textContent=i?L.nama:'Dirakit dari apa?';isiTeks(L.teks,L.keyakinan);tombol(i&&['Rakit','gr kecil',()=>menuju(0)],i<n?['Lanjut: '+kecil(D.bongkar[i+1].nama),'mr',()=>menuju(i+1)]:['Selesai','mr',()=>pergi('zirah/'+kz)]);return}
  if(mode==='tur'){const H=D.tur.henti,[id,q]=H[henti],b=D.bagian.find(x=>x.id===id);[...$('titikan').children].forEach((e,j)=>e.classList.toggle('sudah',j<=henti));$('no').textContent=b.nama;$('jd').textContent=q;isiTeks(H[henti][6]??b.teks,b.keyakinan);
    tombol(henti&&['Kembali','gr kecil',()=>keHenti(henti-1)],henti<H.length-1?['Lanjut: '+kecil(D.bagian.find(x=>x.id===H[henti+1][0]).nama),'mr',()=>keHenti(henti+1)]:[Z.helm===false?'Bandingkan zirahnya':'Bandingkan helmnya','mr',()=>{duo=pasangan(kz==='mamluk'?'mamluk':kz).split(',');topikAwal=Z.helm===false?'badan':'helm';pergi('bandingkan')}]);return}
  if(mode==='alat'){const a=alat;$('no').textContent=NZ(a.zirah);$('jd').textContent=a.sebutan&&rata(a.sebutan)!==rata(a.nama)?`${a.nama} (${a.sebutan})`:a.nama;isiTeks([a.teks,benda?.ukuran].filter(Boolean).join(' '),a.keyakinan);tombol(['‹','gr mungil',()=>geserAlat(-1)],a.langkah?['Lihat saat dipakai','mr',()=>{tMau=a.langkah;pergi('zirah/'+a.zirah)}]:null,['›','gr mungil',()=>geserAlat(1)]);$('tbb').firstChild.setAttribute('aria-label','Benda sebelumnya');$('tbb').lastChild.setAttribute('aria-label','Benda berikutnya');return}
  if(mode==='dalam')teksDalam()}
let tMau=null,otomatis=false,topikAwal=null;
$('auto').onclick=$('auto2').onclick=()=>{if(!org)return;hapusPilih();why=false;if(tuju!==null&&otomatis){tuju=null;otomatis=false;setT(Math.min(maks(),Math.ceil(t-.03)));return}if(tenang){setT(maks());return}setT(0);otomatis=true;tuju=maks();kunciTulis='';tulis()};
$('why').onclick=()=>{why=!why;tulis()};$('zs').onchange=e=>pergi('zirah/'+e.target.value);
$('mn').onclick=()=>{const b=$('menu').hidden;$('menu').hidden=!b;$('mn').ariaExpanded=String(b)};document.addEventListener('pointerdown',e=>{if(!$('menu').hidden&&!e.target.closest('#menu,#mn')){$('menu').hidden=true;$('mn').ariaExpanded='false'}},true);
addEventListener('keydown',e=>{if(e.key==='Escape'&&!$('menu').hidden){$('mn').click();$('mn').focus()}});
$('m_sus').onclick=()=>pergi('susunan');$('m_tur').onclick=()=>pergi('tur/'+kz);$('m_bongkar').onclick=()=>pergi('bongkar/'+kz);$('m_dalam').onclick=()=>pergi('dalam/'+kz);$('m_sumber').onclick=()=>{$('menu').hidden=true;bukaSumber()};
$('m_putar').onclick=()=>{kontrol.autoRotate=!kontrol.autoRotate;$('m_putar').ariaPressed=String(kontrol.autoRotate);$('m_putar').textContent=kontrol.autoRotate?'Berhenti berputar':'Putar pelan';$('menu').hidden=true};
$('t').oninput=e=>{if(org){tuju=null;setT(+e.target.value)}};
// ---- kamera ----
function terap(){if(!org)return;kotor=true;if(['banding','tur','dalam','layar'].includes(mode))return;if(mode==='alat'){if(!benda)return;bidik();tulis();return}tata(org,Z,t,mode==='bongkar');if(mode==='pakai')tT[kz]=t;bidik();tulis()}
const maks=()=>mode==='bongkar'?D.bongkar.length-1:D.langkah.length-1;
function batas(){const b=new THREE.Box3(),q=new THREE.Box3(),o=org;if(mode==='alat')return b.copy(benda.kotak);
  if(mode==='bongkar'){const s=o.j.helm.skala,T=new V3(...o.j.helm.geser);for(const p of o.bag){q.copy(p.geometry.boundingBox).translate(p.position);q.min.multiplyScalar(s).add(T);q.max.multiplyScalar(s).add(T);b.union(q)}return b}
  const z=zum,a=o.j.alas-.06,[l,c]=Z.ruang(t),r=l+(.22-l)*z,c0=Math.min(c,.36);return b.set(new V3(-r,a+(-.40-a)*z,-.15),new V3(r,c+(c0+.02-c)*z,.15))}
const zumT=()=>dekat??(Z.dekat(t)?1:0);
function bidik(){const b=batas(),s=b.getSize(new V3()),H=innerHeight,A=area(),tn=Math.tan(camera.fov*Math.PI/360),al=mode==='alat',L=al?Math.hypot(s.x,s.z)*.96:mode==='bongkar'?Math.hypot(s.x,s.z)*.93+.03:s.x;
  const d=Math.max((s.y+.03)*.5/tn/(A.h/H),L*.5/tn/(A.w/H)/.96)+(al?Math.max(.05,L*.42):.12),v=camera.position.clone().sub(kontrol.target),r=v.length()/jarak;
  if(al)b.getCenter(kontrol.target);else kontrol.target.set(0,(b.max.y+b.min.y)/2,0);kontrol.minDistance=al?d*.4:.35;jarak=d;kontrol.maxDistance=d*1.8;
  if(!(r>.05&&r<20))v.set(.42,.10,.95).setLength(d);else v.multiplyScalar(d*r/v.length());camera.position.copy(kontrol.target).add(v);}
function letakLantai(){const H=innerHeight,W=innerWidth,p=vT.set(0,org.j.alas-.05,0).clone().project(camera),d=camera.position.distanceTo(vT.set(0,org.j.alas-.05,0)),w=.80*H/(2*Math.tan(camera.fov*Math.PI/360)*d),k=Math.max(.16,Math.min(1,(camera.position.y-org.j.alas)/d));$('lantai').style.cssText=`left:${(p.x+1)/2*W-w}px;top:${(1-p.y)/2*H-w*k}px;width:${2*w}px;height:${2*w*k}px`}
function setT(v){const l=t;if(terpilih){terpilih=null;$('titik').hidden=true}t=Math.min(maks(),Math.max(0,v));if(Math.ceil(l-.03)!==Math.ceil(t-.03))dekat=null;if(tenang||self.__uji)zum=zumT();terap();arahkan()}
function arahkan(){$('petunjuk').hidden=pernahKetuk||mode!=='pakai'||t<.99}
function menuju(v){otomatis=false;v=Math.min(maks(),Math.max(0,v));if(tenang){tuju=null;setT(v)}else{tuju=v;laju=Math.max(1,Math.abs(v-t)/2.4)}}
let laju=1;
/*KETUK*/
function tampilPilih(){const b=terpilih?.b;$('titik').hidden=!terpilih?.p;if(mode==='banding'){if(b){const x=el('button','','×');x.setAttribute('aria-label','Tutup penjelasan');x.className='x';x.onclick=()=>hapusPilih();$('beda').replaceChildren(x,el('b','',`${terpilih.siapa}: ${b.nama}`),b.teks+' ',lencana(b.keyakinan))}else tulisTopik()}else tulis()}

// ---- tur helm: kamera pindah dari satu bagian ke bagian lain ----
let kam=null;const arahH=(az,e)=>new V3().setFromSphericalCoords(1,Math.PI/2-e,az);
async function bukaTur(k){const ini=rute;hapusPilih();tuju=null;kz=k;if(!org||kz!==k)tunggu3D(k);aturMode('tur');$('jr').textContent=ZIRAH[k].helm===false?'Tur dari dekat':'Tur helm';kembaliKe('zirah/'+k);
  try{const o=await siapkan(k,ini);if(!o)return;for(const q in orang)(await orang[q]).g.visible=false;if(rute!==ini)return;org=o;Z=ZIRAH[k];D=dataZ(k,o);if(!D.tur)return pergi('zirah/'+k);dandan(o,k);daftarSumber=D.sumber;o.g.visible=true;$('tunggu').hidden=true;t=D.tur.t;tata(o,Z,t,false);
    $('titikan').replaceChildren(...D.tur.henti.map(([id],i)=>{const b=el('button');b.append(el('i'));b.setAttribute('aria-label','Ke '+D.bagian.find(x=>x.id===id).nama);b.onclick=()=>keHenti(i);return b}));
    kontrol.minDistance=.2;kontrol.maxDistance=3;henti=0;ukur();keHenti(0,true)}
  catch(e){delete orang[ZIRAH[k].dasar??k];if(rute===ini)gagal(e)}}
function keHenti(i,langsung){hapusPilih();henti=i;const [,,p,az,e,d]=D.tur.henti[i],A=area(),s=Math.max(1,innerHeight/A.h*.8,innerHeight/A.w*.62),q=new V3(...p),ps=q.clone().addScaledVector(arahH(az,e),d*s);
  if(langsung||tenang||self.__uji){kam=null;kontrol.target.copy(q);camera.position.copy(ps)}else{const a=camera.position.clone().sub(kontrol.target),b=ps.clone().sub(q),sa=new THREE.Spherical().setFromVector3(a),sb=new THREE.Spherical().setFromVector3(b);let dt=sb.theta-sa.theta;dt-=Math.round(dt/Math.PI/2)*Math.PI*2;kam={w:0,t0:kontrol.target.clone(),t1:q,a:[sa.radius,sa.phi,sa.theta],b:[sb.radius,sb.phi,sa.theta+dt]}}
  kunciTulis='';tulis();kotor=true}
function majuKam(dt){const k=kam;k.w=Math.min(1,k.w+dt/.8);const w=halus(k.w);kontrol.target.lerpVectors(k.t0,k.t1,w);const [r,f,h]=k.a.map((x,i)=>x+(k.b[i]-x)*w);camera.position.setFromSphericalCoords(r*(1+.25*Math.sin(Math.PI*w)),f,h).add(kontrol.target);if(k.w>=1)kam=null;kotor=true}
const vT=new V3();function titikTur(){if(mode!=='tur'||terpilih||!org)return;const [,,p]=D.tur.henti[henti];vT.set(...p).project(camera);const e=$('titik');e.hidden=!!kam;e.classList.remove('balik');e.style.transform=`translate(${(vT.x+1)/2*innerWidth}px,${(1-vT.y)/2*innerHeight}px)`}

// ---- bandingkan ----
let topik=null,sisiB=null,duo=['templar','sersan'];const kunciB=k=>k==='templar'?'ksatria':k,UB=['ksatria','sersan','samurai','mamluk'];
async function banding(){const ini=rute;hapusPilih();tuju=null;aturMode('banding');$('kol').hidden=$('beda').hidden=!sisiB;ukur();$('tunggu').hidden=false;$('tg').removeAttribute('src');muatan('Memuat kedua zirah…');org=null;
  ['n0','n1'].forEach((n,i)=>{if(!$(n).options.length)pilihan($(n));$(n).value=duo[i]});
  try{await situs();const pakai=duo.join(),o=[await siapkan(duo[0],ini),await siapkan(duo[1],ini)];if(!o[0]||!o[1]||duo.join()!==pakai)return;for(const q in orang)(await orang[q]).g.visible=false;
    org=o[0];mode='banding';kontrol.minDistance=.35;$('tunggu').hidden=true;$('kol').hidden=$('beda').hidden=false;const T=S.banding.topik,lama=sisiB;topik=T.find(x=>x.id===(topikAwal??topik?.id))??T[1];topikAwal=null;
    sisiB=o.map((x,i)=>{const D=dataZ(duo[i],x);return{k:duo[i],o:x,Z:ZIRAH[duo[i]],D,t:lama?.find(s=>s.k===duo[i])?.t??tB(duo[i],D,topik),nama:KET[duo[i]].n}});sisiB.satu=o[0]===o[1];if(lama)sisiB.k=lama.k;sisiB.forEach(s=>dandan(s.o,s.k));
    $('tp').replaceChildren(...T.map(x=>{const b=el('button','',x.nama);b.id='tp_'+x.id;b.onclick=()=>pilihTopik(x);return b}));daftarSumber=[...S.banding.sumber,...sisiB.flatMap(s=>s.D.sumber)].filter((a,i,L)=>L.findIndex(b=>b.url===a.url&&b.klaim===a.klaim)===i);
    {const v=camera.position.clone().sub(kontrol.target);if(v.length()<.01||!lama)v.set(.42,.10,.95);v.normalize();kontrol.target.set(0,0,0);jarak=1;kontrol.maxDistance=1.7;camera.position.copy(v)}pilihTopik(topik,true);ukur()}
  catch(e){for(const k of duo)delete orang[ZIRAH[k].dasar??k];if(rute===ini)gagal(e)}}
['n0','n1'].forEach((n,i)=>$(n).onchange=e=>{const k=e.target.value,l=duo[i];duo=duo.slice();if(duo[1-i]===k)duo[1-i]=l;duo[i]=k;banding()});
const tB=(k,D,x)=>ZIRAH[k].paket?D.banding[x.id].t:x.t[k],isiB=(s,x)=>ZIRAH[s.k].paket?s.D.banding[x.id]:{isi:x.isi[kunciB(s.k)],kenapa:x.kenapa[kunciB(s.k)]};
function tulisTopik(){const x=topik;for(const y of S.banding.topik)$('tp_'+y.id).ariaPressed=String(y===x);const [a,b]=duo.map(kunciB),[p,q]=sisiB.map(s=>isiB(s,x)),siap=x.pasang[[a,b].sort((p,q)=>UB.indexOf(p)-UB.indexOf(q)).join('-')];$('i0').textContent=p.isi;$('i1').textContent=q.isi;
  if(siap)$('beda').replaceChildren(el('b','',siap[0]),siap[1]+' ',lencana(x.keyakinan));else{const baris=(s,t)=>{const e=el('p');e.append(el('strong','',kapital(pendek(s.k))+': '),t);return e};const z=baris(sisiB[1],q.kenapa+' ');z.append(lencana('ditafsirkan'));$('beda').replaceChildren(el('b','','Kenapa berbeda?'),baris(sisiB[0],p.kenapa),z)}}
function pilihTopik(x,langsung){topik=x;terpilih=null;tampilPilih();sisiB.forEach(s=>{s.dari=s.t;s.ke=tB(s.k,s.D,x)});sisiB.kd=sisiB.k??x.kotak;sisiB.kk=x.kotak;sisiB.p=0;if(langsung||tenang||self.__uji)sisiB.p=1;majuB(0);kotor=true}
function majuB(dt){const Q=sisiB;Q.p=Math.min(1,Q.p+dt/1.1);const p=halus(Q.p);Q.k=Q.kd.map((a,i)=>a+(Q.kk[i]-a)*p);for(const s of Q){s.t=s.dari+(s.ke-s.dari)*p;if(!Q.satu)tata(s.o,s.Z,s.t,false)}if(Q.p>=1)Q.kd=Q.kk}
function sisiSiap(i){const s=sisiB[i];if(sisiB.satu){dandan(s.o,s.k);tata(s.o,s.Z,s.t,false)}return s}
const lebarB=()=>{const A=area();return A.l+A.w+(lebar()?14:0)};
function gambarB(){const W=innerWidth,H=innerHeight,R=area(),A=lebarB(),w=A/2,atas=R.t+4,bebas=Math.max(120,R.h-8),bawah=H-atas-bebas,tn=Math.tan(kamB.fov*Math.PI/360),[y0,y1,hw]=sisiB.k;
  const v=camera.position.clone().sub(kontrol.target),r=v.length()/jarak,d=(Math.max((y1-y0)*.5/tn/(bebas/H),hw/tn/(w*.96/H))+.16)*r;v.setLength(d);
  kamB.aspect=w/H;kamB.setViewOffset(w,H,0,(bawah-atas)/2,w,H);kamB.position.set(0,(y0+y1)/2,0).add(v);kamB.lookAt(0,(y0+y1)/2,0);kamB.updateProjectionMatrix();
  renderer.setViewport(0,0,W,H);renderer.setScissorTest(false);renderer.clear();renderer.setScissorTest(true);
  sisiB.forEach((_,i)=>{const s=sisiSiap(i);sisiB[1-i].o.g.visible=false;s.o.g.visible=true;renderer.setViewport(i*w,0,w,H);renderer.setScissor(i*w,0,w,H);bayang();renderer.render(scene,kamB)});
  renderer.setScissorTest(false);renderer.setViewport(0,0,W,H);for(const s of sisiB)s.o.g.visible=false;if(terpilih)letakTitik(kamB,terpilih.sisi*w,w)}

// ---- satu benda ----
/*SUSUN*/
async function bukaAlat(id){const ini=rute;hapusPilih();tuju=null;aturMode('alat');$('jr').textContent='Inventaris';kembaliKe('inventaris');$('tunggu').hidden=false;$('tg').removeAttribute('src');muatan('Memuat benda…');if(benda){benda.G.visible=false;benda=null}
  try{IV??=await ambil('inventaris.json');const a=IV.alat.find(x=>x.id===id);if(!a)return pergi('inventaris');alat=a;const o=await siapkan(a.zirah,ini);if(!o)return;for(const q in orang)(await orang[q]).g.visible=false;if(rute!==ini)return;org=o;kz=a.zirah;Z=ZIRAH[kz];D=dataZ(kz,o);daftarSumber=D.sumber;dandan(o,kz);
    for(const n in o.tulang)o.tulang[n].quaternion.set(0,0,0,1);o.g.updateMatrixWorld(true);benda=susun(o,a);benda.G.visible=true;bayang();$('tunggu').hidden=true;camera.position.setFromSphericalCoords(jarak,Math.PI/2-a.el,a.az).add(kontrol.target);kunciTulis='';ukur()}
  catch(e){delete orang[ZIRAH[alat?.zirah]?.dasar??alat?.zirah];if(rute===ini)gagal(e)}}
const geserAlat=d=>{const A=IV.alat.filter(a=>a.kat===alat.kat);pergi('benda/'+A[(A.indexOf(alat)+d+A.length)%A.length].id,true)};

// ==== lihat dari dalam ====
/*DALAM*/
async function bukaDalam(k){const ini=rute;hapusPilih();tuju=null;kz=k;if(!org)tunggu3D(k);aturMode('dalam');$('jr').textContent='Dari dalam helm';kembaliKe('zirah/'+k);
  try{const o=await siapkan(k,ini);if(!o)return;for(const q in orang)(await orang[q]).g.visible=false;if(rute!==ini)return;org=o;Z=ZIRAH[k];D=dataZ(k,o);if(!Z.dalam)return pergi('zirah/'+k);daftarSumber=D.sumber;t=13;dandan(o,'ksatria');tata(o,ZIRAH.ksatria,13,false);$('tunggu').hidden=true;await masuk();dandan(o,k)}
  catch(e){if(rute===ini)gagal(e)}}
function keluarDalam(){didalam=false;kontrol.enabled=true}

// ==== ukuran, gambar, rute ====
function ukur(){const w=innerWidth,h=innerHeight;if(!w||!h||mode==='layar')return;kotor=true;renderer.setSize(w,h,false);const pr=renderer.getPixelRatio();rt.forEach(r=>r.setSize(w*pr,h*pr));topengBaru=true;const A=area(),x=w/2-(A.l+A.w/2),y=h/2-(A.t+A.h/2);
  for(const k of [camera,mataK,mataR,mataT]){k.aspect=w/h;k.setViewOffset(w,h,x,y,w,h);k.updateProjectionMatrix()}
  if(mode==='tur'){const r=Math.min(A.w,A.h)*.96;$('bulat').style.cssText=`left:${A.l+A.w/2-r/2}px;top:${A.t+A.h/2-r/2}px;width:${r}px;height:${r}px`}
  if(mode==='banding'){const b=$('belah').style;b.left=b.top=0;b.width=lebarB()+'px';b.height=(lebar()||w>h?h:A.t+A.h+24)+'px'}
  if(!didalam&&org){if(mode==='tur')keHenti(henti,true);else terap()}}
camera.position.set(.42,.10,.95);addEventListener('resize',()=>{kunciTulis='';slotKe=-1;ukur()});new ResizeObserver(()=>ukur()).observe($('panggung'));
let lalu=0,akhir='';
function gambar(kini){const lama=Math.min(.45,(kini-lalu)/1000),dt=Math.min(.12,lama);lalu=kini;if(mode==='layar')return;
  if(didalam){const q=[yaw,pitch,tanpa,!!lawan].join();if(q===akhir&&!topengBaru)return;akhir=q;kepala.rotation.set(-pitch,yaw,0,'YXZ');gabung.material.uniforms.k.value=tanpa?1:0;renderer.toneMapping=THREE.NoToneMapping;
    if(topengBaru){topengBaru=false;[mataK,mataR].forEach((k,i)=>{renderer.setRenderTarget(rt[i]);renderer.render(topeng,k)})}
    renderer.setRenderTarget(rt[2]);renderer.render(lap,mataT);renderer.toneMapping=THREE.ACESFilmicToneMapping;renderer.setRenderTarget(null);renderer.render(sg,cg);return}
  if(!org){if(kotor){kotor=false;renderer.clear()}return}
  if(tuju!==null&&(mode==='pakai'||mode==='bongkar')){const s=tuju-t,l=(otomatis?dt:lama*laju)*(mode==='bongkar'?1.1:(Z.ks&&t>10.99&&t<12||Z===ZIRAH.mamluk&&t>8.99&&t<10||Z.lambat&&t>Z.lambat[0]&&t<Z.lambat[1])?.45:.9);if(Math.abs(s)<=l){const v=tuju;tuju=null;otomatis=false;kunciTulis='';setT(v)}else setT(t+Math.sign(s)*l)}
  if(mode==='banding'){if(!sisiB)return;let u=kontrol.update();if(sisiB.p<1){majuB(dt);u=true}if(u||kotor){kotor=false;gambarB()}return}
  if(mode==='pakai'){const z=zumT();if(z!==zum){const l=dt*1.5;zum=Math.abs(z-zum)<=l?z:zum+Math.sign(z-zum)*l;terap()}}
  if(mode==='tur'&&kam)majuKam(dt);
  if(kontrol.update()||kotor){kotor=false;renderer.render(scene,camera);if(mode==='pakai')letakLantai();if(terpilih)letakTitik(camera,0,innerWidth);else titikTur()}}
let rute='',sebelum='';const kembaliKe=r=>{$('kb').href='#'+r;$('kb').dataset.ke=r};
function pergi(r,ganti){if(r===rute)return;try{history[ganti?'replaceState':'pushState'](null,'','#'+r)}catch{}tampil(r)}
const LAMA={samurai:'zirah/samurai',mamluk:'zirah/mamluk',ksatria:'zirah/ksatria'};
function tampil(r){r=LAMA[r]??r;let [a,b]=r.split('/');if(!['peta','eropa','ordo-templar','susunan','tokoh','daftar','inventaris','bandingkan','zirah','bongkar','tur','dalam','benda'].includes(a)||['zirah','bongkar','tur','dalam'].includes(a)&&!ZIRAH[b]||a==='bongkar'&&ZIRAH[b].helm===false){a=r='peta'}
  sebelum=rute;rute=r;if(didalam)keluarDalam();kam=null;otomatis=false;const id={'ordo-templar':'ordo',inventaris:'rak'}[a]??a,tiga=['bandingkan','zirah','bongkar','tur','dalam','benda'].includes(a);
  for(const s of document.querySelectorAll('.layar'))s.hidden=s.id!==(tiga?'ruang':id);$('gl').hidden=!tiga;document.body.toggleAttribute('data-gl',tiga);document.body.dataset.layar=id;$('bawah').hidden=!['peta','daftar','rak','bandingkan'].includes(id);
  for(const n of document.querySelectorAll('nav a'))n.dataset.ke===({eropa:'peta','ordo-templar':'peta',susunan:'peta',tokoh:'peta',zirah:'peta',tur:'peta',bongkar:'peta',dalam:'peta',benda:'inventaris'}[a]??a)?n.setAttribute('aria-current','page'):n.removeAttribute('aria-current');
  if(a==='ordo-templar'){dariS=false;gambarOrdo()}if(a==='susunan')gambarSusunan();
  if(!tiga){hapusPilih();sembunyi();mode='layar';tuju=null;document.body.dataset.mode='layar';$('titik').hidden=$('lantai').hidden=$('belah').hidden=$('bulat').hidden=true}
  if(a==='peta')gambarPeta();if(a==='eropa')gambarEropa();if(a==='daftar')gambarDaftar();if(a==='inventaris')gambarRak();
  if(a==='zirah'){const m=tMau;tMau=null;bukaZirah(b,'pakai').then(()=>{if(m&&rute===r&&org){setT(m-1);menuju(m)}})}if(a==='bongkar')bukaZirah(b,'bongkar');if(a==='tur')bukaTur(b);if(a==='dalam')bukaDalam(b);if(a==='benda')bukaAlat(b);if(a==='bandingkan')banding()}
document.addEventListener('click',e=>{const a=e.target.closest('[data-ke]');if(!a||e.ctrlKey||e.metaKey||e.shiftKey)return;e.preventDefault();if(a.dataset.duo){duo=a.dataset.duo.split(',')}pergi(a.dataset.ke)});
const dariAlamat=()=>{const r=decodeURIComponent(location.hash.slice(1))||'peta';if(r!==rute)tampil(r)};addEventListener('popstate',dariAlamat);addEventListener('hashchange',dariAlamat);
pilihan($('zs'));
if(!self.__uji)renderer.setAnimationLoop(gambar);dariAlamat();situs().catch(()=>{});
/*UJI*/
