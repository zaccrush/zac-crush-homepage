"""Builds the seminar pages under /techniques/: the front headlock with Hiep Nguyen, and leg locks with Pato. Both were at Dragon MMA in Saigon. Zac asked for them on Dec 27, 2026. Words and numbers are in data/seminars_data.py; the players are the ones from techniques.py and shell.py."""
from cinema import BOX, JS
from shell import CTA, PLAY, SCRIPT as YT_SCRIPT, SITE, Z, crumbs, e_, faq, iso, person, pic, press, render, tc, website
from techniques import SCRIPT as LESSONS, lesson, node, short, written
from seminars_data import CHAPTERS, CLIPS, DATE, FULL, LONG, MOVES, PMOVES, PQA, QA, SHORTS
nl = "\n"; HUB = f"{SITE}/techniques/"
def nav(name): return f'<nav class="crumbs" aria-label="Breadcrumb"><a href="/techniques/">Techniques</a><span aria-hidden="true">/</span><span aria-current="page">{name}</span></nav>'
def answers(qa, note): return f'''    <section class="t-mist" id="answers" aria-labelledby="h-qa">
      <div class="wrap">
        <h2 id="h-qa">Quick answers</h2>
        <div class="answers">
{nl.join(f"          <div><h3>{e_(q)}</h3><p>{e_(a)}</p></div>" for q, a in qa)}
        </div>
        <p class="note">{note}</p>
      </div>
    </section>'''
def moves(ms, h="Written down.", cls=""): return f'''    <section id="written" aria-labelledby="h-written">
      <div class="wrap">
        <h2 id="h-written">{h}</h2>
        <ol class="tq-moves{cls}">
{nl.join(written(m) for m in ms)}
        </ol>
      </div>
    </section>'''
def page(u, title, head, desc, og, about, vids, who):
    return {"@type": "CollectionPage", "@id": u + "#page", "url": u, "name": title, "headline": head, "description": desc, "inLanguage": "en", "isPartOf": {"@id": website["@id"]}, "author": Z, "about": about, "mentions": who,
            "breadcrumb": {"@id": u + "#breadcrumb"}, "datePublished": DATE, "dateModified": DATE, "primaryImageOfPage": og, "video": [{"@id": v["@id"]} for v in vids], "hasPart": {"@id": u + "#answers"}}
ARKAIN = {"@type": "SportsActivityLocation", "name": "Arkain Grappling", "url": f"{SITE}/gyms/vietnam/arkain-grappling/"}
DRAGON = {"@type": "SportsActivityLocation", "name": "Dragon MMA", "url": f"{SITE}/gyms/vietnam/dragon-mma/"}

# ---------------------------------------------------------------- the front headlock, with Hiep
U = HUB + "front-headlock-seminar/"; OG = f"{SITE}/assets/og/front-headlock-seminar.jpg"
TITLE = "Front Headlock for BJJ and Wrestling: Full Seminar | Zac Crush"
DESC = "Two films and ten short lessons on the front headlock by Zac Crush and Hiep Nguyen at Dragon MMA, Saigon: stop the shot, then anaconda, pancake or back take."
HIEP = {"@type": "Person", "@id": U + "#hiep-nguyen", "name": "Hiep Nguyen", "jobTitle": "Wrestling coach and co-founder, Arkain Grappling", "worksFor": ARKAIN}
main = f'''    <section class="t-deep film-top" aria-labelledby="h-tq">
      <div class="wrap">
        {nav("Front headlock seminar")}
        <div class="head-row">
          <h1 id="h-tq" class="long">The front headlock: he shot, we took his head.</h1>
          <p>Hiep Nguyen and I taught this together at Dragon MMA in Saigon. The room was loud, so there’s no talking here. Just music, and every step written on the picture.</p>
        </div>
      </div>
    </section>

{lesson(LONG[0], 0)}

    <section class="tq-shorts" id="shorts" aria-labelledby="h-shorts">
      <div class="wrap"><h2 id="h-shorts">Ten short ones.</h2><p class="lede">One detail each, about half a minute. Take one to training tonight.</p></div>
      <ul class="reels five">
{nl.join(short(s) for s in SHORTS)}
      </ul>
{BOX}
    </section>

{lesson(LONG[1], 1)}

{moves(MOVES)}

    <section class="half flip t-blue" id="hiep" aria-labelledby="h-hiep">
      <div>
        <h2 id="h-hiep">The one in the pink shorts.</h2>
        <p class="lede">Hiep Nguyen wrestled for his university in America and started Arkain Grappling with Pato. I’ve wrestled him at a tournament and on a beach. Neither was easy. Here we took turns: one of us shows it, the other one gets thrown around.</p>
        <div class="btns"><a class="btn primary" href="/gyms/vietnam/arkain-grappling/">Train with Hiep at Arkain</a><a class="btn" href="/vietnam-grappling-podcast/?ep=9">Hear him on my podcast</a></div>
      </div>
      <div class="pic">{pic("vn-arkain-tie", "(max-width: 800px) 100vw, 47vw")}</div>
    </section>

{answers(QA, """Filmed at <a href="/gyms/vietnam/dragon-mma/">Dragon MMA</a> in Phú Nhuận on September 14, 2024. More: <a href="/techniques/">takedowns without shooting</a> and <a href="/techniques/leg-locks/">leg locks with Pato</a>. Want this at your gym? <a href="/book/">Book a seminar</a>. Music: “The Complex”, “Hiding Your Reality”, “Undaunted” and “I Can Feel it Coming” by Kevin MacLeod (<a href="https://incompetech.com/" rel="noopener">incompetech.com</a>), <a href="https://creativecommons.org/licenses/by/4.0/" rel="noopener license">CC BY 4.0</a>.""")}

{CTA}'''
def with_hiep(n): return {**n, "actor": [Z, {"@id": HIEP["@id"]}], "contributor": {"@id": HIEP["@id"]}, "dateCreated": "2024-09-14"}
vids = [with_hiep(node(l["key"], f"{l['name']}: front headlock seminar with Zac Crush and Hiep Nguyen", l["secs"], l["desc"], l["key"].split("-", 1)[1], l["chapters"], U)) for l in LONG] + [with_hiep(node(k, n, s, a, "shorts", (), U)) for k, n, s, _, a in SHORTS]
render("techniques/front-headlock-seminar/index.html", U, TITLE, DESC, "website", OG, "Zac Crush in a front headlock on Hiep Nguyen at Dragon MMA in Saigon",
       [person, website, page(U, TITLE, "Front headlock seminar at Dragon MMA, Saigon", DESC, OG, ["Front headlock", "Wrestling", "Grappling", "Anaconda choke", "Brazilian jiu-jitsu"], vids, [HIEP, DRAGON]), *vids, faq(U, QA), *press, crumbs([("Zac Crush", SITE + "/"), ("Techniques", HUB), ("Front headlock seminar", U)])], main, LESSONS, "a-blue")

# ---------------------------------------------------------------- leg locks, with Pato
U = HUB + "leg-locks/"; OG = f"{SITE}/assets/og/leg-locks.jpg"
TITLE = "Leg Lock Seminar: Foot Locks to Heel Hooks | Pato, Zac Crush"
DESC = "Watch the whole leg lock seminar by Pato of Arkain Grappling at Dragon MMA, Saigon: straight foot lock, 50/50 and heel hook, with chapters and six short lessons."
PATO = {"@type": "Person", "@id": f"{SITE}/interviews/pato/#pato", "name": "Patricio Reyes Vergara", "alternateName": "Pato", "jobTitle": "Head coach and co-founder, Arkain Grappling", "worksFor": ARKAIN}
def clip(c):
    i, name, secs, up, p, line, _ = c
    return f'''        <li><button type="button" data-id="{i}" data-wide data-title="{e_(name)}, taught by Pato"><span class="pic">{pic(p, "(max-width: 680px) 78vw, 33vw", alt="")}{PLAY}</span><b>{e_(name)}</b><span class="line">{e_(line)}</span><span class="when">{tc(secs)}</span></button></li>'''
main = f'''    <section class="page-hero ep-hero t-deep" aria-labelledby="h-ll">
      <div class="wrap">
        <div>
          {nav("Leg locks")}
          <h1 id="h-ll">Leg locks: 46 minutes of Pato wanting your foot.</h1>
          <p class="lede">He’s head coach of Arkain Grappling and he had an idea: teach leg locks for a morning, and give the money to the fighters. We put a mic on him and pressed record.</p>
          <div class="meta"><span>Dragon MMA, Saigon</span><time datetime="2024-07-20">July 20, 2024</time><span>46 min</span></div>
          <div class="btns"><a class="btn" href="https://www.youtube.com/watch?v={FULL["id"]}" target="_blank" rel="noopener">Watch on YouTube</a><a class="btn" href="#clips">The short ones</a></div>
        </div>
        <div class="screen" id="player" data-id="{FULL["id"]}" data-start="0" data-title="{e_(FULL["name"])}">
          <button class="facade" type="button" aria-label="Play: {e_(FULL["name"])}">
            {pic(FULL["pic"], "(max-width: 960px) 100vw, 52vw", "", "eager")}
            {PLAY}
          </button>
        </div>
      </div>
    </section>

    <section aria-labelledby="h-ch">
      <div class="wrap">
        <h2 id="h-ch">Jump to the part you need</h2>
        <ol class="chapters">
{nl.join(f'          <li><a href="?t={s}" data-t="{s}"><span class="ts">{tc(s)}</span><span>{e_(t)}</span></a></li>' for s, t in CHAPTERS)}
        </ol>
      </div>
    </section>

    <section class="tq-shorts t-blue" id="clips" aria-labelledby="h-clips">
      <div class="wrap"><h2 id="h-clips">One lock at a time.</h2><p class="lede">Six lessons from the same morning, two to five minutes each.</p></div>
      <ul class="reels three wide">
{nl.join(clip(c) for c in CLIPS)}
      </ul>
{BOX}
    </section>

{moves(PMOVES, cls=" two")}

    <section class="half t-red" id="tap" aria-labelledby="h-tap">
      <div class="pic">{pic("iv-pato", "(max-width: 800px) 100vw, 47vw")}</div>
      <div>
        <h2 id="h-tap">Tap early. He says it, too.</h2>
        <p class="lede">A heel hook goes for the knee, and by the time it hurts it can be late. Learn these with a coach in the room, go slowly, and tap before you think you need to.</p>
        <div class="btns"><a class="btn primary" href="/interviews/pato/">Meet Pato</a><a class="btn" href="/gyms/vietnam/arkain-grappling/">Train at Arkain</a></div>
      </div>
    </section>

    <section class="half flip t-blue" id="prize" aria-labelledby="h-prize">
      <div>
        <h2 id="h-prize">Where the money went.</h2>
        <p class="lede">The room raised 7.6 million đồng. It went to the winners’ prize money at Saigon Superfights II, two months later on the same mats.</p>
        <div class="btns"><a class="btn primary" href="/saigon-superfights/ii/">See who won it</a></div>
      </div>
      <div class="pic">{pic("vn-dragon-room", "(max-width: 800px) 100vw, 47vw")}</div>
    </section>

{answers(PQA, """The videos are on my <a href="/vietnam-grappling-podcast/">Vietnam Grappling Podcast</a> channel. More to learn: <a href="/techniques/front-headlock-seminar/">the front headlock with Hiep Nguyen</a>, who started Arkain with Pato, and <a href="/techniques/">takedowns without shooting</a>.""")}

{CTA}'''
def ytnode(i, name, secs, up, p, desc, anchor, ch=()):
    n = {"@type": "VideoObject", "@id": f"{U}#video-{i}", "name": name, "description": desc, "thumbnailUrl": f"https://i.ytimg.com/vi/{i}/maxresdefault.jpg", "embedUrl": f"https://www.youtube.com/embed/{i}", "url": U + anchor, "uploadDate": up + "T15:00:00+07:00", "dateCreated": "2024-07-20",
         "duration": iso(secs), "inLanguage": "en", "genre": ["Sports", "Instructional"], "actor": {"@id": PATO["@id"]}, "producer": Z, "isFamilyFriendly": True}
    if ch: n["hasPart"] = [{"@type": "Clip", "name": t, "startOffset": s, "endOffset": ch[k + 1][0] if k + 1 < len(ch) else secs, "url": f"{U}?t={s}"} for k, (s, t) in enumerate(ch)]
    return n
vids = [ytnode(FULL["id"], FULL["name"], FULL["secs"], FULL["up"], FULL["pic"], FULL["desc"], "", CHAPTERS)] + [ytnode(i, f"{n}, taught by Pato of Arkain Grappling", s, up, p, d, "#clips") for i, n, s, up, p, _, d in CLIPS]
render("techniques/leg-locks/index.html", U, TITLE, DESC, "website", OG, "Pato of Arkain Grappling teaching a leg lock at Dragon MMA in Saigon",
       [person, website, page(U, TITLE, "Pato’s leg lock seminar in Saigon", DESC, OG, ["Leg lock", "Heel hook", "Straight foot lock", "Grappling", "Brazilian jiu-jitsu"], vids, [PATO, DRAGON]), *vids, faq(U, PQA), *press, crumbs([("Zac Crush", SITE + "/"), ("Techniques", HUB), ("Leg locks", U)])],
       main, YT_SCRIPT + "\n" + JS.replace("getElementById('player')", "getElementById('no-player')"), "a-blue")
print("built the seminars: front headlock,", len(SHORTS), "shorts; leg locks,", len(CLIPS), "clips")
