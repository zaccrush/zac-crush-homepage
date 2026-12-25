"""Builds /high-school/: Zac's wrestling at Alleghany High School in Virginia (he asked for the page on Dec 25, 2026: every tape, every result, every source).

At the top is the film "Senior year", in two cuts like the film on /highlights/ (a phone held upright gets the tall one; captions off until someone turns them on).
Then the story as Zac told it, and one player that holds the family's tapes; nothing loads until someone presses play or picks one. Under that: the season line by line
from the public results, the tournaments at the end, three frames from the tapes, the seasons before and after, what is still missing, and the sources. Everything is in data/highschool_data.py.
Nobody but Zac is named: every other wrestler in these videos was a high school student. Schools only, no ages, nothing blurred.
"""
import hashlib, sys
from shell import CTA, DATA, IMAGES, PLAY, ROOT, SITE, W, Z, crumbs, day, e_, faq, iso, person, pic, press, render, tc, website
sys.path.insert(0, str(DATA))
from highschool_data import FILM, LOG, POST, QA, SOURCES, STORY, TAPES, UP, WINS

U, nl = f"{SITE}/high-school/", "\n"
TITLE = "Zac Crush in High School | Alleghany Wrestling, 2002 to 2003"
DESC = "Zac Crush’s high school wrestling at Alleghany in Virginia: a short film of his senior year, five matches from his family’s tapes, the 2002-03 results on record, and the sources."
OG = f"{SITE}/assets/og/high-school.jpg"
V = "/assets/video/"
WORDS = {2: "two", 5: "five", 14: "Fourteen"}
BY = {t["key"]: t for t in TAPES}
assert WINS["total"] == sum(len(rows) for _, rows in LOG) == WINS["pins"] + WINS["techs"] + WINS["majors"] + WINS["decisions"] + WINS["forfeits"], "WINS and LOG have drifted apart"

def ver(name):
    """?v= from the file itself, so a new cut shows at once."""
    f = ROOT / "assets/video" / name; return f"{V}{name}?v={hashlib.sha1(f.read_bytes()).hexdigest()[:8]}" if f.exists() else V + name
PHONE = "(max-width: 700px) and (orientation: portrait)"          # who gets the tall cut and the tall poster
def srcset(name, ext): return ", ".join(f"/assets/img/z/{name}-{w}.{ext} {w}w" for w in IMAGES[name]["widths"])
def poster():
    """One picture, two shapes: the tall poster on a phone held upright, the wide one everywhere else."""
    w, t = IMAGES["hs-film"], IMAGES["hs-film-phone"]; out = []
    for ext, kind in (("avif", "image/avif"), ("webp", "image/webp")):
        out.append(f'<source type="{kind}" media="{PHONE}" srcset="{srcset("hs-film-phone", ext)}" sizes="100vw" width="{t["w"]}" height="{t["h"]}">')
        out.append(f'<source type="{kind}" srcset="{srcset("hs-film", ext)}" sizes="(min-width: 1500px) 1400px, 100vw" width="{w["w"]}" height="{w["h"]}">')
    return f'<picture>{"".join(out)}<img src="/assets/img/z/hs-film-1280.webp" alt="{e_(w["alt"])}" width="{w["w"]}" height="{w["h"]}" fetchpriority="high"></picture>'
def tape(k, t):
    cur = ' aria-current="true"' if k == 0 else ""
    return f'''            <li><a class="tape-item" href="{ver(t["key"] + ".mp4")}" data-tape="{t["key"]}" data-poster="{ver(t["key"] + ".jpg")}" data-title="{e_(t["name"])}" data-won="{e_(t["won"])}"{cur}>
              <img src="{ver(t["key"] + ".jpg")}" alt="" width="96" height="72" loading="lazy">
              <span class="ti"><b>{e_(t["b"])}</b><span>{e_(t["won"])}. {e_(t["line"])}</span><small><time datetime="{t["date"]}">{day(t["date"])}</time>, {tc(t["secs"])}</small></span>
            </a></li>'''
def watch(key, what): return f'<button class="hs-watch" type="button" data-watch="{key}" aria-label="Watch: {e_(what)}">Watch</button>' if key else ""
def month(m, rows):
    out = [f'            <tbody>\n              <tr class="m"><th colspan="4" scope="colgroup">{e_(m)}</th></tr>']
    for school, when, lb, result, key in rows:
        out.append(f'              <tr><th scope="row">{e_(school)}{f"<small>{e_(when)}</small>" if when else ""}</th><td class="w">{lb} lb</td><td class="r">{e_(result)}</td><td class="t">{watch(key, BY[key]["name"] if key else "")}</td></tr>')
    return nl.join(out) + "\n            </tbody>"
def finish(p):
    big, event, when, what, key = p
    return f'''          <li><b>{big}</b><div><h3>{e_(event)}</h3><p>{e_(when)}</p></div><p class="won">{e_(what)} {watch(key, BY[key]["name"] if key else "")}</p></li>'''

t0 = TAPES[0]
SHOTS = [("hs-home", "At home against Covington, December 9, 2002"), ("hs-podium", "The Region III podium, February 22, 2003"), ("hs-arena", "The state tournament, March 7, 2003")]
main = f'''    <section class="t-deep hs-top" aria-labelledby="h-hs">
      <div class="wrap">
        <div class="hs-head">
          <h1 id="h-hs">High school</h1>
          <div>
            <p class="lede">Alleghany High School, Virginia. My family filmed my last season on a camcorder, and the results are still online. The film is a minute and a half of it. The whole matches are under it.</p>
            <div class="meta"><span>2002 to 2003</span><span>135 pounds</span><span>{tc(FILM["secs"])}, sound on</span></div>
          </div>
        </div>
        <div class="screen hl-screen" id="film"><button class="facade" type="button" data-wide="{ver(FILM["key"] + ".mp4")}" data-tall="{ver(FILM["key"] + "-tall.mp4")}" data-captions-src="{ver(FILM["key"] + ".vtt")}" data-title="{e_(FILM["name"])}" aria-label="Play the film">{poster()}{PLAY}</button></div>
        <p class="hl-get">Take it with you: <a href="{ver(FILM["key"] + "-tall.mp4")}" download="zac-crush-senior-year-vertical.mp4">the tall cut for phones</a> or <a href="{ver(FILM["key"] + ".mp4")}" download="zac-crush-senior-year.mp4">the wide cut</a>.</p>
      </div>
    </section>

    <section id="senior-year" aria-labelledby="h-story">
      <div class="wrap two">
        <div class="prose">
          <h2 id="h-story">Senior year.</h2>
          <p>The way I remember it. The scores are the ones on the record.</p>
        </div>
        <div class="hs-story">
{nl.join(f"          <p>{e_(x)}</p>" for x in STORY)}
        </div>
      </div>
    </section>

    <section class="t-deep hs-reels" id="tapes" aria-labelledby="h-tapes">
      <div class="wrap">
        <div class="head-row">
          <h2 id="h-tapes">The tapes.</h2>
          <p>{WORDS[len(TAPES)].capitalize()} of them, as they came off the camcorder. Pick one and it plays here.</p>
        </div>
        <div class="tape hs-tapes">
          <figure class="monitor">
            <div class="screen hs-screen" id="tape-screen" data-first="{t0["key"]}">
              <button class="facade" type="button" aria-label="Play: {e_(t0["name"])}">{pic("hs-hand", "(max-width: 960px) 100vw, 58vw")}{PLAY}</button>
            </div>
            <figcaption class="hud hud-bottom"><span id="tape-now">{e_(t0["name"])}</span><span class="hs-won" id="tape-won">{e_(t0["won"])}</span></figcaption>
          </figure>
          <ol class="tape-list" aria-label="The tapes">
{nl.join(tape(k, t) for k, t in enumerate(TAPES))}
          </ol>
        </div>
      </div>
    </section>

    <section id="record" aria-labelledby="h-record">
      <div class="wrap two">
        <div class="prose">
          <h2 id="h-record">The season on the record.</h2>
          <p>Mat Talk Online kept Virginia’s results from that winter. Every line with my name on it is here, with the school I wrestled and nobody else’s name.</p>
          <p><strong>{WORDS[WINS["total"]]} wins</strong> in the dual meets that were reported: {WORDS[WINS["pins"]]} pins, {WORDS[WINS["techs"]]} technical falls, a major decision, the 10-7 at Salem and {WORDS[WINS["forfeits"]]} forfeits.</p>
          <p>Then the tournaments. I lost the district final and the region final to the Salem wrestler I’d beaten in January, and went 1-2 at states.</p>
        </div>
        <div>
          <table class="hs-log">
            <caption class="sr-only">Zac Crush’s dual-meet results for Alleghany High School, December 2002 and January 2003</caption>
            <thead><tr><th scope="col">Against</th><th scope="col">Weight</th><th scope="col">Result</th><th scope="col"><span class="sr-only">Tape</span></th></tr></thead>
{nl.join(month(m, rows) for m, rows in LOG)}
          </table>
        </div>
      </div>
    </section>

    <section id="tournaments" aria-labelledby="h-post">
      <div class="wrap two">
        <div class="prose">
          <h2 id="h-post">February and March.</h2>
          <p>District, then region, then state.</p>
          <p>One tape has the last ten seconds of the region final and then the podium. Second step.</p>
        </div>
        <ol class="hl-medals" aria-label="Tournaments">
{nl.join(finish(p) for p in POST)}
        </ol>
      </div>
    </section>

    <section class="hs-shots" aria-labelledby="h-shots">
      <h2 class="sr-only" id="h-shots">Frames from the tapes</h2>
      <ul>
{nl.join(f"        <li><figure>{pic(p, '(max-width: 800px) 100vw, 34vw')}<figcaption>{e_(c)}</figcaption></figure></li>" for p, c in SHOTS)}
      </ul>
    </section>

    <section class="t-mist" id="before-and-after" aria-labelledby="h-then">
      <div class="wrap two">
        <div class="prose">
          <h2 id="h-then">Before and after.</h2>
          <p>The winter before, I was third in the district at 130 pounds. The winter after, I was on a college roster.</p>
          <div class="btns"><a class="btn primary" href="/highlights/">Watch the highlights</a><a class="btn" href="/story/">Read my story</a></div>
        </div>
        <dl class="facts">
          <div><dt>2001 to 2002</dt><dd>Third in the Blue Ridge District at 130 pounds. The third-place match ended with a pin at 2:41.</dd></div>
          <div><dt>2003 to 2004</dt><dd>A freshman on the Virginia Military Institute’s roster, NCAA Division I.</dd></div>
        </dl>
      </div>
    </section>

    <section id="missing" aria-labelledby="h-missing">
      <div class="wrap two">
        <div class="prose">
          <h2 id="h-missing">What I can’t find yet.</h2>
          <p>The Roanoke Times printed its Timesland rankings, and the Virginian Review was the paper that covered Alleghany. I haven’t found either paper’s pages from those winters online.</p>
          <p>The tapes also show the James River Invitational on December 21, 2002 and a day at Riverheads on January 4, 2003. I haven’t found results for either, or for the Bison Duals.</p>
          <p>If you have a clipping, a bracket or a program, <a href="https://www.instagram.com/zaccrush_/" target="_blank" rel="noopener">send it to me on Instagram</a>.</p>
        </div>
        <div>
          <h2 id="sources">Sources</h2>
          <ul class="srcs">
{nl.join(f'            <li><a href="{e_(u)}" target="_blank" rel="noopener">{e_(t)}</a></li>' for t, u in SOURCES)}
            <li>My family’s tapes. Dates and times are the camcorder’s own clock.</li>
          </ul>
        </div>
      </div>
    </section>

    <section id="answers" aria-labelledby="h-qa">
      <div class="wrap">
        <h2 id="h-qa">Quick answers</h2>
        <div class="answers">
{nl.join(f"          <div><h3>{e_(q)}</h3><p>{e_(a)}</p></div>" for q, a in QA)}
        </div>
        <p class="note">More of the mat: <a href="/highlights/">the highlights</a>, <a href="/work/#competitor">the competitor</a> and <a href="/story/">my story</a>.</p>
      </div>
    </section>

{CTA}'''

film = {"@type": "VideoObject", "@id": U + "#film-senior-year", "name": FILM["name"], "description": FILM["desc"], "thumbnailUrl": f"{SITE}{V}{FILM['key']}.jpg", "contentUrl": f"{SITE}{V}{FILM['key']}.mp4", "url": U + "#film",
        "uploadDate": FILM["date"] + "T00:00:00+07:00", "datePublished": FILM["date"], "duration": iso(FILM["secs"]), "inLanguage": "en", "genre": ["Sports", "Wrestling"], "director": Z, "author": Z, "about": Z, "isFamilyFriendly": True}
def video(t):
    return {"@type": "VideoObject", "@id": f"{U}#{t['key']}", "name": t["name"], "description": t["desc"], "thumbnailUrl": f"{SITE}{V}{t['key']}.jpg", "contentUrl": f"{SITE}{V}{t['key']}.mp4", "url": U + "#tape-screen",
            "uploadDate": UP + "T00:00:00+07:00", "datePublished": UP, "dateCreated": t["date"], "duration": iso(t["secs"]), "inLanguage": "en", "genre": ["Sports", "Wrestling"], "about": Z, "isFamilyFriendly": True}
page = {"@type": "CollectionPage", "@id": U + "#page", "url": U, "name": TITLE, "headline": "Zac Crush’s high school wrestling", "description": DESC, "inLanguage": "en", "isPartOf": {"@id": website["@id"]}, "author": Z, "about": Z,
        "breadcrumb": {"@id": U + "#breadcrumb"}, "datePublished": UP, "dateModified": UP, "primaryImageOfPage": OG, "video": {"@id": film["@id"]}, "hasPart": [{"@id": f"{U}#{t['key']}"} for t in TAPES],
        "citation": [u for _, u in SOURCES]}
SCRIPT = '''    // The film loads when someone presses play. A phone held upright gets the tall cut. Captions are off until they're switched on in the player.
    (function () {
      var box = document.getElementById('film'), b = box.querySelector('.facade');
      b.addEventListener('click', function () {
        var d = b.dataset, tall = matchMedia('__PHONE__').matches, v = document.createElement('video'), k = document.createElement('track');
        v.controls = v.playsInline = true; v.setAttribute('playsinline', ''); v.setAttribute('aria-label', d.title); v.preload = 'auto';
        v.width = tall ? 1080 : 1920; v.height = tall ? 1920 : 1080; v.src = tall ? d.tall : d.wide;
        k.kind = 'captions'; k.srclang = 'en'; k.label = 'English'; k.src = d.captionsSrc; v.appendChild(k);
        v.addEventListener('play', function () { var o = document.querySelector('#tape-screen video'); if (o) o.pause(); });
        b.replaceWith(v); v.focus({ preventScroll: true }); var p = v.play(); if (p) p.catch(function () {});
      });
    })();
    // The tapes: one player, and nothing loads until someone presses play or picks a tape. "Watch" in the results plays that tape up here.
    (function () {
      var box = document.getElementById('tape-screen'), now = document.getElementById('tape-now'), won = document.getElementById('tape-won'), items = document.querySelectorAll('.tape-item');
      function find(key) { for (var i = 0; i < items.length; i++) if (items[i].dataset.tape === key) return items[i]; }
      function show(a, scroll) {
        if (!a) return;
        var v = box.querySelector('video');
        if (!v) {
          v = document.createElement('video'); v.controls = v.playsInline = true; v.setAttribute('playsinline', ''); v.preload = 'auto'; v.width = 640; v.height = 480;
          box.querySelector('.facade').replaceWith(v);
        }
        if (v.dataset.key !== a.dataset.tape) { v.dataset.key = a.dataset.tape; v.poster = a.dataset.poster; v.src = a.href; v.setAttribute('aria-label', a.dataset.title); }
        now.textContent = a.dataset.title; won.textContent = a.dataset.won;
        items.forEach(function (x) { x.setAttribute('aria-current', x === a ? 'true' : 'false'); });
        if (scroll) { var r = box.getBoundingClientRect(); if (r.top < 0 || r.bottom > innerHeight) box.scrollIntoView({ block: 'center', behavior: matchMedia('(prefers-reduced-motion: reduce)').matches ? 'auto' : 'smooth' }); }
        var f = document.querySelector('#film video'); if (f) f.pause();
        v.focus({ preventScroll: true }); var p = v.play(); if (p) p.catch(function () {});
      }
      box.querySelector('.facade').addEventListener('click', function () { show(find(box.dataset.first), false); });
      items.forEach(function (a) { a.addEventListener('click', function (e) { if (e.metaKey || e.ctrlKey || e.shiftKey) return; e.preventDefault(); show(a, true); }); });
      document.querySelectorAll('[data-watch]').forEach(function (b) { b.addEventListener('click', function () { show(find(b.dataset.watch), true); }); });
      var k = new URLSearchParams(location.search).get('tape');   // shared links: ?tape=hs-salem-2003
      if (k) show(find(k), true);
    })();'''.replace("__PHONE__", PHONE)
render("high-school/index.html", U, TITLE, DESC, "video.other", OG, IMAGES["hs-hand"]["alt"],
       [person, website, page, film, *[video(t) for t in TAPES], faq(U, QA), *press, crumbs([("Zac Crush", SITE + "/"), ("Work", W), ("Highlights", SITE + "/highlights/"), ("High school", U)])], main, SCRIPT, "a-blue")
print("built High school: the film,", len(TAPES), "tapes,", WINS["total"], "wins on the record")
