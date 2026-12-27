import subprocess,re,os
V='/home/claude/site/assets/video/'; K={'dragon-stop-the-shot':'dragon-part-1','dragon-front-headlock':0,'dragon-pancake':0,'dragon-read-his-elbow':0,'dragon-grip':0}
def pk(f): r=subprocess.run(['ffmpeg','-hide_banner','-nostats','-i',f,'-vn','-af','ebur128=peak=true','-f','null','-'],capture_output=True,text=True).stderr[-900:]; return float(re.findall(r'I:\s+(-?[\d.]+)',r)[-1]),float(re.findall(r'Peak:\s+(-?[\d.]+)',r)[-1])
for k,w in K.items():
    for lim in (.76,.68,.6,.52):
        o=V+k+'.mp4'; t='/tmp/r.mp4'
        subprocess.run(['ffmpeg','-v','error','-y','-i',o,'-i',f'out/{w or k}.wav','-map','0:v','-map','1:a','-c:v','copy','-af',f'alimiter=limit={lim}:attack=2:release=80:level=false','-c:a','aac','-b:a','256k','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-movflags','+faststart',t],check=True)
        i,p=pk(t)
        if p<=-1: break
    subprocess.run(['mv',t,o]); print(k,lim,i,p,round(os.path.getsize(o)/1e6,1))
