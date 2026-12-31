import sys,subprocess,cv2,numpy as np,glob,os,json
F=sys.argv[2:]; R=[]
for f in F:
    d=float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f'out/{f}.mp4'],capture_output=True,text=True).stdout); row=[]
    for q in (.3/d,.35,.7,1-.6/d):
        r=subprocess.run(['ffmpeg','-v','error','-ss',str(q*d),'-i',f'out/{f}.mp4','-frames:v','1','-vf','scale=180:320','-f','rawvideo','-pix_fmt','bgr24','-'],capture_output=True).stdout; row.append(np.frombuffer(r,np.uint8).reshape(320,180,3) if len(r)==172800 else np.zeros((320,180,3),np.uint8))
    x=np.hstack(row).copy(); cv2.putText(x,f'{f} {d:.1f}',(4,16),0,.5,(0,255,255),1); R.append(x)
while len(R)%3: R.append(R[0]*0)
cv2.imwrite(sys.argv[1],np.vstack([np.hstack(R[i:i+3]) for i in range(0,len(R),3)]),[1,82])
