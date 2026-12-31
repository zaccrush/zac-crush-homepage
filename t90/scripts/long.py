import sys,os,time,json,textwrap,hashlib
from eng2 import *; import eng2
import build2
from spec import V as SV
W,H=1920,1080; C,K,U,R,F='The Complex','Killers','Undaunted','Hiding Your Reality','I Can Feel it Coming'
q='2948'; fx=lambda x,y,h:dict(mode='fix',c=(x,y),h=h)
SI,S2,ST,CR,FL=fx(960,600,620),fx(945,610,560),fx(1010,545,860),fx(960,570,740),fx(1060,600,800)
class SPort(build2.Port):
    """a portrait phone picture shown 1220x1080 on the right"""
    def __init__(s,src,a,b,oy): super().__init__(src,a,b,1080,956,oy)
class Panel:
    def __init__(s,title,big,name,steps):
        s.bg=np.full((H,W,3),INK[::-1],np.uint8); F1=font(44,700,104); put(s.bg,text(title,F1,QUIET,84,92)); cv2.rectangle(s.bg,(84,176),(204,188),RED[::-1],-1)
        fz=300
        while font(fz,850,112).getbbox(big)[2]>540: fz-=6
        put(s.bg,text(big,font(fz,850,112),WHITE,80,230)); y=230+int(fz*1.18); G=font(58,800,106)
        for l in s.wrapt(name,G,560): put(s.bg,text(l,G,WHITE,84,y)); y+=70
        s.y=max(y+50,760); s.st=[(a,b,[text(l,font(46,600,102),WHITE,84,s.y+i*58) for i,l in enumerate(s.wrapt(t,font(46,600,102),560))]) for a,b,t in steps]
    @staticmethod
    def wrapt(t,f,w):
        L=[];c=''
        for x in t.split():
            if c and f.getbbox(c+' '+x)[2]>w: L.append(c); c=x
            else: c=(c+' '+x).strip()
        return L+[c] if c else L
    def wrap(s,pic,t):
        o=s.bg.copy(); o[:,700:]=cv2.resize(pic,(1220,1080),interpolation=cv2.INTER_CUBIC)
        for a,b,L in s.st:
            al=min(smooth((t-a)/.25),smooth((b-t)/.25))
            if al>0:
                for l in L: put(o,l,al)
        return o
def st_of(src,a,b,pl=None):
    """the Shorts' own words that fall inside a..b of the same recording"""
    out=[]
    for v in SV:
        if v.get('rel') or v.get('vo'): continue
        for x,y,t in v['steps']:
            for s in v['shots']:
                if s[0]==src and s[1]-.01<=x<=s[2] and a<=x and y<=b+.3 and (x,y,t) not in out: out.append((x,y,t))
    return sorted(out)
def ink(o,al): return cv2.addWeighted(o,al,np.full_like(o,INK[::-1]),1-al,0)
def rend(shots,out,labels=(),wrap=None,xf=.4,only=None):
    st=[];t=0
    for s in shots: st.append(t); t+=s.n
    N=t; X=int(xf*FPS); ims=[]
    if only is None: p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r','30','-i','-','-an','-vf','scale=out_color_matrix=bt709:out_range=tv,format=yuv420p','-c:v','libx264','-preset','veryfast','-crf','19','-g','60','-bf','2','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-video_track_timescale','30000','-movflags','+faststart',out],stdin=subprocess.PIPE)
    for n in (range(N) if only is None else only):
        i=max(j for j in range(len(shots)) if st[j]<=n); k=n-st[i]
        if only is not None: o=shots[i].still(k) if hasattr(shots[i],'still') else shots[i].frame(k)
        else:
            o=shots[i].frame(k)
            if i and k<X: a=smooth((k+1)/(X+1)); o=cv2.addWeighted(o,a,shots[i-1].frame(n-st[i-1]),1-a,0)
            elif i: shots[i-1].close()
        T=n/FPS; o=o.copy()
        for l in labels: l.draw(o,T)
        if wrap: o=wrap.wrap(o,T)
        if N-1-n<12: o=ink(o,smooth((N-1-n)/12))
        if wrap and n<12: o=ink(o,smooth(n/12))
        if only is None: p.stdin.write(o.tobytes())
        else: ims.append(o)
    for s in shots: s.close()
    if only is not None: return ims
    p.stdin.close(); assert p.wait()==0; return N/FPS
class Sec:
    """one part of a film: an optional title, then pictures; voice from the pictures, or its own pieces"""
    def __init__(s,k,card,shots,voice=None,panel=None,small='',cd=2.6,vgap=.35,lab=True,raw=False,size=None,own=None):
        s.k,s.card,s.shots,s.voice,s.panel,s.small,s.cd,s.lab,s.raw,s.size=k,card,shots,voice,panel,small,cd if card else 0,lab,raw,size
        s.st=[]; t=s.cd
        for x in shots: s.st.append(t); t+=round((x[2]-x[1])*30)/30
        s.P=[]; s.R=[]
        if voice:
            u=s.cd+.3
            for a in voice: s.P.append((u,*a)); u+=a[2]-a[1]+vgap
            s.need=u-vgap+.6; f=s.need-t; assert f<=60,(k,'needs',f); x=s.shots[-1]; s.shots[-1]=(x[0],x[1],x[2]+f,x[3]); t=s.need
        elif raw: s.R=[(s.st[i],x[0],x[1],x[2],-24) for i,x in enumerate(shots)]
        else: s.P=[(s.st[i],x[0],x[1],x[2]) for i,x in enumerate(shots)]
        if own: s.P=[(s.cd+o,*r) for o,*r in own]
        s.D=round(t*30)/30 if shots else s.cd
        if not voice and not raw and shots: s.D+=.4; x=s.shots[-1]; s.shots[-1]=(x[0],x[1],x[2]+.4,x[3])
    def parts(s):
        o=[]
        if s.card: o.append(Card(s.cd,W,H,s.card,s.small,s.size))
        for x in s.shots: o.append(SPort(x[0],x[1],x[2],x[3]['oy']) if x[3].get('mode')=='port' else Shot(x[0],x[1],x[2],W,H,x[3],push=.035 if x[3]['mode']=='fix' else 0))
        L=[];stp=[]
        if s.lab:
            for i,x in enumerate(s.shots):
                for a,b,t in st_of(x[0],x[1],x[2]):
                    A=s.st[i]+a-x[1]+.1; B=min(s.st[i]+b-x[1],A+4.2 if not s.panel else 1e9); stp.append((A,B,t))
        if s.panel: wr=Panel(s.panel[0],s.panel[1],s.panel[2],s.panel[3] if len(s.panel)>3 else stp)
        else: wr=None; L=[Label(a,b,t,'',fz=58) for a,b,t in stp]
        return o,L,wr
    def go(s,only=None):
        o,L,wr=s.parts(); f=f'sec/{s.k}.mp4'
        if only: N=sum(x.n for x in o); return rend(o,None,L,wr,only=[int(N*z) for z in only])
        if not os.path.exists(f): T=time.time(); d=rend(o,'sec/tmp.mp4',L,wr); os.rename('sec/tmp.mp4',f); print('  part',s.k,round(d,1),'s took',round(time.time()-T),flush=True)
        s.D=float(subprocess.run(['ffprobe','-v','error','-show_entries','stream=duration','-of','csv=p=0',f],capture_output=True,text=True).stdout.split()[0]); return f
def music(SS,trks):
    """real tracks one after another; a new one only starts where a part starts, on a bar"""
    D=sum(s.D for s in SS); N=int(D*SR); M=np.zeros((N,2),np.float32); t=0; used=[]; it=iter(trks*6); cur=None
    def nx():
        k,b=next(it); g=GR[k]; x=mus(k); return k,int((g['t0']+b*g['bar']-.012)*SR),int((sf.info(f'mus/{k}.wav').duration-9)*SR)
    cur=nx(); seg=[(0,cur)]; pos=cur[1]
    for i,s in enumerate(SS):
        n=int(s.D*SR)
        if pos+n>cur[2] and i and (pos-cur[1])>40*SR: cur=nx(); pos=cur[1]; seg.append((int(t*SR),cur))
        if pos+n>cur[2]:       # one part longer than the track: change once inside it
            o=int(t*SR)+cur[2]-pos; cur=nx(); seg.append((o,cur)); n=n-(o-int(t*SR)); pos=cur[1]
        pos+=n; t+=s.D
    xf=int(1.2*SR)
    for j,(o,(k,s0,e)) in enumerate(seg):
        z=min(N,(seg[j+1][0] if j+1<len(seg) else N)+(xf if j+1<len(seg) else 0)); y=mus(k)[s0:s0+z-o].copy()
        if j: y[:xf]*=ramp(xf)[:,None]
        if j+1<len(seg): y[-xf:]*=ramp(xf)[::-1][:,None]
        M[o:o+len(y)]+=y; used.append(k)
    w=SR//4; r=np.sqrt((M[:N//w*w].reshape(-1,w,2)**2).mean((1,2)))+1e-4; r=np.exp(gf(np.log(r),6,mode='nearest'))
    return M*.1/np.interp(np.arange(N)/w,np.arange(len(r))+.5,r)[:,None],list(dict.fromkeys(used))
def film(name,SS,trks,room=False):
    o=f'out/{name}.mp4'
    if os.path.exists(o): return
    fs=[s.go() for s in SS]; open('tmp/l.txt','w').write(''.join(f"file '../{f}'\n" for f in fs)); run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i','tmp/l.txt','-c','copy','tmp/l.mp4'])
    t=0;P=[];RW=[];dr=[];ch=[]
    for s in SS:
        P+=[(t+x[0],*x[1:]) for x in s.P]; RW+=[(t+x[0],*x[1:]) for x in s.R]
        if s.card: dr.append((t,t+s.cd))
        ch.append((round(t,1),s.card or (s.panel and s.panel[1]+' '+s.panel[2]) or s.k)); t+=s.D
    if room: dr=[(0,t)]
    M,used=music(SS,trks); r=mix(t,P,None,0,'tmp/l.wav',raw=RW,drive=dr,bed=-17.,gap=-10.,M=M); join('tmp/l.mp4','tmp/l.wav',o)
    json.dump(dict(dur=t,ch=ch,music=used,P=P),open(f'out/{name}.json','w')); print(name,round(t,1),r,used,flush=True)
QS=[Sec('q1','Nervous before\nyou compete?',[(q,54.75,98.1,SI),('mall',212.0,216.5,dict(mode='two',x=(60,1880),y=(600,1081),min=16000,hmin=760,hmax=960,zoom=1.35)),(q,102.6,134.9,SI),(q,136.9,185.9,S2)],own=[(0,q,54.75,134.9),(80.15,q,136.9,185.9)]),
 Sec('q2','He wants to\njump guard',[(q,283.2,314.0,ST)]),
 Sec('q3','He’s much bigger\nthan you',[(q,341.5,375.98,SI),(q,382.88,492.85,ST),(q,504.29,592.5,ST)]),
 Sec('q4','A wrestler\nlearns jiu-jitsu',[(q,661.6,689.6,SI),(q,689.6,806.9,ST)]),
 Sec('q5','Takedown,\nor pull guard?',[(q,830.42,852.1,ST),(q,861.94,938.57,CR)]),
 Sec('q6','He won’t\nsnap down',[(q,1061.97,1111.44,ST),(q,1123.27,1180.2,ST)]),
 Sec('q7','How I structure\nmy training',[(q,1238.47,1318.5,CR)]),
 Sec('q8','Stuck under\nhigh mount',[(q,1364.8,1397.95,SI)]),
 Sec('q9','Against a\nleg locker',[(q,1423.95,1464.15,SI)]),
 Sec('q10','Four matches\nin one day',[(q,1522.6,1585.0,SI),(q,1587.95,1676.6,FL)]),
 Sec('q11','Recovery',[(q,1694.2,1731.25,SI)]),
 Sec('q12','Food between\nmatches',[(q,1752.31,1787.13,SI)]),
 Sec('q13','Your first\ncompetition',[(q,1814.8,1831.9,SI)])]
Q=dict((s.k,s) for s in QS); BY='Zac Crush at SBG Borneo, Kuching, Malaysia'
def T_(k,t,sm=BY,size=None): return Sec(k,t,[],small=sm,cd=3.6,size=size)
def E_(k,t): return Sec(k,t,[],small='zaccrush.com/techniques',cd=6)
M2=dict(mode='two',x=(60,1880),y=(600,1081),min=16000,hmin=760,hmax=960,zoom=1.35)
def h(k,card,sh,vo): return Sec(k,card,[('mall',a,b,M2) for a,b in sh],voice=vo,lab=False,cd=2.2)
def nn(k,big,name,a,b,oy=600): return Sec(k,None,[('d44',a,b,dict(mode='port',oy=oy))],panel=('Nine in a row, no break',big,name),raw=True)
def gy(k,big,name,sh,oy=560): return Sec(k,None,[('2947',a,b,dict(mode='port',oy=oy)) for a,b in sh],panel=('Everybody gets one round',big,name))
def dt(k,big,name,sh,vo): return Sec(k,None,[('d44',a,b,dict(mode='port',oy=640)) for a,b in sh],voice=vo,panel=('Front headlock details',big,name,[]))
FILMS={
 'long-questions':(lambda:[T_('t-questions','20 minutes of\nyour questions')]+QS+[E_('e-1','Now go\nand train')],[(C,8),(K,1),(R,8),(F,0),(U,8)]),
 'long-bigger':(lambda:[T_('t-bigger','How I beat\nbigger people'),Q['q3'],E_('e-2','Next: how to\ntrain for it')],[(K,33),(C,33)]),
 'long-wrestler':(lambda:[T_('t-wrestler','What jiu-jitsu\ntaught a wrestler'),Q['q4'],Q['q5'],E_('e-1','Now go\nand train')],[(C,33),(U,16)]),
 'long-nerves':(lambda:[T_('t-nerves','Before you\ncompete'),Q['q1'],Q['q12'],Q['q13'],E_('e-3','Go and\ncompete')],[(F,0),(R,16)]),
 'long-four-matches':(lambda:[T_('t-four','Built for\ntournament day'),Q['q7'],Q['q10'],Q['q11'],E_('e-1','Now go\nand train')],[(R,8),(C,33)]),
 'long-four-problems':(lambda:[T_('t-problems','Four problems,\nfour answers'),Q['q6'],Q['q2'],Q['q8'],Q['q9'],E_('e-1','Now go\nand train')],[(U,8),(F,24)]),
 'long-hand-fighting':(lambda:[Sec('t-hands','The hand\nfighting lesson',[],small='Taught at SBG Borneo. Tested the next day in a shopping mall.',cd=3.6),
   h('h1','Push and pull',[(192.5,203)],[('2934',134.7,146.3)]),h('h2','Head up',[(204,222)],[('2934',149.56,167.2)]),h('h3','80/20',[(222,300)],[('2934',172.42,226.14)]),
   h('h4','Push with\nyour forearm',[(386,407),(500,522)],[('2934',253.4,296.18)]),h('h5','Never off balance',[(984,1012)],[('2933',44.09,72.22)]),
   h('h6','Circle, and\nnever cross',[(940.5,963.8),(968.3,976.3)],[('2934',553.49,583.66)]),h('h7','One short step',[(522,554)],[('2934',613.66,647.6)]),h('h8','Your body,\nnot your arms',[(556,583.8)],[('2934',713.73,741.69)]),
   E_('e-4','Feel it with\na partner')],[(C,33),(U,17)]),
 'long-headlock-details':(lambda:[Sec('t-details','Five front\nheadlock details',[],small='The lesson from SBG Borneo, over live rounds at Dragon MMA, Saigon',cd=3.6),
   dt('d1','1','Press on his triceps',[(46,68)],[('2944',202.05,222.98)]),dt('d2','2','Stay. He gets tired.',[(86,126),(262,288)],[('2944',375.99,387.46),('2944',621.11,654.78)]),
   dt('d3','3','Point your knee',[(556,582)],[('2944',880.6,904.9)]),dt('d4','4','Ear on his armpit',[(582,601)],[('2944',959.24,972.6)]),
   dt('d5','5','Be a boa constrictor',[(204,237.5)],[('2944',1169.42,1178.19),('2944',1184.09,1208.75)]),E_('e-1','Now go\nand train')],[(K,91),(F,24)]),
 'long-nine':(lambda:[Sec('t-nine','Nine opponents,\nno break',[],small='Zac Crush at Dragon MMA, Saigon, Vietnam',cd=3.6),
   nn('n1','1','',9,73.4),nn('n2','2','',74.5,126),nn('n3','3','',128,163),nn('n3b','3','He wants another round',166,238),nn('n4','4','',240,289.5),nn('n5','5','',291,391.5),nn('n6','6','',402,484.6),nn('n7','7','',494,599),nn('n8','8','',605,658.5),nn('n9','9','The last one, and he’s fresh',678,803),
   E_('e-5','Nine.\nDone.')],[(K,73),(C,33),(U,28),(F,0),(R,8)]),
 'long-the-whole-gym':(lambda:[Sec('t-gym','I let the whole\ngym choke me',[],small='The students took the microphone. SBG Borneo, Kuching, Malaysia',cd=3.6),
   gy('g1','1','The local MMA champion',[(49.6,84.8)]),gy('g2','2','The super heavyweight',[(92.3,124.2)],440),gy('g3','3','The lawyer',[(128.6,149.8)]),gy('g4','4','Coach Ken',[(212.6,254.6)]),
   gy('g5','5','Coach Eric, black belt',[(432.0,474.4)]),gy('g6','6','The super woman',[(488.4,522.8)]),gy('g7','7','The new guy',[(537.0,563.2),(576.5,587.4)]),gy('g8','8','Coach Doreen',[(737.0,798.0)]),
   Sec('e-6','Thank you,\nSBG Borneo',[],small='zaccrush.com/malaysia',cd=6)],[(C,33),(K,75),(F,24)]),
}
if __name__=='__main__':
    ks=sys.argv[2:] or list(FILMS)
    for k in ks:
        SS,tr=FILMS[k][0](),FILMS[k][1]
        if sys.argv[1]=='p':
            rows=[]
            for s in SS: im=s.go(only=(.35,.65,.92) if not s.shots else (.12,.3,.5,.7,.9)); im+= [im[0]*0]*(5-len(im)); rows.append(np.hstack([cv2.resize(i,(480,270),interpolation=cv2.INTER_AREA) for i in im]))
            cv2.imwrite(f'prev/{k}.jpg',np.vstack(rows),[1,84]); print(k,round(sum(s.D for s in SS)),'s',[(s.k,round(s.D,1)) for s in SS],flush=True)
        else: film(k,SS,tr,room=k=='long-nine')
