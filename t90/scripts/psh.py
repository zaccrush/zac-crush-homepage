import cv2,numpy as np,glob,sys
F=sorted(glob.glob('post/*.jpg')); I=[]
for f in F: i=cv2.resize(cv2.imread(f),(200,250),interpolation=cv2.INTER_AREA); cv2.putText(i,f[5:-4],(3,14),0,.42,(0,255,255),1); I.append(i)
while len(I)%12: I.append(I[0]*0)
cv2.imwrite('cs/post.jpg',np.vstack([np.hstack(I[i:i+12]) for i in range(0,len(I),12)]),[1,85])
