R='/home/claude/rd/b/'
def kisi(w,h,id):return f'<svg aria-hidden="true" width="{w}" height="{h}" viewBox="0 0 {w} {h}" style="position: absolute; left: 0; top: 0"><defs><pattern id="{id}" width="80" height="80" patternUnits="userSpaceOnUse"><path d="M16 0V80M32 0V80M48 0V80M64 0V80M0 16H80M0 32H80M0 48H80M0 64H80" stroke="#dbe7ea" stroke-width="1"></path><path d="M0 0H80M0 0V80" stroke="#bfd3da" stroke-width="1.2"></path></pattern></defs><rect width="{w}" height="{h}" fill="url(#{id})"></rect></svg>'
def nav(a0):return '<div style="display: flex; align-items: center; gap: 30px; font-size: 17px; font-weight: 500">'+''.join(f'<a href="#" style="padding: 10px 0{"; border-bottom: 3px solid #b52c18" if a==a0 else ""}">{a}</a>' for a in('Garis waktu','Peta','Bandingkan','Kotak temuan'))+'<a href="#" style="padding: 9px 12px; border: 1.5px solid #1c2a35">EN</a></div>'
kepala=lambda a:f'<div style="position: absolute; left: 0; right: 0; top: 0; height: 72px; box-sizing: border-box; padding: 0 40px; background-color: #fbfcf8; border-bottom: 2px solid #1c2a35; display: flex; align-items: center; justify-content: space-between"><a href="C-Beranda.dc.html" style="font-size: 27px; font-weight: 700; letter-spacing: -0.02em">Panoply</a>{nav(a)}</div>'
# barisan: tinggi manekin 1,75 m = 4 px per cm (dari garis tanah)
H=lambda px,tot:px
L=[('figure_norman','Norman','1050',1.0),('figure_templar1170','Templar','1170',1.0),('figure_richard','Richard I','1200',1.0),('figure_templar','Templar','1250',1.0),('figure_mongol','Mongol','1300',1.0),('figure_samurai','Samurai','1300',1.0),('figure_majapahit','Majapahit','1350',1.0),('figure_milan','Milan','1450',1.0),('figure_masamune','Masamune','1600',1.0)]
# tinggi gambar asli (piksel pada kamera 2,5 m / 1100 px) supaya semua sejajar skalanya
T=dict(figure_norman=927,figure_templar1170=983,figure_richard=917,figure_templar=909,figure_mongol=908,figure_samurai=986,figure_majapahit=814,figure_milan=913,figure_masamune=934)
W=dict(figure_norman=488,figure_templar1170=399,figure_richard=471,figure_templar=465,figure_mongol=393,figure_samurai=504,figure_majapahit=393,figure_milan=395,figure_masamune=415)
cm=1.62 # px per cm
s=2.5/1100*100*cm
tanah=606;x0=92;lebar=(1240-x0)/len(L);o=''
for i,(n,a,t,_) in enumerate(L):
    h=T[n]*s;w=W[n]*s;cx=x0+lebar*(i+.5);p=n=='figure_templar'
    o+=f'<a href="C-Zirah.dc.html" style="position: absolute; left: {cx-w/2:.0f}px; top: {tanah-h:.0f}px; width: {w:.0f}px; height: {h:.0f}px"><img src="@@{n}" alt="{a}, sekitar {t}" style="width: {w:.0f}px; height: {h:.0f}px"></a><div style="position: absolute; left: {cx-lebar/2:.0f}px; top: {tanah+14}px; width: {lebar:.0f}px; text-align: center; font-size: 17px; line-height: 1.25"><div style="font-weight: 700{"; color: #b52c18" if p else ""}">{t}</div><div style="font-weight: 500">{a}</div></div>'
ukur=''.join(f'<path d="M64 {tanah-c*cm:.1f}H{76 if c%50==0 else 70}" stroke="#1c2a35" stroke-width="{2 if c%50==0 else 1.2}"></path>'+(f'<text x="56" y="{tanah-c*cm+5:.1f}" text-anchor="end" font-family="\'Familjen Grotesk\', sans-serif" font-size="15" font-weight="500" fill="#1c2a35">{c}</text>' if c%50==0 else '') for c in range(0,201,10))
cx=x0+lebar*3.5
open(R+'C-Beranda.html','w').write(f'''Buku lapangan, beranda
1280x800
<div style="position: relative; width: 1280px; height: 800px; box-sizing: border-box; overflow: hidden; background-color: #fbfcf8; color: #1c2a35; font-family: 'Familjen Grotesk', sans-serif">
{kisi(1280,800,'kisi1')}
{kepala('Garis waktu')}
<h1 style="position: absolute; left: 40px; top: 100px; width: 640px; margin: 0; font-weight: 700; font-size: 50px; line-height: 1.02; letter-spacing: -0.03em">Lima abad zirah, digambar dengan skala yang sama</h1>
<p style="position: absolute; right: 40px; top: 108px; width: 300px; margin: 0; font-family: 'Shantell Sans', cursive; font-size: 18px; line-height: 1.4; color: #1f5795">Di sini pelat baja sudah menggantikan rantai di hampir seluruh badan.</p>
<svg aria-hidden="true" width="1280" height="800" viewBox="0 0 1280 800" style="position: absolute; left: 0; top: 0"><path d="M70 {tanah-200*cm:.0f}V{tanah}" stroke="#1c2a35" stroke-width="2"></path>{ukur}<path d="M40 {tanah}H1240" stroke="#1c2a35" stroke-width="2.5"></path><text x="40" y="{tanah-200*cm-14:.0f}" font-family="'Familjen Grotesk', sans-serif" font-size="15" font-weight="500" fill="#1c2a35">cm</text><rect x="{cx-lebar/2+3:.0f}" y="{tanah-218*cm:.0f}" width="{lebar-6:.0f}" height="{218*cm+62:.0f}" fill="none" stroke="#b52c18" stroke-width="2.5" stroke-dasharray="9 6"></rect><path d="M1086 166C1092 206 1080 250 1058 288M1058 288l0-16M1058 288l13-10" fill="none" stroke="#1f5795" stroke-width="2.2" stroke-linecap="round"></path></svg>
{o}
<div style="position: absolute; left: 40px; right: 40px; bottom: 28px; box-sizing: border-box; padding: 16px 20px; background-color: #ffffff; border: 2px solid #1c2a35; display: flex; align-items: center; justify-content: space-between; gap: 32px">
<div style="display: flex; flex-direction: column; gap: 2px"><div style="font-size: 23px; font-weight: 700; letter-spacing: -0.01em">Kenapa Templar 1250 memakai dua helm?</div><div style="font-size: 17px">Helm besarnya dilepas saat perlu bernapas dan melihat. Di bawahnya masih ada topi baja kecil.</div></div>
<a href="C-Zirah.dc.html" style="flex: none; padding: 16px 24px; background-color: #b52c18; color: #ffffff; font-size: 18px; font-weight: 600">Bongkar lapisannya</a>
</div>
</div>
''')
lap=['Celana rantai dan lutut','Gambeson','Baju rantai','Sarung tangan rantai','Topi kain','Topi baja kecil','Tudung rantai','Baju luar dan sabuk','Pedang di pinggang','Helm tertutup','Pedang dicabut','Perisai']
def strata(w,hb,id):
    P=f'<defs><pattern id="{id}r" width="8" height="8" patternUnits="userSpaceOnUse"><circle cx="4" cy="4" r="2.6" fill="none" stroke="#1c2a35" stroke-width="1"></circle></pattern><pattern id="{id}g" width="7" height="10" patternUnits="userSpaceOnUse"><path d="M3.5 0V10" stroke="#1c2a35" stroke-width="1"></path></pattern><pattern id="{id}b" width="6" height="6" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><path d="M3 0V6" stroke="#1c2a35" stroke-width="1.2"></path></pattern><pattern id="{id}k" width="6" height="6" patternUnits="userSpaceOnUse"><circle cx="3" cy="3" r=".9" fill="#1c2a35"></circle></pattern></defs>'
    j='rgrrgbrkbbbk';o=P
    for i in range(12):
        y=(11-i)*hb;q=j[i];a=i<7;c=i==7
        o+=f'<rect x="1" y="{y+1}" width="{w-2}" height="{hb}" fill="{"#b52c18" if c else "#ffffff"}"></rect>'+('' if c else f'<rect x="1" y="{y+1}" width="{w-2}" height="{hb}" fill="url(#{id}{q})" opacity="{1 if a else .22}"></rect>')+f'<rect x="1" y="{y+1}" width="{w-2}" height="{hb}" fill="none" stroke="#1c2a35" stroke-width="1.6"></rect>'
    return f'<svg aria-hidden="true" width="{w}" height="{12*hb+2}" viewBox="0 0 {w} {12*hb+2}" style="flex: none; display: block">{o}</svg>'
hb=38
# gambar depan: 1374 px = 178,6 cm
px=600/178.6;tx=520;ty=112;tw=round(600*521/1300)
def tj(x1,y1,x2,y2):return f'<path d="M{x1} {y1}H{x2}" stroke="#1c2a35" stroke-width="1.6"></path><circle cx="{x1}" cy="{y1}" r="4" fill="#b52c18"></circle>'
def tk(x,y,j,t,kanan=True):return f'<div style="position: absolute; {"left" if kanan else "right"}: {x}px; top: {y}px; width: 132px; font-size: 16px; line-height: 1.25; text-align: {"left" if kanan else "right"}"><div style="font-weight: 700">{j}</div><div>{t}</div></div>'
open(R+'C-Zirah.html','w').write(f'''Buku lapangan, layar zirah
1280x800
<div style="position: relative; width: 1280px; height: 800px; box-sizing: border-box; overflow: hidden; background-color: #fbfcf8; color: #1c2a35; font-family: 'Familjen Grotesk', sans-serif">
{kisi(1280,800,'kisi2')}
{kepala('Garis waktu')}
<div style="position: absolute; left: 40px; top: 96px; display: flex; flex-direction: column; gap: 16px">
<div style="display: flex; flex-direction: column; gap: 4px"><h1 style="margin: 0; font-size: 32px; font-weight: 700; letter-spacing: -0.02em; line-height: 1.1">Ksatria Templar</h1>
<div style="display: flex; gap: 6px; font-size: 17px; font-weight: 500"><a href="#" style="padding: 9px 12px; background-color: #fbfcf8; border: 1.5px solid #1c2a35">1170</a><a href="#" style="padding: 9px 12px; border: 1.5px solid #1c2a35; background-color: #1c2a35; color: #ffffff">1250</a><a href="#" style="padding: 9px 12px; background-color: #fbfcf8; border: 1.5px solid #1c2a35">1300</a></div></div>
<div style="display: flex; gap: 12px">{strata(92,hb,'s')}<div style="display: flex; flex-direction: column; font-size: 16px; padding-top: 1px">{''.join(f'<a href="#" style="height: {hb}px; display: flex; align-items: center{"; font-weight: 700; color: #b52c18" if i==7 else "; color: #56646f" if i>7 else ""}">{i+1}. {lap[i]}</a>' for i in range(11,-1,-1))}</div></div>
<div style="font-family: 'Shantell Sans', cursive; font-size: 17px; line-height: 1.35; color: #1f5795; width: 290px">Dibaca dari bawah, seperti lapisan tanah.</div>
</div>
<img src="@@t_depan" alt="Templar tampak depan pada lapisan 8, baju luar putih dan sabuk" style="position: absolute; left: {tx}px; top: {ty}px; width: {tw}px; height: 600px">
<svg aria-hidden="true" width="1280" height="800" viewBox="0 0 1280 800" style="position: absolute; left: 0; top: 0">{tj(650,285,790,285)}{tj(642,346,790,346)}{tj(690,500,790,500)}<path d="M{tx-26} {ty}V{ty+600}M{tx-33} {ty}h14M{tx-33} {ty+600}h14" stroke="#1f5795" stroke-width="1.8"></path><path d="M440 {ty+600}H800" stroke="#1c2a35" stroke-width="2.5"></path></svg>
<div style="position: absolute; left: {tx-104}px; top: 398px; width: 70px; text-align: right; font-size: 16px; font-weight: 500; color: #1f5795">179 cm</div>
{tk(798,262,'Salib merah','Letaknya perkiraan')}{tk(798,334,'Sabuk','')}{tk(798,478,'Baju luar','Tanpa lengan')}
<div style="position: absolute; left: 440px; top: {ty+612}px; display: flex; gap: 10px">
<a href="#" style="padding: 13px 18px; background-color: #fbfcf8; border: 2px solid #1c2a35; font-size: 17px; font-weight: 600">Lepas</a>
<a href="#" style="padding: 13px 22px; border: 2px solid #b52c18; background-color: #b52c18; color: #ffffff; font-size: 17px; font-weight: 600">Pasang pedang</a>
</div>
<div style="position: absolute; right: 40px; top: 96px; width: 300px; display: flex; flex-direction: column; gap: 16px">
<div style="background-color: #ffffff; border: 2px solid #1c2a35; padding: 20px 22px 22px; display: flex; flex-direction: column; gap: 12px">
<h2 style="margin: 0; font-size: 27px; line-height: 1.08; font-weight: 700; letter-spacing: -0.02em">Baju luar dan sabuk</h2>
<p style="margin: 0; font-size: 17px; line-height: 1.42">Kain putih tanpa lengan di luar rantai, dengan salib merah di dada.</p>
<h3 style="margin: 4px 0 0; font-size: 19px; line-height: 1.2; font-weight: 700; color: #b52c18">Kenapa baru ada sekitar 1240?</h3>
<p style="margin: 0; font-size: 17px; line-height: 1.42">Sebelumnya mereka memakai jubah biara berlengan. Jubah itu menghambat gerak lengan, jadi paus mengizinkan baju luar yang lebar.</p>
</div>
<div style="background-color: #ffffff; border: 2px solid #1c2a35; padding: 16px 22px 18px; display: flex; flex-direction: column; gap: 10px">
<div style="display: flex; align-items: center; justify-content: space-between; font-size: 17px; font-weight: 700"><span>Ditafsirkan</span><svg role="img" aria-label="Tingkat bukti 2 dari 3" width="66" height="16" viewBox="0 0 66 16"><rect x="1" y="1" width="18" height="14" fill="#1c2a35" stroke="#1c2a35" stroke-width="1.6"></rect><rect x="24" y="1" width="18" height="14" fill="#1c2a35" stroke="#1c2a35" stroke-width="1.6"></rect><rect x="47" y="1" width="18" height="14" fill="none" stroke="#1c2a35" stroke-width="1.6"></rect></svg></div>
<p style="margin: 0; font-size: 16px; line-height: 1.42">Izin paus tahun 1240 masih ada. Letak dan besar salibnya tafsiran dari gambar sezaman. <a href="#" style="color: #1f5795; text-decoration: underline; text-underline-offset: 3px">Lihat sumbernya</a></p>
</div>
<div style="display: flex; flex-wrap: wrap; gap: 8px; font-size: 16px; font-weight: 500">{''.join(f'<a href="#" style="padding: 11px 13px; background-color: #fbfcf8; border: 1.5px solid #1c2a35">{b}</a>' for b in('Siapa dia','Tiap bagian','Bertempur','Kuda perang'))}</div>
</div>
</div>
''')
M=[x for x in L if x[0] in('figure_norman','figure_templar','figure_milan')]
cm2=1.72;s2=2.5/1100*100*cm2;tn=560;o=''
for i,(n,a,t,_) in enumerate(M):
    h=T[n]*s2;w=W[n]*s2;c=56+ (390-56)/3*(i+.5);o+=f'<a href="C-Zirah-HP.dc.html" style="position: absolute; left: {c-w/2:.0f}px; top: {tn-h:.0f}px; width: {w:.0f}px; height: {h:.0f}px"><img src="@@{n}" alt="{a}, sekitar {t}" style="width: {w:.0f}px; height: {h:.0f}px"></a><div style="position: absolute; left: {c-55:.0f}px; top: {tn+10}px; width: 110px; text-align: center; font-size: 17px; line-height: 1.2"><div style="font-weight: 700{"; color: #b52c18" if n=="figure_templar" else ""}">{t}</div><div style="font-weight: 500">{a}</div></div>'
uk=''.join(f'<path d="M44 {tn-c*cm2:.1f}H{56 if c%50==0 else 50}" stroke="#1c2a35" stroke-width="{2 if c%50==0 else 1.2}"></path>'+(f'<text x="38" y="{tn-c*cm2+5:.1f}" text-anchor="end" font-family="\'Familjen Grotesk\', sans-serif" font-size="14" font-weight="500" fill="#1c2a35">{c}</text>' if c%50==0 else '') for c in range(0,201,10))
ikon=lambda d:f'<svg aria-hidden="true" width="22" height="22" viewBox="0 0 22 22" fill="none" stroke="currentColor" stroke-width="1.7">{d}</svg>'
bawah='<div style="position: absolute; left: 0; right: 0; bottom: 0; height: 66px; background-color: #ffffff; border-top: 2px solid #1c2a35; display: grid; grid-template-columns: repeat(4, minmax(0, 1fr)); font-size: 14px; font-weight: 500">'+''.join(f'<a href="#" style="display: flex; flex-direction: column; align-items: center; justify-content: center; gap: 4px{"; color: #b52c18" if i==0 else ""}">{ikon(d)}{b}</a>' for i,(b,d) in enumerate([('Waktu','<path d="M2 11h18M6 7v8M11 5v12M16 7v8"></path>'),('Peta','<path d="M2 5l6-2 6 2 6-2v14l-6 2-6-2-6 2zM8 3v14M14 5v14"></path>'),('Banding','<path d="M3 4h6v14H3zM13 4h6v14h-6z"></path>'),('Temuan','<path d="M3 7h16v12H3zM6 3h10l3 4H3z"></path>')]))+'</div>'
open(R+'C-Beranda-HP.html','w').write(f'''Buku lapangan, beranda HP
390x844
<div style="position: relative; width: 390px; height: 844px; box-sizing: border-box; overflow: hidden; background-color: #fbfcf8; color: #1c2a35; font-family: 'Familjen Grotesk', sans-serif">
{kisi(390,844,'kisi3')}
<div style="position: absolute; left: 20px; right: 20px; top: 12px; display: flex; align-items: center; justify-content: space-between"><a href="#" style="font-size: 25px; font-weight: 700; letter-spacing: -0.02em">Panoply</a><a href="#" style="width: 44px; height: 44px; box-sizing: border-box; display: flex; align-items: center; justify-content: center; background-color: #ffffff; border: 1.5px solid #1c2a35; font-size: 16px; font-weight: 600">EN</a></div>
<h1 style="position: absolute; left: 20px; top: 74px; width: 350px; margin: 0; font-size: 32px; line-height: 1.04; font-weight: 700; letter-spacing: -0.03em">Lima abad zirah, digambar dengan skala yang sama</h1>
<svg aria-hidden="true" width="390" height="844" viewBox="0 0 390 844" style="position: absolute; left: 0; top: 0"><path d="M50 {tn-200*cm2:.0f}V{tn}" stroke="#1c2a35" stroke-width="2"></path>{uk}<path d="M20 {tn}H390" stroke="#1c2a35" stroke-width="2.5"></path><rect x="170" y="{tn-216*cm2:.0f}" width="107" height="{216*cm2+58:.0f}" fill="none" stroke="#b52c18" stroke-width="2.5" stroke-dasharray="8 6"></rect></svg>
{o}
<div style="position: absolute; left: 20px; right: 20px; bottom: 82px; box-sizing: border-box; padding: 14px 16px 16px; background-color: #ffffff; border: 2px solid #1c2a35; display: flex; flex-direction: column; gap: 12px"><div style="font-size: 20px; line-height: 1.15; font-weight: 700; letter-spacing: -0.01em">Kenapa Templar 1250 memakai dua helm?</div><a href="C-Zirah-HP.dc.html" style="padding: 14px; text-align: center; background-color: #b52c18; color: #ffffff; font-size: 17px; font-weight: 600">Bongkar lapisannya</a></div>
{bawah}
</div>
''')
open(R+'C-Zirah-HP.html','w').write(f'''Buku lapangan, layar zirah HP
390x844
<div style="position: relative; width: 390px; height: 844px; box-sizing: border-box; overflow: hidden; background-color: #fbfcf8; color: #1c2a35; font-family: 'Familjen Grotesk', sans-serif">
{kisi(390,844,'kisi4')}
<div style="position: absolute; left: 8px; right: 20px; top: 10px; display: flex; align-items: center; justify-content: space-between"><div style="display: flex; align-items: center"><button aria-label="Kembali" style="width: 44px; height: 44px; padding: 0; background: none; border: 0; color: #1c2a35">{ikon('<path d="M14 4l-7 7 7 7"></path>')}</button><span style="font-size: 21px; font-weight: 700; letter-spacing: -0.02em">Ksatria Templar</span></div><button style="height: 44px; padding: 0 14px; background-color: #1c2a35; border: 0; color: #ffffff; font-family: 'Familjen Grotesk', sans-serif; font-size: 17px; font-weight: 600">1250</button></div>
<div style="position: absolute; left: 20px; top: 76px">{strata(54,32,'h')}</div>
<img src="@@t_depan" alt="Templar tampak depan pada lapisan 8" style="position: absolute; left: 142px; top: 70px; width: 156px; height: 390px">
<svg aria-hidden="true" width="390" height="844" viewBox="0 0 390 844" style="position: absolute; left: 0; top: 0"><path d="M74 {76+32*4.5:.0f}H196" stroke="#b52c18" stroke-width="2"></path><circle cx="198" cy="{76+32*4.5:.0f}" r="4.5" fill="#b52c18"></circle><path d="M100 460H370" stroke="#1c2a35" stroke-width="2.5"></path><path d="M322 70V460M315 70h14M315 460h14" stroke="#1f5795" stroke-width="1.8"></path></svg>
<div style="position: absolute; left: 331px; top: 252px; width: 50px; font-size: 15px; line-height: 1.15; font-weight: 500; color: #1f5795">179 cm</div>
<div style="position: absolute; left: 20px; right: 20px; top: 482px; box-sizing: border-box; padding: 16px 18px 18px; background-color: #ffffff; border: 2px solid #1c2a35; display: flex; flex-direction: column; gap: 9px">
<h1 style="margin: 0; font-size: 25px; line-height: 1.05; font-weight: 700; letter-spacing: -0.02em">8. Baju luar dan sabuk</h1>
<h2 style="margin: 0; font-size: 18px; line-height: 1.2; font-weight: 700; color: #b52c18">Kenapa baru ada sekitar 1240?</h2>
<p style="margin: 0; font-size: 16px; line-height: 1.4">Jubah biara berlengan menghambat gerak lengan, jadi paus mengizinkan baju luar yang lebar.</p>
<div style="display: flex; align-items: center; justify-content: space-between; font-size: 16px"><span style="display: flex; align-items: center; gap: 10px; font-weight: 700"><svg aria-hidden="true" width="50" height="12" viewBox="0 0 50 12"><rect x="1" y="1" width="13" height="10" fill="#1c2a35" stroke="#1c2a35" stroke-width="1.5"></rect><rect x="18" y="1" width="13" height="10" fill="#1c2a35" stroke="#1c2a35" stroke-width="1.5"></rect><rect x="35" y="1" width="13" height="10" fill="none" stroke="#1c2a35" stroke-width="1.5"></rect></svg>Ditafsirkan</span><a href="#" style="padding: 8px 0; color: #1f5795; text-decoration: underline; text-underline-offset: 3px">Lihat sumbernya</a></div>
<div style="display: flex; gap: 10px"><a href="#" style="padding: 13px 16px; border: 2px solid #1c2a35; font-size: 17px; font-weight: 600">Lepas</a><a href="#" style="flex: 1; padding: 15px; text-align: center; background-color: #b52c18; color: #ffffff; font-size: 17px; font-weight: 600">Pasang pedang</a></div>
</div>
<div style="position: absolute; left: 0; right: 0; bottom: 0; height: 56px; background-color: #ffffff; border-top: 2px solid #1c2a35; padding-left: 8px; display: flex; overflow: hidden; white-space: nowrap; font-size: 16px; font-weight: 600"><a href="#" style="padding: 17px 12px">Siapa dia</a><a href="#" style="padding: 17px 12px; background-color: #1c2a35; color: #ffffff">Memakai</a><a href="#" style="padding: 17px 12px">Bagian</a><a href="#" style="padding: 17px 12px">Bertempur</a><a href="#" style="padding: 17px 12px">Kuda perang</a></div>
</div>
''')
