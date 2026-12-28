# Kumpulkan semua teks tampilan dari data situs -> translations/id.json (urut, unik)
import json,glob,re,collections,sys
KUNCI={'teks','t','klaim','judul','nama','n','kenapa','isi','bahan','tombol','pembuka','x','sebutan','tempat','sub'  ,'pasang'}
T=collections.OrderedDict(); LAIN=collections.defaultdict(set)
LEWAT={'warna','tekstur','peta_uv','normal','orm','jenis','usang','id','url','kena','jala','r','s','lambang'}
def c(o,ok,k=''):
    if k in LEWAT or k=='peta' and isinstance(o,dict) and 'w' not in o: return
    if k=='henti':
        for h in o:
            for v in (h[1],h[6] if len(h)>6 else None):
                if isinstance(v,str): T.setdefault(v,'henti')
        return
    if k=='kategori':
        for h in o: T.setdefault(h[1],k)
        return
    if k in('bantu',) and isinstance(o,list):
        for h in o: T.setdefault(h if isinstance(h,str) else '',k)
        return
    if isinstance(o,dict):
        for q,v in o.items(): c(v,ok or q in KUNCI,q)
    elif isinstance(o,list): [c(v,ok,k) for v in o]
    elif isinstance(o,str):
        if ok and k!='id': T.setdefault(o,k)
        else: LAIN[o].add(k)
fs=[f for f in ['assets/site/data/situs.json','assets/site/data/ksatria-1310.json','assets/site/data/samurai-1300.json','assets/site/data/mamluk-1300.json','web/src/data/armours.json','assets/site/data/inventaris.json']+sorted(glob.glob('assets/site/paket/*/zirah.json'))+['assets/site/data/urai.json']]
for f in fs:
    try: c(json.load(open(f,encoding='utf-8')),False)
    except FileNotFoundError: print('tidak ada',f)
    except json.JSONDecodeError as e: raise SystemExit(f'{f} bukan JSON yang benar: {e}')
L=[(s,k) for s,k in T.items()]
if __name__=='__main__':
    json.dump([s for s,_ in L],open('translations/id.json','w',encoding='utf-8',newline='\n'),ensure_ascii=False)
    print(len(L),sum(len(s) for s,_ in L)); print('bertabrakan:',[(s,T[s],LAIN[s]) for s in T if s in LAIN])
    print(collections.Counter(k for _,k in L))
