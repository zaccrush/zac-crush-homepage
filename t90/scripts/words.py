import sys,json,soundfile as sf
from faster_whisper import WhisperModel
m=WhisperModel('small.en',device='cpu',compute_type='int8',cpu_threads=2)
for n in sys.argv[1:]:
    a=sf.read(f'wav/{n}.wav',dtype='float32')[0]
    s,_=m.transcribe(a,language='en',vad_filter=True,condition_on_previous_text=False,beam_size=3,word_timestamps=True)
    out=[];o=open(f'tr/{n}.w.txt','w')
    for x in s:
        ws=[[round(float(w.start),2),round(float(w.end),2),w.word.strip()] for w in x.words]; out+=ws
        o.write(' '.join(f'{w[0]:.1f}|{w[2]}' if i%5==0 else w[2] for i,w in enumerate(ws))+'\n');o.flush()
    json.dump(out,open(f'tr/{n}.json','w')); print('done',n,flush=True)
