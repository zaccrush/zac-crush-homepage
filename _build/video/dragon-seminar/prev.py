import sys,cv2,numpy as np
from vids import *
# still previews: one frame per label/step
k=sys.argv[1]; v=build(k); wr=v.get('wrap'); st=v['starts']; D=st[-1]
T=sorted([ (l.t0+l.t1)/2 for l in v['labels']]) if not wr else sorted([(a+b)/2 for a,b,_ in wr.steps])
if len(sys.argv)>2: T=[float(x) for x in sys.argv[2:]]
ims=[]
for t in T:
    i=max(j for j in range(len(v['sh'])) if st[j]<=t); o=v['sh'][i]; o.c=None; o=o.frame(int((t-st[i])*30)).copy()
    for l in v.get('labels',()): l.draw(o,t)
    if wr: o=wr.wrap(o,t)
    o=cv2.resize(o,(640,360) if not wr else (360,640),interpolation=cv2.INTER_AREA); cv2.putText(o,f'{t:.1f}',(o.shape[1]-90,30),0,.7,(0,255,255),2); ims.append(o)
n=3 if not wr else 6; h,w=ims[0].shape[:2]; S_=np.zeros((-(-len(ims)//n)*h,n*w,3),np.uint8)
for j,f in enumerate(ims): S_[j//n*h:j//n*h+h,j%n*w:j%n*w+w]=f
cv2.imwrite(f'cs/p-{k}.jpg',S_,[1,85]); print(k,round(D,1),len(ims))
