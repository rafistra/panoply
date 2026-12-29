import json,os,re
R='/home/claude/pb/';SZ=json.load(open(R+'ukuran.json'));INK,VER,BIR,VEL='#2b2018','#8f2718','#234e66','#e9d9b0'
GG="font-family: 'Grenze Gotisch', serif; font-weight: 500";PAKAI=set()
LAYAR={}   # nama -> (judul,w,h,isi)
def st(**k):return '; '.join(f"{a.replace('_','-')}: {b if isinstance(b,str) else str(b)+'px'}" for a,b in k.items())
def img(n,alt='',s='',h=None,w=None):
    a,b=SZ[n];PAKAI.add(n)
    if h and not w:w=round(a*h/b)
    if w and not h:h=round(b*w/a)
    return f'<img src="@@{n}" alt="{alt}" style="display: block; width: {w}px; height: {h}px; {s}">'
BAY='filter: drop-shadow(0 4px 4px rgba(30,20,10,.42))'
def h1(t,u=56,s=''):return f'<h1 style="margin: 0; {GG}; font-size: {u}px; line-height: .98; text-wrap: balance; {s}">{t}</h1>'
def h2(t,u=30,c=VER,s=''):return f'<h2 style="margin: 0; {GG}; font-size: {u}px; line-height: 1.05; color: {c}; text-wrap: balance; {s}">{t}</h2>'
def p(t,u=21,s=''):return f'<p style="margin: 0; font-size: {u}px; line-height: 1.36; {s}">{t}</p>'
def kol(isi,g=16,s=''):return f'<div style="display: flex; flex-direction: column; gap: {g}px; {s}">{isi}</div>'
def bar(isi,g=12,s=''):return f'<div style="display: flex; gap: {g}px; {s}">{isi}</div>'
def ab(x,y,w,isi,s='',h=None):return f'<div style="position: absolute; left: {x}px; top: {y}px; width: {w}px; {f"height: {h}px; " if h else ""}{s}">{isi}</div>'
def ke(n):return f'{n}.dc.html' if n!='#' else '#'
def tb(t,n='#',u=21,s='',kuat=True):
    g=f'background-color: {VER}; color: #fff6e0; font-weight: 600; border: 1.5px solid {VER}' if kuat else f'border: 1.5px solid {INK}; font-weight: 500'
    return f'<a href="{ke(n)}" style="box-sizing: border-box; padding: 13px 22px; text-align: center; font-size: {u}px; line-height: 1.15; {g}; {s}">{t}</a>'
def tl(t,n='#',u=20,s=''):return f'<a href="{ke(n)}" style="font-size: {u}px; color: {VER}; text-decoration: underline; text-underline-offset: 3px; {s}">{t}</a>'
def intan(k,b=1.):   # 3 = terbukti, 2 = ditafsirkan, 1 = perkiraan
    return f'<svg role="img" aria-label="Keyakinan {k} dari 3" width="{round(60*b)}" height="{round(18*b)}" viewBox="0 0 60 18" style="display: block; flex: none">'+''.join(f'<path d="M{10+20*i} 1l8 8-8 8-8-8z" fill="{VER if i<k else "none"}" stroke="{INK}" stroke-width="1.3"></path>' for i in range(3))+'</svg>'
YK={3:'Terbukti',2:'Ditafsirkan',1:'Perkiraan'}
def bukti(k,t,u=19,tautan='Lihat sumbernya',n='L-Sumber',garis=True):
    g=f'padding-top: 14px; border-top: 1.5px solid {INK}; ' if garis else ''
    return f'<div style="display: flex; gap: 14px; align-items: flex-start; {g}"><div style="padding-top: 4px; flex: none">{intan(k)}</div><p style="margin: 0; font-size: {u}px; line-height: 1.32"><strong style="font-weight: 600">{YK[k]}.</strong> {t}{" "+tl(tautan,n,u) if tautan else ""}</p></div>'
def huruf(c,u=104):return f'<svg role="img" aria-label="{c}" width="{u}" height="{u}" viewBox="0 0 104 104" style="flex: none; display: block"><rect x="1" y="1" width="102" height="102" fill="{VER}" stroke="{INK}" stroke-width="2"></rect><rect x="8" y="8" width="88" height="88" fill="{BIR}" stroke="#d6b765" stroke-width="2"></rect><path d="M16 88q10-16 0-30M88 16q-14 8-30 0" fill="none" stroke="#d6b765" stroke-width="2"></path><circle cx="16" cy="56" r="3" fill="#d6b765"></circle><circle cx="56" cy="15" r="3" fill="#d6b765"></circle><text x="52" y="82" text-anchor="middle" font-family="\'Grenze Gotisch\', serif" font-weight="600" font-size="90" fill="{VEL}">{c}</text></svg>'
def mistar(w,n,pos,warna=None,t=10):   # skala peta; pos 0..1
    s=w/n;r=''.join(f'<rect x="{i*s:.1f}" y="0" width="{s:.1f}" height="{t}" fill="{INK if i%2==0 else VEL}" stroke="{INK}" stroke-width="1.2"></rect>' for i in range(n))
    m=f'<svg aria-hidden="true" width="22" height="29" viewBox="0 0 26 34" style="position: absolute; left: {pos*w-11:.0f}px; top: -10px"><path d="M2 2h22v17L13 32 2 19z" fill="{VER}" stroke="{INK}" stroke-width="1.6"></path></svg>' if pos is not None else ''
    return f'<div style="position: relative; height: {t+4}px"><svg aria-hidden="true" width="{w}" height="{t+2}" viewBox="-1 -1 {w+0.5} {t+2}" style="display: block">{r}</svg>{m}</div>'
def label(n,k='',u=20,s='',uk=17):return f'<span class="kertas" style="display: flex; flex-direction: column; align-items: center; padding: 4px 11px 5px; background-color: {VEL}; border: 1px solid {INK}; box-shadow: 0 2px 4px rgba(43,32,24,.35); white-space: nowrap; {s}"><span style="font-weight: 600; font-size: {u}px; line-height: 1.1">{n}</span>'+(f'<span style="font-size: {uk}px; line-height: 1.12">{k}</span>' if k else '')+'</span>'
def plat(isi,s=''):return f'<div class="kertas" style="background-color: {VEL}; border: 1.5px solid {INK}; outline: 1px solid {INK}; outline-offset: 4px; box-sizing: border-box; {s}">{isi}</div>'
def ik(d,u=22,s=''):return f'<svg aria-hidden="true" width="{u}" height="{u}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round" style="flex: none; {s}"><path d="{d}"></path></svg>'
def segel(u=30):   # segel lilin: penanda zirah tokoh
    return f'<svg role="img" aria-label="Zirah tokoh" width="{u}" height="{u}" viewBox="0 0 40 40" style="display: block; flex: none"><path d="M20 1.500c4-.8 6.500 2 9.500 3.200 3.500 1.300 6 3 6.600 6.800.5 3 2.900 5.200 2.400 8.900-.4 3.400-1.600 5.500-2.600 8.600-1.200 3.700-4 5.300-7.200 6.600-2.900 1.200-5.200 3.200-9 2.900-3.600-.3-5.800-1.500-8.900-2.900-3.300-1.500-5.700-3.400-6.900-6.900-1-3-2.900-5.100-2.500-8.600.4-3.200 1-5.700 2.500-8.500C5.500 8.300 7.800 6.400 11 4.800c3-1.500 5.400-2.700 9-3.300z" fill="{VER}" stroke="#5c150b" stroke-width="1.4"></path><circle cx="20" cy="20" r="13" fill="none" stroke="#5c150b" stroke-width="1.4"></circle><circle cx="20" cy="16" r="4.600" fill="{VEL}"></circle><path d="M11.500 28.500c.6-5 4-7 8.500-7s7.900 2 8.500 7c-2.400 2-5.300 3-8.500 3s-6.100-1-8.500-3z" fill="{VEL}"></path></svg>'
def leg():return f'<div class="kertas" style="background-color: {VEL}; border: 1px solid {INK}; box-shadow: 0 2px 4px rgba(43,32,24,.35); padding: 6px 12px; display: flex; flex-direction: column; gap: 3px; font-size: 18px"><span>Helm pudar: dari masa lain</span><span style="display: flex; align-items: center; gap: 7px">{segel(20)}Zirah tokoh</span></div>'
KIRI,KANAN,CARI,BAWAH='M15 5l-7 7 7 7','M9 5l7 7-7 7','M10.500 4a6.500 6.500 0 100 13 6.500 6.500 0 000-13zM15.500 15.500L20 20','M5 9l7 7 7-7'
KDA=f'<svg aria-hidden="true" width="19" height="19" viewBox="0 0 24 24" fill="{INK}"><path d="M5 22c.3-5.600-.2-9.600 2.500-13.600L7.900 3l3 2.700c4.200.4 6.300 3.300 9.900 7.300 1.100 1.300.7 3-.8 3.500l-2.200.7-3.700-2.600c-1.300.9-.5 3.700 1.900 7.400z"></path></svg>'
NAV=[('Peta','Main','H-Peta','Peta'),('Pertanyaan','L-Pertanyaan','H-Pertanyaan','Tanya'),('Daftar isi','L-Daftar','H-Daftar','Daftar'),('Bandingkan','L-Bandingkan','H-Bandingkan','Banding'),('Lampiran benda','L-Lampiran','H-Lampiran','Benda')]
def kepalaL(a,latar=False):
    L=''.join(f'<a href="{ke(l)}" style="padding: 8px 0; border-bottom: 2px solid {VER if i==a else "transparent"}">{t}</a>' for i,(t,l,_,_) in enumerate(NAV))
    return f'<div {"class=kertas " if latar else ""}style="position: absolute; left: 0; right: 0; top: 0; height: 72px; box-sizing: border-box; padding: 0 40px; {f"background-color: {VEL}; " if latar else ""}border-bottom: 1.5px solid {INK}; display: flex; align-items: center; justify-content: space-between"><a href="Main.dc.html" style="{GG}; font-weight: 600; font-size: 36px; line-height: 1">Panoply</a><div style="display: flex; align-items: center; gap: 30px; font-size: 20px; font-weight: 500">{L}<a href="#" aria-label="Ganti ke bahasa Inggris" style="padding: 8px 12px; border: 1px solid {INK}">EN</a></div></div>'.replace('class=kertas ','class="kertas" ')
BAB=[('Siapa dia','Siapa'),('Memakai zirahnya','Pakai'),('Bertempur','Tempur'),('Dari mana kita tahu','Sumber')]
def tabL(a,bab=None,y=100):
    r=''
    for i,(t,n) in enumerate(bab or BAB):
        on=i==a;r+=f'<a href="{ke("L-"+n) if n!="#" else "#"}" {"" if on else "class=!kertas! "}style="padding: 13px 18px; border: 1.5px solid {INK}; border-right: 0; margin-left: {0 if on else 22}px; {f"background-color: {BIR}; color: #fff6e0" if on else "background-blend-mode: multiply; background-color: #f1deb4"}">{t}</a>'.replace('!','"')
    return f'<div style="position: absolute; right: 0; top: {y}px; width: 204px; display: flex; flex-direction: column; gap: 10px; font-size: 20px; line-height: 1.2; font-weight: 500">{r}</div>'
def halL(nama,judul,a,isi,lusuh='worn_book',latar=None,depan=''):
    PAKAI.update({lusuh,'paper'});l=f'<img src="@@{lusuh}" alt="" style="position: absolute; left: 0; top: 0; width: 1280px; height: 800px; pointer-events: none">'
    if latar:PAKAI.add(latar);b=f'<img src="@@{latar}" alt="" style="position: absolute; left: 0; top: 0; width: 1280px; height: 800px">'
    else:b=''
    LAYAR[nama]=(judul,1280,800,f'<div class="kertas" style="position: relative; width: 1280px; height: 800px; box-sizing: border-box; overflow: hidden; background-color: {VEL}; color: {INK}; font-family: Grenze, serif">\n{b}{kepalaL(a,bool(latar))}\n{isi if latar else ""}{l}\n{depan if latar else isi}\n</div>')
def bingkai(n,x,y,w,h,fig,s=''):   # fig: (gambar, tinggi, x-tengah, bawah, alt)
    PAKAI.add(n);r=f'<img src="@@{n}" alt="" style="position: absolute; left: 0; top: 0; width: {w}px; height: {h}px">'
    for q in fig:
        g,t,cx,by,alt=q;a,b=SZ[g];lw=round(a*t/b);r+=f'<img src="@@{g}" alt="{alt}" style="position: absolute; left: {round(cx-lw/2)}px; top: {by-t}px; width: {lw}px; height: {t}px; {BAY}">';PAKAI.add(g)
    return f'<div style="position: absolute; left: {x}px; top: {y}px; width: {w}px; height: {h}px; overflow: hidden; {s}">{r}</div>'
# ---- HP
def navH(a):return f'<div class="kertas" style="position: absolute; left: 0; right: 0; bottom: 0; height: 60px; background-color: {VEL}; border-top: 1.5px solid {INK}; display: grid; grid-template-columns: repeat(5, minmax(0, 1fr)); font-size: 17px; font-weight: 500; text-align: center">'+''.join(f'<a href="{ke(h)}" style="padding: 19px 0; {f"background-color: {BIR}; color: #fff6e0" if i==a else ""}">{t}</a>' for i,(_,_,h,t) in enumerate(NAV))+'</div>'
def babH(a,bab=None):
    B=bab or BAB;s=lambda i,d,t:f'<a href="{ke("H-"+B[i][1]) if B[i][1]!="#" else "#"}" aria-label="{t}: {B[i][0]}" style="width: 60px; flex: none; display: flex; align-items: center; justify-content: center; border-{"right" if d==KIRI else "left"}: 1.5px solid {INK}">{ik(d)}</a>' if 0<=i<len(B) else f'<span style="width: 60px; flex: none"></span>'
    return f'<div class="kertas" style="position: absolute; left: 0; right: 0; bottom: 0; height: 60px; background-color: {VEL}; border-top: 1.5px solid {INK}; display: flex">{s(a-1,KIRI,"Bab sebelumnya")}<a href="#" style="flex: 1; display: flex; align-items: center; justify-content: center; gap: 8px; background-color: {BIR}; color: #fff6e0"><span style="display: flex; flex-direction: column; align-items: center"><span style="font-size: 19px; font-weight: 600; line-height: 1.1">{B[a][0]}</span><span style="font-size: 16px; line-height: 1.15">Bab {a+1} dari {len(B)}</span></span>{ik(BAWAH,18)}</a>{s(a+1,KANAN,"Bab berikutnya")}</div>'
def halH(nama,judul,isi,kaki,atas='',belakang=''):
    PAKAI.update({'worn_book_mobile','paper'});LAYAR[nama]=(judul,390,844,f'<div class="kertas" style="position: relative; width: 390px; height: 844px; box-sizing: border-box; overflow: hidden; background-color: {VEL}; color: {INK}; font-family: Grenze, serif">\n{belakang}<img src="@@worn_book_mobile" alt="" style="position: absolute; left: 0; top: 0; width: 390px; height: 844px; pointer-events: none">\n{atas}\n{isi}\n{kaki}\n</div>')
def atasH(t,kembali='#',kanan='',garis=True):return f'<div style="position: absolute; left: 0; right: 0; top: 0; height: 60px; box-sizing: border-box; padding: 0 20px 0 6px; display: flex; align-items: center; justify-content: space-between; {f"border-bottom: 1.5px solid {INK}" if garis else ""}"><a href="{ke(kembali)}" style="display: flex; align-items: center; gap: 4px; height: 44px; font-size: 21px; font-weight: 500"><span style="width: 44px; height: 44px; display: flex; align-items: center; justify-content: center">{ik(KIRI)}</span>{t}</a>{kanan}</div>'
def pilih(t):return f'<a href="#" style="display: flex; align-items: center; gap: 6px; height: 42px; box-sizing: border-box; padding: 0 12px; border: 1.5px solid {INK}; font-size: 19px; font-weight: 500">{t}{ik(BAWAH,16)}</a>'
CARIH=f'<a href="H-Daftar.dc.html" aria-label="Cari" style="width: 44px; height: 44px; box-sizing: border-box; display: flex; align-items: center; justify-content: center; border: 1px solid {INK}">{ik(CARI,20)}</a>'
ENH=f'<a href="#" aria-label="Ganti ke bahasa Inggris" style="width: 44px; height: 44px; box-sizing: border-box; display: flex; align-items: center; justify-content: center; border: 1px solid {INK}; font-size: 18px; font-weight: 500">EN</a>'
def merekH(latar=True):return f'<div {"class=!kertas! " if latar else ""}style="position: absolute; left: 0; right: 0; top: 0; height: 64px; box-sizing: border-box; padding: 0 20px; background-color: {VEL if latar else "transparent"}; border-bottom: 1.5px solid {INK}; display: flex; align-items: center; justify-content: space-between"><a href="H-Peta.dc.html" style="{GG}; font-weight: 600; font-size: 31px; line-height: 1">Panoply</a><div style="display: flex; gap: 8px">{ENH}{CARIH}</div></div>'.replace('!','"')
