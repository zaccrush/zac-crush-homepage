"""Captions for the music-only films: the steps on the picture, for screen readers and search."""
from vids import *
def ts(t): return f'{int(t//3600):02d}:{int(t//60)%60:02d}:{t%60:06.3f}'
KEY={'dragon-part-1':'dragon-stop-the-shot','dragon-part-2':'dragon-three-finishes'}
import re
src=open('vids.py').read()
def words(k):
    v=build(k); 
    if v.get('wrap'): return None
for k in ALL:
    rows=[]
    if k in S:
        import vids; keep={}
        real=vids.Tall
        class T0_(real):
            def __init__(s,h,st,p): keep['st']=st; keep['h']=h; real.__init__(s,h,st,p)
        vids.Tall=T0_; S[k](); vids.Tall=real; rows=[(a,b,t) for a,b,t in keep['st']]
    else:
        import vids; keep=[]; real=vids.Label
        class L(real):
            def __init__(s,a,b,B,sm,*r,**q): keep.append((a,b,B+('\n'+sm if sm else ''))); real.__init__(s,a,b,B,sm,*r,**q)
        vids.Label=L; build(k); vids.Label=real; rows=keep
    o='WEBVTT\n\n00:00:00.000 --> 00:00:01.500\n[Music]\n\n' if rows[0][0]>1.6 else 'WEBVTT\n\n'
    o+='\n\n'.join(f'{ts(a)} --> {ts(b)}\n{t}' for a,b,t in rows)+'\n'
    open(f'out/{k}.vtt','w').write(o); open(f'/home/claude/site/assets/video/{KEY.get(k,k)}.vtt','w').write(o)
print(open('out/dragon-thumb.vtt').read()[:400])
