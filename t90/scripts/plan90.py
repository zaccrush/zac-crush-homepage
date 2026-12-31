import json,datetime as D,os
from spec import V
S={v['k']:v for v in V}
LT={'long-bigger':('How I Beat Bigger, Stronger Grapplers | Wrestling for BJJ','I don’t shoot first. I hold inside control, watch where he steps, let him miss three or four shots, and go when he’s tired. Somebody asked me about the biggest opponent I ever had (120 or 130 kilos), and this was the answer.',['how to beat a bigger opponent','absolute division','match strategy','ADCC rules'],'How I beat bigger people'),
'long-the-whole-gym':('I Let the Whole Gym Choke Me While They Commentated | SBG Borneo','The end of the seminar. Everybody gets one round with me, and the students take the microphone. A super heavyweight, a lawyer, a black belt using one percent, and a joke about a cow.',['bjj funny','bjj commentary','king of the mat','jiu jitsu malaysia'],'I let the whole gym choke me'),
'long-hand-fighting':('The Hand Fighting Lesson, Then a Shopping Mall | Wrestling for BJJ','Everything on your feet starts with the hands. The voice is my lesson at SBG Borneo. The picture is the takedown game we played the next day in a mall in Kuching, against people who really didn’t want to go down.',['hand fighting','collar tie','inside tie','wrestling basics'],'The hand fighting lesson'),
'long-nerves':('Nervous Before You Compete? This Is What Helps | BJJ and Wrestling','I used to be a nervous wreck before every match. How I travel, when I weigh in, what I eat between matches, and what I’d tell anybody before their first competition.',['competition nerves','first bjj tournament','weigh in','what to eat before a match'],'Before you compete'),
'long-nine':('9 Opponents in a Row, No Break | Dragon MMA, Saigon','Nine training partners, one after another, and I stay on the mat. Number three wanted a second round. Number nine was fresh.',['shark tank','bjj sparring','iron man bjj','saigon'],'Nine opponents, no break'),
'long-wrestler':('What Jiu-Jitsu Taught a Wrestler the Hard Way','My worst habits, why I stopped shooting on people, the T-shirt that made me learn guard, and the one time I pulled it.',['wrestler in bjj','wrestling vs bjj','guard','bad habits'],'What jiu-jitsu taught a wrestler'),
'long-four-problems':('He Won’t Snap Down, He Jumps Guard: 4 Problems, 4 Answers | BJJ','Four questions from the mat: the snap down that doesn’t work, the guard jumper, high mount, and the leg locker.',['snap down','guard jump defense','mount escape','leg lock defense'],'Four problems, four answers'),
'long-headlock-details':('5 Front Headlock Details, Over Live Rounds | Wrestling for BJJ','Five small things that make a front headlock hurt. The lesson is from SBG Borneo. The rounds are from Dragon MMA in Saigon.',['front headlock','anaconda choke','bjj details','top pressure'],'Five front headlock details'),
'long-four-matches':('How to Train for Tournament Day | Four Matches, One Body','Two sessions a day, three CrossFit workouts a week, and four six-minute matches in a row in practice. Then the part most people skip: saving energy, and recovering.',['bjj competition training','conditioning for bjj','crossfit','round robin'],'Built for tournament day'),
'long-questions':('20 Minutes of Wrestling and BJJ Questions, Answered on the Mat','The whole question time from my seminar in Borneo: nerves, guard jumpers, bigger opponents, bad habits, snap downs, training, leg locks, four matches in a day, and fruit.',['bjj questions','wrestling for bjj','seminar','grappling'],'20 minutes of your questions')}
SUN=['long-bigger','long-the-whole-gym','long-hand-fighting','long-nerves','long-nine','long-wrestler','long-four-problems','long-headlock-details','long-four-matches','long-questions']
PIN={'2027-02-16':'qa-four-in-a-row','2027-02-17':'qa-two-days-early','2027-02-18':'qa-fruit','2027-02-19':'qa-nervous-wreck','2027-02-20':'qa-first-competition'}   # Da Lat Superfights is on Feb 20
FULL={'long-bigger':'qa-120-kilos qa-i-dont-take-it qa-weakest-moment qa-let-him-up qa-show-your-cards qa-never-on-top qa-make-him-shoot','long-nerves':'qa-nervous-wreck qa-nothing-to-lose qa-two-days-early qa-fruit qa-first-competition',
 'long-wrestler':'qa-worst-habit qa-dont-shoot-on-a-wrestler qa-your-guard-sucks qa-pulled-guard-once qa-dont-win-every-round qa-assess-first','long-four-problems':'qa-guard-jumper qa-wont-snap-down qa-two-seconds qa-45-minutes qa-dont-get-there qa-leg-locks',
 'long-four-matches':'qa-better-shape qa-burn-out qa-superpower qa-four-in-a-row qa-the-island qa-recovery'}
FULL={k:l for l,s in FULL.items() for k in s.split()}
def full_of(k):
    if k in FULL: return FULL[k]
    p=S[k]['pl']; return 'long-nine' if k[:4]=='nine' else 'long-the-whole-gym' if k[:2]=='kc' else 'long-hand-fighting' if p=='hf' and S[k]['vo'][0][1]!='2944' and S[k]['vo'][0][0]!='2944' else 'long-headlock-details' if p=='hf' else None
OLD={'mv':'kE27Adu-4SY'}
Q=dict(qa='qa-better-shape qa-let-him-up qa-dont-shoot-on-a-wrestler qa-your-guard-sucks qa-120-kilos qa-superpower qa-dont-win-every-round qa-guard-jumper qa-nothing-to-lose qa-weakest-moment qa-leg-locks qa-blue-belts qa-the-island qa-worst-habit qa-i-dont-take-it qa-two-seconds qa-burn-out qa-pulled-guard-once qa-show-your-cards qa-dont-get-there qa-assess-first qa-twice-a-day qa-wont-snap-down qa-give-him-your-leg qa-never-on-top qa-recovery qa-make-him-shoot qa-45-minutes',
 mv='mv-he-tells-you mv-bend-your-arms mv-anaconda-finish mv-head-under-armpit mv-one-minute-drill mv-no-space mv-too-tall-to-snap mv-battle-of-the-elbow mv-defense-drill mv-cowcatcher',
 hf='hf-head-down hf-80-20 hf-boa hf-never-cross hf-knee-game hf-breaks-them hf-push-from-here hf-one-step hf-never-change-grip hf-not-stronger hf-his-feet hf-ear-on-armpit hf-foundation hf-off-balance hf-hand-off-the-mat',
 kc='kc-lawyer kc-one-percent kc-coach-ken kc-muscle-one kc-super-woman kc-super-heavyweight kc-coach-doreen kc-local-champion kc-coach-dad',nine='nine-1 nine-2 nine-3 nine-4 nine-5 nine-6 nine-7 nine-8 nine-9',mall='mall-snap-down mall-he-shoots mall-picked-up mall-stuffed')
Q={k:v.split() for k,v in Q.items()}; assert sorted(sum(Q.values(),[])+list(PIN.values()))==sorted(S),set(S)^set(sum(Q.values(),[])+list(PIN.values()))
def order():
    n={k:len(v) for k,v in Q.items()}; T=sum(n.values()); done={k:0 for k in Q}; out=[]; last=None
    # nine and mall wait: the longer films explain them
    for i in range(T):
        best=max((k for k in Q if done[k]<n[k] and (k!=last or sum(done[j]<n[j] for j in Q)==1)),key=lambda k:(n[k]*(i+1.)/T-done[k])+(.15 if k in('hf','kc') else 0)-(.6 if k in('mall',) and i<6 else 0)); out.append(Q[best][done[best]]); done[best]+=1; last=best
    return out
def calendar():
    d=D.date(2027,1,1); it=iter(order()); s=iter(SUN); C=[]
    for i in range(90):
        x=d+D.timedelta(i); k=PIN.get(x.isoformat())
        if not k: k=next(s,None) if x.weekday()==6 else None
        C.append((x.isoformat(),k or next(it)))
    return C
CAL=calendar(); DAY={k:d for d,k in CAL}; assert len(DAY)==90
if __name__=='__main__':
    for d,k in CAL: print(d,D.date.fromisoformat(d).strftime('%a'),k)
