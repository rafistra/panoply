"""Bagian benda kaku dari modelkit.py, tanpa manekin, jadi jalan juga di Windows dan cukup dengan numpy.
Isinya dibaca langsung dari modelkit.py dan base/weapons.py, bukan disalin: Kaku, lembar, pipa, loft, putar_bubut, pindah, cermin, kisi, nor, gab, pita, luarkan.
Kaku.bola butuh trimesh: `import rigid,trimesh; rigid.trimesh=trimesh`. Kalau `bengkel` sudah diimpor, berkas ini tidak diperlukan."""
from pathlib import Path
import numpy as np
def _potong(berkas,*batas):
    s=(Path(__file__).resolve().parent/berkas).read_text(encoding='utf-8')
    for a,b in batas:
        if a not in s or b not in s[s.index(a):]: raise RuntimeError(f'penanda {a!r} sampai {b!r} tidak ada di {berkas}; sesuaikan rigid.py')
        i=s.index(a); exec(compile(s[i:s.index(b,i)],berkas,'exec'),globals())
_potong('base/weapons.py',('def gab(','def tabung('))
_potong('modelkit.py',('u_=lambda a:','# ---------------- kain dan lapisan lunak'),('class Kaku:','# ---------------- genggaman dan pose'))
