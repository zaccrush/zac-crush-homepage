"""Builds /beyond-the-fight/ (hub) and one page per episode from data/beyond/epNN.py."""
import importlib, sys
from shell import *

sys.path.insert(0, str(DATA / "beyond"))
BASE = SITE + "/beyond-the-fight/"; GMA = {"@id": W + "#gma"}; SERIES = {"@id": W + "#gma-beyond-the-fight"}
TODAY = "2026-12-22"
EPS = [importlib.import_module(f.stem).EP for f in sorted((DATA / "beyond").glob("ep*.py"))]
SMALL = {6, 9}   # no 1280px thumbnail on YouTube

def names(e): return " and ".join(g["name"] for g in e["guests"])
def url(e): return BASE + e["slug"] + "/"
def yt(e, t=None): return f"https://www.youtube.com/watch?v={e['id']}" + (f"&t={t}s" if t else "")
def thumb(e): return f"https://i.ytimg.com/vi/{e['id']}/{'sddefault' if e['n'] in SMALL else 'maxresdefault'}.jpg"
def ts(e, t): return f'<a class="ts" href="{e_(yt(e, t))}" data-t="{t}" target="_blank" rel="noopener" aria-label="Play from {tc(t)}">{tc(t)}</a>'

workg = json.loads(re.search(r'<script type="application/ld\+json">\s*(\{.*?\})\s*</script>', (ROOT / "work/index.html").read_text(), re.S).group(1))["@graph"]
gma = next(n for n in workg if n.get("@id") == GMA["@id"])
series = {"@type": "PodcastSeries", "@id": SERIES["@id"], "name": "GMA Beyond The Fight", "alternateName": ["Beyond The Fight", "GMA Beyond The Fight Podcast"],
    "url": BASE, "description": "Gods of Martial Arts podcast hosted by Zac Crush: 13 interviews with fighters, coaches and promoters from across Southeast Asia.",
    "actor": Z, "publisher": GMA, "inLanguage": "en", "startDate": EPS[0]["date"], "endDate": EPS[-1]["date"], "numberOfEpisodes": len(EPS),
    "sameAs": "https://www.youtube.com/@godsofmartialarts", "about": ["Mixed martial arts", "Martial arts in Southeast Asia"]}

for i, e in enumerate(EPS):
    U, locked, start = url(e), e.get("locked"), (e["chapters"][0][0] if e["chapters"] else 0)
    og = f"https://zaccrush.com/assets/og/beyond-the-fight-{e['n']:02d}.jpg"
    full = f"GMA Beyond The Fight Ep. {e['n']}: {e['official']}"
    # ---------- structured data ----------
    gs = []
    for k, x in enumerate(e["guests"], 1):
        n = {"@type": "Person", "@id": U + ("#guest" if len(e["guests"]) == 1 else f"#guest-{k}"), "name": x["name"], "description": x["job"]}
        if x.get("alt"): n["alternateName"] = x["alt"]
        if x["same"]: n["sameAs"] = x["same"]
        gs.append(n)
    grefs = [{"@id": n["@id"]} for n in gs]
    ep = {"@type": "PodcastEpisode", "@id": U + "#episode", "name": full, "episodeNumber": e["n"], "url": U, "sameAs": yt(e), "datePublished": e["date"],
          "duration": iso(e["secs"]), "description": e["desc"], "image": thumb(e), "inLanguage": "en", "partOfSeries": SERIES, "actor": [Z, *grefs], "about": grefs, "publisher": GMA}
    nodes = [{"@type": "WebPage", "@id": U + "#page", "url": U, "name": e["title"], "description": e["desc"], "inLanguage": "en", "isPartOf": {"@id": "https://zaccrush.com/#website"},
              "datePublished": TODAY, "dateModified": TODAY, "author": Z, "about": grefs, "mainEntity": {"@id": U + "#episode"}, "breadcrumb": {"@id": U + "#breadcrumb"}, "primaryImageOfPage": og,
              "hasPart": {"@id": U + "#answers"}, "speakable": {"@type": "SpeakableSpecification", "cssSelector": ["#h-ep", ".ep-hero .lede"]}},
             crumbs([("Zac Crush", "https://zaccrush.com/"), ("Work", W), ("Beyond The Fight", BASE), (f"Ep. {e['n']}: {names(e)}", U)]), ep]
    if not locked:
        ep["video"] = {"@id": U + "#video"}
        ch = e["chapters"]
        nodes.append({"@type": "VideoObject", "@id": U + "#video", "name": full, "description": e["desc"], "thumbnailUrl": thumb(e), "uploadDate": e["date"] + "T00:00:00+07:00",
            "duration": iso(e["secs"]), "embedUrl": f"https://www.youtube.com/embed/{e['id']}", "url": yt(e), "inLanguage": "en", "actor": [Z, *grefs], "publisher": GMA, "mainEntityOfPage": {"@id": U + "#page"},
            "hasPart": [{"@type": "Clip", "name": t, "startOffset": s, "endOffset": (ch[k + 1][0] if k + 1 < len(ch) else e["secs"]), "url": f"{U}?t={s}"} for k, (s, t) in enumerate(ch)]})
    nodes += [faq(U, e["qa"]), *gs, series, gma, person, website, *press]
    # ---------- page ----------
    if locked:
        player = f'''<div class="screen vf" id="player">
          <a class="facade" href="{yt(e)}" target="_blank" rel="noopener" aria-label="Watch Ep. {e['n']} on YouTube, sign-in needed">
            <img src="{thumb(e)}" alt="Episode {e['n']} artwork: {e_(names(e))} with host Zac Crush" width="1280" height="720" fetchpriority="high">
            {PLAY}<span class="tip mono">Watch on YouTube ↗ · sign-in needed</span>
          </a>
          <span class="corners" aria-hidden="true"></span>
        </div>'''
    else:
        player = f'''<div class="screen vf" id="player" data-id="{e['id']}" data-start="{start}" data-title="{e_(full)}">
          <button class="facade" type="button" aria-label="Play: {e_(full)}">
            <img src="{thumb(e)}" alt="Episode {e['n']} artwork: {e_(names(e))} with host Zac Crush" width="1280" height="720" fetchpriority="high">
            {PLAY}
          </button>
          <span class="corners" aria-hidden="true"></span>
        </div>'''
    m = [f'''    <section class="page-hero ep-hero" aria-labelledby="h-ep">
      <div class="wrap">
        <div>
          <nav class="crumbs mono" aria-label="Breadcrumb"><a href="/work/">Work</a><span aria-hidden="true">/</span><a href="/beyond-the-fight/">Beyond The Fight</a><span aria-hidden="true">/</span><span class="gold" aria-current="page">Ep. {e['n']}</span></nav>
          <h1 id="h-ep">{e['h1']}</h1>
          <p class="lede">{e_(e['dek'])}</p>
          <div class="meta mono"><span>GMA Beyond The Fight</span><span>Hosted by Zac Crush</span><span><time datetime="{e['date']}">{day(e['date'], True)}</time></span><span>{mins(e['secs'])} min</span></div>
        </div>
        {player}
      </div>
    </section>

    <section aria-labelledby="h-about">
      <div class="wrap two">
        <div class="prose">
          <h2 id="h-about">About the episode</h2>
''' + "\n".join(f"          <p>{e_(p)}</p>" for p in e["intro"]) + f'''
        </div>
        <dl class="facts mono">
''' + "\n".join(f"          <div><dt>{e_(a)}</dt><dd>{e_(b)}</dd></div>" for a, b in e["facts"]) + f'''
          <div><dt>Streamed</dt><dd>{day(e['date'])}, live on Facebook and YouTube</dd></div>
        </dl>
      </div>
    </section>''']
    if e["chapters"]:
        m.append('''    <section aria-labelledby="h-ch">
      <div class="wrap">
        <div class="kicker mono"><span class="gold">Chapters</span><span class="hide-sm">Tap a time to play it here</span></div>
        <h2 id="h-ch">Jump to a moment</h2>
        <ol class="chapters">
''' + "\n".join(f'          <li><a href="{e_(yt(e, s))}" data-t="{s}" target="_blank" rel="noopener"><span class="ts">{tc(s)}</span><span>{e_(t)}</span></a></li>' for s, t in e["chapters"]) + '''
        </ol>
      </div>
    </section>''')
    why = "\n".join(f"            <p>{e_(p)}</p>" for p in e["why"])
    pull = f'''
          <figure class="pull"><blockquote>“{e_(e['quote'][0])}”</blockquote><figcaption>{e_(e['quote'][1])} {ts(e, e['quote'][2])}</figcaption></figure>''' if e["quote"] else ""
    ideas = ('''
        <ul class="ideas">
''' + "\n".join(f'          <li><h3>{e_(a)}</h3><p>{e_(b)} {ts(e, s)}</p></li>' for a, b, s in e["ideas"]) + "\n        </ul>") if e["ideas"] else ""
    ctx = e["more"][0]
    m.append(f'''    <section aria-labelledby="h-why">
      <div class="wrap{' two' if ideas else ''}">
        <div>
          <h2 id="h-why">Why it matters</h2>
          <div class="prose">
{why}
          </div>{pull}
          <div class="btns mono" style="margin-top:30px"><a class="btn" href="{ctx[0]}">{e_(ctx[1])}</a></div>
        </div>{ideas}
      </div>
    </section>''')
    m.append('''    <section id="answers" aria-labelledby="h-qa">
      <div class="wrap">
        <h2 id="h-qa">Quick answers</h2>
        <div class="answers">
''' + "\n".join(f'          <div><h3>{e_(q)}</h3><p>{e_(a)}{(" " + ts(e, s)) if s is not None else ""}</p></div>' for q, a, s in e["qa"]) + ('''
        </div>
        <p class="note">Written from YouTube’s automatic transcript of the episode and checked against outside sources where we could. Quotes are lightly cleaned up. Tell Zac if something needs fixing.</p>
      </div>
    </section>''' if not locked else '''
        </div>
      </div>
    </section>'''))
    prev, nxt = (EPS[i - 1] if i else None), (EPS[i + 1] if i + 1 < len(EPS) else None)
    pn = (f'<a class="pv" href="/beyond-the-fight/{prev["slug"]}/"><span class="dir mono">← Ep. {prev["n"]}</span><b>{e_(names(prev))}</b></a>' if prev else "") + \
         (f'<a class="nx" href="/beyond-the-fight/{nxt["slug"]}/"><span class="dir mono">Ep. {nxt["n"]} →</span><b>{e_(names(nxt))}</b></a>' if nxt else "")
    srcs = [(f"{full}, on YouTube", yt(e))] + e["sources"]
    m.append(f'''    <section aria-labelledby="h-src">
      <div class="wrap">
        <h2 id="h-src">Sources and more episodes</h2>
        <ul class="srcs">
''' + "\n".join(f'          <li><a href="{e_(u)}" target="_blank" rel="noopener">{e_(t)} ↗</a></li>' for t, u in srcs) + f'''
        </ul>
        <nav class="pn" aria-label="More episodes">{pn}</nav>
        <div class="btns mono" style="margin-top:22px"><a class="btn" href="/beyond-the-fight/">All {len(EPS)} episodes</a></div>
      </div>
    </section>''')
    m.append(CTA)
    render(f"beyond-the-fight/{e['slug']}/index.html", U, e["title"], e["desc"], "article", og, f"GMA Beyond The Fight episode {e['n']} with {names(e)}, hosted by Zac Crush", nodes, "\n\n".join(m), "" if locked else SCRIPT)

# ---------- hub ----------
from hub import *
total = sum(e["secs"] for e in EPS)
cards = "\n".join(f'''          <a class="epc" href="/beyond-the-fight/{e['slug']}/">
            <span class="pic"><img src="https://i.ytimg.com/vi/{e['id']}/sddefault.jpg" alt="" width="640" height="360" loading="{'eager' if k < 3 else 'lazy'}"><span class="len">{tc(e['secs'])}</span></span>
            <span class="top mono"><span class="gold">Ep. {e['n']}</span><time datetime="{e['date']}">{day(e['date'], True)}</time></span>
            <h3>{e_(names(e))}</h3>
            <p>{e_(BLURB[e['n']])}</p>
          </a>''' for k, e in enumerate(reversed(EPS)))
byn = {e["n"]: e for e in EPS}
themes = "\n".join(f'''          <div><h3>{e_(t)}</h3><ul>
''' + "\n".join(f'            <li><a href="/beyond-the-fight/{byn[n]["slug"]}/"><span class="ts">Ep. {n}</span><span>{e_(x)}</span></a></li>' for n, x in items) + "\n          </ul></div>" for t, items in THEMES)
og = "https://zaccrush.com/assets/og/beyond-the-fight.jpg"
hub_nodes = [{"@type": "CollectionPage", "@id": BASE + "#page", "url": BASE, "name": HUB_TITLE, "description": HUB_DESC, "inLanguage": "en", "isPartOf": {"@id": "https://zaccrush.com/#website"},
    "datePublished": TODAY, "dateModified": TODAY, "author": Z, "about": SERIES, "mainEntity": {"@id": BASE + "#list"}, "breadcrumb": {"@id": BASE + "#breadcrumb"}, "primaryImageOfPage": og},
  crumbs([("Zac Crush", "https://zaccrush.com/"), ("Work", W), ("Beyond The Fight", BASE)]),
  {"@type": "ItemList", "@id": BASE + "#list", "name": "GMA Beyond The Fight episodes", "numberOfItems": len(EPS), "itemListElement": [{"@type": "ListItem", "position": e["n"], "url": url(e), "name": f"Ep. {e['n']}: {names(e)}"} for e in EPS]},
  {**series, "episode": [{"@type": "PodcastEpisode", "@id": url(e) + "#episode", "name": f"GMA Beyond The Fight Ep. {e['n']}: {e['official']}", "episodeNumber": e["n"], "url": url(e), "datePublished": e["date"]} for e in EPS]},
  faq(BASE, HUB_QA), gma, person, website, *press]
hub = f'''    <section class="page-hero" aria-labelledby="h-hub">
      <div class="wrap">
        <nav class="crumbs mono" aria-label="Breadcrumb"><a href="/work/">Work</a><span aria-hidden="true">/</span><span class="gold" aria-current="page">Beyond The Fight</span></nav>
        <h1 id="h-hub">GMA Beyond <em>The Fight</em></h1>
        <p class="lede">{e_(HUB_LEDE)}</p>
        <div class="meta mono"><span>{len(EPS)} episodes</span><span>{total // 3600} hours</span><span>March to August 2025</span><span>Hosted by Zac Crush</span></div>
        <div class="btns mono" style="margin-top:28px"><a class="btn primary" href="/beyond-the-fight/sov-men/">Start with Ep. 7: Sov Men</a><a class="btn" href="#episodes">All episodes</a></div>
      </div>
    </section>

    <section id="episodes" aria-labelledby="h-eps">
      <div class="wrap">
        <div class="kicker mono"><span class="gold">Episodes</span><span class="hide-sm">Newest first</span></div>
        <h2 id="h-eps">Pick a conversation</h2>
        <div class="eps-grid">
{cards}
        </div>
      </div>
    </section>

    <section aria-labelledby="h-th">
      <div class="wrap">
        <h2 id="h-th">Find your topic</h2>
        <div class="themes">
{themes}
        </div>
      </div>
    </section>

    <section id="answers" aria-labelledby="h-qa">
      <div class="wrap">
        <h2 id="h-qa">About the show</h2>
        <div class="answers">
''' + "\n".join(f"          <div><h3>{e_(q)}</h3><p>{e_(a)}</p></div>" for q, a in HUB_QA) + f'''
        </div>
      </div>
    </section>

{CTA}'''
render("beyond-the-fight/index.html", BASE, HUB_TITLE, HUB_DESC, "website", og, "GMA Beyond The Fight: 13 episodes hosted by Zac Crush", hub_nodes, hub)

print("built", len(EPS), "episodes + hub")
