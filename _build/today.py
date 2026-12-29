"""OFF THE SITE since December 29, 2026, when Zac asked for it to go. Not in build.py's SECTIONS; the videos, data/days.json and people's comments are kept. Don't bring it back or post to it unless he asks.
Where is Zac today? The band on the homepage (band()) and the archive at /where-is-zac/: the two newest days in full, comments and suggestions (say.py), then every video by date and place.

Zac asked for it on December 24, 2026: he drops a video in the chat, and it goes on the site. Don't edit data/days.json by hand for a new video; post_day.py does all of it.
"Last seen … days ago" is counted in the visitor's browser, in Vietnam time, so nothing needs a build to stay true.
"""
import itertools, json
import say
from shell import CTA, DATA, HERE, PLAY, SITE, Z, crumbs, day, e_, iso, person, pic, press, render, tc, website

months = "January February March April May June July August September October November December".split()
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
# A real track in a day's film needs its credit wherever the film plays (CC BY 4.0). In days.json: "music": "shadow".
MUSIC = {"shadow": 'Music: “The Breathing Shadow” by <a href="https://freemusicarchive.org/music/elijah-k/single/the-breathing-shadowmp3/" rel="noopener">Elijah_K</a>, edited to fit, <a href="https://creativecommons.org/licenses/by/4.0/" rel="noopener license">CC BY 4.0</a>.'}
def credit(d): return f'\n        <p class="hl-get">{MUSIC[d["music"]]}</p>' if d.get("music") else ""
def talk(d, cls="btn"): return f'<button class="{cls}" type="button" data-say="{d["key"]}" data-where="{e_(d["place"])}">Leave a comment</button>'
def band():
    """The newest video on the homepage: its stamp, its story, three reactions and the comment box."""
    d = DAYS[0]; w = "56vw" if d["shape"] == "wide" else "36vw" if d["shape"] == "tall" else "44vw"
    rows = "".join(f'<li><a href="/where-is-zac/#{x["key"]}"><time datetime="{x["date"]}">{day(x["date"], True).rsplit(",", 1)[0]}</time><b>{e_(x["place"])}</b></a></li>' for x in DAYS[1:4])
    link = f' <a class="lnk" href="{d["link"]}">More about it</a>' if d.get("link") else ""
    return f'''    <section class="today t-mist {d['shape'] or 'four-five'}" id="today" aria-labelledby="h-today">
      <div class="top">
        <h2 id="h-today">Where is Zac today?</h2>
        {stamp(d)}
      </div>
      <div class="pic"><button class="facade" type="button" {media(d)} data-title="Zac Crush in {e_(where(d))}, {day(d['date'])}" aria-label="Play the video from {e_(d['place'])}, {day(d['date'])}">{pic(d["pic"], f"(max-width: 800px) 100vw, {w}")}{PLAY}</button></div>
      <div class="tale">
        <p class="ago" data-seen="{d['date']}">Last seen here on {day(d['date'])}.</p>
        <p>{e_(d['line'])}{link}</p>{credit(d)}
        {say.reacts(d["key"])}
        <div class="btns"><button class="btn primary" type="button" data-plays="today">Play the video</button>{talk(d)}</div>
        <p class="more-talk"><a class="lnk" data-talk="{d["key"]}" href="/where-is-zac/#say" hidden></a></p>
        <div class="before"><h3>Before that</h3><ol>{rows}</ol><p><a class="lnk" href="/where-is-zac/#archive">All {len(DAYS)} videos in the archive</a></p></div>
      </div>
    </section>
{say.sheet(d["key"], d["place"])}'''
AGO = '''    // Where is Zac today: how long ago that was, counted in Vietnam time.
    document.querySelectorAll('[data-seen]').forEach(function (p) {
      var n = Math.round((Date.parse(new Date(Date.now() + 7 * 36e5).toISOString().slice(0, 10)) - Date.parse(p.dataset.seen)) / 864e5);
      p.textContent = n < 1 ? 'Right here.' : n === 1 ? 'Here, as of yesterday.' : 'Last seen here ' + n + ' days ago. ' + (n < 8 ? 'I’ve probably moved.' : 'I’m probably fine.');
    });'''
def big(d):
    """One of the two newest days, in full. The six silent seconds play by themselves while it's on screen."""
    y, m, n = d["date"].split("-"); prev = f' data-loop="/assets/video/{d["file"]}-loop.mp4"' if d.get("loop") else ""
    link = f' <a class="lnk" href="{d["link"]}">More about it</a>' if d.get("link") else ""
    return f'''          <li class="bigday">
            <button class="shot" type="button" data-open="{d['key']}"{prev} aria-label="Play the video from {e_(d['place'])}, {day(d['date'])}">{pic(d["pic"], "(max-width: 800px) 100vw, 34vw", alt="")}{PLAY}<span class="len">{tc(d['secs'])}</span></button>
            <h2><time datetime="{d['date']}"><b>{int(n)}</b><span>{months[int(m) - 1]}<br>{y}</span></time><span class="spot">{e_(d['place'])}</span></h2>
            <p>{e_(d['line'])}{link}</p>{credit(d)}
            {say.reacts(d["key"], f"How was {months[int(m) - 1]} {int(n)}?")}
            <p class="act">{talk(d)}<a class="lnk" data-talk="{d["key"]}" href="#say" hidden></a></p>
          </li>'''
def card(d):
    more = f'<a class="lnk whole" href="{d["link"]}">More about it</a>' if d.get("link") else ""
    shape = {"tall": "data-tall", "wide": "data-wide"}.get(d["shape"], "")
    length = f"<span>{tc(d['secs'])}</span>" if d.get("secs") else ""
    return f'''        <li id="{d['key']}"><button type="button" data-key="{d['key']}" data-land="{e_(d['land'])}" {media(d)} {shape} data-title="Zac Crush in {e_(where(d))}, {day(d['date'])}"><span class="pic">{pic(d["pic"], "(max-width: 680px) 50vw, (max-width: 1100px) 33vw, 25vw", alt="")}{PLAY}</span><time datetime="{d['date']}">{day(d['date'], True).rsplit(",", 1)[0]}</time><b>{e_(where(d))}</b><span class="line">{e_(d['line'])}</span><span class="when">{length}</span></button>{more}</li>'''
def group(id_, h, rows):
    return f'''    <section class="fresh log" id="{id_}" aria-labelledby="h-{id_}">
      <div class="wrap"><h2 id="h-{id_}">{h}</h2></div>
      <ul class="reels four days">
{nl.join(card(d) for d in rows)}
      </ul>
    </section>'''
parts, jump = [], []
for y, rows in itertools.groupby(DAYS, key=lambda d: d["date"][:4]):
    rows = list(rows); jump.append((f"y{y}", y, len(rows)))
    if len(rows) > 24:                                  # a busy year gets a heading for each month
        by = [(m, list(r)) for m, r in itertools.groupby(rows, key=lambda d: d["date"][:7])]
        parts += [group(f"y{y}" if i == 0 else f"m{m}", f"{months[int(m[5:]) - 1]} {y}", r) for i, (m, r) in enumerate(by)]
    else: parts.append(group(f"y{y}", y, rows))
lands = len({d["land"] for d in DAYS}); places = len({d["place"] for d in DAYS})
WORDS = "no one two three four five six seven eight nine ten eleven twelve".split(); say_n = lambda n: WORDS[n] if n < 13 else str(n)
tally = {}
for d in DAYS: tally[d["land"]] = tally.get(d["land"], 0) + 1
chips = f'<button class="chip" type="button" data-land="" aria-pressed="true">Everywhere {len(DAYS)}</button>' + "".join(f'<button class="chip" type="button" data-land="{e_(k)}" aria-pressed="false">{e_(k)} {n}</button>' for k, n in sorted(tally.items(), key=lambda x: (-x[1], x[0])))
new = DAYS[0]
# once a film with a real track has moved down into the archive, its credit stays under the list
later = "".join(f'{nl}    <p class="wrap hl-get">{day(d["date"])}. {MUSIC[d["music"]]}</p>' for d in DAYS[2:] if d.get("music"))
main = f'''    <section class="twodays t-mist" id="today" aria-labelledby="h-today">
      <div class="top">
        <h1 id="h-today">Where is Zac today?</h1>
        {stamp(new)}
        <p class="ago" data-seen="{new['date']}">Last seen here on {day(new['date'])}.</p>
        <p>I film my day, and it goes up here. Watch it, say something, or tell me where to go next.</p>
        <div class="btns"><button class="btn primary" type="button" data-say="" data-kind="idea">Tell me what to do next</button><a class="btn" href="#archive">See all {len(DAYS)} videos</a></div>
      </div>
      <ol>
{nl.join(big(d) for d in DAYS[:2])}
      </ol>
    </section>

{say.wall(new["key"], new["place"])}

    <section class="log-top" id="archive" aria-labelledby="h-log">
      <div class="wrap">
        <div class="head-row"><h2 id="h-log">The archive</h2><p>{len(DAYS)} videos from {say_n(places)} places in {say_n(lands)} countries, newest first.</p></div>
        <div class="chips" role="group" aria-label="Show one country">{chips}</div>
        <div class="btns"><button class="btn primary" type="button" id="play-all">Play them all</button><button class="btn" type="button" id="surprise">Surprise me</button></div>
        <p class="sr-only" id="log-count" role="status"></p>
      </div>
    </section>

{(nl * 2).join(parts)}{later}

{CTA}
    <div class="under" hidden>{say.reacts(new["key"])}<div class="steps"><button class="btn" type="button" data-step="-1">Newer</button><button class="btn" type="button" data-step="1">Older</button><button class="btn" type="button" data-comment>Comment</button></div></div>'''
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
render("where-is-zac/index.html", U, TITLE, DESC, "website", f"{SITE}/assets/og/where-is-zac.jpg", "Where is Zac today? The latest video from Zac Crush, and every one before it", [person, website, page, items, *vids, *press, crumbs([("Zac Crush", SITE + "/"), ("Where is Zac today?", U)])], main, "\n".join([AGO, (HERE / "templates/archive.js").read_text().rstrip(), say.JS]), "a-blue")
print("built Where is Zac today:", len(DAYS), "videos, newest", DAYS[0]["date"])
