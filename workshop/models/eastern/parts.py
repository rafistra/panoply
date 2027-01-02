"""Data halaman "Urai bagian" (exploded.json): tiap benda dipisah menurut bahannya. Nama dan teks tiap bahan ditulis sekali di sini."""
import re
N=dict(
 sol='Sol|Sole|Kulit yang lebih tebal di telapak kaki.|Thicker leather under the foot.',
 tepi_sepatu='Pinggiran kulit|Leather edging|Pinggiran yang dijahit supaya tepinya tidak melar.|A sewn edge that keeps the opening from stretching.',
 tali_kulit='Tali kulit|Leather straps|Tali yang menahan bagian ini di tempatnya. Letaknya perkiraan.|Straps that hold this piece in place. Their position is an estimate.',
 tali_zirah='Tali pengikat|Lacing|Tali kulit yang mengikat lempeng satu sama lain.|Leather laces that tie the plates to one another.',
 tali_busur='Tali busur|Bowstring|Dipasang hanya saat busur dipakai supaya lengannya tidak lemah.|Fitted only when the bow is in use, so the limbs stay strong.',
 tali_pegangan='Tali dan pegangan|Straps and grip|Di sisi dalam, untuk lengan dan genggaman. Susunannya perkiraan.|On the inside, for the arm and the hand. The arrangement is an estimate.',
 tepi_perisai='Tepi perisai|Shield rim|Kulit yang melindungi pinggir papan dari belahan.|Leather that keeps the edge of the board from splitting.',
 papan='Papan|Board|Badan perisai. Tebalnya perkiraan.|The body of the shield. Its thickness is an estimate.',
 muka='Muka perisai|Shield face|Sisi luar yang dicat.|The painted outer side.', cat_perisai='muka',
 anyam='Anyaman berwarna|Coloured weave|Benang berwarna yang melilit lingkaran batang lentur.|Coloured thread wound over rings of flexible rods.',
 gagang='Gagang|Grip|Bagian yang digenggam. Bahan pembungkusnya perkiraan.|The part held in the hand. Its wrapping is an estimate.',
 kulit_sarung='Sarung|Scabbard|Kayu tipis berlapis kulit.|Thin wood covered with leather.',
 kulit_sabuk='Sabuk kulit|Leather belt|Kulit yang dipotong memanjang, dengan ujung yang dibiarkan menjuntai.|A long strip of leather with its end left hanging.',
 kulit_alas='Alas kulit|Leather backing|Lempeng atau sisik dipasang pada lapisan ini.|The plates or scales are fixed to this layer.', kulit_sisik='kulit_alas',
 lapis='Lapisan dalam|Lining|Kain yang memisahkan logam dari baju.|Cloth that keeps the metal off the clothes.', lapis_jubah='lapis', lapis_jingga='lapis', katun='lapis',
 kayu='Batang dari kayu|Wooden shaft|Kayu keras yang lentur, misalnya kayu ash. Jenisnya perkiraan.|A tough, springy wood such as ash. The kind is an estimate.', kayu_tombak='kayu', kayu_falx='kayu', kayu_kapak='kayu',
 kayu_popor='Popor kayu|Wooden stock|Kayu yang menahan laras dan bersandar di bahu.|Wood that holds the barrel and rests on the shoulder.',
 kayu_panah='Batang panah|Arrow shafts|Batang kayu lurus yang ringan.|Light, straight wooden shafts.',
 bulu_panah='Bulu panah|Fletching|Bulu burung yang menjaga panah tetap lurus.|Feathers that keep the arrow straight.',
 baja='Bagian baja|Steel parts|Baja yang dipoles.|Polished steel.', baja_biru='baja',
 besi='Bagian besi|Iron parts|Besi tempa, dengan karat tipis.|Forged iron with a little rust.', besi_tempa='besi', besi_gelap='besi',
 perunggu='Bagian perunggu|Bronze parts|Campuran tembaga dan timah yang tidak berkarat seperti besi.|An alloy of copper and tin that does not rust like iron.', perunggu_terang='perunggu',
 kuningan='Bagian kuningan|Brass parts|Campuran tembaga dan seng yang berwarna seperti emas.|An alloy of copper and zinc, coloured like gold.',
 emas='Bagian emas|Gold parts|Hiasan berwarna emas.|Gold-coloured ornament.', emas_sepuh='emas', emas_helm='emas',
 perak='Bagian perak|Silver parts|Hiasan dari perak atau lapisan perak.|Ornament of silver or silver plating.',
 mutiara='Mutiara|Pearls|Mutiara kecil yang dijahit.|Small pearls sewn on.', garnet='Batu garnet|Garnets|Batu merah tua yang dipasang dalam bingkai logam.|Dark red stones set in metal.',
 gading='Bagian tulang atau gading|Bone or ivory parts|Bahan pucat yang mudah diukir.|A pale material that is easy to carve.',
 tanduk='Tanduk|Horn|Tanduk yang ditipiskan, kuat saat ditekan.|Thinned horn, strong when pressed.', urat='Urat|Sinew|Serat urat hewan, kuat saat ditarik.|Animal sinew, strong when stretched.',
 pita='Pita hias|Decorative bands|Pita tenun atau kain berwarna yang dijahit di tepi.|Woven bands or coloured cloth sewn along the edge.', pita_tenun='pita', pita_kaftan='pita', pita_emas='pita', pita_ungu='pita', pita_perak='pita', pita_biru='pita', pita_dada='pita', sutra_tepi='pita',
 rambut='Janggut|Beard|Perkiraan kami.|Our estimate.', rambut_kepala='Rambut|Hair|Perkiraan kami.|Our estimate.',
 kain_panji='Bendera kecil|Pennon|Kain di bawah mata tombak. Warnanya perkiraan.|Cloth below the spearhead. Its colour is an estimate.',
 wol_rumbai='Rumbai|Fringe|Benang wol yang dibiarkan lepas di tepi.|Wool threads left loose along the edge.', rumbai='wol_rumbai',
 bulu='Bulu hewan|Fur|Bulu di tepi jubah.|Fur along the edge of the cloak.',
 kulit='Kulit|Leather|Kulit samak yang dijahit.|Tanned leather, sewn.', kulit_merah='kulit', kulit_coklat='kulit', kulit_hijau='kulit', kulit_hitam='kulit', bot_hitam='kulit', kulit_putih='Kulit putih|White leather|Kulit yang diputihkan dengan kapur.|Leather whitened with pipe clay.',
 jahitan='Jahitan|Stitching|Garis jahitan yang menahan isi jaket.|Lines of stitching that hold the padding in place.',
 salib='Bola berpola|Patterned ball|Hiasan di batang tombak.|Ornament on the lance shaft.',
 laras='Laras|Barrel|Tabung besi tempat peluru melaju.|The iron tube the bullet travels through.',
 sisik_hitam='Tali bahu bersisik|Scaled shoulder straps|Sisik logam kecil di atas tali kulit.|Small metal scales on leather straps.', tali_merah='Pinggiran merah|Red edging|Kain merah yang melindungi baju dari tepi pelat.|Red cloth that keeps the plate edge off the coat.',
 kantong='Kantong kanvas|Canvas pouches|Untuk magasin dan bekal.|For magazines and supplies.', kanvas='Tali kanvas|Canvas straps|Tali kain yang kuat.|Strong cloth straps.',
 rantai='Rantai|Mail|Cincin besi yang saling mengait.|Linked iron rings.', rantai_gelap='rantai',
 lengan_jingga='Kain jingga|Orange cloth|Kain di bawah bilah. Warnanya dari fresko.|Cloth below the lames. Its colour is from the fresco.', kuning='Hiasan kuning|Yellow trim|Jahitan kain berwarna.|Coloured cloth appliqué.', merah='Hiasan merah|Red trim|Jahitan kain berwarna.|Coloured cloth appliqué.', putih='Hiasan putih|White trim|Jahitan kain berwarna.|Coloured cloth appliqué.', sutra_kuning='Sutra kuning|Yellow silk|Kain halus di bagian tangan.|Fine cloth on the hands.', tali_hijau='Tali hijau|Green cords|Tali berwarna yang mengikat bagian ini.|Coloured cords that tie this piece on.',
 kain_kirys='Kain pelapis|Cloth cover|Kain yang menutup pelat di dalamnya.|Cloth that covers the plates inside.', kain_rompi='kain_kirys')
for a in('anyam_a','anyam_b','anyam_c'): N[a]='anyam'
# bahan zirah Yunani
N.update(gading_babi='Lempeng taring babi hutan|Boar tusk plates|Taring yang dibelah, dilubangi, lalu dijahit berbaris.|Tusks that were split, pierced and sewn on in rows.',
 bulu_kuda='Rambut kuda|Horsehair|Rambut kuda untuk jambul. Warnanya perkiraan.|Horsehair for the crest. Its colour is an estimate.',
 emas_lembar='Lembar emas|Gold foil|Emas tipis yang ditekan pada cetakan sampai bergambar.|Thin gold pressed over a mould until the pattern shows.',
 niello='Hiasan hitam|Black inlay|Campuran logam berwarna gelap yang mengisi bagian cekung.|A dark metal mixture that fills the hollows.',
 tulisan='Huruf yang diukir|Engraved letters|Tulisan Yunani kuno di tepi bawah.|Ancient Greek writing on the lower edge.',
 kayu_busur='Lengan busur|Bow limbs|Kayu, tanduk, dan urat yang direkatkan.|Wood, horn and sinew glued together.',
 kulit_perisai='Sisi dalam|Inner side|Kulit tipis yang menutup papan dari dalam.|Thin leather that covers the board on the inside.',
 rusuk_kayu='Rusuk kayu|Wooden spine|Rusuk tegak yang memperkuat papan.|An upright rib that stiffens the board.',
 meander_='Pita bermotif kunci|Key-pattern band|Motif garis berkelok khas Yunani.|The angular winding pattern typical of Greece.',
 tirai_='Tirai helm|Helmet curtain|Lembar yang menggantung untuk menutup leher.|A hanging sheet that covers the neck.',
 timah='Peluru timah|Lead shot|Peluru cor berbentuk biji almon.|Cast bullets shaped like almonds.',
 tepi_kain='Tepi kain|Cloth edging|Pita atau garis berwarna di tepi kain. Warnanya perkiraan.|A coloured band or line along the hem. Its colour is an estimate.')
for a,b in dict(bulu_merah='bulu_kuda',bulu_putih='bulu_kuda',bulu_putih2='bulu_kuda',bulu_hitam='bulu_kuda',bulu_ungu='bulu_kuda',bulu_biru='bulu_kuda',bulu_='bulu_kuda',bulu_jambul='bulu_kuda',jambul_biru='bulu_kuda',jambul_isi='bulu_kuda',ekor_='bulu_kuda',meander_merah='meander_',perak_kusam='perak',emas_tua='emas',emas_ukir='emas',helm_emas='emas',**{k:'tepi_kain' for k in 'tepi_bata tepi_cokelat tepi_emas tepi_gelap tepi_hitam tepi_krem tepi_kuning tepi_merah tepi_tali tepi_ungu hem_bata garis_bata garis_biru garis_hitam garis_jubah garis_abu pita_krem pita_gelap pita_kotak kotak_kain'.split()}).items(): N.setdefault(a,b)
# bahan yang menjadi badan bendanya, menurut golongan grup
BILAH=('baja','besi','besi_tempa','perak'); SENJATA=dict(tombak='Mata tombak|Spearhead',falx='Bilah|Blade',kapak='Mata kapak|Axe head',gada='Kepala gada|Mace head',palu='Kepala palu|Hammer head',cambuk='Kepala besi|Iron head'); BERBILAH=('pedang','spatha','sabel','belati','pisau','akinakes','palash','shashka','khmali')
RINCI=set('sol tepi_sepatu tali_kulit tali_zirah tali_busur tali_pegangan tepi_perisai gagang kulit_sarung kulit_alas kulit_sisik lapis lapis_jubah lapis_jingga katun bulu_panah kayu_panah perunggu perunggu_terang kuningan emas emas_sepuh emas_helm perak mutiara garnet gading pita_tenun pita_kaftan pita_emas pita_ungu pita_perak pita_biru pita_dada sutra_tepi rambut rambut_kepala kain_panji wol_rumbai rumbai bulu besi besi_tempa besi_gelap jahitan salib sisik_hitam tali_merah kanvas kantong kuning merah putih sutra_kuning tali_hijau lengan_jingga kulit_merah kulit_coklat kulit_hijau kulit_hitam kulit_putih kulit_sabuk kulit baja'.split())
RINCI|={k for k,v in N.items() if v in('bulu_kuda','tepi_kain','meander_')}|set('bulu_kuda tepi_kain meander_ niello tulisan emas_lembar emas_tua emas_ukir perak_kusam tirai_ rusuk_kayu kulit_perisai'.split())
HIAS=re.compile('pita|emas|perak|kuningan|perunggu|gading|tali_|sol$|tepi_|sutra_tepi|kayu|bulu|besi|kulit_sarung|rambut|mutiara|garnet')
LEMPENG={'sisik','lempeng','bilah_merah','sisik_hitam'}
# di Afrika: kayu, kulit, dan kantongnya lain
AFRIKA=dict(
 kayu_tombak='Batang dari kayu|Wooden shaft|Kayu keras yang lentur. Jenis pohonnya perkiraan.|Tough, springy wood. The kind of tree is an estimate.',
 papan='Sisi dalam|Inner face|Sisi perisai yang menghadap pembawanya.|The side of the shield that faces its bearer.',
 tepi_perisai='Tepi perisai|Shield rim|Pinggir yang diperkuat supaya perisai tidak berubah bentuk.|An edge strengthened so the shield keeps its shape.',
 kantong='Kantong kulit|Leather pouch|Kulit yang dilipat dan dijahit.|Leather, folded and stitched.')
for a in('kayu','kayu_gelap','kayu_aras'): AFRIKA[a]=AFRIKA['kayu_tombak']
def teksB(b,daerah=None):
    t=(AFRIKA.get(b) if daerah=='afrika' else None) or N.get(b)
    if t and '|' not in t: t=N[t]
    return None if t is None else t.split('|')
def urai(l,grup,jala,ID,Y,sumber,daerah=None):
    """l: lapis; grup: grup benda ini; jala: {nama jala: jumlah titik}; sumber: kunci sumber untuk teks utamanya"""
    B={}
    for n,(v,luas) in jala.items():
        g,b=n.split('__',1)
        if g in grup: B[b]=max(B.get(b,0),luas)
    if not B: return None
    g=l['grup']; badan=[b for b in B if b not in RINCI]
    if g=='perisai' and 'muka' not in B and B.get('perunggu_terang',0)>.4*B.get('kulit_perisai',9e9): utama='perunggu_terang'; nama='Muka perunggu|Bronze face'
    elif g=='perisai': utama=next((b for b in('muka','cat_perisai','anyam_a','kulit_perisai','papan') if b in B),max(B,key=B.get)); nama=teksB(utama,daerah); nama='|'.join(nama[:2]) if nama else l['nama']
    elif g in BERBILAH or g in SENJATA: utama=next((b for b in BILAH if b in B),max(B,key=B.get)); nama=SENJATA.get(g,'Bilah|Blade') if utama in BILAH or daerah!='afrika' else l['nama']
    else: utama=max(badan or [b for b in B if not HIAS.match(b)] or B,key=B.get); nama=l['nama']
    P=[]; kel={}
    for b in sorted((b for b in B if b!=utama),key=lambda b:B[b]):
        t=teksB(b,daerah); kunci='|'.join(t) if t else None; kel.setdefault(kunci,[]).append(b)
    gabung=kel.pop(None,[]) # bahan tanpa nama sendiri ikut badan benda
    for k,bs in kel.items():
        a,c,d,e=k.split('|'); P.append(dict(n=ID(f'{a}|{c}'),t=ID(f'{d}|{e}'),r=['__('+'|'.join(bs)+')$'],k='perkiraan',s=[]))
    u=dict(n=ID(nama),t=ID(l['teks']),r=['__('+'|'.join([utama]+gabung)+')$'],k=Y[l['y']],s=sumber)
    if utama in LEMPENG: u['e']=.12
    return dict(p=P+[u])
