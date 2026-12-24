"""Where is Zac today? The band on the homepage (band()) and the archive at /where-is-zac/, every video with its date and place.

Zac asked for it on December 24, 2026: he drops a video in the chat, and it goes on the site. Don't edit data/days.json by hand for a new video; post_day.py does all of it.
"Last seen … days ago" is counted in the visitor's browser, in Vietnam time, so nothing needs a build to stay true.
"""
import itertools, json, sys
from cinema import BOX, JS
from shell import CTA, DATA, PLAY, SITE, Z, crumbs, day, e_, iso, person, pic, press, render, tc, website

U, UP, nl = f"{SITE}/where-is-zac/", "2026-12-24", "\n"
TITLE = "Where Is Zac Today? Every Video by Date | Zac Crush"
DESC = "The latest video from Zac Crush, wherever he is in Southeast Asia, and the archive since 2023: each video with its date and place."
DAYS = sorted(json.loads((DATA / "days.json").read_text()), key=lambda d: d["date"], reverse=True)      # newest first; two on one day stay in file order
seen = {}
for d in DAYS:
    k = seen[d["date"]] = seen.get(d["date"], 0) + 1
    d["key"] = d["date"] + (f"-{k}" if k > 1 else "")
where = lambda d: f"{d['place']}, {d['land']}"
def media(d):
    if d.get("id"): return f'data-id="{d["id"]}"'
    return f'data-src="/assets/video/{d["file"]}.mp4"' + (f' data-captions-src="/assets/video/{d["file"]}.vtt"' if d.get("words") else "")
def stamp(d):
    """An arrival stamp with the day's own date, in the style of the place stamps. The letters shrink so long names fit."""
    fs = min(.185, .92 / (.60 * len(d["place"])))
    return f'''<p class="arrival" style="--fs:{fs:.3f}"><span>{e_(d['land'])}</span><b>{e_(d['place'])}</b><time datetime="{d['date']}">{day(d['date'], True)}</time></p>'''
def band(h="h2", more=True):
    """The newest video, its stamp and its story."""
    d = DAYS[0]; w = "56vw" if d["shape"] == "wide" else "36vw" if d["shape"] == "tall" else "44vw"
    rows = "".join(f'<li><a href="/where-is-zac/#{x["key"]}"><time datetime="{x["date"]}">{day(x["date"], True).rsplit(",", 1)[0]}</time><b>{e_(x["place"])}</b></a></li>' for x in DAYS[1:4])
    go = ('<a class="btn" href="/where-is-zac/">Where I’ve been</a>' if more else '<a class="btn" href="/schedule/">Where I’ll be next</a>')
    link = f' <a class="lnk" href="{d["link"]}">More about it</a>' if d.get("link") else ""
    return f'''    <section class="today t-mist {d['shape'] or 'four-five'}" id="today" aria-labelledby="h-today">
      <div class="top">
        <{h} id="h-today">Where is Zac today?</{h}>
        {stamp(d)}
      </div>
      <div class="pic"><button class="facade" type="button" {media(d)} data-title="Zac Crush in {e_(where(d))}, {day(d['date'])}" aria-label="Play the video from {e_(d['place'])}, {day(d['date'])}">{pic(d["pic"], f"(max-width: 800px) 100vw, {w}", "", "" if more else "eager")}{PLAY}</button></div>
      <div class="tale">
        <p class="ago" data-seen="{d['date']}">Last seen here on {day(d['date'])}.</p>
        <p>{e_(d['line'])}{link}</p>
        <div class="btns"><button class="btn primary" type="button" data-plays="today">Play the video</button>{go}</div>{f"""
        <div class="before"><h3>Before that</h3><ol>{rows}</ol></div>""" if more else ""}
      </div>
    </section>'''
AGO = '''    // Where is Zac today: how long ago that was, counted in Vietnam time.
    document.querySelectorAll('[data-seen]').forEach(function (p) {
      var n = Math.round((Date.parse(new Date(Date.now() + 7 * 36e5).toISOString().slice(0, 10)) - Date.parse(p.dataset.seen)) / 864e5);
      p.textContent = n < 1 ? 'Right here.' : n === 1 ? 'Here, as of yesterday.' : 'Last seen here ' + n + ' days ago. ' + (n < 8 ? 'I’ve probably moved.' : 'I’m probably fine.');
    });'''
# the homepage has its own player script; this is the one for the archive
PLAYS = '''    (function () {
      var hole = document.querySelector('.today .pic');
      function go() {
        var b = hole.querySelector('.facade'), v = hole.querySelector('video'), d, f; if (!b) { if (v) v.play(); return; }
        d = b.dataset; f = document.createElement(d.src ? 'video' : 'iframe');
        if (d.src) {
          f.controls = f.playsInline = f.autoplay = true; f.setAttribute('playsinline', ''); f.setAttribute('aria-label', d.title); f.src = d.src;
          if (d.captionsSrc) { var t = document.createElement('track'); t.kind = 'captions'; t.srclang = 'en'; t.label = 'English'; t.src = d.captionsSrc; f.appendChild(t); }
        } else { f.src = 'https://www.youtube-nocookie.com/embed/' + d.id + '?autoplay=1&playsinline=1&rel=0'; f.title = d.title; f.allow = 'autoplay; encrypted-media; picture-in-picture; web-share; fullscreen'; f.allowFullscreen = true; f.referrerPolicy = 'strict-origin-when-cross-origin'; }
        b.replaceWith(f); f.focus();
      }
      hole.querySelector('.facade').addEventListener('click', go);
      document.querySelector('[data-plays]').addEventListener('click', function () { var r = hole.getBoundingClientRect(); if (r.top < 0 || r.bottom > innerHeight) hole.scrollIntoView({ block: 'center' }); go(); });
      document.querySelectorAll('.reels').forEach(function (l) { l.addEventListener('click', function () { var v = hole.querySelector('video'); if (v) v.pause(); }); });
    })();'''

def card(d):
    more = f'<a class="lnk whole" href="{d["link"]}">More about it</a>' if d.get("link") else ""
    shape = {"tall": "data-tall", "wide": "data-wide"}.get(d["shape"], "")
    length = f"<span>{tc(d['secs'])}</span>" if d.get("secs") else ""
    return f'''        <li id="{d['key']}"><button type="button" {media(d)} {shape} data-title="Zac Crush in {e_(where(d))}, {day(d['date'])}"><span class="pic">{pic(d["pic"], "(max-width: 680px) 50vw, (max-width: 1100px) 33vw, 25vw", alt="")}{PLAY}</span><time datetime="{d['date']}">{day(d['date'], True).rsplit(",", 1)[0]}</time><b>{e_(where(d))}</b><span class="line">{e_(d['line'])}</span><span class="when">{length}</span></button>{more}</li>'''
def group(id_, h, rows):
    return f'''    <section class="fresh log" id="{id_}" aria-labelledby="h-{id_}">
      <div class="wrap"><h2 id="h-{id_}">{h}</h2></div>
      <ul class="reels four days">
{nl.join(card(d) for d in rows)}
      </ul>
    </section>'''
months, parts, jump = "January February March April May June July August September October November December".split(), [], []
for y, rows in itertools.groupby(DAYS, key=lambda d: d["date"][:4]):
    rows = list(rows); jump.append((f"y{y}", y, len(rows)))
    if len(rows) > 24:                                  # a busy year gets a heading for each month
        by = [(m, list(r)) for m, r in itertools.groupby(rows, key=lambda d: d["date"][:7])]
        parts += [group(f"y{y}" if i == 0 else f"m{m}", f"{months[int(m[5:]) - 1]} {y}", r) for i, (m, r) in enumerate(by)]
    else: parts.append(group(f"y{y}", y, rows))
lands = len({d["land"] for d in DAYS}); places = len({d["place"] for d in DAYS})
WORDS = "no one two three four five six seven eight nine ten eleven twelve".split(); say = lambda n: WORDS[n] if n < 13 else str(n)
main = f'''{band("h1", False)}

    <section class="log-top" aria-labelledby="h-log">
      <div class="wrap">
        <div class="head-row"><h2 id="h-log">Where I’ve been</h2><p>{len(DAYS)} videos from {say(places)} places in {say(lands)} countries, newest first.</p></div>
        <nav class="toc" aria-label="Jump to a year">{"".join(f'<a href="#{i}">{y}<span class="n">{n}</span></a>' for i, y, n in jump)}</nav>
      </div>
    </section>

{(nl * 2).join(parts)}

{CTA}
{BOX}'''
def video(d):
    n = {"@type": "VideoObject", "@id": f"{U}#{d['key']}-video", "name": d.get("title") or f"Zac Crush in {where(d)}, {day(d['date'])}", "description": d["line"], "url": f"{U}#{d['key']}", "uploadDate": d["up"] + "T00:00:00+07:00", "dateCreated": d["date"],
         "contentLocation": {"@type": "Place", "name": where(d)}, "author": Z, "actor": Z}
    n |= {"thumbnailUrl": f"https://i.ytimg.com/vi/{d['id']}/hqdefault.jpg", "embedUrl": f"https://www.youtube.com/embed/{d['id']}"} if d.get("id") else {"thumbnailUrl": f"{SITE}/assets/video/{d['file']}.jpg", "contentUrl": f"{SITE}/assets/video/{d['file']}.mp4"}
    if d.get("secs"): n["duration"] = iso(d["secs"])
    return n
vids = [video(d) for d in DAYS if d.get("up")]          # only the ones posted here; the others have their VideoObject on their own page
page = {"@type": "CollectionPage", "@id": U + "#page", "url": U, "name": TITLE, "headline": "Where is Zac today?", "description": DESC, "inLanguage": "en", "isPartOf": {"@id": website["@id"]}, "author": Z, "about": Z, "mainEntity": {"@id": U + "#list"}, "breadcrumb": {"@id": U + "#breadcrumb"}, "datePublished": UP, "dateModified": UP,
        **({"video": [{"@id": v["@id"]} for v in vids]} if vids else {})}
items = {"@type": "ItemList", "@id": U + "#list", "name": "Where Zac Crush has been, newest first", "numberOfItems": len(DAYS), "itemListElement": [{"@type": "ListItem", "position": i, "name": f"{day(d['date'])}: {where(d)}", "url": f"{U}#{d['key']}"} for i, d in enumerate(DAYS, 1)]}
render("where-is-zac/index.html", U, TITLE, DESC, "website", f"{SITE}/assets/og/where-is-zac.jpg", "Where is Zac today? The latest video from Zac Crush, and every one before it", [person, website, page, items, *vids, *press, crumbs([("Zac Crush", SITE + "/"), ("Where is Zac today?", U)])], main, "\n".join([AGO, PLAYS, JS]), "a-blue")
print("built Where is Zac today:", len(DAYS), "videos, newest", DAYS[0]["date"])
