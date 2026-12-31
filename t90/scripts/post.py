import sys,cv2,numpy as np,json,os
import build2
from build2 import *
from spec import V
FR=json.load(open('post.json')) if os.path.exists('post.json') else {}
S={v['k']:v for v in V}
for k in sys.argv[1:] or list(S):
    v=S[k]; sh,P,st,T=build2.plan(v); f=FR.get(k,.5); t=f*T[-1]; i=max(j for j in range(len(sh)) if T[j]<=t); s,a,b,c=sh[i]; m=int((t-T[i])*30)
    x=Port(s,a,b,1080,1350,c['oy']) if c.get('mode')=='port' else Shot(s,a,b,1080,1350,c)
    im=x.still(min(m,x.n-1)); cv2.imwrite(f'post/{k}.jpg',cv2.resize(im,(640,800),interpolation=cv2.INTER_AREA),[1,92])
print('ok')
