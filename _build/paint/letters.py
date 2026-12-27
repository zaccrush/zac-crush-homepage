import random,math
# each glyph: (advance width, [stroke = [(x,y[,pressure])...]]), box 0..1 x (times width), 0..1 y down
G={
"A":(.80,[[(.56,-.04),(.40,.45),(.02,1.04)],[(.50,-.02),(.72,.5),(1.0,1.05)],[(.12,.70),(.92,.63)]]),
"B":(.72,[[(.14,-.03),(.12,.5),(.13,1.03)],[(.0,.05),(.62,.02),(.86,.22),(.62,.43),(.18,.49)],[(.2,.49),(.80,.55),(.98,.78),(.66,.99),(.0,.99)]]),
"D":(.76,[[(.14,-.03),(.12,.5),(.13,1.02)],[(.0,.04),(.6,.06),(.98,.48),(.64,.94),(.0,.99)]]),
"E":(.62,[[(.15,-.02),(.12,.5),(.14,1.0)],[(.05,.05),(1.0,.0)],[(.12,.50),(.82,.46)],[(.06,.97),(1.04,.93)]]),
"F":(.60,[[(.15,-.02),(.12,.5),(.13,1.05)],[(.05,.05),(1.04,.0)],[(.12,.50),(.86,.46)]]),
"G":(.76,[[(.94,.15),(.58,-.01),(.13,.28),(.12,.74),(.52,1.0),(.92,.86),(.92,.56)],[(.52,.56),(1.02,.54)]]),
"H":(.76,[[(.11,-.03),(.09,.5),(.11,1.03)],[(.92,-.05),(.90,.5),(.91,1.04)],[(.08,.53),(.95,.47)]]),
"I":(.22,[[(.5,-.04),(.45,.5),(.5,1.03)]]),
"L":(.60,[[(.16,-.04),(.13,.5),(.14,.98)],[(.04,.96),(1.06,.92)]]),
"M":(.94,[[(.10,1.04),(.12,-.02)],[(.10,-.02),(.50,.72)],[(.90,-.03),(.48,.72)],[(.88,-.02),(.91,1.04)]]),
"N":(.80,[[(.10,1.03),(.11,-.03)],[(.09,-.02),(.90,1.0)],[(.90,1.03),(.92,-.05)]]),
"O":(.80,[[(.60,-.01),(.18,.14),(.07,.55),(.30,.96),(.72,.95),(.95,.50),(.74,.08),(.46,.0)]]),
"R":(.74,[[(.14,-.03),(.12,.5),(.13,1.04)],[(.0,.05),(.64,.01),(.90,.24),(.64,.47),(.16,.54)],[(.36,.52),(.68,.76),(1.04,1.05)]]),
"S":(.68,[[(.94,.12),(.55,-.01),(.13,.17),(.28,.43),(.74,.56),(.93,.80),(.52,1.01),(.02,.88)]]),
"T":(.68,[[(-.04,.06),(1.05,.01)],[(.52,.02),(.48,.5),(.50,1.05)]]),
"U":(.76,[[(.10,-.04),(.08,.60),(.42,1.0),(.84,.80),(.92,.35),(.91,-.05)]]),
"V":(.78,[[(.0,-.03),(.48,1.03)],[(1.0,-.05),(.50,1.02)]]),
"W":(1.10,[[(.0,-.03),(.12,.5),(.25,1.02)],[(.52,.12),(.38,.55),(.26,1.0)],[(.50,.10),(.62,.55),(.75,1.02)],[(1.02,-.06),(.90,.5),(.75,1.0)]]),
"Y":(.74,[[(.0,-.03),(.48,.54)],[(1.02,-.05),(.62,.42),(.44,1.05)]]),
"’":(.16,[[(.7,-.10),(.55,.10),(.2,.34)]]),
".":(.20,[[(.10,.90),(.55,.905),(1.0,.90)]]),
" ":(.30,[]),
}
def compose(lines,W,seed,gap=.20,tilt=-2.2,hs=None,wt=.30,track=.25,slant=.10,drips=False):
    """returns canvas size, strokes text, y where the last block starts (fraction)"""
    r=random.Random(seed); out=[]; y=0; pad=W*.045; iw=W-2*pad; rows=[]
    for li,(txt,stretch) in enumerate(lines):
        un=sum(G[c][0] for c in txt)+track*(len(txt)-1); h=iw/un*stretch; rows.append((txt,iw/un,h)); 
    y=pad*1.1+math.tan(math.radians(-tilt))*W*.5+W*.01; tops=[]
    for i,(txt,k,h) in enumerate(rows): tops.append(y); y+=h*(1+gap)+k*wt*.55+(W*.022 if i==len(rows)-2 else 0)      # a little more air above the last word
    H=int(y+pad*1.6+math.tan(math.radians(-tilt))*W*.42); n=0; T=[]
    for li,((txt,k,h),top) in enumerate(zip(rows,tops)):
        x=pad; w=k*wt*(1.0+.45*(h/k-1)); lean=slant*h
        for ci,c in enumerate(txt):
            adv,strokes=G[c]; jx=r.uniform(-.012,.012)*k; jy=r.uniform(-.012,.012)*h; sc=1+r.uniform(-.015,.015); rot=math.radians(r.uniform(-1.1,1.1))
            for st in strokes:
                pts=[]
                for i,p in enumerate(st):
                    px,py=(p[0]+r.uniform(-.018,.018))*adv*k,(p[1]-.5)*h*sc+.5*h+r.uniform(-.012,.012)*h
                    cx,cy=adv*k/2,h/2; qx,qy=px-cx,py-cy; px,py=cx+qx*math.cos(rot)-qy*math.sin(rot),cy+qx*math.sin(rot)+qy*math.cos(rot)
                    X,Y=x+px+jx+(.5-(py/h))*lean,top+py+jy; Y+=math.tan(math.radians(tilt))*(X-W/2)
                    f=i/max(1,len(st)-1); pr=[1.06,1.0,.93][0 if f<.25 else 1 if f<.75 else 2]*r.uniform(.94,1.06)
                    pts.append((X,Y,pr))
                L=sum(math.dist(a[:2],b[:2]) for a,b in zip(pts,pts[1:])); T.append((L,li,w*(1.0 if c=='.' else .8 if c=='’' else 1)*r.uniform(.96,1.05),pts,(r.uniform(.45,.95) if c not in '.’' else 0),r.uniform(.98,1.30)))
            x+=adv*k+track*k
    # writing time: each stroke takes as long as it is long, with a small lift between; lines overlap a touch
    tot=sum(t[0]**.75 for t in T)*1.12; now=0; S=[]
    for n,(L,li,w,pts,dry,load) in enumerate(T):
        if n and li==len(lines)-1!=T[n-1][1]: now+=.05       # a breath before the last word; its time also tells the page which colour it gets
        d=L**.75/tot; S.append(f"{w:.1f} {now:.5f} {now+d:.5f} {dry:.3f} {load:.3f} {len(pts)} "+" ".join(f"{a:.1f} {b:.1f} {c:.3f}" for a,b,c in pts)); now+=d*1.12
    # which line each stroke belongs to, so the last words can have a colour of their own; then paint runs from a few heavy endings
    F=[t[1] for t in T]; low=[(t[3][-1],t[1],i) for i,t in enumerate(T) if t[1]==len(lines)-1 and t[3][-1][1]>t[3][0][1]+t[2]*2 and t[3][-1][1]>t[3][-2][1]+t[2]*.5]
    if drips:
        for (px,py,_),li,i in r.sample(low,min(3,len(low))):
            for _ in range(r.choice([1,2])):
                t0=float(S[i].split()[2]); x=px+r.uniform(-.28,.28)*T[i][2]; ln=r.uniform(.30,.85)*T[i][2]; x1=x+r.uniform(-2,2); w=r.uniform(8,13)*W/1700
                S.append(f"{w:.1f} {t0+.02:.5f} {t0+.45:.5f} 0 3 4 {x:.1f} {py-T[i][2]*1.0:.1f} 1.5 {x:.1f} {py-T[i][2]*.2:.1f} .95 {x1:.1f} {py+ln*.6:.1f} .7 {x1:.1f} {py+ln:.1f} .95"); F.append(li)
    return W,H,S,F
