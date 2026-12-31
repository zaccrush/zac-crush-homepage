import sys,os,soundfile as sf
from faster_whisper import WhisperModel
m=WhisperModel('small.en',device='cpu',compute_type='int8',cpu_threads=2)
for n in sys.argv[1:]:
    if os.path.exists(f'tr/{n}.txt') or not os.path.exists(f'wav/{n}.wav'): continue
    s,_=m.transcribe(sf.read(f'wav/{n}.wav',dtype='float32')[0],language='en',vad_filter=True,condition_on_previous_text=False,beam_size=2)
    o=[f'{x.start:.1f}-{x.end:.1f} [{x.avg_logprob:.2f}] {x.text.strip()}' for x in s]; open(f'tr/{n}.txt','w').write('\n'.join(o)); print('done',n,len(o),flush=True)
