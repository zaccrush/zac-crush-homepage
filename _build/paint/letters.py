"""The headline of /websites/, in Brush: the lettering of the third poster on /tools/ (Zac, Dec 28, 2026). The font stands still; what's worked out here is when each part of it is painted."""
import io,math,pathlib,numpy as np
from PIL import Image,ImageDraw,ImageFont
from fontTools.ttLib import TTFont
from scipy.ndimage import gaussian_filter1d as g1
def face():
    f=TTFont(pathlib.Path(__file__).resolve().parents[2]/'assets/fonts/brush-latin.woff2'); f.flavor=None; b=io.BytesIO(); f.save(b); return b.getvalue()
FACE=face()
def font(s): return ImageFont.truetype(io.BytesIO(FACE),s)
FLAT=2/3       # even paint: paint.js multiplies a colour by .80 + .30 * thickness, so this leaves it exactly as it is
def letter(lines,seed,W=1700,last=.90,gap=.17,tilt=-2.0,edge=.014):
    """cover, time, thickness, 1 where it's the last word. All lines but the last are one size, as wide as the widest allows."""
    pad=int(W*.03); iw=W-2*pad; box=lambda t,s: font(s).getbbox(t,stroke_width=round(s*edge/2)); wide=lambda t,s: box(t,s)[2]-box(t,s)[0]
    s=int(min(iw/wide(t,400) for t in lines[:-1])*400); S=[s]*(len(lines)-1)+[int(iw*last/wide(lines[-1],400)*400)]
    cap=lambda s: box('H',s)[3]-box('H',s)[1]; rise=int(W*math.tan(math.radians(-tilt))); H=int(sum(cap(k)*(1+gap) for k in S)+rise+cap(S[0])*.7)
    r=np.random.default_rng(seed); c=np.zeros((H,W),'f4'); t=np.full((H,W),9.,'f4'); f=np.zeros((H,W),'f4'); y=cap(S[0])*.2+rise/2; now=0; X=np.arange(W,dtype='f4')[None]; Y=np.arange(H,dtype='f4')[:,None]
    for i,(txt,k) in enumerate(zip(lines,S)):
        F=font(k); st=round(k*edge/2); b=box('H',k); x0=pad-box(txt,k)[0]; end=i==len(lines)-1; now+=k*.35 if end else 0       # a breath before the last word
        for j,ch in enumerate(txt):
            if ch==' ': now+=k*.12; continue
            im=Image.new('L',(W,H)); x=x0+F.getlength(txt[:j+1])-F.getlength(ch); ImageDraw.Draw(im).text((x,y-b[1]),ch,font=F,fill=255,stroke_width=st,stroke_fill=255)
            im=im.rotate(-tilt,Image.BICUBIC,center=(W/2,y+cap(k)/2)); a=np.asarray(im,'f4')/255; q=np.nonzero(a>.02); u,v,m,n=q[1].min(),q[1].max(),q[0].min(),q[0].max()
            hair=g1(r.standard_normal(H),2.0)[:,None]*.16+g1(r.standard_normal(H),14)[:,None]*.25       # the brush lands with a ragged front
            p=np.clip(.72*(X-u)/(v-u+1)+.28*(Y-m)/(n-m+1)+hair,0,1); d=(v-u)+k*.25; tt=now+p*d; on=a>c; t=np.where(on,tt,t); f=np.where(on,float(end),f); c=np.maximum(c,a); now+=d*.86
        y+=cap(k)*(1+gap)
    return c,np.where(c>.02,t/now,9.),np.full((H,W),FLAT,'f4'),f
