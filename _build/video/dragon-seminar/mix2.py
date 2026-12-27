"""Music-only sound: one uncut stretch of a real track, starting on a bar, with low hits on the finishes."""
import sys,json,re,subprocess,numpy as np,soundfile as sf
from vids import *
from score import boom
SR=48000
def mix(k):
    v=build(k); D=sum(s.n for s in v['sh'])/FPS; g=G[v['track']]; x,_=sf.read(f"mus/{v['track']}.wav",dtype='float32'); s=int((g['t0']+v['start']*g['bar']-.012)*SR); N=int(D*SR); y=x[s:s+N].copy()
    if len(y)<N: y=np.vstack([y,np.zeros((N-len(y),2),np.float32)])
    # gentle ride: quiet passages come up a little so a phone speaker never goes silent
    w=SR//4; r=np.sqrt((y[:N//w*w].reshape(-1,w,2)**2).mean((1,2)))+1e-5; db=20*np.log10(r); from scipy.ndimage import gaussian_filter1d as gf
    db=gf(db,6,mode='nearest'); t=np.percentile(db,75); up=np.clip((t-3-db)*.55,0,5.5); up[db<t-22]=0; y*=(10**(np.interp(np.arange(N)/w,np.arange(len(up))+.5,gf(up,4))/20))[:,None].astype(np.float32)
    L=np.zeros(N+SR*5,np.float32); pk=np.percentile(abs(y),99.5)
    for a,q in v['hits']: b=boom(a=q); i=int(a*SR); L[i:i+len(b)]+=b[:len(L)-i]
    y+=(L[:N]/max(1e-6,abs(L).max())*pk*.55)[:,None]
    n=int(.012*SR); y[:n]*=np.linspace(0,1,n)[:,None]; n=int((.5 if v.get('wrap') else 1.4)*SR); y[-n:]*=(np.cos(np.linspace(0,np.pi/2,n))**1.2)[:,None]
    sf.write(f'tmp/{k}.wav',y,SR,subtype='FLOAT'); out=f'out/{k}.wav'
    def lvl(f): 
        r=subprocess.run(['ffmpeg','-hide_banner','-nostats','-i',f,'-af','ebur128=peak=true','-f','null','-'],capture_output=True,text=True).stderr[-900:]; return float(re.findall(r'I:\s+(-?[\d.]+)',r)[-1]),float(re.findall(r'LRA:\s+(-?[\d.]+)',r)[-1]),float(re.findall(r'Peak:\s+(-?[\d.]+)',r)[-1])
    gn=-13.5-lvl(f'tmp/{k}.wav')[0]
    for _ in range(2):
        subprocess.run(['ffmpeg','-v','error','-y','-i',f'tmp/{k}.wav','-af',f'volume={gn}dB,alimiter=limit=0.84:attack=3:release=90:level=false','-c:a','pcm_s24le','-ar','48000',out],check=True); a=lvl(out); gn+=-13.5-a[0]
    print(k,round(D,1),'s',v['track'],'I %.1f LRA %.1f TP %.1f'%a,'ride up to %.1f dB'%up.max(),flush=True)
for k in sys.argv[1:] or ALL: mix(k)
