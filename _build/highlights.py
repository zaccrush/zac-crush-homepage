"""Builds /highlights/: Zac's competition highlights (he asked for the page on Dec 25, 2026, and for the film to be cinematic).

The film (third cut, Dec 26, 2026: the second cut's story in four parts, with a darker score, whole sentences and smoother motion) is in two cuts, wide and tall; a phone held upright gets the tall one. Under it: the moves as silent loops, the medals with dates, podium photos,
a line from each broadcast, and the eleven full matches from data/matches.py. Everything on the page is in data/highlights_data.py.
Captions are there but off until someone wants them, because Zac likes a clean picture.
"""
import hashlib, sys
from shell import CTA, DATA, IMAGES, PLAY, ROOT, SITE, W, Z, crumbs, day, e_, faq, iso, person, pic, press, render, tc, website
sys.path.insert(0, str(DATA))
from highlights_data import MEDALS, MOVES, PODIUM, QA, REEL, SAID
from matches import MATCHES, tape_items, title as mtitle

U, nl = f"{SITE}/highlights/", "\n"
WORDS = {8: "Eight", 9: "Nine", 10: "Ten", 11: "Eleven", 12: "Twelve"}
def count(n): return WORDS.get(n, str(n))
TITLE = "Zac Crush Highlights | Takedowns, Submissions & Medals"
DESC = "Zac Crush’s competition highlights: a two-minute film from a Virginia gym in 2003 to today, the moves on a loop, his medals with dates, and eleven full matches."
OG = f"{SITE}/assets/og/highlights.jpg"
V = "/assets/video/"
PHONE = "(max-width: 700px) and (orientation: portrait)"          # who gets the tall cut and the tall poster
def ver(name):
    """?v= from the file itself, so a new cut shows at once."""
    f = ROOT / "assets/video" / name; return f"{V}{name}?v={hashlib.sha1(f.read_bytes()).hexdigest()[:8]}" if f.exists() else V + name
def srcset(name, ext): return ", ".join(f"/assets/img/z/{name}-{w}.{ext} {w}w" for w in IMAGES[name]["widths"])
def poster():
    """One picture, two shapes: the tall poster on a phone held upright, the wide one everywhere else."""
    w, t = IMAGES["hl-reel"], IMAGES["hl-reel-tall"]; out = []
    for ext, kind in (("avif", "image/avif"), ("webp", "image/webp")):
        out.append(f'<source type="{kind}" media="{PHONE}" srcset="{srcset("hl-reel-tall", ext)}" sizes="100vw" width="{t["w"]}" height="{t["h"]}">')
        out.append(f'<source type="{kind}" srcset="{srcset("hl-reel", ext)}" sizes="(min-width: 1500px) 1400px, 100vw" width="{w["w"]}" height="{w["h"]}">')
    return f'<picture>{"".join(out)}<img src="/assets/img/z/hl-reel-1280.webp" alt="{e_(w["alt"])}" width="{w["w"]}" height="{w["h"]}" fetchpriority="high"></picture>'

def move(m):
    return f'''          <li><figure><video muted loop playsinline preload="none" loading="lazy" width="720" height="900" poster="{ver(m["key"] + ".jpg")}" data-src="{ver(m["key"] + ".mp4")}" aria-label="{e_(m["alt"])}"></video>
            <figcaption><b>{e_(m["name"])}</b><span>{e_(m["where"])}</span></figcaption></figure></li>'''
def medal(m):
    year, event, when, what, href = m
    return f'''          <li><b>{year}</b><div><h3><a href="{href}">{e_(event)}</a></h3><p>{e_(when)}</p></div><p class="won">{e_(what)}</p></li>'''
m0 = MATCHES[0]
main = f'''    <section class="t-deep hl-top" aria-labelledby="h-hl">
      <div class="wrap">
        <div class="hl-head">
          <h1 id="h-hl">The wrestler</h1>
          <div>
            <p class="lede">Two minutes, from a high school gym in Virginia in 2003 to the mats of Southeast Asia. The takedowns, one choke in overtime, and two matches with Rafael Raimond that I was honored to take.</p>
            <div class="meta"><span>{tc(REEL["secs"])}</span><span>Sound on</span><span>Every shot is real</span></div>
          </div>
        </div>
        <div class="screen hl-screen" id="reel"><button class="facade" type="button" data-wide="{ver(REEL["key"] + ".mp4")}" data-tall="{ver(REEL["key"] + "-tall.mp4")}" data-captions-src="{ver(REEL["key"] + ".vtt")}" data-title="{e_(REEL["name"])}" aria-label="Play the film">{poster()}{PLAY}</button></div>
        <p class="hl-get">Take it with you: <a href="{ver(REEL["key"] + "-tall.mp4")}" download="zac-crush-highlights-vertical.mp4">the tall cut for phones</a> or <a href="{ver(REEL["key"] + ".mp4")}" download="zac-crush-highlights.mp4">the wide cut</a>. Music: “The Breathing Shadow” by <a href="https://freemusicarchive.org/music/elijah-k/single/the-breathing-shadowmp3/" rel="noopener">Elijah_K</a>, edited to fit, <a href="https://creativecommons.org/licenses/by/4.0/" rel="noopener license">CC BY 4.0</a>.</p>
      </div>
    </section>

    <section class="t-deep hl-moves" id="moves" aria-labelledby="h-moves">
      <div class="wrap">
        <div class="head-row">
          <h2 id="h-moves">Moves I go to.</h2>
          <p>{count(len(MOVES))} of them, on a loop, no sound. I’m a wrestler first, so most of them start on the feet. <a class="lnk" href="/articles/wrestling-takedowns-for-bjj/">Five takedowns to learn first</a></p>
        </div>
        <ul class="hl-loops">
{nl.join(move(m) for m in MOVES)}
        </ul>
      </div>
    </section>

    <section id="record" aria-labelledby="h-record">
      <div class="wrap two">
        <div class="prose">
          <h2 id="h-record">On the record.</h2>
          <p>I wrestled through school and at NCAA Division I level. Everything I do on a mat started there, and <a href="/high-school/">the high school tapes</a> still exist.</p>
          <p>Since 2023 I’ve won 17+ grappling golds across Southeast Asia, and I’ve had more than 250 matches in wrestling, jiu-jitsu, submission wrestling and grappling.</p>
          <p>Four of those golds are here with their dates. The rest go up as I dig out the brackets.</p>
        </div>
        <ol class="hl-medals" aria-label="Medals">
{nl.join(medal(m) for m in MEDALS)}
        </ol>
      </div>
    </section>

    <section class="hl-podium" id="podium" aria-labelledby="h-podium">
      <h2 class="sr-only" id="h-podium">Podiums and raised hands</h2>
      <ul>
{nl.join(f"        <li><figure>{pic(p, '(max-width: 800px) 50vw, 25vw')}<figcaption>{e_(c)}</figcaption></figure></li>" for p, c in PODIUM)}
      </ul>
    </section>

    <section class="t-blue hl-said" id="said" aria-labelledby="h-said">
      <div class="wrap">
        <h2 id="h-said">Said on the broadcast.</h2>
        <ul>
{nl.join(f"          <li><blockquote><p>“{e_(q)}”</p></blockquote><p>{e_(who)}</p></li>" for q, who in SAID)}
        </ul>
      </div>
    </section>

    <section class="t-deep theatre" id="matches" aria-labelledby="h-matches">
      <div class="wrap">
        <div class="work-head">
          <h2 id="h-matches">Whole matches.</h2>
          <p>{count(len(MATCHES))} of them, start to finish. Pick one and it plays here. Not all of them are wins.</p>
        </div>
        <div class="tape">
          <figure class="monitor">
            <div class="screen" id="tape-screen">
              <button class="facade" type="button" data-id="{m0[0]}" data-title="{e_(mtitle(m0))}" aria-label="Play: {e_(mtitle(m0))}">
                <img src="https://i.ytimg.com/vi/{m0[0]}/maxresdefault.jpg" alt="" width="1280" height="720" loading="lazy">
                {PLAY}
              </button>
            </div>
            <figcaption class="hud hud-bottom"><span id="tape-now">{e_(mtitle(m0))}</span><a id="tape-yt" href="https://www.youtube.com/watch?v={m0[0]}" target="_blank" rel="noopener">YouTube</a></figcaption>
          </figure>
          <ol class="tape-list" aria-label="Matches">
{tape_items(MATCHES)}
          </ol>
        </div>
      </div>
    </section>

    <section id="answers" aria-labelledby="h-qa">
      <div class="wrap">
        <h2 id="h-qa">Quick answers</h2>
        <div class="answers">
{nl.join(f"          <div><h3>{e_(q)}</h3><p>{e_(a)}</p></div>" for q, a in QA)}
        </div>
        <p class="note">More of the mat: <a href="/high-school/">high school</a>, <a href="/work/#competitor">the competitor</a>, <a href="/thailand/">Thailand</a>, <a href="/malaysia/">Malaysia</a>, <a href="/indonesia/">Indonesia</a> and <a href="/films/">the short films</a>. Want to learn one? <a href="/techniques/">The techniques</a>.</p>
      </div>
    </section>

{CTA}'''

video = {"@type": "VideoObject", "@id": U + "#film", "name": REEL["name"], "description": REEL["desc"], "thumbnailUrl": f"{SITE}{V}{REEL['key']}.jpg", "contentUrl": f"{SITE}{V}{REEL['key']}.mp4", "url": U + "#reel",
         "uploadDate": REEL["date"] + "T00:00:00+07:00", "datePublished": REEL["date"], "duration": iso(REEL["secs"]), "inLanguage": "en", "genre": ["Sports", "Grappling"], "director": Z, "author": Z, "actor": Z, "isFamilyFriendly": True}
page = {"@type": "CollectionPage", "@id": U + "#page", "url": U, "name": TITLE, "headline": "Zac Crush’s competition highlights", "description": DESC, "inLanguage": "en", "isPartOf": {"@id": website["@id"]}, "author": Z, "about": Z,
        "breadcrumb": {"@id": U + "#breadcrumb"}, "datePublished": REEL["date"], "dateModified": REEL["date"], "primaryImageOfPage": OG, "video": {"@id": video["@id"]}, "hasPart": {"@id": W + "#match-film"}}
SCRIPT = '''    // The film loads when someone presses play. A phone held upright gets the tall cut. Captions are off until they're switched on in the player.
    (function () {
      var box = document.getElementById('reel'), b = box.querySelector('.facade');
      b.addEventListener('click', function () {
        var d = b.dataset, v = document.createElement('video'), k = document.createElement('track');
        v.controls = v.playsInline = true; v.setAttribute('playsinline', ''); v.setAttribute('aria-label', d.title);
        v.src = matchMedia('__PHONE__').matches ? d.tall : d.wide;
        k.kind = 'captions'; k.srclang = 'en'; k.label = 'English'; k.src = d.captionsSrc; v.appendChild(k);
        v.addEventListener('play', function () { document.querySelectorAll('.hl-loops video').forEach(function (o) { o.pause(); o.dataset.held = '1'; }); });
        v.addEventListener('pause', function () { document.querySelectorAll('.hl-loops video').forEach(function (o) { delete o.dataset.held; }); });
        b.replaceWith(v); v.focus({ preventScroll: true }); var p = v.play(); if (p) p.catch(function () {});
      });
    })();
    // The loops play only while they're on screen, and stop for the film. With Reduce Motion or data saver they wait for a tap.
    (function () {
      var all = document.querySelectorAll('.hl-loops video'); if (!all.length) return;
      var calm = matchMedia('(prefers-reduced-motion: reduce)').matches || (navigator.connection && navigator.connection.saveData);
      function load(v) { if (!v.src) v.src = v.dataset.src; }
      if (calm || !('IntersectionObserver' in window)) { all[0].closest('ul').classList.add('calm'); all.forEach(function (v) { v.controls = true; v.addEventListener('play', function () { load(v); }, { once: true }); v.addEventListener('click', function () { load(v); }, { once: true }); }); return; }
      var io = new IntersectionObserver(function (es) { es.forEach(function (e) {
        var v = e.target;
        if (e.isIntersecting && !v.dataset.held) { load(v); var p = v.play(); if (p) p.catch(function () {}); } else v.pause();
      }); }, { rootMargin: '120px 0px', threshold: 0.2 });
      all.forEach(function (v) { io.observe(v); });
    })();
    // Whole matches: a title in the list plays in the screen beside it.
    (function () {
      var screen = document.getElementById('tape-screen');
      function frame(id, title) {
        var f = document.createElement('iframe');
        f.src = 'https://www.youtube-nocookie.com/embed/' + id + '?autoplay=1&playsinline=1&rel=0&enablejsapi=1'; f.title = title; f.allowFullscreen = true; f.referrerPolicy = 'strict-origin-when-cross-origin';
        f.allow = 'accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share; fullscreen'; return f;
      }
      function show(id, title) {
        screen.querySelector('iframe, .facade').replaceWith(frame(id, title));
        document.getElementById('tape-now').textContent = title; document.getElementById('tape-yt').href = 'https://www.youtube.com/watch?v=' + id;
        document.querySelectorAll('.tape-item').forEach(function (x) { x.setAttribute('aria-current', x.dataset.play === id ? 'true' : 'false'); });
        var v = document.querySelector('#reel video'); if (v) v.pause();
      }
      screen.querySelector('.facade').addEventListener('click', function (e) { var d = e.currentTarget.dataset; show(d.id, d.title); });
      document.querySelectorAll('[data-play]').forEach(function (a) { a.addEventListener('click', function (e) {
        if (e.metaKey || e.ctrlKey || e.shiftKey) return;
        e.preventDefault(); show(a.dataset.play, a.dataset.title);
        if (window.innerWidth < 960) screen.scrollIntoView({ behavior: matchMedia('(prefers-reduced-motion: reduce)').matches ? 'auto' : 'smooth', block: 'center' });
      }); });
    })();'''.replace("__PHONE__", PHONE)
render("highlights/index.html", U, TITLE, DESC, "video.other", OG, "Zac Crush stares across the mat before a match at Roll Pro 1, under the words The wrestler",
       [person, website, page, video, faq(U, QA), *press, crumbs([("Zac Crush", SITE + "/"), ("Work", W), ("Highlights", U)])], main, SCRIPT, "a-blue")
print("built Highlights:", len(MOVES), "moves,", len(MEDALS), "medals,", len(MATCHES), "matches")
