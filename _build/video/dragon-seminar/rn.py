import sys,time
from vids import *
for k in sys.argv[1:]:
    t=time.time(); v=build(k); D=render(v['sh'],f'out/{k}.v.mp4',1920,1080,labels=v.get('labels',()),wrap=v.get('wrap'),fade_out=.6 if not v.get('wrap') else .35,crf=14,preset='veryfast'); print('video',k,round(D,1),'s in',round(time.time()-t),flush=True)
