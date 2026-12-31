from eng2 import *
for a,b in ((383,427.7),(1123.4,1164)):
    t=track('2948',a,b)
    for q,z in t[::10]: print(round(q,1),[(int(x[0]),int(x[1]),int(x[2]),int(x[3])) for x in z if x[3]-x[1]>260])
