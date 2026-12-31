import cv2,sys,numpy as np
I=[]
for k in sys.argv[2:]:
    i=cv2.imread(f'prev/{k}.jpg'); cv2.putText(i,k,(6,18),0,.55,(0,255,255),1); I.append(i)
while len(I)%2: I.append(I[0]*0)
cv2.imwrite(sys.argv[1],np.vstack([np.hstack(I[i:i+2]) for i in range(0,len(I),2)]),[1,85])
