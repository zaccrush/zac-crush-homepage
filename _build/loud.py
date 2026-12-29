"""Makes a video loud without distorting it. The picture is copied untouched. Needs ffmpeg; run by hand.

    python3 _build/loud.py assets/video/NAME.mp4        # writes /tmp/loud/NAME.mp4: listen, then copy it back and build
    for f in ...; do python3 _build/loud.py $f; done    # prints loudness, range and peak before ("was") and after ("now")

Zac, Dec 29, 2026: "make all videos much louder". The level is -12 LUFS, the same as the films. A quiet room or a shout
may stop a little lower, because more than that is heard as distortion.
"""
import subprocess as S, sys, re, json, pathlib
T=-12.0; MAXL=2.5
def run(a): return S.run(a,capture_output=True,text=True)
def meas(f,af=""):
    r=run(["ffmpeg","-nostdin","-hide_banner","-i",f,"-vn","-af",(af+"," if af else "")+"ebur128=peak=true","-f","null","-"]).stderr[-900:]
    g=lambda k:float(re.search(k+r":\s+(-?[\d.]+|-inf)",r).group(1))
    return g("I"),g("LRA"),g("Peak")
f=sys.argv[1]; p=pathlib.Path(f); D=pathlib.Path("/tmp/loud"); D.mkdir(exist_ok=True); out=str(D/p.name); wav=str(D/f"{p.stem}.1.wav"); w2=str(D/f"{p.stem}.2.wav")
assert p.resolve()!=pathlib.Path(out).resolve(), "the file is already in /tmp/loud"
pr=json.loads(run(["ffprobe","-v","error","-show_streams","-show_format","-of","json",f]).stdout)
a=[s for s in pr["streams"] if s["codec_type"]=="audio"][0]; br=max(int(a.get("bit_rate",96000)),128000)
I,L,P=meas(f)
pre=[]
if L>9: pre.append("dynaudnorm=f=400:g=21:m=6:p=0.7:s=0")          # quiet parts come up, at most 15 dB
pre="".join(x+"," for x in pre)
run(["ffmpeg","-v","error","-y","-i",f,"-vn","-af","aresample=48000:async=1000:first_pts=0,"+pre+"anull","-c:a","pcm_f32le",wav])
i0,_,_=meas(wav)
# even out to -18 first, so the compressor always sees the same level
comp=f"volume={-18-i0:.2f}dB,acompressor=threshold=-22dB:ratio=3:attack=4:release=140:knee=6:makeup=1"
c0=meas(wav,comp)[0]; g=T-c0; lim=.8
for n in range(7):
    ch=f"{comp},volume={g:.2f}dB,aresample=192000,alimiter=limit={lim:.3f}:attack=4:release=80:level=false,aresample=48000"
    run(["ffmpeg","-v","error","-y","-i",wav,"-af",ch,"-c:a","pcm_f32le",w2]); x=meas(w2)
    d=T-x[0]
    if abs(d)<.25: break
    if g+c0-x[0]>MAXL: break   # any louder and the limiter would be heard
    g+=min(d*1.15,2)
for k in range(4):
    r=run(["ffmpeg","-v","error","-y","-i",f,"-i",w2,"-map","0:v:0","-map","1:a:0","-c:v","copy","-c:a","aac","-b:a",str(br),"-ar",str(a["sample_rate"]) if int(a["sample_rate"])<=48000 else "48000","-ac",str(a["channels"]),"-map_metadata","-1","-movflags","+faststart",out])
    y=meas(out)
    if y[2]<=.5 or k==3: break   # the odd single peak from the encoder, nobody hears it
    lim=max(lim*10**(-min(y[2],1)/20),.63)
    run(["ffmpeg","-v","error","-y","-i",wav,"-af",f"{comp},volume={g:.2f}dB,aresample=192000,alimiter=limit={lim:.3f}:attack=4:release=80:level=false,aresample=48000","-c:a","pcm_f32le",w2])
d1=float(pr["format"]["duration"]); d2=float(json.loads(run(["ffprobe","-v","error","-show_format","-of","json",out]).stdout)["format"]["duration"])
md=lambda q:run(["ffmpeg","-v","error","-i",q,"-map","0:v:0","-c","copy","-f","md5","-"]).stdout.strip()
print(json.dumps(dict(f=p.name,was=[I,L,P],now=list(y),loss=round(g+c0-x[0],1),src0=round(-18-i0,1),dur=round(d2-d1,3),video=md(f)==md(out),size=p.stat().st_size,new=pathlib.Path(out).stat().st_size,err=r.stderr[:200])),flush=True)
for q in(wav,w2): pathlib.Path(q).unlink(missing_ok=True)
