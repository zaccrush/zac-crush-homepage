"""Builds /bloopers/: the takes that went wrong. Everything on the page is in data/funny.py."""
import sys
from cinema import BOX, JS
from interviews import when
from shell import CTA, DATA, PLAY, ROOT, SITE, Z, crumbs, e_, iso, person, pic, press, render, tc, website
sys.path.insert(0, str(DATA))
from funny import FLIP, MIC, REST

U, UP, nl = f"{SITE}/bloopers/", "2026-12-24", "\n"
TITLE = "Bloopers | Zac Crush"
DESC = "Interviews that got away from Zac Crush: fighters forgetting their words, free drinks, flip-flops on a zip line and a dog in the team photo."
def ready(rows):
    out = []
    for x in rows:
        x.setdefault("file", "bl-" + x["key"]); x.setdefault("pic", x["file"])
        if (ROOT / f"assets/video/{x['file']}.mp4").exists(): out.append(x)
    return out
MIC, FLIP, REST = ready(MIC), ready(FLIP), ready(REST)
def card(x, sizes):
    own = x["file"].startswith("bl-") or x.get("cc")
    vtt = f' data-captions-src="/assets/video/{x["file"]}.vtt" data-cc' if own else ""
    shape = "data-tall" if x.get("tall") else "" if x.get("square") else "data-wide"
    more = f'<a class="lnk whole" href="{x["link"]}">See the whole thing</a>' if x.get("link") else ""
    return f'''        <li id="{x['key']}"><button type="button" data-src="/assets/video/{x['file']}.mp4"{vtt} {shape} data-title="{e_(x['b'])}"><span class="pic">{pic(x["pic"], sizes, alt="")}{PLAY}</span><b>{e_(x['b'])}</b><span class="line">{e_(x['line'])}</span><span class="when">{when(x.get("date"))}<span>{tc(x['secs'])}</span></span></button>{more}</li>'''
def row(id_, h, p, rows, cols, sizes, tone=""): return f'''    <section class="fresh{tone}" id="{id_}" aria-labelledby="h-{id_}">
      <div class="wrap">
        <div class="head-row">
          <h2 id="h-{id_}">{h}</h2>
          <p>{p}</p>
        </div>
      </div>
      <ul class="reels {cols} sq" tabindex="0" aria-label="{e_(h)}">
{nl.join(card(x, sizes) for x in rows)}
      </ul>
    </section>''' if rows else ""
FOUR, THREE = "(max-width: 680px) 78vw, (max-width: 1100px) 33vw, 25vw", "(max-width: 680px) 78vw, 33vw"
main = f'''    <section class="page-hero hero-pic t-blue" aria-labelledby="h-bl">
      <div class="wrap">
        <div>
          <h1 id="h-bl">Bloopers</h1>
          <p class="lede">I talk to strangers on camera for a living. Sometimes it goes well.</p>
          <div class="btns"><a class="btn primary" href="#the-mic">Watch it go wrong</a><a class="btn" href="/interviews/">The proper interviews</a></div>
        </div>
        {pic("bl-hero", "(max-width: 960px) 100vw, 50vw", "", "eager")}
      </div>
    </section>

{row("the-mic", "I had one job", "Hold the microphone, ask a question, wait for the answer.", MIC, "four", FOUR)}

{row("flip-flops", "The flip-flop trilogy", "Ratanakiri, Cambodia. It lasted two days.", FLIP, "three", THREE, " t-mist")}

{row("the-rest", "No excuse for these", "We had all day and nobody was asking questions.", REST, "four", FOUR)}

{CTA}
{BOX}'''
ALL = MIC + FLIP + REST
def video(x):
    n = {"@type": "VideoObject", "@id": f"{U}#{x['key']}-video", "name": f"Zac Crush bloopers: {x['b'].strip('“”')}", "description": x["line"], "thumbnailUrl": f"{SITE}/assets/video/{x['file']}.jpg", "contentUrl": f"{SITE}/assets/video/{x['file']}.mp4", "url": f"{U}#{x['key']}",
         "uploadDate": UP + "T00:00:00+07:00", "duration": iso(x["secs"]), "author": Z, "actor": Z}
    if x.get("date"): n["dateCreated"] = x["date"]
    return n
vids = [video(x) for x in ALL if x["file"].startswith("bl-")]      # the others have their VideoObject on their own page
page = {"@type": "CollectionPage", "@id": U + "#page", "url": U, "name": TITLE, "description": DESC, "inLanguage": "en", "isPartOf": {"@id": website["@id"]}, "author": Z, "about": Z, "breadcrumb": {"@id": U + "#breadcrumb"}, "datePublished": UP, "dateModified": UP, "video": [{"@id": v["@id"]} for v in vids]}
render("bloopers/index.html", U, TITLE, DESC, "website", f"{SITE}/assets/og/bloopers.jpg", "Zac Crush in a pink helmet on a zip line", [person, website, page, *vids, *press, crumbs([("Zac Crush", SITE + "/"), ("Bloopers", U)])], main, JS, "a-blue")
print("built Bloopers:", len(ALL), "clips")
