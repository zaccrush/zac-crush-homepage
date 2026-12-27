"""Builds /films/: Zac's short films, cut from real recordings (he asked for the page on Dec 25, 2026). The films are listed in data/films_list.py, newest first.

Each film: the player, then what happened. Captions are there but off until someone wants them, because Zac likes a clean picture. The F word and "shit" are beeped like on TV (Zac, Dec 26, 2026), in the sound and in the captions. A film that has any says so next to its length and is marked isFamilyFriendly: false. The uncut versions are in git history before that day.
"""
import hashlib, sys
from shell import CTA, DATA, IMAGES, PLAY, ROOT, SITE, Z, crumbs, day, e_, iso, person, pic, press, render, tc, website
sys.path.insert(0, str(DATA))
from films_list import FILMS

U, nl = f"{SITE}/films/", "\n"
TITLE = "Films | Short True Stories by Zac Crush"
DESC = "Short films by Zac Crush, cut from real tapes: how the first Saigon Superfights nearly had no fighters, and a one-minute video that took twenty days."
OG = f"{SITE}/assets/og/films.jpg"
# the music credit is part of the license (CC BY 4.0): keep the name, the artist, both links and "edited"
SHADOW = 'The Breathing Shadow by <a href="https://freemusicarchive.org/music/elijah-k/single/the-breathing-shadowmp3/" rel="noopener">Elijah_K</a>, edited to fit, <a href="https://creativecommons.org/licenses/by/4.0/" rel="noopener license">CC BY 4.0</a>'
def music(f): return nl + f"          <div><dt>Music</dt><dd>{SHADOW}</dd></div>" if f.get("shadow") else ""
def links(f):
    L = f.get("links"); return "" if not L else nl + '          <p class="btns">' + "".join(f'<a class="btn" href="{h}">{e_(t)}</a>' for h, t in L) + "</p>"
def fresh(path):   # a new cut gets a new address, so nobody is shown yesterday's copy (files under /assets/ are kept for a day)
    f = ROOT / path.lstrip("/"); return path + ("?v=" + hashlib.sha1(f.read_bytes()).hexdigest()[:8] if f.exists() else "")
def srcset(name, ext): return ", ".join(f"/assets/img/z/{name}-{w}.{ext} {w}w" for w in IMAGES[name]["widths"])
PHONE = "(max-width: 700px) and (orientation: portrait)"          # who gets a film's tall cut and tall poster, when it has them
def poster(f, k):
    """A film with a tall cut (tall=True: KEY-tall.mp4 and the picture PIC-tall) shows the tall poster on a phone held upright."""
    if not f.get("tall"): return pic(f["pic"], "(min-width: 1500px) 1400px, 100vw", "", "eager" if not k else "")
    w, t = IMAGES[f["pic"]], IMAGES[f["pic"] + "-tall"]; out = []
    for ext, kind in (("avif", "image/avif"), ("webp", "image/webp")):
        out.append(f'<source type="{kind}" media="{PHONE}" srcset="{srcset(f["pic"] + "-tall", ext)}" sizes="100vw" width="{t["w"]}" height="{t["h"]}">')
        out.append(f'<source type="{kind}" srcset="{srcset(f["pic"], ext)}" sizes="(min-width: 1500px) 1400px, 100vw" width="{w["w"]}" height="{w["h"]}">')
    return f'<picture>{"".join(out)}<img src="/assets/img/z/{f["pic"]}-1280.webp" alt="{e_(w["alt"])}" width="{w["w"]}" height="{w["h"]}"{"" if k else ' fetchpriority="high"'}{' loading="lazy"' if k else ""}></picture>'
def film(f, k):
    v = f"/assets/video/{f['key']}"; meta = [tc(f["secs"]), day(f["date"])] + (["Cuss words beeped"] if f.get("swears") else [])
    tall = f' data-tall="{fresh(v + "-tall.mp4")}"' if f.get("tall") else ""
    return f'''    <section class="t-deep film-room" id="{f['key']}" aria-labelledby="h-{f['key']}">
      <div class="wrap">
        <div class="screen talk{" has-tall" if f.get("tall") else ""}"><button class="facade" type="button" data-src="{fresh(v + '.mp4')}"{tall} data-captions-src="{fresh(v + '.vtt')}" data-title="{e_(f['name'])}, a short film by Zac Crush" aria-label="Play {e_(f['name'])}">{poster(f, k)}{PLAY}</button></div>
        <div class="billing">
          <h2 id="h-{f['key']}">{e_(f['name'])}</h2>
          <div><p class="lede">{e_(f['line'])}</p><div class="meta">{"".join(f"<span>{e_(m)}</span>" for m in meta)}</div></div>
        </div>
      </div>
    </section>

    <section aria-labelledby="h-{f['key']}-how">
      <div class="wrap two">
        <div class="prose">
          <h2 id="h-{f['key']}-how">{'<br>'.join(e_(x) for x in f['head'])}</h2>
{nl.join(f"          <p>{e_(p)}</p>" for p in f["story"])}{links(f)}
        </div>
        <dl class="facts">
{nl.join(f"          <div><dt>{e_(a)}</dt><dd>{e_(b)}</dd></div>" for a, b in f["facts"])}{music(f)}
        </dl>
      </div>
    </section>'''
main = f'''    <section class="t-deep film-top" aria-labelledby="h-films">
      <div class="wrap">
        <div class="head-row">
          <h1 id="h-films">Films</h1>
          <p>True stories, cut from tapes I never planned to show anyone. Everything in them really happened.</p>
        </div>
      </div>
    </section>

{(nl + nl).join(film(f, k) for k, f in enumerate(FILMS))}

    <section class="half flip t-blue" id="more" aria-labelledby="h-more">
      <div>
        <h2 id="h-more">Shorter, and nobody swears.</h2>
        <p class="lede">Forgotten words, free drinks and three flip-flops that had a hard week.</p>
        <div class="btns"><a class="btn primary" href="/bloopers/">Watch the bloopers</a><a class="btn" href="/interviews/">The proper interviews</a></div>
      </div>
      <div class="pic">{pic("bl-hero", "(max-width: 800px) 100vw, 47vw")}</div>
    </section>

{CTA}'''
def node(f):
    n = {"@type": "VideoObject", "@id": f"{U}#{f['key']}-video", "name": f"{f['name']}, a short film by Zac Crush", "description": f["desc"], "thumbnailUrl": f"{SITE}/assets/video/{f['key']}.jpg", "contentUrl": f"{SITE}/assets/video/{f['key']}.mp4", "url": f"{U}#{f['key']}",
         "uploadDate": f["date"] + "T00:00:00+07:00", "datePublished": f["date"], "duration": iso(f["secs"]), "inLanguage": "en", "genre": f.get("genre", ["Documentary", "Comedy"]), "director": Z, "author": Z, "actor": Z, "isFamilyFriendly": not f.get("swears")}
    return n
vids = [node(f) for f in FILMS]
page = {"@type": "CollectionPage", "@id": U + "#page", "url": U, "name": TITLE, "headline": "Films", "description": DESC, "inLanguage": "en", "isPartOf": {"@id": website["@id"]}, "author": Z, "about": Z, "breadcrumb": {"@id": U + "#breadcrumb"}, "datePublished": min(f["date"] for f in FILMS), "dateModified": FILMS[0]["date"], "video": [{"@id": v["@id"]} for v in vids]}
SCRIPT = '''    // A film loads when someone presses play. Captions are off until they're switched on in the player.
    (function () {
      function play(box) {
        var b = box.querySelector('.facade'), d = b.dataset, v = document.createElement('video'), k = document.createElement('track');
        v.controls = v.playsInline = true; v.setAttribute('playsinline', ''); v.setAttribute('aria-label', d.title); v.src = (d.tall && matchMedia('__PHONE__').matches) ? d.tall : d.src;
        k.kind = 'captions'; k.srclang = 'en'; k.label = 'English'; k.src = d.captionsSrc; v.appendChild(k);
        v.addEventListener('play', function () { document.querySelectorAll('.film-room video').forEach(function (o) { if (o !== v) o.pause(); }); });
        b.replaceWith(v); v.focus({ preventScroll: true }); var p = v.play(); if (p) p.catch(function () {});
      }
      document.querySelectorAll('.film-room .screen').forEach(function (box) { box.querySelector('.facade').addEventListener('click', function () { play(box); }); });
    })();'''
render("films/index.html", U, TITLE, DESC, "video.other", OG, "5,000 Years, a short film by Zac Crush: Zac ties his belt before his match with Cory Ou at the first Saigon Superfights", [person, website, page, *vids, *press, crumbs([("Zac Crush", SITE + "/"), ("Films", U)])], main, SCRIPT.replace('__PHONE__', PHONE), "a-blue")
print("built Films:", len(FILMS))
