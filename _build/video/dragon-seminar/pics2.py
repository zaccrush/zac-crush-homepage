import cv2,json,sys,os,numpy as np
from PIL import Image
from vids import *
IMG='/home/claude/site/assets/img/z/'; VID='/home/claude/site/assets/video/'; J='/home/claude/site/_build/data/images.json'
def fr(k,t,w,**q): T=Take(k,t,t+.1,*((1920,1080) if w else (1080,1350)),**{**(Zq if w else dict(hmin=760,hmax=1078,zoom=1.34)),**q}); return T.frame(0).copy()
P=[('dg-stop','N1',57.6,1,'dragon-stop-the-shot','Hiep Nguyen catches Zac Crush’s shot at Dragon MMA in Saigon',{}),
('dg-finish','N6',148.0,1,'dragon-three-finishes','Zac Crush in a front headlock on Hiep Nguyen at Dragon MMA in Saigon',{}),
('dg-s-thumb','N1',50.9,0,'dragon-thumb','Hiep Nguyen’s hand stops Zac Crush’s shot',{}),
('dg-s-shot','N2',63.4,0,'dragon-simple-shot','Hiep Nguyen drops his knee and shoots on Zac Crush',{}),
('dg-s-head','N3',200,0,'dragon-front-headlock','Hiep Nguyen holds Zac Crush in a front headlock and grabs above his elbow',{}),
('dg-s-chin','N4',64.2,0,'dragon-chin','Hiep Nguyen holds Zac Crush by the chin to show where the hand goes',{}),
('dg-s-steps','N6',58.4,0,'dragon-two-steps','Hiep Nguyen locks an anaconda on Zac Crush before he walks the circle',{}),
('dg-s-pancake','N5',51.5,0,'dragon-pancake','Zac Crush in side control on Hiep Nguyen after a pancake',{}),
('dg-s-armpit','N5',125.5,0,'dragon-elbow-not-armpit','Hiep Nguyen lifts Zac Crush’s arm from the elbow in a front headlock',{}),
('dg-s-read','N6',108.4,0,'dragon-read-his-elbow','Zac Crush feels for Hiep Nguyen’s elbow in a front headlock',{}),
('dg-s-behind','N7',219,0,'dragon-go-behind','Hiep Nguyen on Zac Crush’s back after a go-behind',{}),
('dg-s-grip','N9',577.6,0,'dragon-grip','Zac Crush with a closed grip in a front headlock on Hiep Nguyen',{})]
im=json.load(open(J)); S=[]
def save(key,f,ws,alt,pos):
    W,H=f.size
    for x in ws:
        s=f.resize((x,round(H*x/W)),Image.LANCZOS); s.save(f'{IMG}{key}-{x}.avif',quality=62); s.save(f'{IMG}{key}-{x}.webp',quality=82,method=6)
    im[key]=dict(w=ws[-1],h=round(H*ws[-1]/W),widths=ws,alt=alt,pos=pos)
for key,k,t,w,vid,alt,q in P:
    if not os.path.exists(f'mz/{k}.trk.json'): print('skip',key); continue
    f=fr(k,t,w,**q); S.append(cv2.resize(f,(480,270) if w else (216,270))); f=Image.fromarray(f[:,:,::-1]); save(key,f,[480,800,1280,1920] if w else [480,720,1080],alt,'50% 60%' if not w else '50% 50%'); f.save(f'{VID}{vid}.jpg',quality=86)
Y=[('pl-seminar','E6SxZYqBMkU',(0,0,1280,720),'The poster for Pato’s no-gi leg lock seminar at Dragon MMA, July 20'),('pl-straight','VDYcXicfH4s',(262,0,747,420),'Pato of Arkain Grappling sets up a straight foot lock while he teaches'),
('pl-fifty','evVSO0LLMY4',(236,0,760,427),'Pato teaching the 50/50 foot lock on a partner'),('pl-butterfly','WbH0fjf1A6g',(110,0,853,480),'Pato looks up at the class with his partner’s foot in a half-butterfly grip'),
('pl-details','ZmID4fniUOo',(96,0,889,500),'Pato shows where his feet go in 50/50'),('pl-scramble','TsK9glhWnz4',(170,0,889,500),'Pato lifts his partner’s leg to break his base from a foot lock'),('pl-guard','7ytPCKEPQdc',(80,0,836,470),'Pato’s partner is upside down as he attacks from the closed guard')]
for key,i,(x,y,w,h),alt in Y:
    f=Image.open(f'yt/{i}-maxresdefault.jpg').convert('RGB').crop((x,y,x+w,y+h))
    if w<1280: f=f.resize((1120,630),Image.LANCZOS)
    save(key,f,[480,800,f.size[0]],alt,'50% 50%'); S.append(cv2.resize(np.array(f)[:,:,::-1],(480,270)))
open(J,'w').write(json.dumps(im,indent=1,ensure_ascii=False)+'\n')
for out,k,t,dx,l in (('thumb-dragon-stop','N1',57.5,-.34,['Your','thumb stops','his shot.']),('thumb-dragon-finish','N6',148.0,-.36,['3 finishes.','1 grip.'])):
    f=fr(k,t,1,dx=dx,hmin=560,hmax=780); f=cv2.resize(f,(1280,720),interpolation=cv2.INTER_AREA)
    g=np.clip(1-np.arange(1280)/690,0,1)**.8*.93; f=(f*(1-g[None,:,None])+np.float32(INK[::-1])*g[None,:,None]).astype(np.uint8); fz=100 if len(l)>2 else 96
    F=font(fz,900,100); y=360-int(fz*.98*len(l)/2)-10; cv2.rectangle(f,(52,y-34),(172,y-22),RED[::-1],-1)
    for s in l: put(f,text(s,F,WHITE,48,y,1280,720),1); y+=int(fz*.98)
    cv2.imwrite(f'out/{out}.jpg',f,[1,92]); S.append(cv2.resize(f,(480,270)))
r=[];w=0;rows=[]
for s in S:
    if w+s.shape[1]>1920: rows.append(np.hstack(r+[np.zeros((270,1920-w,3),np.uint8)])); r=[];w=0
    r.append(s); w+=s.shape[1]
rows.append(np.hstack(r+[np.zeros((270,1920-w,3),np.uint8)])); cv2.imwrite('cs/pics.jpg',np.vstack(rows))
