from eng import *
import json
W,H=1920,1080; KA=[(95,950),(96.2,935),(96.8,1090),(97.4,1160),(98,1215),(98.6,1200),(99.2,1200),(99.8,870),(100.4,850),(101,820),(102,820)]
KB=[(105.4,1030),(106,1040),(106.6,1000),(107.2,1090),(107.8,1200),(108.4,1175),(109,1110),(109.6,1020),(110.2,1135),(110.8,1430),(111.4,1350),(112,1325),(113,1320)]
KC=[(281.5,830),(284,840),(285.7,885),(287.1,850),(287.7,480),(290,450),(290.8,560),(292,560)]
G=json.load(open('mus/grid.json')); BAR={k:v['bar'] for k,v in G.items()}
C,HR,UN,KI,FE='The Complex','Hiding Your Reality','Undaunted','Killers','I Can Feel it Coming'
PL='Dragon MMA, Saigon, Vietnam'
Zq=dict(hmin=680,hmax=930,zoom=1.46,dy=.045)
def film(trk,start,rows,booms):
    """rows: ('card',bars,big,small[,size]) | (take,a,bars,[(t0,t1,big,small)...][,opts]). Every change lands on a bar of the music."""
    b=BAR[trk]; sh=[];lab=[];t=0.;q=0.;acc=0
    for r in rows:
        bars=r[1] if r[0]=='card' else r[2]; q+=bars; n=int(round(q*b*FPS))-acc; acc+=n; d=n/FPS
        if r[0]=='card': c=Card(d,W,H,r[2],r[3],**({'size':r[4]} if len(r)>4 else {})); sh.append(c)
        else:
            k,a=r[0],r[1]; T=Take(k,a,a+d,W,H,**{**Zq,**(r[4] if len(r)>4 else {})}); T.n=n; sh.append(T)
            for x,y,B,s in r[3]:
                assert a-.01<=x<y<=a+d+.01,(k,a,a+d,x,y,B); lab.append(Label(t+x-a,t+y-a,B,s,W,H,x=84,fz=64))
        t+=d
    st=[0.]; 
    for s in sh: st.append(st[-1]+s.n/FPS)
    return dict(sh=sh,labels=lab,track=trk,start=start,hits=[(st[i],.5) for i in booms],starts=st)
def short(head,trk,start,rows,booms=()):
    b=BAR[trk]; sh=[];st=[];t=0.;q=0.;acc=0;ss=[]
    for r in rows:
        q+=r[2]; n=int(round(q*b*FPS))-acc; acc+=n; d=n/FPS; k,a=r[0],r[1]
        T=Take(k,a,a+d,1080,1350,**{**dict(hmin=760,hmax=1078,zoom=1.34),**(r[4] if len(r)>4 else {})}); T.n=n; sh.append(T); ss.append(t)
        for x,y,s in r[3]:
            assert a-.01<=x<y<=a+d+.01,(k,a,a+d,x,y,s); st.append((t+x-a,t+y-a,s))
        t+=d
    return dict(sh=sh,wrap=Tall(head,st,PL),track=trk,start=start,hits=[(0,.45)]+[(ss[i]+x-rows[i][1],v) for i,x,v in booms],starts=ss+[t])
BY='Zac Crush and Hiep Nguyen at Dragon MMA, Saigon, Vietnam'
def P1(): return film(C,29,[
 ('N2',62.45,1,[]),('N1',56.4,1,[]),('N3',188.2,1,[]),('N4',109.5,1,[]),
 ('card',2,'Stop the shot',BY),
 ('N1',14.0,6,[(15.0,19.4,'Thumb outside, like a hook','Your thumb decides what this hand can do'),(19.8,24.4,'Go deep, near his armpit','Shallow, you can’t pull anything'),(24.8,26.9,'Now you can move him','')]),
 ('N1',33.2,4,[(33.5,35.9,'He loves to shoot',''),(36.2,38.5,'Your hand is lazy','Thumb out, just resting there'),(38.8,41.6,'He’s in on your legs','')]),
 ('N1',48.3,6,[(48.7,51.0,'Thumb inside his armpit','Same hand, turned in'),(51.3,55.9,'He shoots, the hand is already there',''),(56.4,61.8,'Catch him and go behind','')]),
 ('card',1,'The simple shot','From inside ties'),
 ('N2',45.2,6,[(45.7,49.3,'Reach behind the knee',''),(49.7,53.1,'Small step, drop your knee',''),(53.5,58.6,'It works like a pull','')]),
 ('N2',59.4,3,[(59.8,62.5,'His hand is lazy, outside','Nothing is blocking you'),(62.8,66.0,'Go','')]),
 ('N2',66.6,3,[(67.0,69.6,'His hand is inside',''),(69.9,73.2,'Now it’s very hard','That’s the whole lesson: win the inside')]),
 ('card',2,'His shot,\nyour front headlock',''),
 ('N3',106.4,4,[(107.0,111.0,'Thumb block, but don’t show it','He feels nothing, so he thinks he’s open'),(111.4,115.3,'Let him shoot','')]),
 ('N3',187.9,2,[(188.0,189.9,'Pop his arm off',''),(190.2,192.3,'Head on top','One side of your chest on his spine')],dict(hmax=1070,zoom=1.2)),
 ('N3',194.1,5.5,[(194.5,198.0,'Grab above his elbow','On the triceps, and pull it in tight'),(198.4,202.0,'Keep your own elbow close','Open it and he slips out'),(202.4,206.4,'Don’t lock your hands','That’s a different move')],dict(hmax=1070,zoom=1.2)),
 ('card',1,'Where your\nweight goes',''),
 ('N4',10.7,5.5,[(11.7,16.4,'Head on the wrong side','Your chest is over-extended'),(16.9,22.0,'He just stands up','')]),
 ('N4',25.6,5,[(26.0,30.8,'Head on the right side','Now your shoulder is on him'),(31.2,34.4,'He can only move his legs',''),(34.8,36.8,'And you go behind','')]),
 ('N4',46.0,4,[(46.4,50.2,'Too far back: he can go',''),(50.6,54.9,'Bring the knee in','No space between you')]),
 ('N4',62.9,3,[(63.3,66.2,'Don’t hold the neck',''),(66.6,69.5,'Hold the chin','Middle finger on his jawline')]),
 ('card',1,'The circle drill',''),
 ('N4',103.9,8,[(104.4,108.9,'Get a good front headlock','One hand on the chin, one above the elbow'),(109.4,115.0,'Lean on him and circle',''),(115.5,121.8,'Six to eight seconds, then switch','Everything else opens from here')]),
 ('card',4,'Next: three\nways to finish','zaccrush.com/techniques'),
 ],booms=(4,8,12,15,20,22))
def P2(): return film(HR,4,[
 ('N9',580.2,1,[]),('N5',47.9,1,[]),('N6',108.0,1,[]),('N6',171.6,1,[]),
 ('card',2,'Front headlock:\nthree ways to finish',BY,128),
 ('N9',527.0,4,[(527.6,531.4,'The arm on his neck: palm down',''),(531.8,535.6,'Close your grip','Palm to palm')]),
 ('N9',537.2,4,[(537.6,541.4,'No gaps in the grip',''),(541.8,545.8,'Never open hands','If he can touch it off, it’s gone')]),
 ('N9',565.6,3,[(566.0,572.0,'Tension on his triceps','Pull that arm across him')]),
 ('N9',577.2,2.5,[(577.6,580.2,'That opens the anaconda',''),(580.5,582.7,'Roll','')],dict(dx=-.05)),
 ('N6',97.1,1.5,[(97.4,100.2,'At full speed','')],dict(fix=1040)),
 ('N6',21.9,4,[(22.4,26.2,'His shoulder on your elbow','Go deep, not just up to his hands'),(26.6,30.6,'Now he can’t go anywhere','')]),
 ('N6',56.0,3,[(56.4,59.2,'Two steps, in a circle',''),(59.5,62.4,'Then roll','It’s a circle, not a push')]),
 ('card',1,'The pancake','Also called the cow catcher'),
 ('N5',35.6,8,[(36.4,39.4,'Bad shot, front headlock',''),(39.8,45.2,'Pull his elbow off the mat','He fights it. He’s strong.'),(45.6,48.8,'So let it go','His elbow flies up to the ceiling'),(49.2,53.2,'Side control','')]),
 ('N5',62.0,3,[(62.4,65.0,'Again: he resists',''),(65.3,68.4,'Use his push','')]),
 ('N5',97.6,4,[(98.0,102.6,'Don’t lift from his armpit',''),(103.0,106.2,'He’s very strong there','')]),
 ('N5',112.9,8,[(113.3,118.0,'Lift from his elbow',''),(118.4,123.6,'Step your leg up with it',''),(124.2,130.4,'Knee right behind his elbow','Now he can’t bring it back')]),
 ('N5',133.4,5,[(133.8,139.6,'Punch the hand through','All the way to his far shoulder'),(140.2,144.2,'There’s a submission here too','')]),
 ('card',1,'His elbow tells\nyou what to do',''),
 ('N6',94.9,3,[(95.6,98.0,'His elbow goes across',''),(98.3,101.2,'1. Anaconda','')],dict(fix=1060,dy=0)),
 ('N6',105.4,3,[(106.0,108.6,'His elbow goes up',''),(108.9,111.8,'2. Pancake','')],dict(fix=1060,dy=0)),
 ('N6',163.2,6,[(163.8,167.0,'It stays in the middle','You can’t do anything with it'),(167.4,170.8,'3. Take the back',''),(171.2,176.3,'Seat belt, then your hook','')]),
 ('N6',253.9,4,[(254.4,258.4,'Block his arm as you go','Head first, then your hand'),(258.8,262.6,'Only as deep as his wrist','Go deeper and he rolls you')]),
 ('N7',217.6,3,[(218.0,220.8,'Hand comes in',''),(221.1,224.0,'Run to the other side','')]),
 ('card',3,'Next: stop\nthe shot','zaccrush.com/techniques'),
 ],booms=(4,12,18,24))
S={
 'dragon-thumb':lambda:short('Your thumb\nstops his shot',C,33,[
   ('N1',33.2,4,[(33.5,38.4,'Your hand is lazy'),(38.7,42.0,'He’s in on your legs')],dict(hmin=960)),
   ('N1',48.3,6,[(48.6,51.0,'Thumb inside his armpit'),(51.3,55.9,'He shoots: it’s already there'),(56.4,61.9,'Catch him and go behind')]),
   ('N1',14.6,5,[(15.0,21.0,'Thumb outside: a hook'),(21.4,25.7,'Now you can move him')])],[(1,51.0,.5),(1,57.0,.6)]),
 'dragon-simple-shot':lambda:short('When to shoot,\nand when not to',HR,32,[
   ('N2',59.4,3,[(59.7,62.5,'His hand is outside'),(62.8,65.9,'Go')]),
   ('N2',66.6,3,[(66.9,69.6,'His hand is inside'),(69.9,73.1,'Don’t')]),
   ('N2',45.2,6,[(45.5,49.3,'1. Reach behind the knee'),(49.7,53.1,'2. Small step, drop the knee'),(53.5,58.4,'3. It works like a pull')])],[(0,63.0,.6),(1,69.0,.5)]),
 'dragon-front-headlock':lambda:short('He shoots.\nYou own his head.',C,70,[
   ('N1',55.9,2.5,[(56.2,61.4,'Catch his shot')]),
   ('N3',194.1,5.5,[(194.4,198.0,'1. Grab above his elbow'),(198.4,202.0,'2. Keep your elbow close'),(202.4,206.5,'3. Don’t lock your hands')],dict(zoom=1.15)),
   ('N4',115.9,3,[(116.2,122.5,'Lean on him and circle')])],[(0,57.0,.6),(2,121.0,.5)]),
 'dragon-chin':lambda:short('Hold the chin,\nnot the neck',HR,48,[
   ('N4',62.9,3,[(63.2,69.4,'Middle finger on his jawline')]),
   ('N4',10.9,5,[(11.6,16.4,'Head on this side?'),(16.8,21.9,'He just stands up')]),
   ('N4',25.6,5,[(25.9,30.8,'Head on the other side'),(31.2,34.4,'Your shoulder is on him'),(34.8,36.7,'Go behind')])],[(1,21.0,.5),(2,34.9,.5)]),
 'dragon-grip':lambda:short('One grip opens\nthe anaconda',UN,43,[
   ('N9',527.0,4,[(527.3,531.6,'1. Arm on his neck: palm down'),(532.0,536.8,'2. Palm to palm, closed')]),
   ('N9',565.6,3,[(565.9,572.8,'3. Tension on his triceps')]),
   ('N9',577.2,2.5,[(577.5,583.3,'4. Roll')]),
   ('N6',97.1,2,[(97.4,101.8,'At full speed')],dict(fix=1076,kx=KA))],[(3,99.2,.7)]),
 'dragon-pancake':lambda:short('Elbow stuck?\nPancake him.',C,45,[
   ('N5',35.6,8,[(35.9,39.4,'Bad shot, front headlock'),(39.8,45.2,'He fights for his elbow'),(45.6,48.8,'So let it go'),(49.2,53.6,'Side control')]),
   ('N5',62.0,3,[(62.3,65.0,'Again: he resists'),(65.3,68.6,'Use his push')])],[(0,48.8,.7),(1,67.0,.6)]),
 'dragon-elbow-not-armpit':lambda:short('Don’t lift\nhis armpit',FE,24,[
   ('N5',97.6,3,[(97.9,105.0,'He’s very strong here')]),
   ('N5',112.9,5,[(113.2,118.0,'Lift from his elbow'),(118.4,125.2,'Step your leg up with it')]),
   ('N5',133.4,4,[(133.7,139.4,'Punch through to the shoulder'),(139.8,143.4,'And over he goes')])],[(1,119.8,.5),(2,140.4,.7)]),
 'dragon-read-his-elbow':lambda:short('His elbow tells\nyou everything',C,70,[
   ('N6',95.45,2.5,[(95.7,98.0,'Elbow goes across'),(98.3,101.0,'1. Anaconda')],dict(fix=1076,kx=KA)),
   ('N6',105.4,3,[(105.8,108.6,'Elbow goes up'),(108.9,112.1,'2. Pancake')],dict(fix=1070,kx=KB)),
   ('N6',163.2,6,[(163.7,167.0,'Elbow stays in the middle'),(167.4,170.8,'3. Take the back'),(171.2,176.8,'Seat belt, hook in')])],[(0,99.0,.6),(1,109.8,.6),(2,173.0,.6)]),
 'dragon-go-behind':lambda:short('Go behind without\ngetting rolled',HR,32,[
   ('N6',281.9,4,[(282.2,286.2,'Reach too deep...'),(286.9,290.6,'...and he rolls you')],dict(fix=1070,kx=KC)),
   ('N6',253.9,4,[(254.2,258.4,'Block his arm on the way'),(258.8,262.6,'Only as deep as his wrist')]),
   ('N7',213.6,5,[(213.9,217.3,'Hand on his back: a claw'),(217.7,221.0,'Bring the hand in'),(221.3,224.6,'Run to the other side')])],[(0,287.6,.7),(2,223.0,.6)]),
 'dragon-two-steps':lambda:short('Anaconda:\ntake two steps',FE,24,[
   ('N6',21.9,4,[(22.2,26.4,'His shoulder on your elbow'),(26.8,31.8,'Deep, so he can’t come out')]),
   ('N6',47.4,2.5,[(47.7,53.4,'Don’t drop your knee')]),
   ('N6',56.0,3,[(56.3,59.2,'Two steps, in a circle'),(59.5,63.3,'Now roll')])],[(2,60.4,.7)]),
}
def build(k): return P1() if k=='dragon-part-1' else P2() if k=='dragon-part-2' else S[k]()
ALL=['dragon-part-1','dragon-part-2']+list(S)
