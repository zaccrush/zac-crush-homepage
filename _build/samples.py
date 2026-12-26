#!/usr/bin/env python3
"""Draws the five sample designs on /websites/#looks: one per kind of client, each on a computer and a phone. Run by hand, only when a design changes:
    python3 _build/samples.py FONTS     # FONTS: a node_modules folder with the @fontsource packages named in FONT below; needs Playwright, Chrome and Pillow with AVIF

Zac asked for them on Dec 26, 2026: the strip there "should look like what a client would want". Each has its own colours and type, because no client's site should look like zaccrush.com.
Honest on purpose: four are drawn with Zac's own things (him, his gym, his events, his parents' visit). Only the motorbike tour is made up, and the page says so. Never add a made-up client.
Every fact in the four is already on this site. Pictures go in assets/img/z/look-KEY-VERSION; a changed design needs a new VERSION, because images are kept for a week.
"""
import json, pathlib, sys
from PIL import Image
from playwright.sync_api import sync_playwright

ROOT = pathlib.Path(__file__).resolve().parents[1]; IMG = ROOT / "assets/img/z"; OUT = pathlib.Path("/tmp/looks"); OUT.mkdir(exist_ok=True)
VERSION = "a"
def photo(n): return (IMG / f"{n}-{json.loads((ROOT / '_build/data/images.json').read_text())[n]['widths'][-1]}.webp").as_uri()
FONT = [("Anton", "anton", 400, ""), ("Archivo Narrow", "archivo-narrow", 600, ""), ("Bricolage", "bricolage-grotesque", 800, ""), ("Bricolage", "bricolage-grotesque", 500, ""), ("Dela", "dela-gothic-one", 400, ""), ("Space", "space-grotesk", 500, ""),
        ("Space", "space-grotesk", 700, ""), ("Young", "young-serif", 400, ""), ("Instrument", "instrument-sans", 500, ""), ("Instrument", "instrument-sans", 700, ""), ("Cormorant", "cormorant-garamond", 500, ""), ("Cormorant", "cormorant-garamond", 500, "italic"), ("Caveat", "caveat", 500, "")]
def faces(base):
    return "".join(f"@font-face{{font-family:{f!r};font-weight:{w};font-style:{s or 'normal'};src:url({(pathlib.Path(base).resolve() / '@fontsource' / p / 'files' / f'{p}-{sub}-{w}-{s or chr(110) + 'ormal'}.woff2').as_uri()});unicode-range:{r}}}"
                   for f, p, w, s in FONT for sub, r in (("latin", "U+0000-00FF,U+2000-206F,U+20AC,U+2212"), ("latin-ext", "U+0100-02AF,U+1E00-1EFF"), ("vietnamese", "U+0102-0103,U+0110-0111,U+0128-0129,U+0168-0169,U+01A0-01A1,U+01AF-01B0,U+1EA0-1EF9,U+20AB"))
                   if (pathlib.Path(base) / "@fontsource" / p / "files" / f"{p}-{sub}-{w}-{s or 'normal'}.woff2").exists())
BASE = "*{box-sizing:border-box;margin:0;padding:0}html,body{height:100%;overflow:hidden}a{color:inherit;text-decoration:none}img{display:block}ul{list-style:none}"

# key -> (address in the bar, stage colour, css, html). Desktop is 1360 x 880, phone 390 x 800.
def looks():
    return {
    "fighter": ("yourname.com", "#1b1f14", '''
body{background:#d4ff3a;color:#11140a;font:600 19px/1.3 "Archivo Narrow"}
nav{position:relative;z-index:3;display:flex;justify-content:space-between;align-items:center;padding:26px 44px;font-size:20px}nav b{font:400 30px Anton;text-transform:uppercase}nav ul{display:flex;gap:34px}
h1{position:absolute;z-index:1;left:36px;right:36px;top:104px;font:400 300px/1.1 Anton;transform:scaleY(1.32);transform-origin:0 0;text-transform:uppercase;letter-spacing:-.012em;white-space:nowrap;display:flex;justify-content:space-between}
.z{position:absolute;z-index:2;left:50%;bottom:-150px;width:800px;transform:translateX(-50%)}
.l{position:absolute;z-index:3;left:44px;bottom:44px;width:300px}.l p{font-size:25px;line-height:1.22;margin-bottom:20px}.btn{display:inline-block;background:#11140a;color:#d4ff3a;font:400 24px Anton;text-transform:uppercase;padding:15px 26px}
.r{position:absolute;z-index:3;right:44px;bottom:44px;text-align:right}.r li+li{margin-top:12px}.r b{display:block;font:400 74px/1 Anton}
@media(max-width:600px){nav{padding:20px}nav ul{display:none}nav:after{content:"Menu";font-size:18px}h1{left:18px;right:18px;top:74px;font-size:94px;transform:scaleY(1.8)}.z{width:540px;bottom:0}.l{left:0;right:0;bottom:0;width:auto;background:#11140a;color:#d4ff3a;padding:22px 20px 24px}.l p{font-size:20px;margin-bottom:14px}.btn{display:block;text-align:center;background:#d4ff3a;color:#11140a}.r{display:none}}''',
     f'''<nav><b>Zac Crush</b><ul><li>Fights<li>Story<li>Seminars<li>Sponsors</ul></nav><h1><span>Zac</span><span>Crush</span></h1><img class="z" src="{photo('zac')}"><div class="l"><p>Wrestler and grappler. Virginia to Southeast Asia.</p><a class="btn">Watch me fight</a></div><ul class="r"><li><b>250+</b>matches<li><b>17+</b>golds since 2023</ul>'''),
    "gym": ("yourgym.com", "#e8dcc4", '''
body{background:#12372a;color:#fbf3e2;font:500 20px/1.4 Bricolage}
nav{display:flex;justify-content:space-between;align-items:center;padding:26px 48px;font-size:19px}nav b{font-weight:800;font-size:27px;letter-spacing:-.03em}nav ul{display:flex;gap:32px;align-items:center}nav .btn{background:#ffb627;color:#12372a;padding:12px 22px;border-radius:99px;font-weight:800}
.g{display:grid;grid-template-columns:1fr 590px;gap:44px;padding:14px 48px 0}h1{font-weight:800;font-size:112px;line-height:.9;letter-spacing:-.05em;margin:40px 0 26px}h1 em{font-style:normal;color:#ffb627}.g p{font-size:24px;max-width:21em}
.ph{height:556px;border-radius:36px;background:url(PH) 80% 55%/150%;}
.c{display:grid;grid-template-columns:repeat(4,1fr);gap:16px;padding:28px 48px}.c li{background:#1d4c3a;border-radius:22px;padding:22px 24px;font-size:18px}.c b{display:block;font-weight:800;font-size:31px;letter-spacing:-.03em;line-height:1.1}.c li:first-child{background:#ffb627;color:#12372a}
@media(max-width:600px){nav{padding:18px 20px}nav li:not(:last-child){display:none}nav b{font-size:22px}nav .btn{padding:9px 16px;font-size:16px}.g{display:block;padding:0 20px}h1{font-size:67px;margin:14px 0 14px}.g p{font-size:19px;margin-bottom:18px}.ph{height:290px;border-radius:26px;background-size:112%;background-position:100% 66%}.c{grid-template-columns:1fr 1fr;gap:10px;padding:14px 20px}.c li{padding:15px 16px;border-radius:18px;font-size:16px}.c b{font-size:23px}}'''.replace("PH", photo("bam-river")),
     '''<nav><b>The Jungle Grind</b><ul><li>Classes<li>Coaches<li>Find us<li><a class="btn">Come train</a></ul></nav><div class="g"><div><h1>Train where the <em>road ends.</em></h1><p>Wrestling, jiu-jitsu and MMA in Banlung, Cambodia. Local Cambodians train for free.</p></div><div class="ph"></div></div><ul class="c"><li><b>$15</b>a day<li><b>$90</b>a week<li><b>$280</b>a month<li><b>Free</b>for locals</ul>'''),
    "event": ("yourevent.com", "#2a0f4a", '''
body{background:#0c0716;color:#fff;font:500 20px/1.35 Space}
.bg{position:absolute;inset:0;background:linear-gradient(180deg,rgba(12,7,22,.35),rgba(12,7,22,0) 30%,rgba(12,7,22,.94) 78%),url(PH) 50% 20%/cover}
nav{position:relative;display:flex;justify-content:space-between;align-items:center;padding:28px 48px}nav b{font:400 23px Dela}nav ul{display:flex;gap:32px;align-items:center}.btn{display:inline-block;background:#ff4d2e;color:#fff;font-weight:700;padding:16px 28px}
.t{position:absolute;left:48px;right:48px;bottom:44px}h1{font:400 128px/.96 Dela;letter-spacing:-.045em}h1 span{color:#ff4d2e}
.f{display:flex;justify-content:space-between;align-items:end;margin-top:30px;padding-top:26px;border-top:3px solid #ff4d2e}.f ul{display:flex;gap:52px}.f b{display:block;font:400 34px/1.15 Dela}.f .btn{display:none}
@media(max-width:600px){nav{padding:20px}nav ul{display:none}nav:after{content:"Menu"}.bg{background-position:46% 0;background-size:cover,auto 74%}.t{left:20px;right:20px;bottom:22px}h1{font-size:51px}.f{display:block;margin-top:18px;padding-top:18px}.f ul{gap:22px;margin-bottom:18px;font-size:16px}.f b{font-size:24px}.f .btn{display:block;text-align:center}}'''.replace("PH", photo("cc-hand")),
     '''<div class="bg"></div><nav><b>Saigon Superfights</b><ul><li>The card<li>Results<li>Sponsors<li><a class="btn">Sign up to fight</a></ul></nav><div class="t"><h1>One mat.<br>One winner.<br><span>No excuses.</span></h1><div class="f"><ul><li><b>Five</b>editions<li><b>2024</b>the first one<li><b>Saigon</b>Vietnam</ul><a class="btn">See the results</a></div></div>'''),
    "business": ("yourbusiness.com", "#f3b89a", '''
body{background:#fff6ec;color:#19323c;font:500 20px/1.45 Instrument}
nav{display:flex;justify-content:space-between;align-items:center;padding:24px 48px}nav b{font:400 29px Young;color:#d5432a}nav ul{display:flex;gap:32px;align-items:center}.btn{display:inline-block;background:#d5432a;color:#fff;font-weight:700;border-radius:10px;padding:14px 24px}
.h{position:relative;margin:0 24px;height:476px;border-radius:26px;background:linear-gradient(90deg,rgba(4,40,66,.6),rgba(4,40,66,0) 70%),url(PH) 50% 40%/cover;color:#fff;padding:58px 48px}h1{font:400 88px/1 Young;letter-spacing:-.02em;margin-bottom:20px}.h p{font-size:24px;max-width:18em;margin-bottom:28px}
.c{display:grid;grid-template-columns:repeat(3,1fr);gap:20px;padding:24px}.c li{background:#fff;border:2px solid #f1dcc8;border-radius:22px;padding:24px 28px;display:grid;grid-template-columns:1fr auto;gap:4px 12px;align-content:start}.c b{font:400 31px/1.15 Young}.c i{font-style:normal;font-weight:700;font-size:28px;color:#d5432a}.c span{grid-column:1/-1;font-size:18px;line-height:1.4}.c a{grid-column:1/-1;margin-top:14px;font-weight:700;color:#d5432a;text-decoration:underline;text-underline-offset:4px}
@media(max-width:600px){nav{padding:16px 18px}nav li:not(:last-child){display:none}nav b{font-size:21px}nav .btn{padding:10px 16px;font-size:16px}.h{margin:0 12px;height:384px;padding:26px 22px;background:linear-gradient(180deg,rgba(4,40,66,.66),rgba(4,40,66,.12) 90%),url(PH) 52% 50%/cover}h1{font-size:49px;margin-bottom:12px}.h p{font-size:19px;margin-bottom:18px}.c{grid-template-columns:1fr;gap:10px;padding:12px}.c li{padding:16px 20px;border-radius:18px}.c b{font-size:23px}.c i{font-size:22px}.c span{font-size:16px}.c a{display:none}}'''.replace("PH", photo("headland")),
     '''<nav><b>Coast Road Rides</b><ul><li>Rides<li>The bikes<li>Questions<li><a class="btn">Book a seat</a></ul></nav><div class="h"><h1>See the coast<br>from the saddle.</h1><p>Small groups, good bikes, and somebody who knows where to eat.</p><a class="btn">Pick your dates</a></div><ul class="c"><li><b>One day</b><i>$65</i><span>Fishing villages, lunch and a swim.</span><a>What’s included</a><li><b>Three days</b><i>$240</i><span>Back roads and two nights by the sea.</span><a>What’s included</a><li><b>Seven days</b><i>$590</i><span>The long way up the coast, bikes and rooms.</span><a>What’s included</a></ul>'''),
    "story": ("yourfamily.com", "#b9c4b1", '''
body{background:#faf7f0;color:#2f3a2c;font:500 25px/1.42 Cormorant}
nav{display:flex;justify-content:space-between;align-items:baseline;padding:30px 60px;font-size:24px}nav b{font:500 34px Caveat;color:#a4512f}nav ul{display:flex;gap:34px}
.g{display:grid;grid-template-columns:1fr 520px;gap:70px;padding:34px 60px}h1{font-weight:500;font-size:124px;line-height:.9;letter-spacing:-.035em;margin:24px 0 30px}h1 em{color:#a4512f}.g p{max-width:20em;font-size:28px}.btn{display:inline-block;margin-top:28px;border-bottom:2px solid #a4512f;color:#a4512f;font-size:27px;font-style:italic}
.p{position:relative;height:640px}.p figure{position:absolute;background:#fff;padding:16px 16px 62px;box-shadow:0 14px 40px rgba(47,58,44,.2)}.p figure:first-child{right:0;top:0;width:430px;rotate:2.4deg}.p figure+figure{left:-34px;bottom:-26px;width:318px;rotate:-5deg}.p img{width:100%;aspect-ratio:1/1.08;object-fit:cover;object-position:50% 20%}.p figure+figure img{aspect-ratio:1.25}.p figcaption{position:absolute;left:18px;right:18px;bottom:13px;font:500 29px Caveat;color:#4b5647}
@media(max-width:600px){nav{padding:18px 22px}nav ul{display:none}nav b{font-size:28px}nav:after{content:"Chapters";font-size:21px}.g{display:block;padding:0 22px}h1{font-size:67px;margin:8px 0 14px}.g p{font-size:22px}.btn{margin-top:12px;font-size:23px}.p{height:400px;margin-top:24px}.p figure:first-child{width:272px;right:4px;padding:12px 12px 48px}.p figure+figure{width:200px;left:-6px;bottom:4px;padding:10px 10px 42px}.p figcaption{font-size:23px;bottom:8px}}''',
     f'''<nav><b>Mom &amp; Dad in Vietnam</b><ul><li>The ride<li>The photos<li>The people<li>Leave a note</ul></nav><div class="g"><div><h1>They got on the <em>bike.</em></h1><p>Mom and Dad came to see where their son lives. This is what happened next, in photos and in stories.</p><a class="btn">Read it from the start</a></div><div class="p"><figure><img src="{photo('parents')}"><figcaption>Helmets on.</figcaption></figure><figure><img src="{photo('sunfield')}"><figcaption>Rice, all the way.</figcaption></figure></div></div>'''),
    }

ALT = {"fighter": "Sample design for a fighter’s website, on a computer and a phone: Zac Crush flexing on bright lime, his name in huge black letters behind him",
       "gym": "Sample design for a gym’s website, on a computer and a phone: The Jungle Grind in dark green, two men wrestling on a river bank, and the prices",
       "event": "Sample design for an event’s website, on a computer and a phone: Saigon Superfights in black and red-orange, a referee raising the winner’s hand",
       "business": "Sample design for a small business website, on a computer and a phone: a made-up motorbike tour company with a green headland over a blue sea and three priced rides",
       "story": "Sample design for a family’s website, on a computer and a phone: snapshots of Zac’s mom and dad on a motorbike in Vietnam, laid out like an album"}

def main(fonts):
    F = faces(fonts); data = ROOT / "_build/data/images.json"; images = json.loads(data.read_text())
    with sync_playwright() as p:
        b = p.chromium.launch(channel="chrome", args=["--allow-file-access-from-files"])
        def shot(html, out, w, h, dpr):
            f = OUT / (out + ".html"); f.write_text(html); pg = b.new_page(viewport={"width": w, "height": h}, device_scale_factor=dpr); pg.goto(f.as_uri()); pg.evaluate("document.fonts.ready"); pg.wait_for_timeout(250)
            pg.screenshot(path=OUT / (out + ".png")); pg.close(); return (OUT / (out + ".png")).as_uri()
        for k, (url, stage, css, body) in looks().items():
            doc = f'<!doctype html><meta charset=utf-8><meta name=viewport content="width=device-width"><style>{F}{BASE}{css}</style><body>{body}'
            d, m = shot(doc, k + "-d", 1360, 880, 1.5), shot(doc, k + "-m", 390, 800, 2)
            shot(f'''<!doctype html><meta charset=utf-8><style>{F}{BASE}body{{background:{stage}}}.w{{position:absolute;left:70px;top:84px;width:1330px;border-radius:16px;overflow:hidden;box-shadow:0 30px 80px rgba(0,0,0,.32)}}.w i{{display:flex;align-items:center;gap:10px;height:50px;padding:0 20px;background:#f2f2f0;font:500 19px Instrument;color:#555}}.w i:before{{content:"";width:62px;height:14px;background:radial-gradient(circle 7px at 7px 7px,#c9c9c5 98%,transparent),radial-gradient(circle 7px at 31px 7px,#c9c9c5 98%,transparent),radial-gradient(circle 7px at 55px 7px,#c9c9c5 98%,transparent)}}.w i span{{margin:0 auto;padding:5px 34px;border-radius:8px;background:#fff}}.w i:after{{content:"";width:62px}}.w img{{width:100%}}
.m{{position:absolute;right:56px;bottom:56px;width:334px;padding:11px;border-radius:46px;background:#0b0b0c;box-shadow:0 26px 70px rgba(0,0,0,.45)}}.m img{{width:100%;border-radius:36px}}</style><body><div class=w><i><span>{url}</span></i><img src="{d}"></div><div class=m><img src="{m}"></div>''', "look-" + k, 1600, 1200, 1)
            im = Image.open(OUT / f"look-{k}.png").convert("RGB"); name = f"look-{k}-{VERSION}"
            for w in (720, 1080, 1600):
                s = im if w == 1600 else im.resize((w, w * 3 // 4), Image.LANCZOS); s.save(IMG / f"{name}-{w}.avif", quality=62); s.save(IMG / f"{name}-{w}.webp", quality=84, method=6)
            images[name] = {"w": 1600, "h": 1200, "widths": [720, 1080, 1600], "alt": ALT[k]}
        b.close()
    data.write_text(json.dumps(images, indent=1, ensure_ascii=False) + "\n"); print("drew", len(looks()), "sample designs")
if __name__ == "__main__": main(sys.argv[1] if len(sys.argv) > 1 else sys.exit(__doc__))
