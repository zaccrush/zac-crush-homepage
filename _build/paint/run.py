import subprocess,numpy as np
from PIL import Image
from letters import compose
def paint(W,H,S,seed,clean=0):
    o=subprocess.run(['./brush',str(clean)],input=(f"{W} {H} {seed} {len(S)}\n"+"\n".join(S)).encode(),capture_output=True)
    a=np.frombuffer(o.stdout,np.float32).reshape(3,H,W); return a[0].copy(),a[1].copy(),a[2].copy()
CLEAN=.9      # how full the brush is for the letters (Zac, Dec 28, 2026: "make the text a little cleaner, like the text on the media kit")
def letter(lines,seed,W=1700,**k):
    """cover, time, height, flag(last line)"""
    W,H,S,F=compose(lines,W,seed,**k); L=max(F)
    a=paint(W,H,[s for s,f in zip(S,F) if f<L or k.get('one')],seed,CLEAN); b=paint(W,H,[s for s,f in zip(S,F) if f==L],seed+1,CLEAN)
    on=b[0]>=a[0]*.999; on&=b[0]>.02; c=np.maximum(a[0],b[0]); return c,np.where(on,b[1],a[1]),np.where(on,b[2],a[2]),on.astype('f4')
def show(L,bg,fg,st,path):
    c,t,z,f=L; col=np.array(fg)*(1-f[...,None])+np.array(st)*f[...,None]; sh=(.80+.30*z)[...,None]
    im=np.array(bg)*(1-c[...,None])+np.clip(col*sh,0,255)*c[...,None]; Image.fromarray(im.astype('uint8')).save(path)
