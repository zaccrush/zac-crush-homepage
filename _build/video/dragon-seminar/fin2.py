import subprocess,sys,os
SITE='/home/claude/site/assets/video/'; KEY={'dragon-part-1':'dragon-stop-the-shot','dragon-part-2':'dragon-three-finishes'}
C=['-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-map_metadata','-1','-movflags','+faststart']
def run(a):
    r=subprocess.run(['ffmpeg','-v','error','-y']+a,capture_output=True,text=True)
    if r.returncode: raise SystemExit(r.stderr)
for k in sys.argv[1:]:
    v,a=f'out/{k}.v.mp4',f'out/{k}.wav'; o=SITE+KEY.get(k,k)+'.mp4'; D=float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',v]))
    if 'part' in k:
        br=int(94*8000/D)-200
        for p in (1,2): run(['-i',v]+([] if p==1 else ['-i',a,'-map','0:v','-map','1:a','-c:a','aac','-b:a','192k'])+['-c:v','libx264','-preset','medium','-b:v',f'{br}k','-maxrate',f'{int(br*1.9)}k','-bufsize',f'{br*3}k','-pass',str(p),'-passlogfile',f'tmp/{k}','-pix_fmt','yuv420p']+(['-an','-f','null','/dev/null'] if p==1 else C+[o]))
    else: run(['-i',v,'-i',a,'-map','0:v','-map','1:a','-c:a','aac','-b:a','192k','-c:v','libx264','-preset','medium','-crf','19','-maxrate','9000k','-bufsize','18000k','-pix_fmt','yuv420p']+C+[o])
    d=[subprocess.check_output(['ffprobe','-v','error','-select_streams',s,'-show_entries','stream=duration','-of','csv=p=0',o],text=True).strip() for s in 'va']; print(k,d,round(os.path.getsize(o)/1e6,1),'MB',flush=True)
