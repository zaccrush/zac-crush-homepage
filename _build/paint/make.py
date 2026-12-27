"""Paints everything the top of /websites/ needs. Run by hand: gcc -O3 -ffast-math brush.c -o brush -lm && python3 make.py OUTDIR"""
import sys,json,os,numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter as gf, gaussian_filter1d as g1
from run import letter,paint
OUT=sys.argv[1]; os.makedirs(OUT,exist_ok=True); INFO={}
T3=[("I’LL BUILD THE",.98),("WEBSITE THAT",.98)]; E=("STORY.",.84)
WORDS={"":(T3+[("TELLS YOUR",.78),E],7),"fighter":(T3+[("TELLS YOUR FIGHT",1.05),E],21),"gym":(T3+[("TELLS YOUR GYM’S",1.05),E],11),
 "event":(T3+[("TELLS YOUR EVENT’S",1.12),E],5),"business":(T3+[("TELLS YOUR",.78),("BUSINESS’S",.86),E],9),"story":(T3+[("TELLS THE WHOLE",1.05),E],14)}
def fill(a,c,s=6):
    w=(c>.45)*1.0; o=a*w
    for k in (s,s*4,s*16): 
        n=gf(w,k); m=gf(o,k)/np.maximum(n,1e-6); a=np.where(w>0,a,np.where((n>1e-4),m,a)); w=np.where((w>0)|(n>1e-4),1.0,0.0); o=a*w
    return np.clip(a,0,1)
def save(p,c,*ch,q=80,aq=80):      # colour and see-through, for the plain pictures
    im=Image.fromarray(np.stack([np.clip(x,0,1)*255 for x in (*ch,c)],-1).round().astype('uint8'),'RGBA'); im.save(p,quality=q,alpha_quality=aq,method=6,exact=True); print(p,im.size,os.path.getsize(p)//1024,'KB')
def pack(p,c,t,z,width,q=62):
    """Three grey pictures on top of each other in one file: where the paint is, when it lands, how thick it is. Nothing see-through: browsers forget the colour of those pixels."""
    f=width/c.shape[1]; sz=(width,round(c.shape[0]*f)); im=Image.new('L',(sz[0],sz[1]*3))
    for i,x in enumerate((c,t,z)): im.paste(Image.fromarray((np.clip(x,0,1)*255).round().astype('uint8')).resize(sz,Image.LANCZOS),(0,sz[1]*i))
    im.save(p,quality=q,method=6); print(p,sz,os.path.getsize(p)//1024,'KB'); return sz
for k,(w,seed) in WORDS.items() if len(sys.argv)<3 else ():      # any second word: leave the letters alone
    c,t,z,f=letter(w,seed); ys=np.where((c>.5).sum(1)>14)[0]; y0,y1=max(0,ys[0]-14),ys[-1]+18; c,t,z,f=(q[y0:y1] for q in (c,t,z,f)); m=t[t<8].max(); t=np.where(t<8,t/m,0); c=np.where(t>0,c,np.minimum(c,.44))
    n='words'+('-'+k if k else ''); tt=gf(fill(t,c),1.0); pack(f'{OUT}/{n}.webp',c,tt,gf(z,1),1360); pack(f'{OUT}/{n}-s.webp',c,tt,gf(z,1),820)
    on=(f>.5)&(c>.6); INFO[k]=round(float((t[on].min()+t[(f<.5)&(c>.6)].max())/2),3); print(k,INFO[k],t[on].min()-t[(f<.5)&(c>.6)].max())
    # the finished words in the first colours, for a browser that can't draw them
    col=np.array([255,255,255.])*(1-f[...,None])+np.array([255,225,74.])*f[...,None]; im=np.concatenate([np.clip(col*(.80+.30*z)[...,None],0,255),c[...,None]*255],-1).astype('uint8')
    if not k: Image.fromarray(im,'RGBA').resize((1200,round(1200*im.shape[0]/1700)),Image.LANCZOS).save(f'{OUT}/words-still.webp',quality=80,method=6)
# the wall: six wide passes, each picks up where the last one ended
r=np.random.default_rng(3); W,H=1280,800; y,x=np.mgrid[0:H,0:W].astype('f4'); N=6; t=np.full((H,W),9.,'f4'); h=np.full((H,W),.5,'f4')
for i in range(N):
    cy=(i+.5)*H/N; hw=H/N*.72; wav=g1(r.standard_normal(W),90)*90+(x[0]-W/2)*-.045
    edge=g1(r.standard_normal((H,W)),2.2,axis=0)*3+g1(r.standard_normal((H,W)),60,axis=1)*26
    ins=np.abs(y-cy-wav[None])+edge<hw
    br=g1(r.standard_normal(H),1.1); br/=br.std(); lo=g1(r.standard_normal(H),14); lo/=lo.std()
    p=(x if i%2==0 else W-1-x)/W; tt=i*.135+p*.30+(br*.010+lo*.012)[:,None]+gf(r.standard_normal((H,W)),(.8,14))*.06
    tone=.5+.16*g1(r.standard_normal((H,W)),260,axis=1)*22+.10*(br*.7+lo)[:,None]
    n=ins&(t>8); t[ins]=np.minimum(t[ins],tt[ins]); h[ins]=tone[ins]
t[t>8]=1; t=(t-t.min())/(t.max()-t.min()); save(f'{OUT}/wall.webp',np.ones_like(t),np.clip(h,0,1),t,np.zeros_like(t),q=74)
# the photo's edges: fat strokes. wide = ragged on the left (computers), tall = ragged on top (phones)
def swathe(w,h,rows,seed,left):
    rr=np.random.default_rng(seed); S=[]; n=len(rows)
    for i,(cy,x0,x1) in enumerate(rows):
        a=(x1,cy*h+rr.uniform(-6,6)); b=(x0,cy*h+rr.uniform(-6,6)-10*(1 if left else -1)); a,b=((b,a) if i%2 else (a,b)); 
        S.append(f"{h/n*1.75:.0f} {i/n*.72:.4f} {i/n*.72+.30:.4f} {.55} 1.45 3 {a[0]:.0f} {a[1]:.0f} 1 {(a[0]+b[0])/2:.0f} {(a[1]+b[1])/2+rr.uniform(-8,8):.0f} 1.03 {b[0]:.0f} {b[1]:.0f} .95")
    return paint(w,h,S,seed)
w,hh=1100,1100; c,t,z=swathe(w,hh,[(-.02,110,w+260),(.16,30,w+260),(.34,95,w+260),(.52,22,w+260),(.70,80,w+260),(.88,40,w+260),(1.03,120,w+260)],4,1)
X=np.arange(w)/w; c=np.maximum(c,np.clip((X-.30)/.02,0,1)[None]); t=np.where(t<8,t,0); 
pack(f'{OUT}/edge-wide.webp',c,gf(fill(t,c),1),z,880,55)
w,hh=900,1000; c,t,z=swathe(w,hh,[(.15,w*.30,w+240),(.19,-240,w*.74),(.29,-260,w+260),(.40,-260,w+260),(.56,-260,w+260),(.72,-260,w+260),(.88,-260,w+260),(1.02,-260,w+260)],8,0)
Y=np.arange(hh)/hh; c=np.maximum(c,np.clip((Y-.19)/.10,0,1)[:,None]); t=np.where(t<8,t,0); pack(f'{OUT}/edge-tall.webp',c,gf(fill(t,c),1),z,720,55)
# one dab of paint, for the buttons
c,t,z=paint(220,150,["92 0 1 .35 1.35 3 26 88 .95 110 70 1.05 196 62 .95"],2); save(f'{OUT}/dab.webp',c,z,z,z,q=80)
if INFO: json.dump(INFO,open('last.json','w'))      # when the last word starts: _build/websites.py reads it
