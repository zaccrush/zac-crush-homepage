from snap import *
import long as L
for s in L.QS:
    for j,(src,a,b,c) in enumerate(s.shots):
        if j+1==len(s.shots): b-=.4
        na=(a,0) if j and s.shots[j-1][2]==a else snap(src,a,-.6,.6,a,b); nb=(b,0) if j+1<len(s.shots) and s.shots[j+1][1]==b else snap(src,b,-.6,.8,a,b)
        print(s.k,f'{a}>{na[0]:.2f} ({na[1]})',ctx(src,na[0]),f'   ## {b:.1f}>{nb[0]:.2f} ({nb[1]})',ctx(src,nb[0]))
for k in ('long-hand-fighting','long-headlock-details'):
    for s in L.FILMS[k][0]():
        for t,src,a,b in s.P:
            na=snap(src,a,-.5,.4,a,b); nb=snap(src,b,-.5,.6,a,b); print(s.k,src,f'{a}>{na[0]:.2f} ({na[1]})',ctx(src,na[0]),f'   ## {b:.1f}>{nb[0]:.2f} ({nb[1]})',ctx(src,nb[0]))
