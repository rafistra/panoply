"""python3 bengkel/compare_capture.py <folder lama> <folder baru>: beda terbesar tiap gambar"""
import cv2,glob,sys,os,numpy as np
A,B=sys.argv[1:3];n=t=0
for f in sorted(glob.glob(A+'/*.png')):
    a,b=[cv2.imread(x,-1).astype(int) for x in(f,B+'/'+os.path.basename(f))];d=np.abs(a-b).max(2);n+=1;p=(d>12).mean()*100
    if d.max()>0:t+=1
    if p>.02:print(os.path.basename(f),'maks',d.max(),'piksel berubah %.3f%%'%p)
print(n,'gambar,',t,'berbeda sekecil apa pun')
