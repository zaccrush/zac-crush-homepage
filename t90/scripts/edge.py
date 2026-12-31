import numpy as np, sys
from caps import *
import eng2
def en(src,a,b):
    import os,soundfile as sf
    f=f'au/{src}.flac'; x,sr=sf.read(f,start=int(max(0,a)*48000),stop=int(b*48000),dtype='float32'); x=x if x.ndim==1 else x.mean(1); return x
R=[]
for v in V:
    if v.get('room') or (len(sys.argv)>1 and v['k'] not in sys.argv[1:]): continue
    for t,src,a,b in pieces(v):
        x=en(src,a,b); h=480; e=20*np.log10(np.sqrt((x[:len(x)//h*h].reshape(-1,h)**2).mean(1))+1e-7); sp=np.percentile(e,75); lo=np.percentile(e,8)
        s=lambda u,w:(np.percentile(e[u:w],80)-lo)/(sp-lo+1e-3)
        hd,tl=s(0,7),s(len(e)-13,None); fl=('HEAD ' if hd>.62 else '')+('TAIL' if tl>.62 else '')
        if fl:
            ws=words(src); A=[f'{w[0]:.2f}-{w[1]:.2f} {w[2]}' for w in ws if a-.8<w[1] and w[0]<a+.7]; B=[f'{w[0]:.2f}-{w[1]:.2f} {w[2]}' for w in ws if b-1.0<w[1] and w[0]<b+1.6]
            print(v['k'],src,fl,round(hd,2),round(tl,2),f'\n   a={a}:',A if 'HEAD' in fl else '',f'\n   b={b}:',B if 'TAIL' in fl else '')
