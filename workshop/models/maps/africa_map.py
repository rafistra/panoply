# Peta Afrika bergaya gambar tangan, dengan tinta dan cat yang sama seperti peta dunia dan Eropa.
# PAKAI: python3 workshop/models/run.py workshop/models/maps/africa_map.py <folder keluaran>
#        tambahkan <folder geojson> untuk menyusun ulang pr_africa*.json dari Natural Earth (ne_50m_land.geojson, ne_50m_lakes.geojson; domain publik)
import sys,json,os
from pathlib import Path
M=Path(__file__).resolve().parent; keluar=Path(sys.argv[1]).resolve(); keluar.mkdir(parents=True,exist_ok=True)
UKUR=dict(africa=(1280,800,516,96,8.05),africa_mobile=(390,520,34,92,4.62))      # lebar, tinggi, x di 17,6 BB, y di 37,4 LU, piksel per derajat
# sungai ditulis dari hulu ke muara, bujur lalu lintang
SUNGAI=dict(nil=[[32.5,1],[31.8,5],[31.6,9.5],[32.6,13],[32.5,15.6],[33.9,17.6],[33.9,19.3],[31.9,18.9],[30.4,19.8],[31.5,22],[32.9,24.1],[32.7,26],[31.5,27],[30.9,28.5],[31.2,30],[31.3,31.4]],nilbiru=[[37.3,11.9],[35.2,11],[34.3,12.5],[32.5,15.6]],
 niger=[[-10.8,9.1],[-9,11.5],[-8,12.6],[-6,13.5],[-4.2,14.5],[-3,16.7],[-.5,17],[.3,16.2],[2.1,13.5],[3.5,11.7],[4.6,9.8],[6,8.2],[6.7,7.8],[6.6,5.8],[6.1,4.5]],benue=[[13.5,8],[12.4,9.2],[10,7.8],[8.5,7.7],[6.7,7.8]],senegal=[[-10.8,13.8],[-12.2,14.9],[-13.5,16.1],[-15,16.6],[-16.4,16]],volta=[[-1.5,11],[-.9,9],[0,7.5],[.6,5.9]],
 kongo=[[27,-11.5],[26.8,-8],[26,-5],[25.5,-2],[25.2,.5],[23.5,2.1],[20.5,2],[18.2,.5],[16.5,-1.8],[15.3,-4.3],[13.5,-5.8],[12.5,-6]],ubangi=[[27.5,4.2],[22.8,4.4],[20,4.8],[18.6,4.4],[18.2,2],[17.7,-.4]],zambezi=[[23,-12],[22.8,-15],[24.5,-17.5],[25.9,-17.9],[28,-16.8],[30.4,-15.7],[33.5,-16.2],[35.5,-18],[36.2,-18.8]],limpopo=[[27,-24],[29,-22.2],[31.3,-22.4],[32.8,-24.5],[33.4,-25.1]],
 oranye=[[28.5,-29.5],[27,-30.5],[24,-29.2],[22,-28.8],[20,-28.6],[17.5,-28.8],[16.6,-28.6]],shabelle=[[41,7.5],[43.5,5.5],[45.3,3],[44.4,1.9]],juba=[[41.5,5],[42.2,3.5],[42.4,1.5],[42.6,0]],tigris=[[43,36.5],[44.4,33.3],[46.8,31.6],[48,30.3]],efrat=[[38.2,37],[40.2,35.2],[43.5,33.2],[45.5,31.3],[48,30.3]])
GUNUNG=dict(atlas=[[-8.5,31],[-5.5,32.4],[-2.5,33.6]],telli=[[2,36],[6,35.5]],hoggar=[[5.6,23.3]],tibesti=[[17.6,20.8]],marra=[[24.2,13.2]],etiopia=[[38.6,13.4],[38.4,11.2],[39.4,9.2],[40,7]],kamerun=[[10.4,6]],rwenzori=[[29.9,.4]],kenya=[[37.3,-.2]],kilimanjaro=[[37.4,-3.1]],drakensberg=[[29.2,-28],[28.6,-30],[27.3,-31.4]],yaman=[[44,15],[43.6,17.2]],toros=[[31,37.2],[35,37.4]],zagros=[[46,35],[49,32.6]])
DANAU={'Lake Victoria','Lake Tanganyika','Lake Malawi','Lake Turkana','Lake Albert','Lake Edward','Lake Tana'}
def susun(G):
    D=json.load(open(G/'ne_50m_land.geojson'))['features']; A=json.load(open(G/'ne_50m_lakes.geojson'))['features']; R=[]
    for f in D: g=f['geometry']; R+=[c for p in(g['coordinates'] if g['type']=='MultiPolygon' else [g['coordinates']]) for c in p]
    for f in A:
        if f['properties'].get('name') in DANAU: g=f['geometry']; R+=[p[0] for p in(g['coordinates'] if g['type']=='MultiPolygon' else [g['coordinates']])]; print(f['properties']['name'])
    R.append([[14.2+1.1*c,13.2+.9*s] for c,s in((1,0),(.7,.7),(.1,1),(-.7,.6),(-1,0),(-.6,-.7),(.1,-.9),(.8,-.6))])      # Danau Chad, sebesar pada abad ke-19
    for n,(W,H,x0,y0,k) in UKUR.items():
        P=lambda L:[[round(x0+(a+17.6)*k,1),round(y0+(37.4-b)*k,1)] for a,b in L]
        def potong(p):      # Sutherland-Hodgman terhadap kotak sedikit di luar gambar
            for s,t,d in((0,-40,1),(0,W+40,-1),(1,-40,1),(1,H+40,-1)):
                q=[]; dl=lambda v:(v[s]-t)*d>=0
                for a,b in zip(p,p[1:]+p[:1]):
                    if dl(a): q.append(a)
                    if dl(a)!=dl(b): u=(t-a[s])/(b[s]-a[s]); q.append([round(a[0]+(b[0]-a[0])*u,1),round(a[1]+(b[1]-a[1])*u,1)])
                p=q
                if not p: return p
            return p
        r=[c for c in(potong(P(c)) for c in R) if len(c)>3]; json.dump(dict(W=W,H=H,rings=r,sungai={a:P(b) for a,b in SUNGAI.items()},gunung={a:P(b) for a,b in GUNUNG.items()}),open(M/f'pr_{n}.json','w'),separators=(',',':')); print(n,len(r))
if len(sys.argv)>2: susun(Path(sys.argv[2]).resolve())
t=(M/'hand_drawn_map.py').read_text().split("satu=lambda x,y")[0].replace('/home/claude/rd/',str(M)+'/').replace("open(f'pr_{n}.json')","open(f'{M}/pr_{n}.json')").replace("(kapal if 'world' in n else kog)","kapal")
os.chdir(keluar); (keluar/'u').mkdir(exist_ok=True); exec(t)
# hijau di hutan hujan dan sabana, kosong di Sahara dan Kalahari
def hijau(n):
    W,H,x0,y0,k=UKUR[n]; n_=lambda a,b,x:np.clip((x-a)/(b-a),0,1)
    def f(X,Y): la=37.4-(Y-y0)/k; lo=(X-x0)/k-17.6; return np.clip(.10+2.1*n_(16,9,la)*n_(-22,-12,la)*n_(53,46,lo)+1.1*n_(33.5,35.5,la)*n_(13,9,lo)+1.3*n_(-26,-29,la)*n_(25,29,lo),.08,2.2)
    return f
def kotak(n,L):
    W,H,x0,y0,k=UKUR[n]; return [(j,x0+(a+17.6)*k,y0+(37.4-d)*k,x0+(b+17.6)*k,y0+(37.4-c)*k,m,u) for j,a,b,c,d,m,u in L]      # jenis, bujur, lintang, jumlah, ukuran
if __name__=='__main__':
    buat('africa',53,[(0,0,1280,72),(0,724,1280,800),(30,330,390,690)],2.1,17,(452,262),40,
     dict(hijau=hijau('africa'),ombak=30,kapal=(1188,560,25),isi=kotak('africa',[('d',-12,10,17.5,29,15,13),('d',14,28,17.5,30,10,13),('d',16,23,-27,-20,4,11),('d',42,54,17,24,5,12),('p',-12,8,7,11.5,10,10),('p',12,28,-5,5,22,11),('p',14,30,6,10,8,10),('p',30,38,-10,-1,8,10),('p',16,34,-16,-8,12,10)])))
    buat('africa_mobile',57,[(0,0,390,20)],1.5,9,(30,330),0,
     dict(hijau=hijau('africa_mobile'),ombak=10,kapal=(346,452,13),isi=kotak('africa_mobile',[('d',-12,10,17.5,29,7,9),('d',14,28,17.5,30,5,9),('p',-12,8,7,11.5,5,7),('p',12,28,-5,5,11,7.5),('p',16,34,-16,-8,6,7)])))
