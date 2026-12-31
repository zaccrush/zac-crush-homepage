import json,re,sys
W={}
def words(src):
    if src not in W:
        f=f'tr/{src}.json' if src in('2948','2947') else f'/home/claude/w/tr/sbg{src}.json'; W[src]=json.load(open(f))
    return W[src]
FIX=[(r'(?i)jiu -jitsu',lambda m:'Jiu-Jitsu' if m[0][0]=='J' else 'jiu-jitsu'),(r'(?i)\bjujitsu',lambda m:'jiu-jitsu'),(r'(\w) -(\w)',r'\1-\2'),(r'80ccs?','ADCC'),(r'(\d+) %',r'\1%'),(r'10 ,000','10,000'),(r'\bZach\b','Zac'),(r'[Cc]ow catcher','cowcatcher'),(r'\bsuper fight\b','superfight'),
(r'happened to do a gee','happened to do a gi'),(r'\bI can do my face, I can do my faints','I can do my feints'),(r"I'm doing on the fourth",'I’m doing it on the fourth'),(r'and has gotten me expected\.','and he’s not expecting it.'),(r'And once t-shirt said your','And one T-shirt said: your'),(r'10,000 people was five','10,000 people, five'),(r'skyrocketed by','skyrocketed my'),(r"I'd jiu-jitsu multiply",'my jiu-jitsu multiplied'),(r'so I had to honor I learned','so I had to… I learned'),
(r'that means and you switch','that means you switch'),(r'two of the harder of a time','too hard of a time'),(r'get a role in','get a roll in'),(r"I'll give him your leg\. Or give",'Give him your leg. Or give'),(r"You're working out that install\.",''),(r'yeah, but I just have it drink','but I just drink'),(r'opponents energy','opponent’s energy'),(r'because because','because'),(r'with with','with'),(r"I've I've",'I’ve'),(r'the the','the'),(r'top top','top'),(r'your your','your'),
(r'collar towel|collar side','collar tie'),(r'80 20 advantage','80/20 advantage'),(r'I made an 80','I’m at an 80'),(r"All his head's down",'Oh, his head’s down'),(r'Ty, call her Ty, and','inside tie, collar tie, and'),(r'call her Ty, and','collar tie, and'),(r"he's called a duck",'it’s called a duck'),(r'these insides eyes','these inside ties'),(r'Postury','posture'),(r'our training part is','our training partner is'),(r'do a ready to end the corona\.','go right into the anaconda.'),(r'is with break','is break'),(r"He's bringing somebody this way",'He’s bringing it up this way'),(r'pancake submit mixer','pancake, cement mixer'),(r'come on or anything and','come up underneath and'),(r"my training part my",'my training partner… my'),(r'they may','they may'),(r'better of the','better'),
(r'gable','gable'),(r'Zuhau','Zihao'),(r"U3 is going up next\.",'Yousri is going up next.'),(r"U3 is",'Yousri is'),(r'got COSEX back','got Coach Zac’s back'),(r"you didn't cheat guys\. It's Sarah\.",'guys!'),(r'okay he got it nice good job you see history','okay, he got it! Nice, good job, Yousri'),(r"it's Emma now it's Emma is our resident SBG lawyer she's going up",'Now it’s Emma. Emma is our resident SBG lawyer. She’s going up.'),(r'the Anakinato Uncle Zac','the anaconda on Coach Zac!'),(r'Hi-Rox','Hyrox'),(r'Coach Kent','Coach Ken'),(r'coach Ken is gonna listen to all my lawyers are they gonna be so','Coach Ken is gonna listen to all this. He’s gonna be so motivated'),(r'Coach Ken is 1A Gold\.',''),(r'Recently\? Let\'s',''),(r'^Our favorite coach','Coach Eric is our favorite coach'),(r'kicking in the guillotine','kicking in. The guillotine!'),
(r'did pick up all last','did pickleball last'),(r"she's gonna take on it",'she’s gonna take him down'),(r'comes Mount','comes mount'),(r'Now we have Aaron from Chaos\.','Now we have Aaron.'),(r"focus against Coach Doreen\. Coach Doreen is no match",'focus against Coach Zac. Coach Zac is no match'),(r'running out the mats','running off the mats'),(r"she's brawled",'she sprawled'),(r'coach site is','Coach Saeed is'),(r'^to\.\.\. ',''),(r'^Use your MMA champion\. MMA\. It just look like\.\.\. ',''),(r'got the end cover\.','got the anaconda!'),(r'that for about two$','that for about two minutes.'),(r"husband and$",'husband and father of three.'),(r'\bAnaconda\b','anaconda')]
def fixwords(ws):
    ws=[list(w) for w in ws]
    for a,b in FIX:
        while True:
            t='';pos=[]
            for w in ws: pos.append(len(t)); t+=w[2]+' '
            t=t[:-1]; hit=None
            for m in re.finditer(a,t):
                n=m.expand(b) if isinstance(b,str) else b(m)
                if n!=m[0]: hit=(m,n); break
            if not hit: break
            m,n=hit; i=max(k for k,p in enumerate(pos) if p<=m.start()); j=max(k for k,p in enumerate(pos) if p<max(m.end(),m.start()+1)); s=t[pos[i]:pos[j]+len(ws[j][2])]; new=(s[:m.start()-pos[i]]+n+s[m.end()-pos[i]:]).split(); A,B=ws[i][0],ws[j][1]; k=len(new); ws[i:j+1]=[[A+(B-A)*q/k,A+(B-A)*(q+1)/k,x] for q,x in enumerate(new)]
    return ws
MAN={'kc-coach-ken':[(214.5,216.6,'“Coach Ken sucks!”'),(219.7,221.9,'Coach Ken has a lot of fans.'),(223.1,225,'To be exact, a lot of haters.'),(225.1,226.7,'We hate him so much.')],
 'kc-muscle-one':[(576.4,579.0,'I’m terrible at commentating.'),(579.1,581.4,'Who wants to listen to a joke?'),(581.5,583.6,'So he is naturally an anaconda.'),(583.7,586.0,'What do you call a cow with no legs?'),(586.2,587.7,'Ground beef!')]}
def cues(P,mx=34,key=None):
    out=[]
    for t,src,a,b in P:
        ws=[w for w in words(src) if (w[0]+max(w[1],w[0]+.1))/2>=a-.02 and (w[0]+w[1])/2<=b+.02]
        if key=='kc-muscle-one' and 570<a<600: ws=[]
        ws=fixwords(ws); cur=[]
        def flush():
            if cur: out.append([max(0,t+cur[0][0]-a),t+cur[-1][1]-a+.15,' '.join(x[2] for x in cur)]); cur.clear()
        for w in ws:
            if cur and (w[0]-cur[-1][1]>.7 or len(' '.join(x[2] for x in cur))+len(w[2])>mx or (cur[-1][2][-1] in '.?!' and len(cur)>2)): flush()
            cur.append(w)
        flush()
        for x,y,z in MAN.get(key,[]):
            if a<=x<=b: out.append([t+x-a,t+min(y,b)-a,z])
    out.sort(key=lambda c:c[0]); out=[c for c in out if re.search(r'\w',c[2])]
    for i in range(len(out)-1): out[i][1]=min(max(out[i][1],out[i][0]+.6),out[i+1][0]-.01)
    for c in out: c[2]=c[2].replace("'",'’')
    return out
def ts(x): return f'{int(x//3600):02d}:{int(x%3600//60):02d}:{x%60:06.3f}'
def vtt(C): return 'WEBVTT\n\n'+'\n'.join(f'{ts(a)} --> {ts(b)}\n{t}\n' for a,b,t in C if b>a+.1 and t)
if __name__=='__main__':
    from spec import V
    import build2
    for v in V:
        if v.get('room'): continue
        C=cues(build2.plan(v)[1],key=v['k']); print(f"## {v['k']}:",' / '.join(c[2] for c in C))
