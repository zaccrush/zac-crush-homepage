"""yt90.py queue | manifest : the upload list and, once ids90.json has the ids, titles + publish dates"""
import json,sys,os
from plan90 import *
IDS=json.load(open('ids90.json')) if os.path.exists('ids90.json') else {}
SITE='https://zaccrush.com'
END=f'I’m Zac Crush. I wrestle, I host, and I tell fight stories from Southeast Asia. Subscribe for the next one.\nEvery technique, one a day until March 31: {SITE}/techniques/#daily\nBook a seminar: {SITE}/book/\nInstagram: https://www.instagram.com/zaccrush_/\nTikTok: https://www.tiktok.com/@zac.crush'
def mus(L): return 'Music: '+', '.join(f'"{x}"' for x in L)+' by Kevin MacLeod (incompetech.com). Licensed under Creative Commons: By Attribution 4.0. https://creativecommons.org/licenses/by/4.0/'
def tc(t): t=int(t); return f'{t//3600}:{t%3600//60:02d}:{t%60:02d}' if t>=3600 else f'{t//60}:{t%60:02d}'
def chapters(k):
    j=json.load(open(f'out/{k}.json')); L=[c for c in j['ch'][1:-1]]; out=[]
    for i,(t,n) in enumerate(L):
        n=' '.join(n.replace('\n',' ').split())
        if k=='long-nine': n='Number '+n if n[1:].strip()=='' else f'Number {n[0]}: {n[2:].strip()}'
        elif k in('long-the-whole-gym','long-headlock-details'): n=n[0]+'. '+n[2:].strip()
        out.append((0 if i==0 else t,n))
    return out
def meta(k):
    d=DAY[k]
    if k in LT:
        t,x,tags,_=LT[k]; ch='\n'.join(f'{tc(a)} {n}' for a,n in chapters(k)) if len(chapters(k))>2 else ''
        body=x+('\n\n'+ch if ch else '')+('\n\nThe voice is from my seminar at SBG Borneo in Kuching, Malaysia, November 30, 2024.' if k in('long-headlock-details','long-hand-fighting') else '\n\nDragon MMA, Saigon, Vietnam, October 9, 2024.' if k=='long-nine' else '\n\nSBG Borneo, Kuching, Malaysia, November 30, 2024.')
        m=json.load(open(f'out/{k}.json'))['music']
    else:
        v=S[k]; t,tags=v['yt'],v['tags']; body=v['d']; m=[v['trk'][0]]
        if k[:3] in('qa-','mv-'): body+='\n\nFilmed at my seminar at SBG Borneo in Kuching, Malaysia.'
        f=full_of(k)
        if f and DAY[f]<d and IDS.get(f): body+=f'\nThe longer film: https://youtu.be/{IDS[f]}'
        elif k[:3]=='mv-': body+=f'\nThe full front headlock lesson: https://youtu.be/{OLD["mv"]}' if any('headlock' in x or 'anaconda' in x or 'cowcatcher' in x for x in tags) else '\nThe full takedown lesson: https://youtu.be/ePPQ2d_q3dU'
    base=['wrestling','bjj','jiu jitsu','grappling','no gi','Zac Crush']; tg=[]
    for x in tags+base:
        if x.lower() not in [y.lower() for y in tg]: tg.append(x)
    return t,f'{body}\n\n{END}\n\n{mus(m)}',tg
REC=lambda k:'2024-10-09' if k[:4]=='nine' or k=='long-nine' else '2024-12-01' if k[:4]=='mall' or k=='long-hand-fighting' or (k[:2]=='hf' and S[k]['shots'][0][0]=='mall') else '2024-11-30'
PL=lambda k:'PLSp5J8t_RTHQ' if k[:2] in('qa','kc') or k in LT else 'PLDKciXvv9Mzs' if k[:2] in('mv','hf') else 'PLLQXufUZJOlc'
if __name__=='__main__':
    ks=[k for d,k in CAL if k in IDS or os.path.exists(f'out/{k}.mp4')]
    if sys.argv[1]=='queue':
        Q=[]
        for k in ks:
            if k in IDS: continue
            t,x,g=meta(k); Q.append(dict(file=k+'.mp4',title=t,description=x,tags=g,date=REC(k)))
        json.dump(Q,open('/home/claude/q/ytm/queue-90.json','w'),ensure_ascii=False,indent=1); print(len(Q),[q['file'] for q in Q])
    else:
        M=[]
        for k in ks:
            if k not in IDS: continue
            t,x,g=meta(k); assert len(t)<=100 and len(x)<4900 and '<' not in x and '>' not in x and sum(len(y)+2 for y in g)<480,k
            M.append(dict(part='snippet,status,recordingDetails',playlistId=PL(k),body=dict(id=IDS[k],snippet=dict(title=t,description=x,tags=g,categoryId='17',defaultLanguage='en',defaultAudioLanguage='en'),status=dict(privacyStatus='private',publishAt=DAY[k]+'T13:00:00Z',selfDeclaredMadeForKids=False,embeddable=True,publicStatsViewable=True,license='youtube'),recordingDetails=dict(recordingDate=REC(k)+'T00:00:00Z'))))
        json.dump(M,open('/home/claude/q/ytm/manifest-90.json','w'),ensure_ascii=False,indent=1); print(len(M))
