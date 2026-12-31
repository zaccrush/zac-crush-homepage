import numpy as np,os,json,soundfile as sf,subprocess
import spec
from spec import V
from caps import words
def au(src):
    f=f'au/{src}.flac'
    if not os.path.exists(f): subprocess.run(['ffmpeg','-v','error','-y','-i',f'dl/{src}.mov','-map','0:a:0','-c:a','flac',f],check=True)
    return f
E={}
def env(src):
    if src not in E:
        import resource
        f=au(src); I=sf.info(f); out=[]
        with sf.SoundFile(f) as h:
            st=I.samplerate//100
            for bl in h.blocks(blocksize=st*6000,dtype='float32',always_2d=True):
                m=bl.mean(1); m=m-np.convolve(m,np.ones(240)/240,'same') if len(m)>240 else m; n=len(m)//st; out.append((m[:n*st].reshape(n,st)**2).mean(1))
        E[src]=10*np.log10(np.convolve(np.concatenate(out),np.ones(5)/5,'same')+1e-9)
    return E[src]
def snap(src,t,lo,hi,A,B):
    e=env(src); r=e[int((A-4)*100):int((B+4)*100)]; l,s=np.percentile(r,6),np.percentile(r,78); ws=words(src); best=None
    for i in range(int((t+lo)*100),int((t+hi)*100)):
        u=i/100; n=(e[i-3:i+4].mean()-l)/(s-l); ins=any(w[0]+.07<u<w[1]-.07 for w in ws if abs(w[0]-u)<3)
        c=max(n,0)+.45*abs(u-t)+.2*ins
        if best is None or c<best[0]: best=(c,u,n)
    return best[1],round(best[2],2)
def ctx(src,t):
    ws=words(src); a=[w[2] for w in ws if t-1.6<w[0] and (w[0]+w[1])/2<t][-4:]; b=[w[2] for w in ws if (w[0]+w[1])/2>=t and w[0]<t+1.6][:4]; return ' '.join(a)+' || '+' '.join(b)
if __name__=='__main__':
    O={}
    for v in V:
        if v.get('room'): continue
        L=v['vo'] if v.get('vo') else [(x[0],x[1],x[2]) for x in v['shots']]
        N=[]; cont=False
        for j,(src,a,b) in enumerate(L):
            na,qa=(a,0) if (j and L[j-1][0]==src and abs(L[j-1][2]-a)<.02) else snap(src,a,-.6,.45,a,b)
            nb,qb=(b,0) if (j+1<len(L) and L[j+1][0]==src and abs(L[j+1][1]-b)<.02) else snap(src,b,-.6,.75,a,b)
            N.append((src,round(na,2),round(nb,2)))
            f='' if max(qa,qb)<.35 else '  <<<<'
            print(f"{v['k']:28s} {src} {a:.2f}>{na:.2f} ({qa}) {ctx(src,na)}   ##   {b:.2f}>{nb:.2f} ({qb}) {ctx(src,nb)}{f}")
        O[v['k']]=N
    json.dump(O,open('edges.json','w'))
