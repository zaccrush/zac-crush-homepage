import json,sys
d=json.load(open(sys.argv[1])); o='';t0=None;pe=0
for r in d:
    a,b,w=r[0],r[1],r[2]
    if t0 is None or a-t0>40 or a-pe>3:
        if o: print(o)
        o=f'[{a:.0f}]'; t0=a
    o+=' '+w.strip(); pe=b
print(o)
