import json,copy
T,D,K='terbukti','ditafsirkan','perkiraan'
L=lambda n,p,t,k,b,y:dict(nama=n,petak=p,teks=t,kenapa=k,tombol=b,keyakinan=y)
B=lambda i,n,t,y,*k:dict(id=i,nama=n,teks=t,keyakinan=y,kena=[x if isinstance(x,list) else [x] for x in k])
H=json.load(open('/home/claude/zirah/page/armours/hospitaller/armour.json'))
def I(id_): return lambda i,kat,n,s,j,l,b,t,y,az=.45,el=.08,**k:dict(id=id_+'_'+i,kat=kat,nama=n,sebutan=s,jala=j,langkah=l,bahan=b,teks=t,keyakinan=y,az=az,el=el,**k)
def ambil(id_,i,l): a=copy.deepcopy(next(x for x in H['inventaris'] if x['id']=='hospitaller_'+i)); a['id']=id_+'_'+i; a['langkah']=l; return a
bg=lambda i:copy.deepcopy(next(x for x in H['bagian'] if x['id']==i))
S=dict(
 aturan=dict(klaim='Aturan Templar mendaftar perlengkapan ksatria: baju dan celana rantai, helm atau topi besi, pedang, perisai, tombak, gada Turki, baju luar, jaket berisi, sepatu rantai, dan tiga pisau.',judul='La Règle du Temple, edisi Henri de Curzon (1886), pasal 138',url='https://yorkritetexas.org/sandbox-kt/wp-content/uploads/sites/5/2022/10/La_regle_du_Temple-1.pdf'),
 baju1240=dict(klaim='Pada Februari 1240 Paus Gregorius IX mengizinkan ksatria Templar memakai baju luar lebar bersalib saat keadaan berbahaya, karena jubah biaranya menghambat gerak lengan.',judul='Templar Sources 1240, Universität Hamburg',url='https://www.spaetmittelalter.uni-hamburg.de/templar-sources/TemplarSources/Templar1240.html'),
 maille=dict(klaim='Fresko kapel Cressac di Prancis, dari sekitar akhir abad ke-12, memperlihatkan ksatria berhelm nasal dengan perisai panjang, tombak, dan salib kecil di dada kiri.',judul='Agrigoroaei, kajian tentang lukisan Cressac (HAL)',url='https://halshs.archives-ouvertes.fr/halshs-01359073/file/Une_lecture_templiere_de_l_Ancien_Testam.pdf'),
 wiki=dict(klaim='Templar mendapat mantel putih pada Konsili Troyes 1129. Salib merah ditambahkan pada masa Perang Salib kedua, sekitar 1147.',judul='Wikipedia, Knights Templar',url='https://en.wikipedia.org/wiki/Knights_Templar'))

BJ=B('janggut','Janggut dan kumis','Aturan ordo dari sekitar 1138 meminta para saudara berjanggut dan berkumis, tetapi tidak berlebihan. Imam ordo justru bercukur. Bentuk dan panjangnya di sini perkiraan.',D,'^janggut'); S['janggut']=dict(klaim='Aturan Latin tahun 1129 melarang janggut dan kumis yang berlebihan. Versi Prancisnya, sekitar 1138, mewajibkan keduanya, sedangkan imam harus bercukur.',judul='Templars Now, Did Knights Templar wear beards?',url='https://www.templarsnow.com/2019/11/did-knights-templar-wear-beards.html')
