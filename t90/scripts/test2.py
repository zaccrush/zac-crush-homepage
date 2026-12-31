from eng2 import *; import time
t=time.time(); QA=dict(mode='one',at=(930,560),h=600)
s=Shot('2948',160.4,184.6,1080,1398,QA,push=.06); D=render([s],'tmp/t.mp4',1080,1398,wrap=Tall('You have absolutely\nnothing to lose',[(.2,4,'White belt? Blue belt?')])); print('render',D,time.time()-t); t=time.time()
print(mix(D,[(0,'2948',160.4,184.6)],'The Complex',33,'tmp/t.wav'),time.time()-t)
