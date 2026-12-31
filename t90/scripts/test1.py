from eng2 import *; import time
t=time.time()
QA=dict(mode='one',at=(930,560),h=600)
s=Shot('2948',160.4,184.6,1080,1398,QA,push=.06); print('lost',s.lost,'x',s.X[::120].round(),'y',s.Y[::120].round(),time.time()-t)
w=Tall('You have absolutely\nnothing to lose',[(.2,4,'White belt? Blue belt?')])
im=render([s],None,1080,1398,wrap=w,only=[60,300,600]); cv2.imwrite('tmp/t1.jpg',cv2.resize(np.hstack(im),(1620,960))); print(time.time()-t)
s=Shot('2944',764,808,1080,1398,dict(mode='two',x=(330,1420),y=(790,1062)))
print('lost',s.lost); im=render([s],None,1080,1398,wrap=Tall('Anaconda:\nthe grip never changes',[(0,40,'Same grip')]),only=[60,400,900]); cv2.imwrite('tmp/t2.jpg',cv2.resize(np.hstack(im),(1620,960))); print(time.time()-t)
