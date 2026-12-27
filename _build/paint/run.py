import subprocess,numpy as np
from PIL import Image
from letters import letter
def paint(W,H,S,seed,clean=0):
    o=subprocess.run(['./brush',str(clean)],input=(f"{W} {H} {seed} {len(S)}\n"+"\n".join(S)).encode(),capture_output=True)
    a=np.frombuffer(o.stdout,np.float32).reshape(3,H,W); return a[0].copy(),a[1].copy(),a[2].copy()
def show(L,bg,fg,st,path):
    c,t,z,f=L; col=np.array(fg)*(1-f[...,None])+np.array(st)*f[...,None]; sh=(.80+.30*z)[...,None]
    im=np.array(bg)*(1-c[...,None])+np.clip(col*sh,0,255)*c[...,None]; Image.fromarray(im.astype('uint8')).save(path)
