from eng2 import *
p=subprocess.Popen(['ffmpeg','-v','error','-ss','50','-t','1790','-i','dl/2948.mov','-vf','fps=1,scale=640:360','-f','rawvideo','-pix_fmt','bgr24','-'],stdout=subprocess.PIPE,stdin=subprocess.DEVNULL); i=0; H=[]
while True:
    r=p.stdout.read(640*360*3)
    if len(r)<640*360*3: break
    b=det(np.frombuffer(r,np.uint8).reshape(360,640,3)); m=[z for z in b if z[3]-z[1]>740 or (z[2]-z[0])*(z[3]-z[1])>400000]
    if m: H.append((50+i,[int(v) for v in m[0][:4]]))
    i+=1
print(H)
