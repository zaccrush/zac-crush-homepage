#!/usr/bin/env python3
"""OFF THE SITE since December 29, 2026, when Zac asked for it to go. Not in build.py's SECTIONS; the videos, data/days.json and people's comments are kept. Don't bring it back or post to it unless he asks.
Posts a video to "Where is Zac today?": the band on the homepage and the archive at /where-is-zac/. Needs ffmpeg and Pillow.

    python3 _build/post_day.py VIDEO --place "Banlung" --land "Cambodia" --line "One short sentence, the way Zac says it."
    then: python3 _build/build.py, look at it, commit, push

Optional: --date 2026-12-24 (otherwise the day it was filmed, read from the file; if the file doesn't say, today in Vietnam), --still 3.5 (the second to use as the picture),
--from 2 --to 40 (seconds to keep), --captions FILE.vtt, --alt "What the picture shows", --link /schedule/, --cover PHOTO (a photo to use as the picture instead of a frame), --title "Name for search engines", --pos "50% 20%" (where the face is), --undo 2026-12-24 (takes a post down again).
--loop 13.7 (where the six silent seconds for the archive start; a good moment with Zac in it). To change it later: python3 _build/post_day.py --reloop 2026-12-24 --loop 23.9

Town and country only, never the exact spot. The copy for the site carries no location data. If the file has GPS, it's printed here so the town can be checked, and nowhere else. Nothing is ever blurred.
"""
import argparse, datetime, hashlib, io, json, re, subprocess, sys, tempfile
from pathlib import Path
from PIL import Image, ImageCms, ImageOps, features
ROOT = Path(__file__).resolve().parents[1]; DATA = ROOT / "_build/data"; VIDEO = ROOT / "assets/video"; IMG = ROOT / "assets/img/z"
days = json.loads((DATA / "days.json").read_text()); images = json.loads((DATA / "images.json").read_text())
def save():
    (DATA / "days.json").write_text("[\n" + ",\n".join(json.dumps(d, ensure_ascii=False) for d in days) + "\n]\n")
    (DATA / "images.json").write_text(json.dumps(images, indent=1, ensure_ascii=False) + "\n")
def run(*a): subprocess.run([str(x) for x in a], check=True)
def loop(key, at, secs):
    """Six silent seconds, small, that play by themselves in the archive."""
    at = min(float(at), max(secs - 6, 0)); f = VIDEO / f"{key}-loop.mp4"
    run("ffmpeg", "-v", "error", "-y", "-ss", at, "-t", min(6, secs), "-i", VIDEO / f"{key}.mp4", "-an", "-map_metadata", "-1", "-vf", "scale='if(gt(iw,ih),960,540)':-2:flags=lanczos,format=yuv420p", "-c:v", "libx264", "-preset", "slow", "-crf", "28", "-maxrate", "1500k", "-bufsize", "3000k", "-g", "60", "-movflags", "+faststart", f)
    print(f"preview: {f.stat().st_size / 1e6:.1f} MB, from {at:.1f} s")

p = argparse.ArgumentParser(); p.add_argument("video", nargs="?")
for a in ("place", "land", "line", "date", "still", "from", "to", "captions", "alt", "link", "title", "pos", "cover", "undo", "loop", "reloop"): p.add_argument("--" + a, dest=a + "_" if a == "from" else a)
o = p.parse_args()
if o.undo:
    if not re.match(r"\d{4}-\d\d-\d\d", o.undo): sys.exit("--undo needs the whole date, like 2026-12-24")
    gone = [d for d in days if d["file"].startswith("day-" + o.undo)]
    if len(gone) != 1: sys.exit(f"{len(gone)} posts match {o.undo}. Posted here: " + (", ".join(d["file"][4:] for d in days if d["file"].startswith("day-")) or "none"))
    days.remove(gone[0]); images.pop(gone[0]["pic"], None); save()
    for f in [*VIDEO.glob(gone[0]["file"] + "*"), *IMG.glob(gone[0]["pic"] + "-*")]:
        if re.fullmatch(re.escape(gone[0]["file"]) + r"(?:-\d{3,4}|-loop)?\.\w+", f.name): f.unlink()
    print(f"Taken down: {o.undo}. Now build and push."); sys.exit(0)
if o.reloop:
    d = next((d for d in days if d["file"].startswith("day-" + o.reloop)), None) or sys.exit(f"No post from {o.reloop}.")
    loop(d["file"], o.loop or d["secs"] * .4, d["secs"]); d["loop"] = 1; save(); sys.exit(0)
if not (o.video and o.place and o.land and o.line): p.error("needs VIDEO, --place, --land and --line")

info = json.loads(subprocess.run(["ffprobe", "-v", "error", "-show_streams", "-show_format", "-of", "json", o.video], capture_output=True, text=True, check=True).stdout)
v = next(s for s in info["streams"] if s["codec_type"] == "video"); tags = {k.lower(): x for k, x in info["format"].get("tags", {}).items()}
turn = next((abs(int(s["rotation"])) for s in v.get("side_data_list", []) if "rotation" in s), 0) % 180
w, h = (v["height"], v["width"]) if turn else (v["width"], v["height"])
start = float(o.from_ or 0); end = float(o.to or info["format"]["duration"]); secs = end - start

# the day it was filmed. iPhones write the local date; the other tag is UTC, so it's moved to Vietnam time
local, utc = tags.get("com.apple.quicktime.creationdate"), tags.get("creation_time")
now = datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=7)))
if o.date: date, why = o.date, "as asked"
elif local: date, why = local[:10], "from the phone"
elif utc and utc[:4] > "2010": date, why = (datetime.datetime.fromisoformat(utc.replace("Z", "+00:00")) + datetime.timedelta(hours=7)).date().isoformat(), "from the file (could be the day it was exported)"
else: date, why = now.date().isoformat(), "today in Vietnam, because the file doesn't say"
datetime.date.fromisoformat(date)
print(f"date: {date} ({why})"); print("filmed near:", tags.get("com.apple.quicktime.location.iso6709") or tags.get("location") or "the file doesn't say")

# HDR from newer iPhones is brought back to normal colour first, or it looks washed out in most browsers
hdr = v.get("color_transfer") in ("arib-std-b67", "smpte2084")
tone = "zscale=t=linear:npl=203,format=gbrpf32le,zscale=p=bt709,tonemap=mobius:desat=0,zscale=t=bt709:m=bt709:r=tv," if hdr else ""
short = min(1080 if secs <= 75 else 720, min(w, h)) // 2 * 2
size = f"scale={'-2:' + str(short) if w > h else str(short) + ':-2'}:flags=lanczos"
peak = min(5000 if secs <= 40 and short > 720 else 3200 if short > 720 else 1700, int(88 * 8000 / max(secs, 1)) - 128)      # GitHub refuses files over 100 MB
if peak < 500: sys.exit(f"{secs / 60:.0f} minutes is too long for one file. Trim it with --from and --to, or put it on YouTube and add a line with its \"id\" to days.json.")
out = VIDEO / "day-new.mp4"
fps = "fps=30," if eval(v["avg_frame_rate"].replace("/0", "/1")) > 31 else ""
run("ffmpeg", "-v", "error", "-y", "-ss", start, "-t", secs, "-i", o.video, "-map", "0:v:0", "-map", "0:a:0?", "-map_metadata", "-1", "-map_chapters", "-1", "-dn", "-sn", "-vf", f"{fps}{tone}{size},format=yuv420p", "-c:v", "libx264", "-preset", "slow", "-crf", "24",
    "-maxrate", f"{peak}k", "-bufsize", f"{peak * 2}k", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-c:a", "aac", "-b:a", "112k", "-ac", "2", "-movflags", "+faststart", out)
left = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format_tags:stream_tags", "-of", "json", str(out)], capture_output=True, text=True).stdout.lower()
if "location" in left or "iso6709" in left: out.unlink(); sys.exit("The copy still had location data in it, so it was thrown away.")

# A name no address ever had before. Cloudflare remembers what it finds at an address for a day, "not found" included, so a reused name can show an old file or none.
key = f"day-{date}-{hashlib.sha1(out.read_bytes() + (Path(o.cover).read_bytes() if o.cover else b'')).hexdigest()[:6]}"; out = out.rename(VIDEO / f"{key}.mp4")
with tempfile.TemporaryDirectory() as tmp:
    png = Path(tmp) / "still.png"
    run("ffmpeg", "-v", "error", "-y", "-ss", min(float(o.still) - start if o.still else secs * .3, max(secs - .2, 0)), "-i", out, "-frames:v", "1", png)
    im = Image.open(png).convert("RGB")
vw, vh = im.size
if o.cover:                                            # a photo he sent: turned the right way up, plain sRGB, nothing else carried over
    raw = Image.open(o.cover); icc = raw.info.get("icc_profile"); im = ImageOps.exif_transpose(raw).convert("RGB")
    if icc: im = ImageCms.profileToProfile(im, ImageCms.ImageCmsProfile(io.BytesIO(icc)), ImageCms.createProfile("sRGB"), outputMode="RGB")
    im = Image.frombytes("RGB", im.size, im.tobytes())
W, H = im.size; widths = sorted({min(x, W) for x in ((480, 720, 1080) if W <= H else (700, 1080, 1600))})
if not features.check("avif"): sys.exit("This Pillow can't write AVIF: pip install -U pillow")
for x in widths:
    s = im.resize((x, round(H * x / W)), Image.LANCZOS); s.save(IMG / f"{key}-{x}.avif", quality=58); s.save(IMG / f"{key}-{x}.webp", quality=80, method=6)
im.save(VIDEO / f"{key}.jpg", quality=84)
images[key] = {"w": W, "h": H, "widths": widths, "alt": o.alt or f"Zac Crush in {o.place}, {o.land}", **({"pos": o.pos} if o.pos else {})}
if o.captions: (VIDEO / f"{key}.vtt").write_text(Path(o.captions).read_text())
new = dict(date=date, place=o.place, land=o.land, line=o.line, file=key, pic=key, secs=round(secs), shape="wide" if vw / vh > 1.2 else "tall" if vw / vh < .65 else "", up=now.date().isoformat())
if o.link: new["link"] = o.link
if o.title: new["title"] = o.title
if o.captions: new["words"] = 1
loop(key, float(o.loop) - start if o.loop else secs * .4, secs); new["loop"] = 1
days.insert(next((i for i, d in enumerate(days) if d["date"] <= date), len(days)), new); save()
print(f"posted {key}: {vw}x{vh}, {secs:.0f} s, {out.stat().st_size / 1e6:.1f} MB{', HDR brought back to normal colour' if hdr else ''}. Now build, look at it, and push.")
