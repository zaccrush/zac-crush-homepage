"""Bulk engine, Dec 31 2026: one spec line -> one finished Short or film. Real frames only, dissolves between shots, words at the top."""
import cv2,json,subprocess,os,hashlib,re,sys,numpy as np,soundfile as sf
from PIL import Image,ImageDraw,ImageFont
from scipy.ndimage import gaussian_filter1d as gf,median_filter as mf
from scipy.signal import butter,sosfiltfilt,stft,istft,lfilter
FPS=30;SR=48000;INK=(10,31,58);RED=(210,20,44);WHITE=(255,255,255);QUIET=(185,198,216)
VF="fps=30,"+open('/home/claude/w/vf.txt').read().strip().replace('hlg.cube','/home/claude/t/hlg.cube')
def smooth(t): t=min(max(t,0),1); return t*t*(3-2*t)
def ease(t): t=min(max(t,0),1); return 1-(1-t)**3
_f={}
def font(size,w=800,wd=100):
    if (size,w,wd) in _f: return _f[size,w,wd]
    f=ImageFont.truetype('fonts/archivo.ttf',size); v=[]
    for a in f.get_variation_axes():
        n=a['name'].decode() if isinstance(a['name'],bytes) else a['name']; v.append(w if 'eight' in n else wd)
    f.set_variation_by_axes(v); _f[size,w,wd]=f; return f
def text(s,f,col,x,y):
    b=f.getbbox(s); im=Image.new('L',(b[2]+8,b[3]+12),0); ImageDraw.Draw(im).text((2,2),s,font=f,fill=255); return (np.array(im),col,x,y)
def put(o,l,a=1,dy=0,dx=0):
    m,col,x,y=l; x+=dx;y+=dy; H,W=o.shape[:2]; h=min(m.shape[0],H-y); w=min(m.shape[1],W-x)
    if h<=0 or w<=0 or y<0 or x<0: return
    r=o[y:y+h,x:x+w]; al=(m[:h,:w].astype(np.float32)*(a/255))[...,None]; r[:]=(r*(1-al)+np.float32(col[::-1])*al+.5).astype(np.uint8)
# ---------- who is where
_S=None
def det(f):
    global _S
    if _S is None:
        import onnxruntime as ort; o=ort.SessionOptions(); o.intra_op_num_threads=2; _S=ort.InferenceSession('yolo11s.onnx',o)
    im=np.full((640,640,3),114,np.uint8); im[140:500]=f
    p=_S.run(None,{_S.get_inputs()[0].name:(im[:,:,::-1].transpose(2,0,1)[None]/255).astype(np.float32)})[0][0]; c=p[4]; k=c>.25; b=p[:4,k]; c=c[k]
    if not k.any(): return []
    x=(b[0]-b[2]/2)*3; y=(b[1]-b[3]/2-140)*3; w=b[2]*3; h=b[3]*3
    i=cv2.dnn.NMSBoxes(np.stack([x,y,w,h],1).tolist(),c.tolist(),.25,.6); return [[round(float(v)) for v in (x[j],y[j],x[j]+w[j],y[j]+h[j])] for j in np.array(i).flatten()]
def track(src,a,b):
    fn=f'trk/{src}_{a:.2f}_{b:.2f}.json'
    if os.path.exists(fn): return json.load(open(fn))
    p=subprocess.Popen(['ffmpeg','-v','error','-ss',f'{a}','-t',f'{b-a}','-i',f'dl/{src}.mov','-vf','fps=4,scale=640:360','-f','rawvideo','-pix_fmt','bgr24','-'],stdout=subprocess.PIPE,stdin=subprocess.DEVNULL); out=[]
    while True:
        r=p.stdout.read(640*360*3)
        if len(r)<640*360*3: break
        out.append([a+len(out)/4,det(np.frombuffer(r,np.uint8).reshape(360,640,3))])
    json.dump(out,open(fn,'w')); return out
def track_z(src,a,b):
    """the same boxes, each with the mean brightness of the chest as a fifth number: Zac wears white and red, his partner black"""
    fn=f'trk/{src}_{a:.2f}_{b:.2f}.z.json'
    if os.path.exists(fn): return json.load(open(fn))
    p=subprocess.Popen(['ffmpeg','-v','error','-ss',f'{a}','-t',f'{b-a}','-i',f'dl/{src}.mov','-vf','fps=4,scale=640:360','-f','rawvideo','-pix_fmt','bgr24','-'],stdout=subprocess.PIPE,stdin=subprocess.DEVNULL); out=[]
    while True:
        r=p.stdout.read(640*360*3)
        if len(r)<640*360*3: break
        im=np.frombuffer(r,np.uint8).reshape(360,640,3); L=[]
        for z in det(im):
            x0,y0,x1,y1=[v/3 for v in z[:4]]; w,h=x1-x0,y1-y0; c=im[int(max(0,y0+.17*h)):int(y0+.42*h)+1,int(max(0,x0+.25*w)):int(x1-.25*w)+1]; L.append([float(v) for v in z[:4]]+[float(c.mean()) if c.size else 0.])
        out.append([a+len(out)/4,L])
    json.dump(out,open(fn,'w')); return out
class Shot:
    """cam: dict(mode='two',x=(x0,x1),y=(y0,y1)) follows the pair | dict(mode='one',at=(x,y)) follows one person | dict(mode='fix',c=(x,y),h=H)"""
    def __init__(s,src,a,b,W,H,cam,push=.0):
        s.lost=0;s.src,s.a,s.b,s.W,s.H=src,a,b,W,H; s.n=int(round((b-a)*FPS)); N=s.n+20; t=a+np.arange(N)/FPS; ar=W/H
        m=cam.get('mode','two')
        if m=='fix': X=np.full(N,float(cam['c'][0]));Y=np.full(N,float(cam['c'][1]));Hh=np.full(N,float(cam['h']))
        else:
            tr=track(src,a,b+.7); ts=np.array([o[0] for o in tr]); E=np.full((len(ts),4),np.nan)
            if m=='one':
                p=np.array(cam['at'],float); r=cam.get('r',150)
                for i,(q,bx) in enumerate(tr):
                    c=[(np.hypot((z[0]+z[2])/2-p[0],(z[1]+min(z[3],z[1]+260))/2-p[1]),z) for z in bx if (z[3]-z[1])>90]
                    if c and min(c)[0]<r: z=min(c)[1]; E[i]=z; p=.5*p+.5*np.array([(z[0]+z[2])/2,(z[1]+min(z[3],z[1]+260))/2])
            elif m=='zac':
                tr=track_z(src,a,b+.7); P=np.full((len(ts),4),np.nan); lp=None
                for i,(q,bx) in enumerate(tr[:len(ts)]):
                    up=[z for z in bx if z[1]<470 and z[3]-z[1]>370 and 380<(z[0]+z[2])/2<1800]; me=[z for z in up if z[4]>cam.get('br',105)]
                    if not me and lp is not None: me=[z for z in bx if z[4]>cam.get('br',105) and abs((z[0]+z[2])/2-lp)<170 and z[3]-z[1]>170 and z[1]<700 and z[3]<1000]
                    if me:
                        z=min(me,key=lambda z:abs((z[0]+z[2])/2-(lp if lp is not None else 960))); E[i]=z[:4]; lp=(z[0]+z[2])/2
                    if up: q=np.array(up)[:,:4]; P[i]=[q[:,0].min(),q[:,1].min(),q[:,2].max(),q[:,3].max()]
            else:
                x0,x1=cam.get('x',(0,1920)); y0,y1=cam.get('y',(700,1081)); k=[sorted([z for z in bx if x0<(z[0]+z[2])/2<x1 and y0<z[3]<=y1 and (z[2]-z[0])*(z[3]-z[1])>cam.get('min',14000) and z[1]<cam.get('top',1080) and z[3]-z[1]>cam.get('mh',0)],key=lambda z:-(z[2]-z[0])*(z[3]-z[1]))[:2] for _,bx in tr]
                for i in range(len(ts)):
                    q=[z for j in range(max(0,i-2),min(len(ts),i+3)) for z in k[j]]
                    if q: q=np.array(q); E[i]=[np.percentile(q[:,0],12),np.percentile(q[:,1],15),np.percentile(q[:,2],88),np.percentile(q[:,3],85)]
            s.lost=float(np.isnan(E[:,0]).mean())
            def sm(v,md,sg):
                g=~np.isnan(v); assert g.any(),(src,a,'nobody found'); v=np.interp(np.arange(len(v)),np.where(g)[0],v[g]); return gf(mf(v,md,mode='nearest'),sg,mode='nearest')
            E=np.stack([sm(E[:,j],5,3.) for j in range(4)],1); I=lambda v:np.interp(t,ts,v)
            if m=='zac':
                P=np.stack([sm(P[:,j],5,3.) for j in range(4)],1); need=np.clip((P[:,3]-P[:,1])*1.15,600,740); zc=(E[:,0]+E[:,2])/2; cx=np.clip((P[:,0]+P[:,2])/2,zc-.17*need*ar,zc+.17*need*ar); cy=E[:,1]+.36*need
            elif m=='one': need=np.full(len(ts),float(cam.get('h',620))); cy=E[:,1]+cam.get('off',.22)*need+0.0; cx=(E[:,0]+E[:,2])/2
            else: need=np.maximum((E[:,3]-E[:,1])*cam.get('zoom',1.42),((E[:,2]-E[:,0])+110)/ar); cx=(E[:,0]+E[:,2])/2; cy=(E[:,1]+E[:,3])/2+cam.get('dy',.06)*need
            Hh=np.clip(gf(I(sm(need,9,8)),30,mode='nearest'),cam.get('hmin',740),cam.get('hmax',1074)); X=gf(I(cx),20,mode='nearest')+cam.get('dx',0)*Hh*ar; Y=gf(I(cy),24,mode='nearest')
        if push: Hh=Hh*(1-push*np.linspace(0,1,N))
        w=np.minimum(Hh*ar,1916); Hh=w/ar; bnd=cam.get('bound',(0,1920)); X=np.clip(X,bnd[0]+w/2+1,bnd[1]-1-w/2); Y=np.clip(Y,Hh/2+1,1079-Hh/2)
        s.X,s.Y,s.w=gf(X,8,mode='nearest'),gf(Y,8,mode='nearest'),gf(w,8,mode='nearest'); s.p=None;s.pos=-1;s.f=None
        hh=s.w*H/W; m=6; s.ox=int(max(0,(s.X-s.w/2).min()-m))//2*2; s.oy=int(max(0,(s.Y-hh/2).min()-m))//2*2; s.cw=int(min(1920,(s.X+s.w/2).max()+m)-s.ox)//2*2; s.ch=int(min(1080,(s.Y+hh/2).max()+m)-s.oy)//2*2
    def still(s,i):
        s.p=subprocess.Popen(['ffmpeg','-v','error','-ss',f'{s.a+i/FPS}','-i',f'dl/{s.src}.mov','-an','-frames:v','1','-vf',VF.replace('fps=30,',f'crop={s.cw}:{s.ch}:{s.ox}:{s.oy},'),'-f','rawvideo','-pix_fmt','bgr24','-'],stdout=subprocess.PIPE,stdin=subprocess.DEVNULL); s.pos=i-1; o=s.frame(i); s.close(); s.pos=-1; return o
    def frame(s,i):
        if s.p is None: s.p=subprocess.Popen(['ffmpeg','-v','error','-threads','2','-ss',f'{s.a}','-t',f'{s.b-s.a+1}','-i',f'dl/{s.src}.mov','-an','-vf',VF.replace('fps=30,',f'fps=30,crop={s.cw}:{s.ch}:{s.ox}:{s.oy},'),'-f','rawvideo','-pix_fmt','bgr24','-'],stdout=subprocess.PIPE,stdin=subprocess.DEVNULL,bufsize=1<<23)
        while s.pos<i:
            r=s.p.stdout.read(s.cw*s.ch*3); s.pos+=1
            if len(r)==s.cw*s.ch*3: s.f=np.frombuffer(r,np.uint8).reshape(s.ch,s.cw,3)
        j=min(i,len(s.X)-1); z=s.W/s.w[j]; M=np.float32([[z,0,s.W/2-z*(s.X[j]-s.ox)],[0,z,s.H/2-z*(s.Y[j]-s.oy)]])
        o=cv2.warpAffine(s.f,M,(s.W,s.H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REFLECT); b=cv2.GaussianBlur(o,(0,0),1.2*max(1,z/1.5)); return cv2.addWeighted(o,1.4,b,-.4,0)
    def close(s):
        if s.p: s.p.kill(); s.p.stdout.close(); s.p.wait(); s.p=None; s.f=None
class Card:
    def __init__(s,dur,W,H,big,small='',size=None):
        s.n=int(round(dur*FPS)); s.bg=np.full((H,W,3),INK[::-1],np.uint8); fz=size or 140; F=font(fz,850,112); L=big.split('\n'); s.L=[]
        while max(F.getbbox(l)[2] for l in L)>W*.84: fz-=4; F=font(fz,850,112)
        lh=int(fz*1.02); y=H//2-lh*len(L)//2-(20 if small else 0); x=int(W*.08); s.bar=(x,y-52,130,12)
        for l in L: s.L.append(text(l,F,WHITE,x,y)); y+=lh
        if small: s.L.append(text(small,font(max(34,int(fz*.32)),560,100),QUIET,x,y+26))
    def frame(s,i):
        o=s.bg.copy(); x,y,w,h=s.bar; cv2.rectangle(o,(x,y),(x+max(1,int(w*ease(i/16))),y+h),RED[::-1],-1)
        for j,l in enumerate(s.L):
            e=ease((i-4-3*j)/18)
            if e>0: put(o,l,e,int(round((1-e)*26)))
        return o
    def close(s): pass
class Label:
    def __init__(s,t0,t1,big,small='',x=84,y=64,fz=60):
        s.t0,s.t1=t0,t1; F=font(fz,850,108); G=font(int(fz*.58),600,100); w=max(F.getbbox(big)[2],G.getbbox(small)[2] if small else 0)+64; h=int(fz*1.25)+(int(fz*.8) if small else 0)+28
        s.x,s.y,s.w,s.h=x,y,w,h; s.L=[text(big,F,WHITE,x+34,y+11)]+([text(small,G,QUIET,x+34,y+14+int(fz*1.22))] if small else [])
    def draw(s,o,t):
        a=min(smooth((t-s.t0)/.4),smooth((s.t1-t)/.4))
        if a<=0: return
        r=o[s.y:s.y+s.h,s.x:s.x+s.w]; r[:]=cv2.addWeighted(r,1-.94*a,np.full_like(r,INK[::-1]),.94*a,0); e=r[:,:10]; e[:]=cv2.addWeighted(e,1-a,np.full_like(e,RED[::-1]),a,0)
        for l in s.L: put(o,l,a)
class Tall:
    """1080x1920. Title and the changing line sit between y 235 and 515; the picture fills everything under them."""
    PY,PH=522,1398
    def __init__(s,head,steps):
        s.bg=np.full((1920,1080,3),INK[::-1],np.uint8); L=head.split('\n'); fz=88
        while max(font(fz,850,108).getbbox(l)[2] for l in L)>884: fz-=2
        F=font(fz,850,108); y=s.PY-92-int(fz*1.02)*len(L)-8
        for l in L: put(s.bg,text(l,F,WHITE,96,y)); y+=int(fz*1.02)
        cv2.rectangle(s.bg,(0,s.PY-8),(1080,s.PY-1),RED[::-1],-1); s.steps=[]
        for a,b,t in steps:
            q=50
            while font(q,760,102).getbbox(t)[2]>884: q-=1
            assert q>=38,(t,q); s.steps.append((a,b,text(t,font(q,760,102),(255,214,102) if False else WHITE,96,s.PY-84)))
    def wrap(s,pic,t):
        o=s.bg.copy(); o[s.PY:]=pic
        for a,b,l in s.steps:
            al=min(smooth((t-a)/.25),smooth((b-t)/.25))
            if al>0: put(o,l,al)
        return o
def render(shots,out,W,H,labels=(),wrap=None,xf=.4,fade_out=.35,crf=18,preset='veryfast',only=None):
    st=[];t=0
    for s in shots: st.append(t); t+=s.n
    N=t; X=int(xf*FPS); ow,oh=(1080,1920) if wrap else (W,H); ims=[]
    if only is None:
        p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{ow}x{oh}','-r','30','-i','-','-an','-vf','scale=out_color_matrix=bt709:out_range=tv,format=yuv420p','-c:v','libx264','-preset',preset,'-crf',str(crf),'-g','60','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-movflags','+faststart',out],stdin=subprocess.PIPE)
    for n in (range(N) if only is None else only):
        i=max(j for j in range(len(shots)) if st[j]<=n); k=n-st[i]; o=shots[i].frame(k)
        if i and k<X: a=smooth((k+1)/(X+1)); o=cv2.addWeighted(o,a,shots[i-1].frame(n-st[i-1]),1-a,0)
        elif i: shots[i-1].close()
        T=n/FPS
        if labels: o=o.copy()
        for l in labels: l.draw(o,T)
        if wrap: o=wrap.wrap(o,T)
        if fade_out and N/FPS-T<fade_out: o=cv2.convertScaleAbs(o,alpha=smooth((N-1-n)/FPS/fade_out))
        if only is None: p.stdin.write(o.tobytes())
        else: ims.append(o)
    for s in shots: s.close()
    if only is not None: return ims
    p.stdin.close(); assert p.wait()==0; return N/FPS
# ---------- his voice
def run(a): 
    r=subprocess.run(a,capture_output=True,text=True)
    if r.returncode: raise SystemExit(r.stderr[-1500:])
    return r.stderr
def voice(src,a,b):
    """a clean mono take of the wireless mic, room noise learnt from the quietest frames around it"""
    fn=f'vox/{src}_{a:.2f}_{b:.2f}.wav'
    if os.path.exists(fn): return sf.read(fn,dtype='float32')[0]
    if not os.path.exists(f'au/{src}.flac'): run(['ffmpeg','-v','error','-y','-i',f'dl/{src}.mov','-map','0:a:0','-c:a','flac',f'au/{src}.flac'])
    D=sf.info(f'au/{src}.flac').duration; pa=max(0,a-12); pb=min(D,b+12); r=f'tmp/{os.getpid()}'
    run(['ffmpeg','-v','error','-y','-ss',f'{pa}','-to',f'{pb}','-i',f'au/{src}.flac','-af','pan=mono|c0=0.5*c0+0.5*c1,volume=-6dB,adeclip=t=6:w=60:o=75,aresample=48000','-c:a','pcm_f32le',r+'r.wav'])
    x=sf.read(r+'r.wav',dtype='float32')[0]; x=sosfiltfilt(butter(4,75,'hp',fs=SR,output='sos'),x); N,H=2048,512
    f,t,Z=stft(x,SR,nperseg=N,noverlap=N-H); P=np.abs(Z)**2; e=P[(f>150)&(f<4000)].mean(0); noise=P[:,e<=np.percentile(e,8)].mean(1,keepdims=True)*1.3
    post=P/noise; prev=np.ones(P.shape[0]); G=np.empty_like(P); fl=10**(-10/20)
    for i in range(P.shape[1]): pr=.97*prev+.03*np.maximum(post[:,i]-1,0); gi=pr/(1+pr); prev=gi**2*post[:,i]; G[:,i]=np.maximum(gi,fl)
    k=np.hanning(7);k/=k.sum(); G=np.apply_along_axis(lambda c:np.convolve(c,k,'same'),0,G); y=istft(Z*G,SR,nperseg=N,noverlap=N-H)[1][:len(x)]
    sf.write(r+'d.wav',y,SR,subtype='FLOAT')
    eq=("arnndn=m=rn/rnnoise-models-master/beguiling-drafter-2018-08-30/bd.rnnn:mix=0.85,equalizer=f=220:t=q:w=0.9:g=-3,equalizer=f=450:t=q:w=1.0:g=-3,equalizer=f=2600:t=q:w=0.8:g=5,equalizer=f=5000:t=q:w=0.9:g=5,treble=g=4:f=8500:w=0.7,"
     "agate=threshold=-36dB:ratio=2.5:range=0.35:attack=5:release=400:knee=6,acompressor=threshold=-24dB:ratio=2.5:attack=10:release=180:makeup=3dB:knee=6,acompressor=threshold=-12dB:ratio=5:attack=2:release=70,dynaudnorm=f=400:g=15:p=0.7:m=6")
    run(['ffmpeg','-v','error','-y','-i',r+'d.wav','-af',eq,'-ar','48000','-c:a','pcm_f32le',r+'e.wav']); y=sf.read(r+'e.wav',dtype='float32')[0]; y=y[int((a-pa)*SR):int((b-pa)*SR)]; sf.write(fn,y,SR,subtype='FLOAT'); return y
GR=json.load(open('mus/grid.json')); _m={}
def mus(k):
    if k not in _m: _m.clear(); _m[k]=sf.read(f'mus/{k}.wav',dtype='float32')[0]
    return _m[k]
def ramp(n): return .5-.5*np.cos(np.pi*np.arange(n)/max(1,n))
def lvl(f): r=run(['ffmpeg','-hide_banner','-nostats','-i',f,'-af','ebur128=peak=true','-f','null','-'])[-900:]; return float(re.findall(r'I:\s+(-?[\d.]+)',r)[-1]),float(re.findall(r'Peak:\s+(-?[\d.]+)',r)[-1])
def mix(D,pieces,trk,bar,out,bed=-17.,gap=-8.,raw=(),drive=(),lufs=-12.,M=None):
    """pieces: (film_time, src, a, b) his voice. raw: (film_time, src, a, b, dB) room sound. drive: (t0,t1) where the music is up. One uncut stretch of a real track."""
    N=int(D*SR); V=np.zeros(N,np.float32); R=np.zeros((N,2),np.float32)
    for ft,src,a,b in pieces:
        y=voice(src,a,b).copy(); n=int(.05*SR); y[:n]*=ramp(n); n=int(.12*SR); y[-n:]*=ramp(n)[::-1]; o=int(ft*SR); y=y[:N-o]; V[o:o+len(y)]+=y
    for ft,src,a,b,db in raw:
        if not os.path.exists(f'au/{src}.flac'): run(['ffmpeg','-v','error','-y','-i',f'dl/{src}.mov','-map','0:a:0','-c:a','flac',f'au/{src}.flac'])
        x,_=sf.read(f'au/{src}.flac',start=int(a*SR),stop=int(b*SR),dtype='float32'); 
        if x.ndim==1: x=np.stack([x,x],1)
        x=sosfiltfilt(butter(2,90,'hp',fs=SR,output='sos'),x,axis=0); x=x/ (np.sqrt((x**2).mean())+1e-6)*10**(db/20); n=int(.3*SR); x[:n]*=ramp(n)[:,None]; x[-n:]*=ramp(n)[::-1][:,None]; o=int(ft*SR); x=x[:N-o]; R[o:o+len(x)]+=np.tanh(x*1.0)
    h=480; e=np.sqrt((V[:N//h*h].reshape(-1,h)**2).mean(1)); on=(e>10**(-36/20)).astype(float); K=len(on); sp=np.array([on[max(0,i-60):i+35].max() if K else 0 for i in range(K)]) if pieces else np.zeros(K); sp=gf(sp,18)
    if M is None:
        g=GR[trk]; x=mus(trk); s0=int((g['t0']+bar*g['bar']-.012)*SR); M=np.zeros((N,2),np.float32); y=x[s0:s0+N]; M[:len(y)]=y
        w=SR//4; r=np.sqrt((M[:N//w*w].reshape(-1,w,2)**2).mean((1,2)))+1e-4; r=np.exp(gf(np.log(r),6,mode='nearest')); M=M*.1/np.interp(np.arange(N)/w,np.arange(len(r))+.5,r)[:,None]   # music at an even -20 dB
    lv=np.where(sp>.5,bed,gap); tt=np.arange(K)/100
    for a,b in drive: lv[(tt>=a)&(tt<b)]=1.
    lv=gf(lv.astype(float),22,mode='nearest'); G=10**((lv+4)/20); n=60; G[-n:]*=ramp(n)[::-1]; G=np.interp(np.arange(N)/h,np.arange(K),G)
    B=sosfiltfilt(butter(2,[350,4200],'band',fs=SR,output='sos'),M,axis=0); M=M-B*(np.interp(np.arange(N)/h,np.arange(K),sp)*.45)[:,None]
    from score import boom; b=boom(a=.35); L=np.zeros(N,np.float32); L[:min(N,len(b))]=b[:N]
    y=V[:,None]+R+(M*G[:,None])+L[:,None]*.35; q=f'tmp/{os.getpid()}m.wav'; sf.write(q,y.astype(np.float32),SR,subtype='FLOAT'); gn=lufs-lvl(q)[0]
    for _ in range(2):
        run(['ffmpeg','-v','error','-y','-i',q,'-af',f'volume={gn}dB,alimiter=limit=0.84:attack=4:release=80:level=false','-ar','48000','-c:a','pcm_s24le',out]); a=lvl(out); gn+=lufs-a[0]
    m=np.repeat(sp>.9,h); rm=lambda z:20*np.log10(np.sqrt((z**2).mean())+1e-9); return dict(I=a[0],TP=a[1],voice_over_music=round(rm(V[:len(m)][m])-rm((M*G[:,None])[:len(m)][m]),1) if m.any() else None)
def join(v,a,out,crf=None):
    run(['ffmpeg','-v','error','-y','-i',v,'-i',a,'-map','0:v','-map','1:a','-c:v','copy','-c:a','aac','-b:a','256k','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-map_metadata','-1','-movflags','+faststart',out])
