import sys,subprocess,cv2,numpy as np
o,src,W,H,cols=sys.argv[1],sys.argv[2],int(sys.argv[3]),int(sys.argv[4]),int(sys.argv[5]); T=[]; q=[float(x) for x in sys.argv[6:]]
for i in range(0,len(q),3):
    a,b,st=q[i:i+3]; p=subprocess.Popen(['ffmpeg','-v','error','-ss',str(a),'-to',str(b),'-i',f'dl/{src}.mov','-vf',f'fps={1/st},scale={W}:{H}','-f','rawvideo','-pix_fmt','bgr24','-'],stdout=subprocess.PIPE,stdin=subprocess.DEVNULL); k=0
    while True:
        r=p.stdout.read(W*H*3)
        if len(r)<W*H*3: break
        f=np.frombuffer(r,np.uint8).reshape(H,W,3).copy(); cv2.putText(f,f'{a+k*st:.1f}'.replace('.0',''),(4,20),0,.6,(0,255,255),2); T.append(f); k+=1
while len(T)%cols: T.append(np.zeros((H,W,3),np.uint8))
cv2.imwrite(o,np.vstack([np.hstack(T[i:i+cols]) for i in range(0,len(T),cols)]),[1,85]); print(len(T))
