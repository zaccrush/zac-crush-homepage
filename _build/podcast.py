"""Builds /vietnam-grappling-podcast/ (hub with all 54 episodes) and one page per episode in data/podcast/full.py."""
import json, sys
import shell as B

sys.path.insert(0, str(B.DATA / "podcast"))
from full import FULL
from listing import ALL
e_, tc, iso, day, mins, Z = B.e_, B.tc, B.iso, B.day, B.mins, B.Z
BASE = "https://zaccrush.com/vietnam-grappling-podcast/"; HUB = "/vietnam-grappling-podcast/"
W = B.W; SERIES = {"@id": W + "#vietnam-grappling-podcast"}; TODAY = "2026-12-22"
PL = "https://www.youtube.com/playlist?list=PLAiMPJ7S0_cIP2j2vo8X9JwxZNp6Zu6QK"; SPOT = "https://open.spotify.com/show/0ZoDCNsaqzHQCTpnQiKMo2"
CH = "https://www.youtube.com/@vietnam-grappling-podcast"
YT = {x["n"]: x for x in json.loads((B.DATA / "podcast/episodes.json").read_text())}
assert sorted(YT) == sorted(ALL) == list(range(1, 55))
NOMAX = {2, 33, 53}
for e in FULL: e["id"], e["secs"] = YT[e["n"]]["id"], YT[e["n"]]["secs"]
PAGE = {e["n"]: e for e in FULL}
def yt(i, t=None): return f"https://www.youtube.com/watch?v={i}" + (f"&t={t}s" if t else "")
def url(e): return BASE + e["slug"] + "/"
def thumb(n): return f"https://i.ytimg.com/vi/{YT[n]['id']}/{'sddefault' if n in NOMAX else 'maxresdefault'}.jpg"
def ts(e, t): return "" if t is None else f' <a class="ts" href="{e_(yt(e["id"], t))}" data-t="{t}" target="_blank" rel="noopener" aria-label="Play from {tc(t)}">{tc(t)}</a>'

series = {"@type": "PodcastSeries", "@id": SERIES["@id"], "name": "Vietnam Grappling Podcast", "alternateName": ["The Saigon Saga Podcast", "The Saigon Saga"], "url": BASE,
    "description": "Vietnam's grappling podcast, founded and hosted by Zac Crush: 54 episodes with the grapplers, coaches and gym owners of Vietnam and Southeast Asia. First released as The Saigon Saga Podcast.",
    "creator": Z, "actor": Z, "inLanguage": "en", "startDate": "2024", "endDate": "2025", "numberOfEpisodes": 54, "sameAs": [CH, PL, SPOT],
    "about": ["Grappling", "Brazilian jiu-jitsu", "Martial arts in Vietnam"]}

for i, e in enumerate(FULL):
    U, n = url(e), e["n"]; ch = e.get("chapters", [])
    og = f"https://zaccrush.com/assets/og/vietnam-grappling-podcast-{n:02d}.jpg"
    full = f"Vietnam Grappling Podcast Ep. {n}: {ALL[n][0]}"
    gs = []
    for k, x in enumerate(e["guests"], 1):
        g = {"@type": "Person", "@id": U + ("#guest" if len(e["guests"]) == 1 else f"#guest-{k}"), "name": x["name"], "description": x["job"]}
        if x.get("alt"): g["alternateName"] = x["alt"]
        if x["same"]: g["sameAs"] = x["same"]
        gs.append(g)
    refs = [{"@id": g["@id"]} for g in gs]
    ep = {"@type": "PodcastEpisode", "@id": U + "#episode", "name": full, "episodeNumber": n, "url": U, "sameAs": [yt(e["id"])] + ([e["spotify"]] if e["spotify"] else []), "datePublished": e["date"],
          "duration": iso(e["secs"]), "description": e["desc"], "image": thumb(n), "inLanguage": "en", "partOfSeries": SERIES, "actor": [Z, *refs]}
    if refs: ep["about"] = refs
    nodes = [{"@type": "WebPage", "@id": U + "#page", "url": U, "name": e["title"], "description": e["desc"], "inLanguage": "en", "isPartOf": {"@id": "https://zaccrush.com/#website"},
              "datePublished": TODAY, "dateModified": TODAY, "author": Z, "mainEntity": {"@id": U + "#episode"}, "breadcrumb": {"@id": U + "#breadcrumb"}, "primaryImageOfPage": og,
              "hasPart": {"@id": U + "#answers"}, "speakable": {"@type": "SpeakableSpecification", "cssSelector": ["#h-ep", ".ep-hero .lede"]}},
             B.crumbs([("Zac Crush", "https://zaccrush.com/"), ("Work", W), ("Vietnam Grappling Podcast", BASE), (f"Ep. {n}: {e['short']}", U)]), ep]
    if e["yt_date"]:      # only when the YouTube date is confirmed
        ep["video"] = {"@id": U + "#video"}
        v = {"@type": "VideoObject", "@id": U + "#video", "name": full, "description": e["desc"], "thumbnailUrl": thumb(n), "uploadDate": e["yt_date"] + "T00:00:00+07:00", "duration": iso(e["secs"]),
             "embedUrl": f"https://www.youtube.com/embed/{e['id']}", "url": yt(e["id"]), "inLanguage": "en", "actor": [Z, *refs], "mainEntityOfPage": {"@id": U + "#page"}}
        if ch: v["hasPart"] = [{"@type": "Clip", "name": t, "startOffset": s, "endOffset": (ch[k + 1][0] if k + 1 < len(ch) else e["secs"]), "url": f"{U}?t={s}"} for k, (s, t) in enumerate(ch)]
        nodes.append(v)
    nodes += [B.faq(U, e["qa"]), *gs, series, B.person, B.website, *B.press]
    m = [f'''    <section class="page-hero ep-hero" aria-labelledby="h-ep">
      <div class="wrap">
        <div>
          <nav class="crumbs mono" aria-label="Breadcrumb"><a href="/work/">Work</a><span aria-hidden="true">/</span><a href="{HUB}">Vietnam Grappling Podcast</a><span aria-hidden="true">/</span><span class="gold" aria-current="page">Ep. {n}</span></nav>
          <h1 id="h-ep">{e['h1']}</h1>
          <p class="lede">{e_(e['dek'])}</p>
          <div class="meta mono"><span>Vietnam Grappling Podcast</span><span>Hosted by Zac Crush</span><span><time datetime="{e['date']}">{day(e['date'], True)}</time></span><span>{mins(e['secs'])} min</span></div>
        </div>
        <div class="screen vf" id="player" data-id="{e['id']}" data-start="0" data-title="{e_(full)}">
          <button class="facade" type="button" aria-label="Play: {e_(full)}">
            <img src="{thumb(n)}" alt="Episode {n} artwork: {e_(e['short'])}, on the Vietnam Grappling Podcast" width="1280" height="720" fetchpriority="high">
            {B.PLAY}
          </button>
          <span class="corners" aria-hidden="true"></span>
        </div>
      </div>
    </section>

    <section aria-labelledby="h-about">
      <div class="wrap two">
        <div class="prose">
          <h2 id="h-about">About the episode</h2>
''' + "\n".join(f"          <p>{e_(p)}</p>" for p in e["intro"]) + '''
        </div>
        <dl class="facts mono">
''' + "\n".join(f"          <div><dt>{e_(a)}</dt><dd>{e_(b)}</dd></div>" for a, b in e["facts"]) + f'''
          <div><dt>Released</dt><dd>{day(e['date'])}, as The Saigon Saga Podcast</dd></div>
        </dl>
      </div>
    </section>''']
    if ch: m.append('''    <section aria-labelledby="h-ch">
      <div class="wrap">
        <div class="kicker mono"><span class="gold">Chapters</span><span class="hide-sm">Tap a time to play it here</span></div>
        <h2 id="h-ch">Jump to a moment</h2>
        <ol class="chapters">
''' + "\n".join(f'          <li><a href="{e_(yt(e["id"], s))}" data-t="{s}" target="_blank" rel="noopener"><span class="ts">{tc(s)}</span><span>{e_(t)}</span></a></li>' for s, t in ch) + '''
        </ol>
      </div>
    </section>''')
    pull = f'''
          <figure class="pull"><blockquote>“{e_(e['quote'][0])}”</blockquote><figcaption>{e_(e['quote'][1])}</figcaption></figure>''' if e["quote"] else ""
    m.append('''    <section aria-labelledby="h-why">
      <div class="wrap two">
        <div>
          <h2 id="h-why">Why it matters</h2>
          <div class="prose">
''' + "\n".join(f"            <p>{e_(p)}</p>" for p in e["why"]) + f'''
          </div>{pull}
          <div class="btns mono" style="margin-top:30px"><a class="btn" href="{e['more'][0]}">{e_(e['more'][1])}</a></div>
        </div>
        <ul class="ideas">
''' + "\n".join(f'          <li><h3>{e_(a)}</h3><p>{e_(b)}{ts(e, s)}</p></li>' for a, b, s in e["ideas"]) + '''
        </ul>
      </div>
    </section>''')
    m.append('''    <section id="answers" aria-labelledby="h-qa">
      <div class="wrap">
        <h2 id="h-qa">Quick answers</h2>
        <div class="answers">
''' + "\n".join(f'          <div><h3>{e_(q[0])}</h3><p>{e_(q[1])}{ts(e, q[2]) if len(q) > 2 else ""}</p></div>' for q in e["qa"]) + '''
        </div>
        <p class="note">Written from the show notes published with the episode, not from a full transcript. Tell Zac if something needs fixing.</p>
      </div>
    </section>''')
    prev, nxt = (FULL[i - 1] if i else None), (FULL[i + 1] if i + 1 < len(FULL) else None)
    pn = (f'<a class="pv" href="{HUB}{prev["slug"]}/"><span class="dir mono">← Ep. {prev["n"]}</span><b>{e_(prev["short"])}</b></a>' if prev else "") + \
         (f'<a class="nx" href="{HUB}{nxt["slug"]}/"><span class="dir mono">Ep. {nxt["n"]} →</span><b>{e_(nxt["short"])}</b></a>' if nxt else "")
    srcs = [("Watch on YouTube", yt(e["id"]))] + ([("Listen on Spotify", e["spotify"])] if e["spotify"] else [])
    m.append('''    <section aria-labelledby="h-src">
      <div class="wrap">
        <h2 id="h-src">Watch, listen, keep going</h2>
        <ul class="srcs">
''' + "\n".join(f'          <li><a href="{e_(u)}" target="_blank" rel="noopener">{t} ↗</a></li>' for t, u in srcs) + f'''
        </ul>
        <nav class="pn" aria-label="More episodes">{pn}</nav>
        <div class="btns mono" style="margin-top:22px"><a class="btn" href="{HUB}">All 54 episodes</a></div>
      </div>
    </section>''')
    m.append(B.CTA)
    alt = f"Vietnam Grappling Podcast episode {n}: {ALL[n][0]}, hosted by Zac Crush"
    B.render(f"vietnam-grappling-podcast/{e['slug']}/index.html", U, e["title"], e["desc"], "article", og, alt, nodes, "\n\n".join(m), B.SCRIPT)

# ---------- hub ----------
TITLE = "Vietnam Grappling Podcast: All 54 Episodes | Zac Crush"
DESC = "Watch all 54 episodes of the Vietnam Grappling Podcast, first called The Saigon Saga. Zac Crush talks to the people building jiu-jitsu and grappling in Vietnam."
LEDE = "Zac Crush’s first show, launched in 2024 as The Saigon Saga. He talks to the grapplers, coaches and gym owners building the sport in Vietnam, often with co-host Adam. Every episode plays right here."
QA = [
 ("What is the Vietnam Grappling Podcast?", "A podcast about jiu-jitsu, grappling and combat sports in Vietnam and Southeast Asia. It started in 2024 as The Saigon Saga Podcast and was later renamed."),
 ("Who hosts it?", "Zac Crush, who founded the show. His friend Adam co-hosts many of the episodes."),
 ("How many episodes are there?", "Fifty-four, running from 6 to 91 minutes. That’s about 32 hours in total."),
 ("Is The Saigon Saga the same show?", "Yes. The Saigon Saga was the first name of the Vietnam Grappling Podcast. The same team also created Saigon Superfights."),
 ("Where can I listen?", "All 54 episodes are on this page and on YouTube. Some of the earlier ones are on Spotify too, under The Saigon Saga Podcast."),
 ("Which episode should I start with?", "Ep. 43 explains what the project is about. If you’re moving to Saigon and want to train, try Ep. 46 with Dharma."),
 ("What did the podcast lead to?", "It got Zac noticed by Johnny Tri Nguyen, who brought him into Gods of Martial Arts. There he became its first English commentator and hosted GMA Beyond The Fight."),
]
THEMES = [
 ("New to Saigon’s mats", [(46, "Dharma on how the gyms work together"), (41, "Ross on his first day"), (12, "Kyu Kim on openness"), (42, "Inside ACE Community Gym")]),
 ("Starting later, or starting over", [(19, "Daniel Anderson, from rugby"), (24, "Ridley, from Muay Thai"), (7, "Mirko Horn, MMA at 34"), (8, "Andy Pham’s nine-match debut")]),
 ("Coaching and kids", [(17, "Liam Resnekov on a coach’s one job"), (20, "Alex Jung on teaching children"), (18, "Dung Pham on knowing your students"), (28, "Chelsey Cashwell on getting women started")]),
 ("Beyond Vietnam", [(47, "Four grapplers from Borneo"), (35, "Dennis de Witte on Cambodia"), (29, "ADCC Thailand with No Gi Alex"), (38, "Sighmaan in the Philippines")]),
]
def row(n):
    t, b = ALL[n]; x = YT[n]; p = PAGE.get(n)
    return (f'            <li><a class="row" href="{yt(x["id"])}" target="_blank" rel="noopener" data-ep="{n}" data-id="{x["id"]}"' + (f' data-page="{HUB}{p["slug"]}/"' if p else "") + (' aria-current="true"' if n == START else "") +
            f'><span class="ts">{n}</span><span class="tx"><b>{e_(t)}</b><small>{e_(b)}</small></span><span class="len">{tc(x["secs"])}</span></a></li>')
START = 43
rows = "\n".join(row(n) for n in range(54, 0, -1))
cards = "\n".join(f'''          <a class="epc" href="{HUB}{e['slug']}/">
            <span class="pic"><img src="https://i.ytimg.com/vi/{e['id']}/sddefault.jpg" alt="" width="640" height="360" loading="lazy"><span class="len">{tc(e['secs'])}</span></span>
            <span class="top mono"><span class="gold">Ep. {e['n']}</span><time datetime="{e['date']}">{day(e['date'], True)}</time></span>
            <h3>{e_(e['short'])}</h3>
            <p>{e_(ALL[e['n']][1])}</p>
          </a>''' for e in reversed(FULL))
def tl(n): return f'{HUB}{PAGE[n]["slug"]}/' if n in PAGE else f'{HUB}?ep={n}#episodes'
themes = "\n".join(f'          <div><h3>{e_(t)}</h3><ul>\n' + "\n".join(f'            <li><a href="{tl(n)}"' + ("" if n in PAGE else f' data-go="{n}"') + f'><span class="ts">Ep. {n}</span><span>{e_(x)}</span></a></li>' for n, x in it) + "\n          </ul></div>" for t, it in THEMES)
hours = round(sum(x["secs"] for x in YT.values()) / 3600)
og = "https://zaccrush.com/assets/og/vietnam-grappling-podcast.jpg"
hub = f'''    <section class="page-hero" aria-labelledby="h-hub">
      <div class="wrap">
        <nav class="crumbs mono" aria-label="Breadcrumb"><a href="/work/">Work</a><span aria-hidden="true">/</span><span class="gold" aria-current="page">Vietnam Grappling Podcast</span></nav>
        <h1 id="h-hub">Vietnam Grappling <em>Podcast</em></h1>
        <p class="lede">{e_(LEDE)}</p>
        <div class="meta mono"><span>54 episodes</span><span>{hours} hours</span><span>Since 2024</span><span>Hosted by Zac Crush</span></div>
        <div class="btns mono" style="margin-top:28px"><a class="btn primary" href="#episodes">Watch the episodes</a><a class="btn" href="{SPOT}" target="_blank" rel="noopener">Spotify ↗</a></div>
      </div>
    </section>

    <section id="episodes" aria-labelledby="h-eps">
      <div class="wrap">
        <div class="kicker mono"><span class="gold">All 54 episodes</span><span class="hide-sm">Tap one to play it here</span></div>
        <h2 id="h-eps">Pick an episode</h2>
        <div class="deck">
          <div class="tv">
            <div class="screen vf" id="deck" data-id="{YT[START]['id']}">
              <button class="facade" type="button" aria-label="Play episode {START}: {e_(ALL[START][0])}">
                <img src="{thumb(START)}" alt="" width="1280" height="720">
                {B.PLAY}
              </button>
              <span class="corners" aria-hidden="true"></span>
            </div>
            <div class="now" id="now" aria-live="polite">
              <p class="mono gold">Ep. {START} · start here</p>
              <h3>{e_(ALL[START][0])}</h3>
              <p class="nb">{e_(ALL[START][1])}</p>
              <div class="btns mono"><a class="btn" href="{HUB}{PAGE[START]['slug']}/">Read about it</a></div>
            </div>
          </div>
          <div class="pick">
            <label class="mono" for="find">Find a name, gym or topic</label>
            <input id="find" type="search" autocomplete="off" placeholder="Chelsey, kids, Borneo…">
            <ol class="rows" reversed start="54">
{rows}
            </ol>
            <button class="btn mono more" type="button" hidden>Show all 54 episodes</button>
            <p class="none" hidden>No episode matches that. Try a shorter word.</p>
          </div>
        </div>
      </div>
    </section>

    <section aria-labelledby="h-full">
      <div class="wrap">
        <div class="kicker mono"><span class="gold">Go deeper</span><span class="hide-sm">Notes, chapters and answers</span></div>
        <h2 id="h-full">Episodes with their own page</h2>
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
''' + "\n".join(f"          <div><h3>{e_(q)}</h3><p>{e_(a)}</p></div>" for q, a in QA) + f'''
        </div>
        <div class="btns mono" style="margin-top:30px"><a class="btn" href="/saigon-superfights/">The events: Saigon Superfights</a><a class="btn" href="/beyond-the-fight/">Next show: GMA Beyond The Fight</a><a class="btn" href="{PL}" target="_blank" rel="noopener">Playlist on YouTube ↗</a></div>
      </div>
    </section>

{B.CTA}'''
CSS = '''
    /* ---------- all-episodes deck ---------- */
    .deck { display: grid; grid-template-columns: minmax(0, 7fr) minmax(0, 6fr); gap: clamp(28px, 4vw, 60px); align-items: start; }
    .tv { position: sticky; top: 24px; }
    .now { margin-top: 20px; min-height: 176px; }
    .now p { margin: 0; }
    .now h3 { margin: 8px 0 6px; font-size: clamp(21px, 2vw, 27px); line-height: 1.2; font-weight: 900; text-wrap: balance; }
    .now .nb { color: var(--cream-2); font-size: 16px; line-height: 1.55; }
    .now .btns { margin-top: 16px; }
    .pick label { display: block; margin-bottom: 8px; color: var(--cream-2); }
    .pick input { width: 100%; padding: 13px 14px; border: 1px solid var(--line); border-radius: 0; background: #0b0b0b; color: var(--cream); font: inherit; font-size: 16px; line-height: 1.3; }
    .pick input::placeholder { color: var(--cream-2); opacity: .75; }
    .pick input:focus-visible { outline: 2px solid var(--gold); outline-offset: 1px; }
    .rows { list-style: none; margin: 14px 0 0; padding: 0; max-height: 640px; overflow-y: auto; border-top: 1px solid var(--line); scrollbar-color: rgba(245,240,230,.3) transparent; overscroll-behavior: contain; }
    .row { display: grid; grid-template-columns: 34px minmax(0, 1fr) auto; gap: 12px; align-items: baseline; padding: 13px 12px 13px 10px; border-bottom: 1px solid var(--line); transition: background .15s; }
    .row:hover { background: rgba(245,240,230,.05); }
    .row[aria-current="true"] { background: rgba(229,184,75,.1); }
    .row[aria-current="true"] b { color: var(--gold); }
    .row b { display: block; font-size: 16px; line-height: 1.35; font-weight: 700; }
    .row small { display: block; margin-top: 3px; color: var(--cream-2); font-size: 14px; line-height: 1.45; }
    .row .len { color: var(--cream-2); font: 500 13px/1.4 var(--mono); font-variant-numeric: tabular-nums; }
    .none { color: var(--cream-2); }
    .pick li[hidden] { display: none; }
    @media (min-width: 961px) { .more { display: none; } }
    @media (max-width: 960px) {
      .deck { grid-template-columns: 1fr; gap: 0; }
      .tv { display: contents; }
      .deck .screen { position: sticky; top: 0; z-index: 5; }
      .now { min-height: 0; margin-bottom: 30px; }
      .rows { max-height: none; overflow: visible; }
      .row { padding-left: 0; padding-right: 0; }
      .row[aria-current="true"] { background: none; }
      .rows.short li:nth-child(n+13) { display: none; }
      .more { width: 100%; margin-top: 18px; justify-content: center; }
      .more[hidden] { display: none; }
    }
'''
JS = '''    (function () {
      var deck = document.getElementById('deck'), now = document.getElementById('now'), rows = [].slice.call(document.querySelectorAll('.row'));
      var calm = matchMedia('(prefers-reduced-motion: reduce)').matches;
      function show(n, play) {
        var r = rows.filter(function (x) { return +x.dataset.ep === n; })[0]; if (!r) return;
        var title = r.querySelector('b').textContent;
        rows.forEach(function (x) { if (x === r) x.setAttribute('aria-current', 'true'); else x.removeAttribute('aria-current'); });
        now.querySelector('p').textContent = 'Ep. ' + n + ' · ' + r.querySelector('.len').textContent;
        now.querySelector('h3').textContent = title;
        now.querySelector('.nb').textContent = r.querySelector('small').textContent;
        var a = now.querySelector('.btn');
        a.href = r.dataset.page || r.href; a.textContent = r.dataset.page ? 'Read about it' : 'Open on YouTube ↗';
        if (r.dataset.page) { a.removeAttribute('target'); a.removeAttribute('rel'); } else { a.target = '_blank'; a.rel = 'noopener'; }
        deck.dataset.id = r.dataset.id;
        if (play) return load(title);
        var b = deck.querySelector('.facade'); if (!b) return;
        b.setAttribute('aria-label', 'Play episode ' + n + ': ' + title);
        b.querySelector('img').src = 'https://i.ytimg.com/vi/' + r.dataset.id + '/sddefault.jpg';
      }
      function load(title) {
        var f = document.createElement('iframe');
        f.src = 'https://www.youtube-nocookie.com/embed/' + deck.dataset.id + '?autoplay=1&playsinline=1&rel=0';
        f.title = title || now.querySelector('h3').textContent;
        f.allow = 'accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share; fullscreen';
        f.allowFullscreen = true; f.referrerPolicy = 'strict-origin-when-cross-origin';
        deck.querySelector('iframe, .facade').replaceWith(f);
      }
      deck.querySelector('.facade').addEventListener('click', function () { load(); });
      rows.forEach(function (r) {
        r.addEventListener('click', function (e) {
          if (e.metaKey || e.ctrlKey || e.shiftKey) return;
          e.preventDefault(); show(+r.dataset.ep, true);
          var b = deck.getBoundingClientRect(); if (b.top < 0 || b.bottom > innerHeight) deck.scrollIntoView({ behavior: calm ? 'auto' : 'smooth', block: 'center' });
        });
      });
      document.querySelectorAll('[data-go]').forEach(function (a) {
        a.addEventListener('click', function (e) {
          if (e.metaKey || e.ctrlKey || e.shiftKey) return;
          e.preventDefault(); show(+a.dataset.go, true); document.getElementById('episodes').scrollIntoView({ behavior: calm ? 'auto' : 'smooth' });
        });
      });
      var list = document.querySelector('.rows'), more = document.querySelector('.more');   // phones: 12 rows first
      function open() { list.classList.remove('short'); more.hidden = true; }
      list.classList.add('short'); more.hidden = false; more.addEventListener('click', open);
      var find = document.getElementById('find'), none = document.querySelector('.none');
      function norm(s) { return s.toLowerCase().normalize('NFD').replace(/[\\u0300-\\u036f]/g, '').replace(/đ/g, 'd').replace(/[’']/g, ''); }
      var hay = rows.map(function (r) { return norm('ep ' + r.textContent); });
      find.addEventListener('input', function () {
        open();
        var w = norm(find.value).trim().split(/\\s+/).filter(Boolean), n = 0;
        rows.forEach(function (r, i) { var ok = w.every(function (x) { return hay[i].indexOf(x) > -1; }); r.parentNode.hidden = !ok; if (ok) n++; });
        none.hidden = n > 0;
      });
      var q = parseInt(new URLSearchParams(location.search).get('ep'), 10); if (q) show(q, false);   // shared links: ?ep=35
    })();'''
eps_ld = []
for n in range(1, 55):
    x = {"@type": "PodcastEpisode", "name": f"Vietnam Grappling Podcast Ep. {n}: {ALL[n][0]}", "episodeNumber": n, "url": url(PAGE[n]) if n in PAGE else f"{BASE}?ep={n}", "sameAs": yt(YT[n]["id"]), "duration": iso(YT[n]["secs"]), "description": ALL[n][1]}
    if n in PAGE: x["@id"] = url(PAGE[n]) + "#episode"; x["datePublished"] = PAGE[n]["date"]
    eps_ld.append(x)
nodes = [{"@type": "CollectionPage", "@id": BASE + "#page", "url": BASE, "name": TITLE, "description": DESC, "inLanguage": "en", "isPartOf": {"@id": "https://zaccrush.com/#website"},
    "datePublished": TODAY, "dateModified": TODAY, "author": Z, "about": SERIES, "mainEntity": {"@id": BASE + "#list"}, "breadcrumb": {"@id": BASE + "#breadcrumb"}, "primaryImageOfPage": og},
  B.crumbs([("Zac Crush", "https://zaccrush.com/"), ("Work", W), ("Vietnam Grappling Podcast", BASE)]),
  {"@type": "ItemList", "@id": BASE + "#list", "name": "Vietnam Grappling Podcast episodes with their own page", "numberOfItems": len(FULL), "itemListElement": [{"@type": "ListItem", "position": k, "url": url(e), "name": f"Ep. {e['n']}: {e['short']}"} for k, e in enumerate(FULL, 1)]},
  {**series, "episode": eps_ld}, B.faq(BASE, QA), B.person, B.website, *B.press]
B.render("vietnam-grappling-podcast/index.html", BASE, TITLE, DESC, "website", og, "Vietnam Grappling Podcast: 54 episodes hosted by Zac Crush", nodes, hub, JS, CSS)
print("built", len(FULL), "podcast pages + hub;", hours, "hours")
