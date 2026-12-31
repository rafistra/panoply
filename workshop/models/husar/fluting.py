# alat pelat baja: isi gotik/fluting.py dengan folder sendiri, ditambah mutiara kecil untuk jalur kuningan
exec(compile(open('/home/claude/zirah/bengkel/gotik/fluting.py').read(),'gotik/fluting.py','exec'))
_a6=np.arange(6)*np.pi/3
def mutiara_(kk,nm,P_,N_,r=.0022,h=.0018):      # butir kuningan kecil: kerucut tumpul bersegi enam dengan arah permukaan membulat
    P_=np.atleast_2d(P_); n=u_(np.broadcast_to(np.atleast_2d(N_),P_.shape)); a=u_(np.cross(n,[.31,.87,.38])); b=np.cross(n,a); c=np.cos(_a6)[None,:,None]*a[:,None]+np.sin(_a6)[None,:,None]*b[:,None]; V=np.concatenate([P_[:,None]+c*r-n[:,None]*.0003,(P_+n*h)[:,None]],1); M_=np.concatenate([u_(c+n[:,None]*.45),n[:,None]],1); g=np.array([[i,(i+1)%6,6] for i in range(6)]); kk.tambah(nm,(V.reshape(-1,3),M_.reshape(-1,3),(np.arange(len(P_))[:,None,None]*7+g).reshape(-1,3)))
