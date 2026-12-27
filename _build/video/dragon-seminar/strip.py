import cv2,sys,numpy as np
f,st,out=sys.argv[1],float(sys.argv[2]),sys.argv[3]; c=cv2.VideoCapture(f); N=int(c.get(7)); ims=[]; n=0
W,H=(320,180) if c.get(3)>c.get(4) else (200,356)
step=int(st*30)
while c.grab():
    if n%step==0:
        o=cv2.resize(c.retrieve()[1],(W,H),interpolation=cv2.INTER_AREA); cv2.putText(o,f'{n/30:.1f}',(W-60,20),0,.55,(0,255,255),2); ims.append(o)
    n+=1
k=6 if W==320 else 10; r=-(-len(ims)//k); S=np.zeros((r*H,k*W,3),np.uint8)
for j,o in enumerate(ims): S[j//k*H:j//k*H+H,j%k*W:j%k*W+W]=o
cv2.imwrite(out,S,[1,84]); print(N,len(ims))
