import cairocffi as c, math, random, numpy as np, cv2
N=1024; S=c.ImageSurface(c.FORMAT_RGB24,N,N); x=c.Context(S); x.scale(N,N); w=lambda h:[int(h[i:i+2],16)/255 for i in(1,3,5)]
x.set_source_rgb(*w('#c79a3c')); x.paint(); random.seed(3)
for i in range(2600):
    a,r=random.random()*6.283,random.random()**.5*.5; px,py=.5+r*math.cos(a),.5+r*math.sin(a); x.set_source_rgba(*(w('#8a6222') if random.random()<.6 else w('#e6c36a')),random.uniform(.05,.16)); x.arc(px,py,random.uniform(.002,.012),0,6.3); x.fill()
R1=.395; x.save(); x.arc(.5,.5,R1,0,6.3); x.clip(); x.set_source_rgb(*w('#a3261d'))
for k in range(4): x.save(); x.translate(.5,.5); x.rotate(k*math.pi/2); x.move_to(-.040,0); x.line_to(-.050,-.42); x.line_to(.050,-.42); x.line_to(.040,0); x.close_path(); x.fill(); x.restore()
x.restore(); x.set_line_width(.105); x.set_source_rgb(*w('#1f1a1c')); x.arc(.5,.5,R1+.0525,0,6.3); x.stroke()
for r in(R1,R1+.103): x.set_line_width(.007); x.set_source_rgb(*w('#d9b45a')); x.arc(.5,.5,r,0,6.3); x.stroke()
for i in range(24):
    a=(i+.5)*2*math.pi/24; px,py=.5+(R1+.050)*math.cos(a),.5+(R1+.050)*math.sin(a); x.set_source_rgb(*w('#d9b45a')); x.set_line_width(.007); x.arc(px,py,.024,0,6.3); x.stroke(); x.arc(px,py,.008,0,6.3); x.fill()
S.finish if 0 else None; A=np.frombuffer(S.get_data(),np.uint8).reshape(N,N,4)[:,:,:3].copy(); g=cv2.GaussianBlur(np.random.default_rng(1).normal(0,1,(N,N)).astype('f4'),(0,0),2)*9; cv2.imwrite('/home/claude/zirah/page/armours/turkopol/shield.jpg',np.clip(A+g[...,None],0,255).astype('u1'),[1,86])
