import sys,json,subprocess,concurrent.futures as C,os,time
s=open(sys.argv[1]).read(); d=json.JSONDecoder().raw_decode(s[s.index('{'):])[0]['results']['data']['data']
assert d['channelTitle']=='Zac Crush'
ids=json.load(open('ids90.json')) if os.path.exists('ids90.json') else {}
def go(r):
    f=r['file']; k=f[:-4]
    if not r.get('location'): return k,None,{a:b for a,b in r.items() if a!='location'}
    x=subprocess.run(['curl','-s','--retry','2','-X','PUT','-H','Content-Type: video/mp4','--data-binary','@out/'+f,'-w','\n%{http_code}',r['location']],capture_output=True,text=True).stdout; b,_,c=x.rpartition('\n')
    try: j=json.loads(b); return k,j.get('id'),(c,j.get('status',{}).get('privacyStatus'),(j.get('error') or {}).get('message'))
    except Exception: return k,None,(c,b[:200])
with C.ThreadPoolExecutor(2) as p:
    for k,i,m in p.map(go,d['results']):
        print(k,i,m,flush=True)
        if i: ids[k]=i; json.dump(ids,open('ids90.json','w'),indent=1)
print(len(ids))
