import sys,os
from build2 import *
for v in V:
    if v['k'] not in sys.argv[1:]: continue
    k=v['k']; sh,P,steps,st=plan(v); o=f'out/{k}.mp4'; src=f'tmp/{k}.v.mp4' if os.path.exists(f'tmp/{k}.v.mp4') else o; D=float(subprocess.run(['ffprobe','-v','error','-select_streams','v','-show_entries','stream=duration','-of','csv=p=0',src],capture_output=True,text=True).stdout)
    raw=[(st[i],s,p,q,-24) for i,(s,p,q,c) in enumerate(sh)]; r=mix(D,P,v['trk'][0],v['trk'][1],f'tmp/{k}.wav',raw=raw,drive=[(0,D)],bed=-17.,gap=-9.); join(src,f'tmp/{k}.wav',f'tmp/{k}.n.mp4'); os.replace(f'tmp/{k}.n.mp4',o); print(k,D,r,flush=True)
