"""The bloopers on /films/: the takes that went wrong. The clips and their words are in data/funny.py. They had a page of their own until Dec 29, 2026; films.py puts ROWS and vids on its page."""
import sys
from interviews import when
from shell import DATA, PLAY, ROOT, SITE, Z, e_, iso, pic, tc
sys.path.insert(0, str(DATA))
from funny import FLIP, MIC, REST

U, UP, nl = f"{SITE}/films/", "2026-12-24", "\n"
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
ROWS = f'''    <section class="t-blue" id="bloopers" aria-labelledby="h-bl">
      <div class="wrap">
        <div class="head-row"><h2 id="h-bl">Bloopers</h2><p>I talk to strangers on camera for a living. Sometimes it goes well.</p></div>
      </div>
    </section>

{row("the-mic", "I had one job", "Hold the microphone, ask a question, wait for the answer.", MIC, "four", FOUR)}

{row("flip-flops", "The flip-flop trilogy", "Ratanakiri, Cambodia. It lasted two days.", FLIP, "three", THREE, " t-mist")}

{row("the-rest", "No excuse for these", "We had all day and nobody was asking questions.", REST, "four", FOUR)}'''
ALL = MIC + FLIP + REST
def video(x):
    n = {"@type": "VideoObject", "@id": f"{U}#{x['key']}-video", "name": f"Zac Crush bloopers: {x['b'].strip('“”')}", "description": x["line"], "thumbnailUrl": f"{SITE}/assets/video/{x['file']}.jpg", "contentUrl": f"{SITE}/assets/video/{x['file']}.mp4", "url": f"{U}#{x['key']}",
         "uploadDate": UP + "T00:00:00+07:00", "duration": iso(x["secs"]), "author": Z, "actor": Z}
    if x.get("date"): n["dateCreated"] = x["date"]
    return n
vids = [video(x) for x in ALL if x["file"].startswith("bl-")]      # the others have their VideoObject on their own page
