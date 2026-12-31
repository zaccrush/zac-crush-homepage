"""den.py OUT SRC A B STEP [SRC A B STEP ...] : dense sheet, times written"""
import sys,subprocess,cv2,numpy as np
o=sys.argv[1]; T=[]; q=sys.argv[2:]
for i in range(0,len(q),4):
    n,a,b,st=q[i],float(q[i+1]),float(q[i+2]),float(q[i+3])
    p=subprocess.Popen(['ffmpeg','-v','error','-ss',str(a),'-to',str(b),'-i',f'dl/{n}.mov','-vf',f'fps={1/st},scale=384:216:force_original_aspect_ratio=decrease,pad=384:216','-f','rawvideo','-pix_fmt','bgr24','-'],stdout=subprocess.PIPE,stdin=subprocess.DEVNULL)
    k=0
    while True:
        r=p.stdout.read(384*216*3)
        if len(r)<384*216*3: break
        f=np.frombuffer(r,np.uint8).reshape(216,384,3).copy(); cv2.putText(f,f'{n[-2:]} {a+k*st:.0f}',(5,24),0,.7,(0,255,255),2); T.append(f); k+=1
while len(T)%5: T.append(np.zeros((216,384,3),np.uint8))
cv2.imwrite(o,np.vstack([np.hstack(T[i:i+5]) for i in range(0,len(T),5)]),[1,82]); print(len(T))
