import sys
from long import *
import build2
T={'long-bigger':('He’s bigger.\nSo what?',(q,441.0,fx(850,520,700))),'long-the-whole-gym':('They all\nchoked me',('2947',118.3,840)),'long-hand-fighting':('Win the\nhands',('mall',224.0,fx(640,560,700))),
'long-nerves':('Nervous?',(q,148.0,fx(770,570,470))),'long-nine':('9 in a row.\nNo break.',('d44',226.5,300)),'long-wrestler':('“Your guard\nsucks”',(q,771.0,fx(700,450,560))),'long-four-problems':('4 problems\n4 answers',(q,291.5,fx(860,520,700))),
'long-headlock-details':('5 details\nthat hurt',('d44',117.0,560)),'long-four-matches':('4 matches\n1 day',(q,1611.0,fx(1080,600,560))),'long-questions':('Ask me\nanything',(q,108.0,fx(775,590,560)))}
def text2(big,W,x,y,fz,out):
    F=font(fz,900,112)
    for l in big.split('\n'): put(out,text(l,F,WHITE,x,y)); y+=int(fz*1.04)
for k in sys.argv[1:] or T:
    big,(src,t,c)=T[k]; o=np.full((720,1280,3),INK[::-1],np.uint8)
    if src in('2947','d44'):
        im=build2.Port(src,t,t+1,1080,1080,c).still(0); o[:,560:]=cv2.resize(im,(720,720),interpolation=cv2.INTER_AREA); lim=470
    else:
        cam=c or M2; im=Shot(src,t-.5 if not c else t,t+1.5,1280,720,cam).still(15 if not c else 0); o[:]=im; g=np.clip(1.05-np.arange(1280)/760,0,1)[None,:,None]*.93; o[:]=(o*(1-g)+np.float32(INK[::-1])*g).astype(np.uint8); lim=600
    fz=150
    while max(font(fz,900,112).getbbox(l)[2] for l in big.split('\n'))>lim: fz-=3
    n=len(big.split('\n')); y=360-int(fz*1.04*n/2)-10; cv2.rectangle(o,(56,y-34),(176,y-20),RED[::-1],-1); text2(big,1280,56,y,fz,o); cv2.imwrite(f'cov/{k}.jpg',o,[1,90])
