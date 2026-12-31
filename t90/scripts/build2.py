import sys,time,json,os
from eng2 import *; import eng2
from spec import V
def pvf(s): return VF.replace('fps=30,',f'crop=1080:{s.H}:0:{s.oy},',1)+',eq=contrast=1.04:saturation=1.04' if s.src=='2947' else f'crop=1080:{s.H}:0:{s.oy},eq=contrast=1.05:saturation=1.05'
class Port:
    def __init__(s,src,a,b,W,H,oy):
        s.src,s.a,s.b,s.W,s.H,s.oy=src,a,b,W,H,min(oy,1920-H); s.n=int(round((b-a)*FPS)); s.p=None; s.pos=-1; s.f=None; s.lost=0
    def frame(s,i):
        if s.p is None: s.p=subprocess.Popen(['ffmpeg','-v','error','-threads','2','-ss',f'{s.a}','-t',f'{s.b-s.a+1}','-i',f'dl/{s.src}.mov','-an','-vf','fps=30,'+pvf(s),'-f','rawvideo','-pix_fmt','bgr24','-'],stdout=subprocess.PIPE,stdin=subprocess.DEVNULL,bufsize=1<<23)
        while s.pos<i:
            r=s.p.stdout.read(1080*s.H*3); s.pos+=1
            if len(r)==1080*s.H*3: s.f=np.frombuffer(r,np.uint8).reshape(s.H,1080,3)
        return s.f
    def still(s,i):
        s.p=subprocess.Popen(['ffmpeg','-v','error','-ss',f'{s.a+i/FPS}','-i',f'dl/{s.src}.mov','-an','-frames:v','1','-vf',pvf(s),'-f','rawvideo','-pix_fmt','bgr24','-'],stdout=subprocess.PIPE,stdin=subprocess.DEVNULL); s.pos=i-1; o=s.frame(i).copy(); s.close(); s.pos=-1; return o
    def close(s):
        if s.p: s.p.kill(); s.p.stdout.close(); s.p.wait(); s.p=None
def plan(v):
    sh=[list(x) for x in v['shots']]
    if v.get('vo'):
        t=0. if v.get('sync') else .15; P=[]
        for s,a,b in v['vo']: P.append((t,s,a,b)); t+=b-a+v.get('gap',.5)
        D=t-v.get('gap',.5)+(.45 if v.get('sync') else .75); have=sum(x[2]-x[1] for x in sh); sh[-1][2]+=D-have
    elif v.get('room'): P=[]
    else:
        P=[];t=0
        for s,a,b,c in sh: P.append((t,s,a,b)); t+=b-a
        sh[-1][2]+=.45                       # a breath after the last word
    st=[0.]; 
    for x in sh: st.append(st[-1]+x[2]-x[1])
    if v.get('rel'): steps=[(a+.15,min(b+.15,st[-1]),t) for a,b,t in v['steps']]
    else:
        steps=[]
        for a,b,t in v['steps']:
            i=next(i for i,x in enumerate(sh) if x[1]-.01<=a<=x[2]); steps.append((max(0,st[i]+a-sh[i][1]),min(st[-1],st[i]+b-sh[i][1]),t))
    return sh,P,steps,st
def shots(sh):
    return [Port(s,a,b,1080,Tall.PH,c['oy']) if c.get('mode')=='port' else Shot(s,a,b,1080,Tall.PH,c,push=.05 if c.get('mode') in('one','fix') else 0) for s,a,b,c in sh]
def pv(X,w,n):
    i=0;m=n
    while m>=X[i].n: m-=X[i].n; i+=1
    return w.wrap(X[i].still(m),n/FPS)
QS=eval(os.environ.get('QS','(.06,.3,.55,.8,.95)'))
if __name__=='__main__':
    ks=sys.argv[2:] or [v['k'] for v in V]
    for v in V:
        k=v['k']
        if k not in ks: continue
        if 'p' in sys.argv[1]:
            sh,P,steps,st=plan(v); X=shots(sh); N=sum(x.n for x in X); w=Tall(v['head'],steps); im=[pv(X,w,int(N*q)) for q in QS];  cv2.imwrite(f'prev/{k}.jpg',cv2.resize(np.hstack(im),(270*len(QS),480),interpolation=cv2.INTER_AREA),[1,85]); print(k,round(N/30,1),[round(x.lost,2) for x in X],flush=True); continue
        o=f'out/{k}.mp4'
        if os.path.exists(o) and 'f' not in sys.argv[1]: continue
        T=time.time(); sh,P,steps,st=plan(v); X=shots(sh); D=render(X,f'tmp/{k}.v.mp4',1080,1398,wrap=Tall(v['head'],steps),crf=17); a=time.time()-T
        raw=[(st[i],s,p,q,-24) for i,(s,p,q,c) in enumerate(sh)] if v.get('room') else []
        r=mix(D,P,v['trk'][0],v['trk'][1],f'tmp/{k}.wav',raw=raw,drive=[(0,D)] if v.get('room') else [],bed=-17.,gap=-9.); join(f'tmp/{k}.v.mp4',f'tmp/{k}.wav',o); os.remove(f'tmp/{k}.v.mp4')
        print(k,round(D,1),'s',round(os.path.getsize(o)/1e6,1),'MB',r,'took',round(a),'+',round(time.time()-T-a),flush=True)
