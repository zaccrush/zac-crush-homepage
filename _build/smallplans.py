"""Builds /small-plans/: Zac's comic films in the style of One Take. A tiny plan, told like a war film (he asked for a series on its own page on Dec 31, 2026).

Zac has not watched them yet, so the page is unlisted: no menu, no links, no sitemap (nav.UNLISTED), noindex here and in _headers.
To list it once he says yes: take it out of nav.UNLISTED, drop the noindex line below and the two rules in _headers, and link it from /films/.
Files: assets/video/KEY.mp4, KEY-small.mp4 (phones), KEY.vtt, KEY.jpg (the still before it plays). The look of the page is the <style> below, prefix sp-.
"""
import hashlib, sys
from shell import DATA, PLAY, ROOT, SITE, crumbs, e_, person, press, render, tc, website
sys.path.insert(0, str(DATA))
from small_plans import FILMS

OUT, U, nl = "small-plans/index.html", f"{SITE}/small-plans/", "\n"
TITLE = "Small Plans | Funny True Films by Zac Crush"
DESC = "Short, true films by Zac Crush. Each one starts with a small plan: pass guard, walk to a lake, put on a fight night. None of them go to plan."
def fresh(path):
    f = ROOT / path.lstrip("/"); return path + ("?v=" + hashlib.sha1(f.read_bytes()).hexdigest()[:8] if f.exists() else "")
def film(f, k):
    v = f"/assets/video/{f['key']}"; w, h = f.get("wh") or ((1080, 1920) if f.get("tall") else (1600, 900)); ar = f' style="--ar:{w / h}"' if f.get("wh") else ""
    meta = [tc(f["secs"]), f["where"]] + (["Cuss words beeped"] if f.get("swears") else [])
    return f'''    <section class="t-deep film-room{" sp-tall" if f.get("tall") else ""}" id="{f['key']}" aria-labelledby="h-{f['key']}">
      <div class="wrap">
        <div class="screen talk"{ar}><button class="facade" type="button" data-src="{fresh(v + '.mp4')}" data-small="{fresh(v + '-small.mp4')}" data-captions-src="{fresh(v + '.vtt')}" data-title="{e_(f['name'])}, a short film by Zac Crush" aria-label="Play {e_(f['name'])}"><img src="{fresh(v + '.jpg')}" alt="{e_(f['alt'])}" width="{w}" height="{h}"{' fetchpriority="high"' if not k else ' loading="lazy" decoding="async"'}>{PLAY}</button></div>
        <div class="billing">
          <h2 id="h-{f['key']}">{e_(f['name'])}</h2>
          <div><p class="lede">{e_(f['line'])}</p><div class="meta">{"".join(f"<span>{e_(m)}</span>" for m in meta)}</div></div>
        </div>
      </div>
    </section>'''
main = f'''    <section class="t-deep film-top" aria-labelledby="h-plans">
      <div class="wrap">
        <div class="head-row">
          <h1 id="h-plans">Small Plans</h1>
          <p>Every film starts with a small plan. Everything after that really happened, except in Bad Traffic, where I made the whole thing up.</p>
        </div>
      </div>
    </section>

{(nl + nl).join(film(f, k) for k, f in enumerate(FILMS))}'''
page = {"@type": "CollectionPage", "@id": U + "#page", "url": U, "name": TITLE, "headline": "Small Plans", "description": DESC, "inLanguage": "en", "isPartOf": {"@id": website["@id"]}, "author": {"@id": person["@id"]}, "breadcrumb": {"@id": U + "#breadcrumb"}}
STYLE = '''  <meta name="robots" content="noindex, nofollow">
  <style>
    .film-room .facade > img { width: 100%; height: 100%; object-fit: cover; }
    .sp-tall .wrap { display: grid; grid-template-columns: auto minmax(0, 1fr); gap: clamp(28px, 5vw, 96px); align-items: end; }
    .sp-tall .screen { aspect-ratio: var(--ar, 9 / 16); height: min(84svh, 900px); width: auto; margin-inline: 0; }
    .sp-tall .billing { grid-template-columns: minmax(0, 1fr); margin-top: 0; }
    main > .film-room:last-child { padding-bottom: clamp(64px, 8vw, 140px); }
    @media (max-width: 800px) {
      .sp-tall .wrap { grid-template-columns: minmax(0, 1fr); gap: 0; }
      .sp-tall .screen { height: auto; width: min(100%, calc(84svh * var(--ar, 9 / 16))); margin-inline: auto; }
      .sp-tall .billing { margin-top: 26px; }
    }
  </style>
'''
SCRIPT = '''    // A film loads when someone presses play, and only one is open at a time: a browser stops loading after six open videos.
    // The one before goes back to its picture and remembers its place. Captions are off until they're switched on in the player.
    (function () {
      var open = null;
      function shut() {
        if (!open) return;
        var v = open.video, b = open.button; open = null;
        b.dataset.at = v.ended ? 0 : v.currentTime; v.pause(); v.replaceWith(b); v.removeAttribute('src'); v.load();
      }
      document.querySelectorAll('.film-room .facade').forEach(function (b) {
        b.addEventListener('click', function () {
          shut();
          var d = b.dataset, v = document.createElement('video'), k = document.createElement('track'), at = +d.at || 0;
          v.controls = v.playsInline = true; v.setAttribute('playsinline', ''); v.setAttribute('aria-label', d.title);
          v.src = matchMedia('(max-width: 800px), (max-height: 500px)').matches ? d.small : d.src;
          k.kind = 'captions'; k.srclang = 'en'; k.label = 'English'; k.src = d.captionsSrc; v.appendChild(k);
          if (at) v.addEventListener('loadedmetadata', function () { v.currentTime = at; }, { once: true });
          b.replaceWith(v); open = { video: v, button: b }; v.focus({ preventScroll: true }); var p = v.play(); if (p) p.catch(function () {});
        });
      });
    })();'''
render(OUT, U, TITLE, DESC, "website", f"{SITE}/assets/og/films.jpg", "Zac Crush ties his belt before a match", [person, website, page, *press, crumbs([("Zac Crush", SITE + "/"), ("Small Plans", U)])], main, SCRIPT, "a-blue")
p = ROOT / OUT; p.write_text(p.read_text().replace("</head>", STYLE + "</head>", 1))
print("built Small Plans:", len(FILMS), "(unlisted)")
