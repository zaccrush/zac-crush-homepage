"""Original score, played from GeneralUser GS. score(dur, sections, bpm, key, order, theme, hits) -> stereo float32 48k
sections: [(t0,t1,'drive'|'talk'|'rest'|'end')]"""
import numpy as np, tinysoundfont as T
from scipy.signal import fftconvolve,butter,sosfilt
SR=48000; SF='sf/GeneralUser-GS-main/GeneralUser-GS.sf2'
CH={'i':(0,3,7),'VI':(-4,0,3),'III':(3,7,10),'VII':(-2,2,5),'iv':(5,8,12),'V':(-5,-1,2),'v':(-5,-2,2)}
ORD={1:['i','VI','III','VII'],2:['i','i','VI','VII'],3:['i','III','VII','iv'],4:['i','VI','iv','V']}
# themes in eighths, scale steps as semitones from the chord root's nearest scale tone; None = rest
TH={1:[[7,None,8,7,3,None,2,3],[3,None,5,3,0,None,-1,0],[7,None,10,8,7,None,3,5],[5,None,7,5,2,None,3,2]],
    2:[[0,3,7,None,8,7,3,None],[0,3,8,None,7,5,3,None],[3,7,10,None,12,10,7,None],[2,5,10,None,8,7,5,None]],
    3:[[12,None,10,8,7,None,None,3],[8,None,7,5,3,None,None,0],[7,None,5,3,10,None,None,7],[5,None,3,2,5,None,None,2]]}
PR=dict(cb=(0,43),vc=(1,42),str=(2,48),spic=(3,48),horn=(4,60),bone=(5,57),timp=(6,47),taiko=(7,116),hi=(8,48),brs=(10,61),choir=(11,52),low=(12,58))
def play(ev,dur):
    s=T.Synth(samplerate=SR,gain=-6); f=s.sfload(SF)
    for n,(c,p) in PR.items(): s.program_select(c,f,0,p); s.control_change(c,91,0); s.control_change(c,93,0)
    s.program_select(9,f,128,0)
    for c,pan in ((0,70),(1,78),(2,52),(3,44),(4,40),(5,84),(6,60),(7,64),(8,34),(10,74),(11,64),(12,60)): s.control_change(c,10,pan)
    ev=sorted(ev,key=lambda e:(e[0],e[1])); out=[];pos=0;n=int(dur*SR)
    for t,on,c,k,v in ev:
        i=min(n,int(t*SR))
        if i>pos: out.append(np.frombuffer(bytes(s.generate(i-pos)),dtype=np.float32).copy()); pos=i
        (s.noteon(c,int(k),int(v)) if on else s.noteoff(c,int(k)))
    if n>pos: out.append(np.frombuffer(bytes(s.generate(n-pos)),dtype=np.float32).copy())
    return np.concatenate(out).reshape(-1,2)
def hall(x,rt=2.1,mix=.22):
    r=np.random.default_rng(4); L=int(rt*SR); t=np.arange(L)/SR; w=np.exp(-6.9*t/rt)
    ir=np.stack([sosfilt(butter(1,[180,5200],'bp',fs=SR,output='sos'),r.standard_normal(L)*w) for _ in 'LR'],1); ir[:int(.018*SR)]=0; ir/=np.sqrt((ir**2).sum(0))
    wet=np.stack([fftconvolve(x[:,c],ir[:,c])[:len(x)] for c in (0,1)],1); return x*(1-mix*.4)+wet*mix*1.6
def boom(f0=120,f1=42,d=2.2,a=1.):
    t=np.arange(int(d*SR))/SR; f=f1+(f0-f1)*np.exp(-t*16); y=np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-t*3.2)
    y+=.30*np.random.default_rng(1).standard_normal(len(t))*np.exp(-t*26); return np.tanh(y*1.3)*a
def riser(d,a=.5):
    n=int(d*SR); t=np.arange(n)/n; x=np.random.default_rng(2).standard_normal(n); X=np.zeros(n)
    for i,(lo,hi) in enumerate([(150,500),(400,1300),(1200,3500)]):
        X+=sosfilt(butter(2,[lo,hi],'bp',fs=SR,output='sos'),x)*np.clip(t*1.4-.3*i,0,1)**2
    return X*a*np.minimum(1,(1-t)*60)
def score(dur,sections,bpm=96,key=38,order=1,theme=1,hits=(),seed=0):
    rng=np.random.default_rng(seed); b=60/bpm; bar=4*b; ev=[]; tail=4
    def nt(n,t,d,k,v):
        c=PR[n][0]; v=np.clip(v+rng.integers(-5,6),12,124); t=max(0,t+rng.normal(0,.004)); ev.append((t,1,c,k,v)); ev.append((t+d,0,c,k,0))
    def kind(t):
        for a,z,q in sections:
            if a-1e-3<=t<z-1e-3: return q
        return 'rest'
    nb=int(np.ceil(dur/bar))+1
    for i in range(nb):
        t0=i*bar; q=kind(t0+.02); ch=CH[ORD[order][i%4]]; r=key+ch[0]; mel=TH[theme][i%4]; phase=(i//4)%4
        half=lambda t:kind(t)
        for e in range(8):
            t=t0+e*b/2; q=kind(t)
            if q=='rest' or t>=dur: continue
            tone=[0,0,ch[2]-ch[0],0,ch[1]-ch[0],0,ch[2]-ch[0],12][e]
            if q=='talk':
                # soft low pulse that always moves, theme low in the cellos every other phrase
                nt('spic',t,b*.22,r+12+tone,62 if e%4 else 78)
                if e%2==0: nt('hi',t,b*.2,r+24+tone,64)
                if e in (0,3,6): nt('cb',t,b*.45,r-0,58)
                if e in (0,): nt('timp',t,b,r if r>=36 else r+12,34); 
                if e==0: nt('taiko',t,b,43,40)
                if e==5 and i%2: nt('taiko',t,b,40,28)
                m=mel[e]
                if phase%2==1 and m is not None: nt('vc',t,b*.95,key+12+m,74); nt('horn',t,b*.95,key+24+m,40)
                if phase%2==0 and e in (0,4): nt('vc',t,b*1.9,key+12+[ch[1],ch[2]][e//4],44)
            else:
                g=1.0 if q=='drive' else .92
                for s16 in (0,1): nt('spic',t+s16*b/4,b*.17,r+12+(tone if s16==0 else 0),(98 if (e*2+s16)%6==0 else 76)*g)
                if e in (0,3,6): nt('cb',t,b*.7,r,104*g); nt('bone',t,b*.6,r+12,84*g); nt('taiko',t,b,45 if e==0 else 41,(118 if e==0 else 96)*g)
                if e in (0,6): nt('timp',t,b,r+12 if r<41 else r,92*g)
                if e in (2,5,7): nt('taiko',t,b*.5,50,58*g)
                for s16 in (0,1): nt('hi',t+s16*b/4,b*.15,r+36+([0,ch[1]-ch[0],ch[2]-ch[0],12][(e*2+s16)%4]),(92 if (e*2+s16)%6==0 else 70)*g)
                if e in (0,3,6): nt('low',t,b*.5,r+12,100*g); nt('brs',t,b*.42,r+24,(104 if e==0 else 88)*g); nt('brs',t,b*.42,r+24+ch[2]-ch[0],84*g)
                if e==0:
                    for c in ch: nt('choir',t,bar*.97,key+24+c,70*g)
                    if i%2==0 or kind(max(0,t-.3))!=q: ev.append((t,1,9,49,int(92*g)))
                m=mel[e]
                if m is not None:
                    nt('horn',t,b*.95,key+24+m,108*g); nt('brs',t,b*.9,key+36+m,74*g); nt('vc',t,b*.95,key+12+m,88*g)
                if e in (0,4): 
                    for c in ch: nt('str',t,b*2,key+24+c,66*g)
    for h in hits:
        if h[1]=='boom' and (len(h)<3 or h[2]>=.5):
            for n,k,v in (('low',key,112),('low',key+7,104),('brs',key+12,108),('brs',key+19,96),('horn',key+12,110),('cb',key-0,115),('timp',key+12 if key<41 else key,112),('taiko',43,120)): nt(n,h[0],1.5,k,v)
            ev.append((h[0],1,9,49,96))
    x=play(ev,dur+tail); x=hall(x)
    lay=np.zeros_like(x)
    for h in hits:
        t,k=h[0],h[1]
        if k=='boom': y=boom(a=h[2] if len(h)>2 else .5); i=int(t*SR); y=y[:max(0,len(lay)-i)]; lay[i:i+len(y)]+=y[:,None]
        if k=='rise': d=h[2]; y=riser(d,h[3] if len(h)>3 else .25); i=int((t-d)*SR); lay[max(0,i):max(0,i)+len(y)]+=y[max(0,-i):][:,None] if i<0 else y[:,None]
    x=x/ (np.sqrt((x**2).mean())+1e-9)*.08
    return (x+lay*.35).astype(np.float32)
if __name__=='__main__':
    import soundfile as sf
    y=score(30,[(0,10,'drive'),(10,20,'talk'),(20,28,'end')],hits=[(0,'boom',.8),(20,'rise',2),(20,'boom',.8)]); sf.write('au/test_score.wav',y,SR); print(y.shape,abs(y).max())
