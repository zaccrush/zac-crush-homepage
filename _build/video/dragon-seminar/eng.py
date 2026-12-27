"""Technique-video engine. No hard cuts: shots dissolve. Real frames only. uint8 OpenCV."""
import cv2,json,subprocess,numpy as np,os
from PIL import Image,ImageDraw,ImageFont
from scipy.ndimage import gaussian_filter1d,median_filter
FPS=30; SR=48000
INK=(10,31,58); RED=(210,20,44); WHITE=(255,255,255); QUIET=(185,198,216)
SRC={l.split()[0]:l.split()[1] for l in open('takes.tsv')}
T0={l.split()[0]:float(l.split()[2]) for l in open('takes.tsv')}; T1={l.split()[0]:float(l.split()[3]) for l in open('takes.tsv')}
def _mk():
    x=np.arange(256)/255.; md=np.clip(1-abs(x-.5)/.42,0,1); hi=np.clip((x-.55)/.45,0,1)
    from scipy.interpolate import PchipInterpolator as P
    c=P([0,.25,.6,1],[0,.222,.632,1]); return [np.uint8(np.clip(c(np.clip(x+m*md+h*hi,0,1)),0,1)*255+.5) for m,h in ((.0,.0),(-.018,-.012),(.008,.008))]
LUTS=np.stack(_mk(),1).reshape(1,256,3); _s=1.09; _l=np.array([.0722,.7152,.2126]); SAT=np.float32(np.eye(3)*_s+(1-_s)*np.tile(_l,(3,1)))
def grade(o): return cv2.transform(cv2.LUT(o,LUTS),SAT)
def font(size,w=800,wd=100):
    f=ImageFont.truetype('fonts/archivo.ttf',size); ax=f.get_variation_axes(); v=[]
    for a in ax:
        n=a['name'].decode() if isinstance(a['name'],bytes) else a['name']; v.append(w if 'eight' in n else wd)
    f.set_variation_by_axes(v); return f
class Take:
    """a continuous stretch of one recording with a smooth virtual camera"""
    def __init__(s,k,a,b,W,H,zoom=1.42,hmin=700,hmax=900,dy=0.0,dx=0.0,fix=None,kx=None):
        s.k,s.a,s.b,s.W,s.H=k,a,b,W,H; s.n=int(round((b-a)*FPS)); tr=json.load(open(f'mz/{k}.trk.json'))
        ts=np.array([o[0] for o in tr]); dt=ts[1]-ts[0]; bx=[sorted(o[1],key=lambda q:-(q[2]-q[0])*(q[3]-q[1]))[:2] for o in tr]
        # the box that holds both of them, looking half a second either way so nobody slips out of frame
        E=np.full((len(ts),4),np.nan); r=int(round(.55/dt))
        for i in range(len(ts)):
            q=[z for j in range(max(0,i-r),min(len(ts),i+r+1)) for z in bx[j]]
            if q: q=np.array(q); E[i]=[np.percentile(q[:,0],12),np.percentile(q[:,1],15),np.percentile(q[:,2],88),np.percentile(q[:,3],85)]
        def sm(v,med,sig):
            g=~np.isnan(v); v=np.interp(np.arange(len(v)),np.where(g)[0],v[g]); return gaussian_filter1d(median_filter(v,med,mode='nearest'),sig,mode='nearest')
        E=np.stack([sm(E[:,j],5,3.2) for j in range(4)],1); need=np.maximum((E[:,3]-E[:,1])*zoom,((E[:,2]-E[:,0])+110)*H/W)
        t=np.arange(-20,s.n+20)/FPS+(a-T0[k]); I=lambda v:np.interp(t,ts,v)
        Hh=np.clip(gaussian_filter1d(I(sm(need,9,8)),30),hmin,hmax); X=gaussian_filter1d(I((E[:,0]+E[:,2])/2),18)+dx*Hh*W/H; Y=gaussian_filter1d(I((E[:,1]+E[:,3])/2),18)+dy*Hh
        if fix: Hh[:]=fix
        if kx: q=np.array(kx,float); X=gaussian_filter1d(np.interp(t+T0[k],q[:,0],q[:,1]),5)
        w=Hh*W/H; w=np.minimum(w,1916); Hh=w*H/W
        X=np.clip(X,w/2+1,1919-w/2); Y=np.clip(Y,Hh/2+1,1079-Hh/2)
        s.X=gaussian_filter1d(X,10)[20:];s.Y=gaussian_filter1d(Y,10)[20:];s.w=w[20:]; s.c=None;s.pos=-1
    def frame(s,i):
        """i may run past n while the shot dissolves out"""
        want=i
        if s.c is None:
            s.c=cv2.VideoCapture(f'src/{SRC[s.k]}.mov'); s.c.set(cv2.CAP_PROP_POS_MSEC,(s.a+i/FPS)*1000); s.pos=want-1
        if s.pos<want:
            while s.pos<want: ok=s.c.grab(); s.pos+=1
            if ok:
                f=s.c.retrieve()[1]; s.f=cv2.resize(f,(2880,1620),interpolation=cv2.INTER_AREA) if f.shape[1]!=2880 else f
        j=min(max(i,0),len(s.X)-1); z=s.W/s.w[j]/1.5
        M=np.float32([[z,0,s.W/2-z*1.5*s.X[j]],[0,z,s.H/2-z*1.5*s.Y[j]]])
        o=cv2.warpAffine(s.f,M,(s.W,s.H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REFLECT)
        b=cv2.GaussianBlur(o,(0,0),1.2); return grade(cv2.addWeighted(o,1.3,b,-.3,0))
class Clip:
    """a stretch of one of his finished films (competition proof)"""
    def __init__(s,path,a,b,W,H,crop=None): s.p,s.a,s.b,s.W,s.H,s.crop=path,a,b,W,H,crop; s.n=int(round((b-a)*FPS)); s.c=None
    def frame(s,i):
        if s.c is None: s.c=cv2.VideoCapture(s.p); s.c.set(cv2.CAP_PROP_POS_FRAMES,int(round(s.a*FPS))); s.pos=-1
        while s.pos<i:
            ok,f=s.c.read(); s.pos+=1
            if ok: s.f=f
        f=s.f
        if s.crop: x,y,w,h=s.crop; f=f[y:y+h,x:x+w]
        return f if f.shape[:2]==(s.H,s.W) else cv2.resize(f,(s.W,s.H),interpolation=cv2.INTER_LANCZOS4)
class Card:
    """ink title card: words rise and settle; one red bar draws across"""
    def __init__(s,dur,W,H,big,small='',num=None,size=None):
        s.n=int(round(dur*FPS)); s.W,s.H=W,H; s.bg=np.full((H,W,3),INK[::-1],np.uint8)
        fz=size or (150 if W>H else 120); f=font(fz,850,112); lines=big.split('\n'); s.L=[]
        lh=int(fz*1.02); y=H//2-lh*len(lines)//2-(20 if small else 0); x=int(W*.09)
        s.bar=(x,y-52,130,12)
        for l in lines: s.L.append(text(l,f,WHITE,x,y,W,H)); y+=lh
        if small: s.L.append(text(small,font(int(fz*.34),560,100),QUIET,x,y+26,W,H))
    def frame(s,i):
        o=s.bg.copy(); x,y,w,h=s.bar; e=ease(i/16); cv2.rectangle(o,(x,y),(x+max(1,int(w*e)),y+h),RED[::-1],-1)
        for j,l in enumerate(s.L):
            e=ease((i-4-3*j)/18)
            if e>0: put(o,l,e,int(round((1-e)*26)))
        return o
def ease(t): t=min(max(t,0),1); return 1-(1-t)**3
def smooth(t): t=min(max(t,0),1); return t*t*(3-2*t)
def text(s,f,col,x,y,W,H):
    b=f.getbbox(s); w,h=b[2]+8,b[3]+12; im=Image.new('L',(w,h),0); ImageDraw.Draw(im).text((2,2),s,font=f,fill=255); return (np.array(im),col,x,y)
def put(o,l,a,dy=0,dx=0):
    m,col,x,y=l; x+=dx;y+=dy; H,W=o.shape[:2]; h=min(m.shape[0],H-y); w=min(m.shape[1],W-x)
    if h<=0 or w<=0 or y<0 or x<0: return
    r=o[y:y+h,x:x+w]; al=(m[:h,:w].astype(np.float32)*(a/255))[...,None]; r[:]=(r*(1-al)+np.float32(col[::-1])*al+.5).astype(np.uint8)
class Label:
    """lower third: ink box, red edge, move name and one line"""
    def __init__(s,t0,t1,big,small,W,H,x=90,y=None,fz=62):
        s.t0,s.t1=t0,t1; F=font(fz,850,108); G=font(int(fz*.62),600,100); wb=F.getbbox(big)[2]; ws=G.getbbox(small)[2] if small else 0
        w=max(wb,ws)+64; h=int(fz*1.25)+(int(fz*.84) if small else 0)+30; s.x,s.y,s.w,s.h=x,(y or H-70-h),w,h
        s.L=[text(big,F,WHITE,s.x+36,s.y+12,W,H)]+([text(small,G,QUIET,s.x+36,s.y+16+int(fz*1.22),W,H)] if small else [])
    def draw(s,o,t):
        a=min(smooth((t-s.t0)/.45),smooth((s.t1-t)/.45))
        if a<=0: return
        x,y,w,h=s.x,s.y,s.w,s.h; r=o[y:y+h,x:x+w]; k=np.full_like(r,INK[::-1]); r[:]=cv2.addWeighted(r,1-.94*a,k,.94*a,0)
        e=o[y:y+h,x:x+10]; e[:]=cv2.addWeighted(e,1-a,np.full_like(e,RED[::-1]),a,0)
        for l in s.L: put(o,l,a)
class Tall:
    """9:16: headline above, 4:5 picture, step line under it. The words never cover the picture."""
    PY,PH=330,1350
    def __init__(s,head,steps,place):
        s.bg=np.full((1920,1080,3),INK[::-1],np.uint8); lines=head.split('\n'); fz=96
        while max(font(fz,850,108).getbbox(l)[2] for l in lines)>960: fz-=2
        f=font(fz,850,108); y=s.PY-34-int(fz*1.04)*len(lines)
        for l in lines: put(s.bg,text(l,f,WHITE,58,y,1080,1920),1); y+=int(fz*1.04)
        cv2.rectangle(s.bg,(0,s.PY-10),(1080,s.PY-1),RED[::-1],-1)
        put(s.bg,text(place,font(31,560,100),QUIET,58,s.PY+s.PH+122,1080,1920),1)
        z=text('zaccrush.com',font(31,760,100),WHITE,0,s.PY+s.PH+122,1080,1920); put(s.bg,(z[0],z[1],1022-z[0].shape[1],z[3]),1)
        s.steps=[(a,b,text(t,font(56,800,104),WHITE,58,s.PY+s.PH+30,1080,1920)) for a,b,t in steps]
        for q in s.steps: assert q[2][0].shape[1]<1000,(q[2][0].shape)
    def wrap(s,pic,t):
        o=s.bg.copy(); o[s.PY:s.PY+s.PH]=pic
        for a,b,l in s.steps:
            al=min(smooth((t-a)/.3),smooth((b-t)/.3))
            if al>0: put(o,l,al)
        return o
def render(shots,out,W,H,labels=(),wrap=None,xf=.5,fade_in=0.0,fade_out=.5,crf=15,preset='slow',only=None):
    """shots overlap: each start = previous end; the outgoing one keeps running while the new one fades up over it"""
    st=[];t=0
    for s in shots: st.append(t); t+=s.n
    N=t; X=int(xf*FPS); ow,oh=(1080,1920) if wrap else (W,H)
    if only is None:
        p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{ow}x{oh}','-r','30','-i','-','-an',
          '-vf','scale=out_color_matrix=bt709:out_range=tv,format=yuv420p','-c:v','libx264','-preset',preset,'-crf',str(crf),'-g','60','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-movflags','+faststart',out],stdin=subprocess.PIPE)
    fr=range(N) if only is None else only; ims=[]
    for n in fr:
        i=max(j for j in range(len(shots)) if st[j]<=n); o=shots[i].frame(n-st[i])
        if i and n-st[i]<X:
            a=smooth((n-st[i]+1)/(X+1)); o=cv2.addWeighted(o,a,shots[i-1].frame(n-st[i-1]),1-a,0)
        T=n/FPS
        if labels: o=o.copy()
        for l in labels: l.draw(o,T)
        if wrap: o=wrap.wrap(o,T)
        g=1.0
        if fade_in and T<fade_in: g=smooth(T/fade_in)
        if fade_out and N/FPS-T<fade_out: g=min(g,smooth((N-1-n)/FPS/fade_out))
        if g<1: o=cv2.convertScaleAbs(o,alpha=g)
        if only is None: p.stdin.write(o.tobytes())
        else: ims.append(o)
    if only is not None: return ims
    p.stdin.close(); assert p.wait()==0; return N/FPS
