"""Builds /moments/: type a word, jump to the second somebody said it (Zac asked on Dec 27, 2026 for ways to use “Claude watches videos” on the site).

It reads the captions of our own videos (assets/video/*.vtt) and the VideoObjects of the finished pages, so it runs after every other section and a new video joins by itself once it has captions and a page.
assets/moments.json holds the lines; the script loads it only when somebody starts to type. PICKS are the ones shown before that: the build stops if a pick's words aren't in the captions at that second.
Left out: videos with children's profiles, films with music only, and Sov Men's (not promoted outside Face to Face, Zac's call).
"""
import hashlib, json, pathlib, re, struct
from cinema import BOX, JS
from shell import CTA, PLAY, ROOT, SITE, TPL, Z, crumbs, e_, person, pic, press, render, tc, website

U, UP, nl = f"{SITE}/moments/", "2026-12-27", "\n"
TITLE = "Find the moment: search every word | Zac Crush"
DESC = "Type a word and jump to the exact second somebody says it: fighters, coaches and first-timers across Southeast Asia, interviewed by Zac Crush."
SKIP = re.compile(r"^(dragon-|ocean-club|oc-|talk-sov-men|highlights-reel|senior-year|tech-takedowns|patrick-simon-bangkok|day-)")
# file, second, the words as the captions have them, who says it
PICKS = [("talk-amanda-meltzer", 82.2, "What do you have to lose?” “Maybe my teeth.", "Amanda Meltzer, fighter"),
         ("talk-hun-chanreach", 263.5, "We made every single brick one at a time.", "Hun Chanreach, Cambodian Top Team"),
         ("sbg-borneo-shark-tank", 290.0, "I am actually scared of Zac.", "At SBG Borneo"),
         ("mirko-horn", 157.6, "I’m lost in the sauce.", "Mirko Horn"),
         ("bl-lost-it", 17.2, "I lost what I want to say.", "Sava, photographer"),
         ("bl-flip-flop-3", 10.9, "Oh my gosh, I lost a flip-flop.", "Me, on a zip line"),
         ("talk-coach-martin", 99.0, "In my opinion, she didn’t lose that fight.", "Martin Avery, coach"),
         ("talk-bach-duong", 232.4, "Don’t be scared.", "Bạch Dương")]
TRY = ["nervous", "scared", "bricks", "funny", "headbutts", "first fight", "drink water", "elbow"]

def cues(p):
    out = []
    for b in re.split(r"\n\s*\n", p.read_text()):
        m = re.search(r"(?:(\d+):)?(\d\d):(\d\d)[.,](\d+) --> [^\n]+\n(.+)", b, re.S)
        if m: out.append([round(int(m[1] or 0) * 3600 + int(m[2]) * 60 + int(m[3]) + float("0." + m[4]), 1), re.sub(r"\s+", " ", re.sub(r"<[^>]+>", "", m[5])).strip()])
    return out
def shape(p):
    """w(ide), t(all) or nothing (4:5), from the size written in the poster's own JPEG header."""
    b = p.read_bytes(); i = 2
    while i < len(b):
        k, n = b[i + 1], struct.unpack(">H", b[i + 2:i + 4])[0]
        if 0xC0 <= k <= 0xCF and k not in (0xC4, 0xC8, 0xCC): h, w = struct.unpack(">HH", b[i + 5:i + 9]); return "w" if w > h else "t" if h / w > 1.5 else ""
        i += 2 + n
    return "w"
found = {}
def walk(x):
    if isinstance(x, dict):
        if x.get("@type") == "VideoObject" and x.get("contentUrl"):
            k = pathlib.Path(x["contentUrl"].split("?")[0]).stem; found.setdefault(k, (x["name"], (x.get("url") or x.get("@id", "")).replace(SITE, "")))
        for v in x.values(): walk(v)
    elif isinstance(x, list):
        for v in x: walk(v)
for f in sorted(ROOT.glob("**/index.html")):
    if f.parent.name == "moments" or "_build" in f.parts: continue
    for b in re.findall(r'<script type="application/ld\+json">(.*?)</script>', f.read_text(), re.S): walk(json.loads(b))
def name(n):
    n = re.sub(r"^Zac Crush bloopers: ", "Bloopers: ", n); n = re.sub(r", interviewed by Zac Crush in ", ", ", n)
    return re.sub(r",? (a short film by|with|by) Zac Crush$", "", n)
V = []
for p in sorted((ROOT / "assets/video").glob("*.vtt")):
    k = p.stem; c = cues(p)
    if SKIP.match(k) or k not in found or not c or not (ROOT / f"assets/video/{k}.jpg").exists() or not (ROOT / f"assets/video/{k}.mp4").exists(): continue
    V.append(dict(k=k, n=name(found[k][0]), u=found[k][1], s=shape(ROOT / f"assets/video/{k}.jpg"), c=c))
raw = json.dumps(V, ensure_ascii=False, separators=(",", ":")); (ROOT / "assets/moments.json").write_text(raw)
DATA_URL = "/assets/moments.json?v=" + hashlib.sha1(raw.encode()).hexdigest()[:8]
LINES = sum(len(v["c"]) for v in V); BY = {v["k"]: v for v in V}
flat = lambda s: re.sub(r"\W+", " ", s.lower()).strip()
for k, t, q, _ in PICKS:
    near = flat(" ".join(s for a, s in BY[k]["c"] if t - 1 <= a <= t + 9))
    for part in q.split("” “"):
        if flat(part) not in near: raise SystemExit(f"moments.py: “{part}” isn't in {k} near {t}: {near}")
def card(k, t, q, who):
    v = BY[k]; sh = {"w": "data-wide", "t": "data-tall", "": ""}[v["s"]]
    return f'''        <li><button type="button" data-src="/assets/video/{k}.mp4#t={max(0, t - .4):.1f}" data-captions-src="/assets/video/{k}.vtt" data-cc {sh} data-title="{e_(v['n'])}"><span class="pic"><img src="/assets/video/{k}.jpg" alt="" loading="lazy" width="640" height="640">{PLAY}</span><b>“{q}”</b><span class="line">{e_(who)}</span><span class="when">at {tc(int(t))}</span></button></li>'''
chips = nl.join(f'            <button class="chip" type="button" data-q="{q}">{q}</button>' for q in TRY)
main = f'''    <section class="page-hero mo-top t-blue" aria-labelledby="h-mo">
      <div class="wrap">
        <h1 id="h-mo">Find the moment</h1>
        <p class="lede">Type a word. Jump to the second somebody said it.</p>
        <form class="find mo-find" role="search" action="/moments/">
          <label for="mo-q">Search {LINES:,} lines from {len(V)} videos</label>
          <input id="mo-q" name="q" type="search" autocomplete="off" enterkeyhint="search" placeholder="nervous, elbow, Phnom Penh…" data-lines="{DATA_URL}">
        </form>
        <div class="chips mo-chips" aria-label="Try one of these">
{chips}
            <button class="chip" type="button" id="mo-any">Surprise me</button>
        </div>
      </div>
    </section>

    <section class="fresh mo-out" id="said" aria-labelledby="h-said">
      <div class="wrap">
        <div class="head-row">
          <h2 id="h-said">Start with these</h2>
          <p id="mo-count" role="status">Tap one. It starts right at the line.</p>
        </div>
      </div>
      <ul class="reels four sq mo" id="mo-list" tabindex="0" aria-label="Moments">
{nl.join(card(*p) for p in PICKS)}
      </ul>
      <div class="wrap mo-more"><button class="btn" type="button" id="mo-more" hidden>Show more</button></div>
    </section>

{CTA}
{BOX}'''
page = {"@type": "CollectionPage", "@id": U + "#page", "url": U, "name": TITLE, "description": DESC, "inLanguage": "en", "isPartOf": {"@id": website["@id"]}, "author": Z, "about": Z, "breadcrumb": {"@id": U + "#breadcrumb"}, "datePublished": UP, "dateModified": UP}
render("moments/index.html", U, TITLE, DESC, "website", f"{SITE}/assets/og/face-to-face.jpg", "Zac Crush interviewing a fighter", [person, website, page, *press, crumbs([("Zac Crush", SITE + "/"), ("Find the moment", U)])], main,
       JS + "\n" + (pathlib.Path(__file__).parent / "templates/moments.js").read_text().rstrip(), "a-blue")
print("built Find the moment:", len(V), "videos,", LINES, "lines,", len(raw) // 1024, "KB")
