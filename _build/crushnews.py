"""Builds /news/, Crush News Now, and the pieces the homepage borrows from it. The stories are in data/news.py. Styles: assets/css/paper.css. The logo: _build/paper/newslogo.py."""
import datetime, hashlib, json, re, sys
from shell import CTA, DATA, IMAGES, PLAY, ROOT, SITE, Z, crumbs, day, e_, person, pic, press, render, website
sys.path.insert(0, str(DATA))
from news import NEWS
from films_list import FILMS
from next_dates import DATES
from schedule import HIDE, stops

U = f"{SITE}/news/"
TITLE = "Crush News Now | MMA and grappling news from Southeast Asia"
DESC = "Fight results, interviews and dates from Cambodia, Vietnam and the rest of Southeast Asia, reported by Zac Crush."
stamp = lambda *fs: hashlib.sha1(b"".join(f.read_bytes() for f in fs)).hexdigest()[:8]
PAPER_CSS = f'<link rel="stylesheet" href="/assets/css/paper.css?v={stamp(ROOT / "assets/css/paper.css")}">'
_v = "?v=" + stamp(*sorted((ROOT / "assets/img/paper").glob("news-*")))
nl = "\n"
LEAD = next((n for n in NEWS if n.get("front")), NEWS[0])
assert [n["date"] for n in NEWS] == sorted((n["date"] for n in NEWS), reverse=True), "news.py: newest story first"
assert len({n["key"] for n in NEWS}) == len(NEWS)
for n in NEWS: assert n["pic"] in IMAGES and n["links"], n["key"]

def at(html, pos): return re.sub(r' style="object-position:[^"]*"', "", html).replace("<img ", f'<img style="object-position:{pos}" ', 1) if pos else html
def piece(n, sizes, eager=False):
    p = f"/assets/img/paper/news-{n}"; s = lambda x: f"{p}-760.{x}{_v} 760w, {p}-1520.{x}{_v} 1520w"
    return f'<picture class="cnw-{n}"><source type="image/avif" srcset="{s("avif")}" sizes="{sizes}"><img src="{p}-760.webp{_v}" srcset="{s("webp")}" sizes="{sizes}" alt="" width="1520" height="904"{" fetchpriority=high" if eager else " loading=lazy decoding=async"}></picture>'
def logo(sizes, eager=False):
    """Two torn pieces: the slab lands on the strip and flattens it. The words are in the heading's own text for search engines and screen readers."""
    return f'<span class="cnw-logo"><span class="cnw-said">Crush News Now</span><span aria-hidden="true">{piece("strip", sizes, eager)}<i class="cnw-bits">{"<i></i>" * 9}</i>{piece("slab", sizes, eager)}</span></span>'
def film(n, first):
    """The film of a story, played where it is. Captions are off until somebody turns them on."""
    f = next(f for f in FILMS if f["key"] == n["film"]); u = f"/assets/video/{f.get('file', f['key'])}"
    a = lambda x: f"{u}{x}?v=" + stamp(ROOT / f"{u[1:]}{x}")
    return f'''<div class="cnw-film"><button class="facade" type="button" data-src="{a(".mp4")}" data-small="{a("-small.mp4")}" data-captions-src="{a(".vtt")}" data-title="{e_(f["name"])}, a short film by Zac Crush" aria-label="Play {e_(f["name"])}, {round(f["secs"] / 60)} minutes">{pic(f["pic"], "(max-width: 900px) 100vw, 56vw", "", "eager" if first else "")}{PLAY}</button></div>'''
def lead(n, h="h2", first=False):
    movie = n.get("film"); photo = film(n, first) if movie else f'''<a class="cnw-pic" href="{n["links"][0][0]}" tabindex="-1" aria-hidden="true">{at(pic(n["pic"], "(max-width: 900px) 100vw, 40vw", "", "eager" if first else ""), n.get("pos"))}</a>'''
    facts = "".join(f"<div><dt>{e_(a)}</dt><dd>{e_(b)}</dd></div>" for a, b in n.get("facts", []))
    links = "".join(f'<a class="btn{"" if i else " primary"}" href="{u}">{e_(t)}</a>' for i, (u, t) in enumerate(n["links"]))
    return f'''<article class="cnw-in{" has-film" if movie else ""}">
          {photo}
          <div>
            <{h}>{e_(n["head"])}</{h}>
            {f"<dl>{facts}</dl>" if facts else ""}
            <p>{e_(n["text"])}</p>
            <div class="btns">{links}__MORE__</div>
          </div>
        </article>'''
def home_block():
    """The front page keeps it to three things: the C, N, N logo, which opens /news/, the film or photo, and one line (Zac, Dec 29 and 30, 2026: "it's too messy", "clean the front page up")."""
    n = LEAD; u = n["links"][0][0]; p = "/assets/img/paper/news-initials"; s = lambda x: f"{p}-420.{x} 420w, {p}-840.{x} 840w"; sz = 'sizes="(max-width: 900px) 280px, 380px"'
    show = film(n, False) if n.get("film") else f'''<a class="cnw-pic" href="{u}" tabindex="-1" aria-hidden="true">{at(pic(n["pic"], "(max-width: 900px) 100vw, 56vw"), n.get("homepos") or n.get("pos"))}</a>'''
    return f'''    <section class="cnw cnw-home torn" id="news" aria-labelledby="h-news">
      <div class="wrap cnw-one">
        <h2 id="h-news"><a href="/news/"><picture><source type="image/avif" srcset="{s("avif")}" {sz}><img src="{p}-420.webp" srcset="{s("webp")}" {sz} alt="Crush News Now" width="840" height="407" loading="lazy" decoding="async"></picture></a></h2>
        {show}
        <h3><a href="{u}">{e_(n.get("home") or n["head"])}</a></h3>
      </div>
    </section>'''

def clip(n):
    more = "".join(f'<a class="lnk" href="{u}">{e_(t)}</a>' for u, t in n["links"])
    return f'''          <li id="{n["key"]}" data-pop><article class="cnw-clip">
            <a class="cnw-pic" href="{n["links"][0][0]}" tabindex="-1" aria-hidden="true">{at(pic(n["pic"], "(max-width: 700px) 100vw, (max-width: 1100px) 50vw, 33vw"), n.get("pos"))}</a>
            <div><p class="cnw-when">{e_(n["tag"])} <time datetime="{n["date"]}">{day(n["date"], True)}</time></p><h3>{e_(n["head"])}</h3><p>{e_(n["text"])}</p><p class="cnw-go">{more}</p></div>
          </article></li>'''
def strip():
    items = [(f"#{n['key']}", None, n["tick"]) for n in NEWS[:6]] + [("/da-lat-superfights/" if d["key"] == "da-lat-superfights" else f"/schedule/#{d['key']}", d, d["name"]) for d in DATES]
    one = lambda u, d, t: f'<li{f""" data-ends="{d["ends"]}" """.rstrip() if d else ""}><a href="{u}">{f"<b>{d["short"]}</b> " if d else ""}{e_(t)}</a></li>'
    row = "".join(one(*i) for i in items)
    return f'''      <div class="cnw-tape">
        <button type="button" class="cnw-hold" aria-label="Stop the headlines" aria-pressed="false"><svg viewBox="0 0 14 14" width="14" height="14" aria-hidden="true"><path class="a" d="M2 1h3.4v12H2zM8.6 1H12v12H8.6z"/><path class="b" d="M2 0l11 7-11 7z"/></svg></button>
        <div class="cnw-run"><ul>{row}</ul><ul aria-hidden="true" inert>{row}</ul></div>
      </div>'''
main = f'''    <section class="cnw-top" aria-labelledby="h-cnw">
      <div class="wrap">
        <h1 id="h-cnw">{logo("(max-width: 700px) 92vw, 760px", True)}</h1>
        <p>Fights, interviews and dates from Cambodia, Vietnam and the rest of Southeast Asia. <time datetime="{NEWS[0]["date"]}">Latest: {day(NEWS[0]["date"])}.</time></p>
      </div>
{strip()}
    </section>

    <section class="cnw torn" id="{LEAD["key"]}" aria-label="Lead story" data-pop>
      <div class="wrap">
        <div class="cnw-bar"><p class="cnw-tag">{e_(LEAD["tag"])}</p><p><time datetime="{LEAD["date"]}">{day(LEAD["date"])}</time></p></div>
        {lead(LEAD, first=True).replace("__MORE__", "")}
      </div>
    </section>

    <section class="t-mist torn cnw-more" aria-labelledby="h-more">
      <div class="wrap">
        <h2 id="h-more">More news</h2>
        <ol class="cnw-clips">
{nl.join(clip(n) for n in NEWS if n is not LEAD)}
        </ol>
      </div>
    </section>

{stops().replace('class="t-deep"', 'class="t-deep torn stubs" data-pop', 1)}

{CTA}'''
items = {"@type": "ItemList", "@id": U + "#stories", "name": "Crush News Now", "numberOfItems": len(NEWS), "itemListElement": [
    {"@type": "ListItem", "position": i, "item": {"@type": "NewsArticle", "@id": f"{U}#{n['key']}", "url": f"{U}#{n['key']}", "headline": n["head"], "description": n["text"], "datePublished": n["date"] + "T00:00:00+07:00",
     "image": f"{SITE}/assets/img/z/{n['pic']}-{max(IMAGES[n['pic']]['widths'])}.webp", "author": Z, "publisher": {"@id": U + "#org"}}} for i, n in enumerate(NEWS, 1)]}
org = {"@type": "NewsMediaOrganization", "@id": U + "#org", "name": "Crush News Now", "url": U, "logo": {"@type": "ImageObject", "url": f"{SITE}/assets/og/crush-news-now-logo.png", "width": 1000, "height": 560}, "founder": Z}
page = {"@type": "CollectionPage", "@id": U + "#page", "url": U, "name": TITLE, "headline": "Crush News Now", "description": DESC, "inLanguage": "en", "isPartOf": {"@id": website["@id"]}, "author": Z, "publisher": {"@id": U + "#org"}, "mainEntity": {"@id": U + "#stories"}, "breadcrumb": {"@id": U + "#breadcrumb"}, "datePublished": "2026-12-29", "dateModified": max("2026-12-29", NEWS[0]["date"])}
FILM_JS = r'''
    document.querySelectorAll('.cnw-film .facade').forEach(function (b) {
      b.addEventListener('click', function () {
        var d = b.dataset, v = document.createElement('video'), t = document.createElement('track');
        v.controls = v.playsInline = true; v.setAttribute('playsinline', ''); v.setAttribute('aria-label', d.title); v.src = matchMedia('(max-width: 800px), (max-height: 500px)').matches ? d.small : d.src;
        t.kind = 'captions'; t.srclang = 'en'; t.label = 'English'; t.src = d.captionsSrc; v.appendChild(t);
        b.replaceWith(v); v.focus({ preventScroll: true }); var p = v.play(); if (p) p.catch(function () {});
      });
    });'''
SCRIPT = HIDE + FILM_JS + r'''
    (function () {
      var root = document.documentElement, still = matchMedia('(prefers-reduced-motion: reduce)').matches, top = document.querySelector('.cnw-top'), tape = top.querySelector('.cnw-tape'), b = top.querySelector('.cnw-hold');
      if (!window.IntersectionObserver) return;
      // Paper stands up once, the first time it comes on screen. With Reduce Motion it is already standing and the headlines wait to be scrolled by hand.
      if (!still) {
        root.classList.add('pop');
        var io = new IntersectionObserver(function (es) { es.forEach(function (e) { if (e.isIntersecting) { e.target.classList.add('up'); io.unobserve(e.target); } }); }, { rootMargin: '0px 0px -14% 0px' });
        document.querySelectorAll('[data-pop]').forEach(function (n) { io.observe(n); });
        tape.classList.add('runs'); new IntersectionObserver(function (e) { tape.classList.toggle('off', !e[0].isIntersecting); }).observe(tape);
      }
      b.addEventListener('click', function () { var on = tape.classList.toggle('held'); b.setAttribute('aria-pressed', on); b.setAttribute('aria-label', on ? 'Move the headlines' : 'Stop the headlines'); });
    })();'''
render("news/index.html", U, TITLE, DESC, "website", f"{SITE}/assets/og/crush-news-now.jpg", "The Crush News Now logo in torn red and ink-blue paper", [person, website, page, org, items, *press, crumbs([("Zac Crush", SITE + "/"), ("Crush News Now", U)])], main, SCRIPT, "a-red")
p = ROOT / "news/index.html"; p.write_text(p.read_text().replace("</head>", f"  {PAPER_CSS}\n</head>", 1))
print("built Crush News Now:", len(NEWS), "stories")
