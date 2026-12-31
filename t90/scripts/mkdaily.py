import json,cv2,os,sys,re,subprocess
from plan90 import *
DU=json.load(open('durs.json')) if os.path.exists('durs.json') else {}
def dur(k):
    f=f'out/{k}.mp4'
    if os.path.exists(f): DU[k]=round(float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f],capture_output=True,text=True).stdout)); json.dump(DU,open('durs.json','w'))
    return DU.get(k,30)
IDS=json.load(open('ids90.json')); R='/home/claude/site/'; os.makedirs(R+'assets/img/daily',exist_ok=True); D=[]; miss=[]
for d,k in CAL:
    w=k in LT; t=LT[k][0].split(' | ')[0] if w else re.sub(r'(\s*#\w+)+$','',S[k]['yt']).strip()
    f=f'out/{k}.mp4'; secs=dur(k)
    if w: im=cv2.imread(f'cov/{k}.jpg'); x={'long-nine':600,'long-the-whole-gym':575,'long-headlock-details':640}.get(k,680); im=cv2.resize(im[:,x:x+576],(640,800),interpolation=cv2.INTER_CUBIC)
    else: im=cv2.imread(f'post/{k}.jpg') 
    if im is None: miss.append(k); im=cv2.imread('post/qa-better-shape.jpg')
    if k not in IDS: miss.append('id '+k)
    cv2.imwrite(R+f'assets/img/daily/{k}.webp',im,[cv2.IMWRITE_WEBP_QUALITY,72]); D.append(dict(d=d,k=k,id=IDS.get(k,'x'+k),n=t,s=secs,wide=w))
open(R+'_build/data/daily.json','w').write('[\n'+',\n'.join(' '+json.dumps(x,ensure_ascii=False) for x in D)+'\n]\n'); print(len(D),'missing',len(miss),miss[:6])
