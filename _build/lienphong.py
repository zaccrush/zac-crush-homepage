"""Builds /gyms/vietnam/lien-phong/: Zac's month at Johnny Tri Nguyen's gym. Everything on the page is in data/lien_phong.py. Zac asked for it on December 23, 2026."""
import sys
from urllib.parse import quote_plus
from cinema import BOX, JS
from shell import CTA, DATA, PLAY, ROOT, SITE, Z, crumbs, day, e_, faq, iso, person, pic, press, render, tc, website
sys.path.insert(0, str(DATA))
from vngyms import same_as, two_blocks
from lien_phong import CLIPS, D, MATCHES, QA, SOURCES, TALKS

U, UP, nl = f"{SITE}/gyms/vietnam/lien-phong/", "2026-12-24", "\n"
TITLE = "Liên Phong MMA, Saigon | Interviews and Training with Zac Crush"
DESC = "Zac Crush taught wrestling at Liên Phong, Johnny Tri Nguyen’s gym in Saigon, in September 2024. Watch 12 interviews with its fighters, training clips and matches."
MAP = "https://www.google.com/maps/search/?api=1&query=" + quote_plus("Lien Phong Training Center Ho Chi Minh City")
def has(f): return (ROOT / f"assets/video/{f}.mp4").exists()
for t in TALKS: t["file"] = "lien-phong-" + t["key"]
for c in CLIPS: c.setdefault("file", "lp-" + c["key"])
CLIPS = [c for c in CLIPS if has(c["file"])]
MATCHES = [dict(m, file=f"lp-match-{m['n']}", key=f"match-{m['n']}", b=f"Match {m['n']}", date=D, tall=not m.get("wide")) for m in MATCHES if has(f"lp-match-{m['n']}")]
def card(x, title, sizes, shape, cc=False, name=None):
    vtt = f' data-captions-src="/assets/video/{x["file"]}.vtt" data-cc' if cc else ""
    line = f'<span class="line">{e_(x["line"])}</span>' if x.get("line") else ""
    b = f'<b{" lang=vi" if name else ""}>{e_(title)}</b>' + (f'<span class="belt">{e_(x["belt"])}</span>' if x.get("belt") else "")
    return f'''        <li><button type="button" data-src="/assets/video/{x['file']}.mp4"{vtt} {shape} data-title="{e_(name or title)}"><span class="pic">{pic("lp-" + x["key"], sizes, alt="")}{PLAY}</span>{b}{line}<span class="when"><time datetime="{x.get('date', D)}">{day(x.get('date', D), True)}</time><span>{tc(x['secs'])}</span></span></button></li>'''
def talk(t, sizes): return card(t, t.get("who") or t["b"], sizes, "data-wide", True, (t["who"] + " and Zac Crush at Liên Phong") if t.get("who") else None)
def clip(c): return card(c, c["b"], "(max-width: 680px) 58vw, 25vw", "data-tall" if c.get("tall") else "data-wide")
champs, rest = [t for t in TALKS if t.get("belt")], [t for t in TALKS if not t.get("belt")]
main = f'''    <section class="page-hero hero-pic t-blue" aria-labelledby="h-lp">
      <div class="wrap">
        <div>
          <nav class="crumbs" aria-label="Breadcrumb"><a href="/gyms/">Where to train</a><span aria-hidden="true">/</span><a href="/gyms/vietnam/">Vietnam</a><span aria-hidden="true">/</span><span aria-current="page">Liên Phong</span></nav>
          <h1 id="h-lp">A month at Liên Phong</h1>
          <p class="lede">Johnny Tri Nguyen’s gym in Saigon looks like a film set and trains like a fight team. In September 2024 I taught wrestling there. On our last Friday night I walked around the mat with a microphone.</p>
          <div class="btns"><a class="btn primary" href="#champions">Watch the interviews</a><a class="btn" href="{e_(MAP)}" target="_blank" rel="noopener">Find it on the map</a></div>
        </div>
        {pic("lp-hero", "(max-width: 960px) 100vw, 50vw", "", "eager")}
      </div>
    </section>

    <section class="fresh" id="champions" aria-labelledby="h-ch">
      <div class="wrap">
        <div class="head-row">
          <h2 id="h-ch">Ten weeks later, these three were champions.</h2>
          <p>We talked on September 27, 2024. On December 7 the first five Gods of Martial Arts belts were handed out, and Liên Phong took three of them home.</p>
        </div>
      </div>
      <ul class="reels three sq" tabindex="0" aria-label="Interviews with the three champions">
{nl.join(talk(t, "(max-width: 680px) 78vw, 33vw") for t in champs)}
      </ul>
    </section>

    <section class="flush" id="the-team" aria-label="The team" style="padding-bottom:0">
      <div class="air"><figure class="lead">{pic("lp-team", "100vw")}<figcaption>September 26, 2024. The dog never missed a class</figcaption></figure></div>
    </section>

    <section class="fresh" id="everyone-else" aria-labelledby="h-ev">
      <div class="wrap">
        <div class="head-row">
          <h2 id="h-ev">Everybody else on the mat</h2>
          <p>A coach, fighters, a complete beginner and somebody’s last class. Some of them answer in Vietnamese. The captions are in English.</p>
        </div>
      </div>
      <ul class="reels five sq" tabindex="0" aria-label="More interviews from Liên Phong">
{nl.join(talk(t, "(max-width: 680px) 78vw, (max-width: 1100px) 30vw, 20vw") for t in rest)}
        <li class="ask"><a href="/book/"><span class="pic"><b>Run a gym?</b></span><b>I’ll bring the mic</b><span class="line">A month, a week or one evening. Tell me who I should meet.</span></a></li>
      </ul>
    </section>

    <section class="fresh t-mist" id="on-the-mat" aria-labelledby="h-mat">
      <div class="wrap">
        <div class="head-row">
          <h2 id="h-mat">What a month looks like</h2>
          <p>Mornings and nights in a wooden hall with a cage in the corner. Filmed between rounds, so hold on.</p>
        </div>
      </div>
      <ul class="reels four" tabindex="0" aria-label="Training clips from Liên Phong">
{nl.join(clip(c) for c in CLIPS)}
      </ul>
    </section>

    <section class="fresh" id="matches" aria-labelledby="h-mt">
      <div class="wrap">
        <div class="head-row">
          <h2 id="h-mt">Then we had matches.</h2>
          <p>Same Friday night, after the interviews. The commentary is mostly in Vietnamese. You’ll get the idea.</p>
        </div>
      </div>
      <ul class="reels five" tabindex="0" aria-label="Matches at Liên Phong">
{nl.join(card(m, m["b"], "(max-width: 680px) 58vw, 20vw", "data-tall" if m["tall"] else "data-wide") for m in MATCHES)}
      </ul>
    </section>

    <section class="half t-deep" id="the-gym" aria-labelledby="h-gym">
      <div class="pic">{pic("jtn", "(max-width: 800px) 100vw, 47vw")}</div>
      <div>
        <h2 id="h-gym">The man who runs it</h2>
        <p class="lede">Johnny Tri Nguyen starred in The Rebel, did stunts on Spider-Man and then built a fight show of his own. I’ve put a mic in front of him twice.</p>
        <div class="btns"><a class="btn primary" href="/johnny-tri-nguyen/">Watch Johnny’s interviews</a><a class="btn" href="/gyms/vietnam/">More gyms in Vietnam</a></div>
      </div>
    </section>

{two_blocks("lien-phong", "Liên Phong", True)}

    <section id="answers" aria-labelledby="h-qa">
      <div class="wrap">
        <h2 id="h-qa">Quick answers</h2>
        <div class="answers">
{nl.join(f'          <div><h3>{e_(q)}</h3><p>{e_(a)}</p></div>' for q, a in QA)}
        </div>
      </div>
    </section>

    <section aria-labelledby="h-src">
      <div class="wrap">
        <h2 id="h-src">Sources</h2>
        <ul class="srcs">
{nl.join(f'          <li><a href="{e_(u)}" target="_blank" rel="noopener">{e_(t)}</a></li>' for t, u in SOURCES)}
        </ul>
      </div>
    </section>

{CTA}
{BOX}'''
GYM = {"@type": ["SportsActivityLocation", "ExerciseGym"], "@id": U + "#gym", "name": "Liên Phong MMA", "alternateName": ["Lien Phong", "Liên Phong Dojo", "Võ đường Liên Phong"], "description": "MMA gym in Ho Chi Minh City run by Johnny Tri Nguyen.",
       "address": {"@type": "PostalAddress", "addressLocality": "Ho Chi Minh City", "addressRegion": "District 7", "addressCountry": "VN"}, "hasMap": MAP, "sameAs": same_as("lien-phong")}
def video(x, name, desc, sec):
    who = {"@type": "Person", "name": x["who"]} if x.get("who") else None
    return {"@type": "VideoObject", "@id": f"{U}#{x['key']}-video", "name": name, "description": desc, "thumbnailUrl": f"{SITE}/assets/video/{x['file']}.jpg", "contentUrl": f"{SITE}/assets/video/{x['file']}.mp4", "url": f"{U}#{sec}",
            "uploadDate": UP + "T00:00:00+07:00", "dateCreated": x.get("date", D), "duration": iso(x["secs"]), "author": Z, "actor": [Z, who] if who else Z, "contentLocation": {"@id": GYM["@id"]}}
vids = [video(t, f"{t['who']}, interviewed by Zac Crush at Liên Phong" if t.get("who") else f"Liên Phong interview: {t['b'].strip('“”')}", t["desc"], "champions" if t.get("belt") else "everyone-else") for t in TALKS]
vids += [video(c, f"Training at Liên Phong: {c['b'][0].lower() + c['b'][1:]}", f"{c['line']} Filmed at Liên Phong in Ho Chi Minh City during Zac Crush’s month of wrestling classes, September 2024.", "on-the-mat") for c in CLIPS]
vids += [video(m, f"Liên Phong grappling match {m['n']}", "A grappling match inside Liên Phong, Ho Chi Minh City, on September 27, 2024, with commentary in Vietnamese.", "matches") for m in MATCHES]
page = {"@type": "WebPage", "@id": U + "#page", "url": U, "name": TITLE, "headline": "A month at Liên Phong", "description": DESC, "inLanguage": "en", "isPartOf": {"@id": website["@id"]}, "about": [{"@id": GYM["@id"]}, Z], "mainEntity": {"@id": GYM["@id"]}, "author": Z,
        "breadcrumb": {"@id": U + "#breadcrumb"}, "datePublished": UP, "dateModified": UP, "video": [{"@id": v["@id"]} for v in vids], "hasPart": {"@id": U + "#answers"}, "primaryImageOfPage": f"{SITE}/assets/og/lien-phong.jpg"}
render("gyms/vietnam/lien-phong/index.html", U, TITLE, DESC, "article", f"{SITE}/assets/og/lien-phong.jpg", "Zac Crush with the Liên Phong team in Saigon",
       [person, website, page, GYM, *vids, faq(U, QA), *press, crumbs([("Zac Crush", SITE + "/"), ("Where to train", SITE + "/gyms/"), ("Vietnam", SITE + "/gyms/vietnam/"), ("Liên Phong", U)])], main, JS, "a-blue")
print("built the Liên Phong page:", len(TALKS), "interviews,", len(CLIPS), "clips,", len(MATCHES), "matches")
