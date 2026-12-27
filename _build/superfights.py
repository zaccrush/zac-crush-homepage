"""Builds /saigon-superfights/ (hub) and one page per event from data/superfights/events.py."""
import sys
from shell import *

sys.path.insert(0, str(DATA / "superfights"))
from events import EVENTS, PEOPLE, VIDEOS
from listing import ALL as EPISODES        # podcast episode titles
from podcast import PAGE as EP_PAGES

HUB = "/saigon-superfights/"; BASE = SITE + HUB; SERIES = {"@id": W + "#saigon-superfights"}
TODAY = "2026-12-22"
NUMBERED = [e for e in EVENTS if not e.get("side")]
OURS = [e for e in EVENTS if not e.get("path")]          # events in the Saigon Superfights series; the rest are sister events
PLAYLIST = "https://www.youtube.com/playlist?list=PLAiMPJ7S0_cLqpe_GSnZb30L4y477RqaI"
CHANNEL = {"@type": "Organization", "name": "Vietnam Grappling Podcast", "url": "https://www.youtube.com/@vietnam-grappling-podcast"}

def yt(i): return "https://www.youtube.com/watch?v=" + i
def thumb(i, size=None): return f"https://i.ytimg.com/vi/{i}/{size or VIDEOS[i][4]}.jpg"
def url(e): return SITE + e["path"] if e.get("path") else BASE + e["key"] + "/"
def href(e): return url(e)[len(SITE):]
def og(e): return f"{SITE}/assets/og/" + ("" if e.get("path") else "saigon-superfights-") + e["key"] + ".jpg"
def city(e): return e["venue"].get("city", "Ho Chi Minh City")
def play_attrs(i): return f'href="{yt(i)}" data-play="{i}" data-title="{e_(VIDEOS[i][0])}" target="_blank" rel="noopener"'
def year(e): return e["date"][:4]

def player(i, hero=True):
    t = VIDEOS[i][0]
    return f'''<figure class="show">
          <div class="screen" id="player" data-id="{i}" data-title="{e_(t)}">
            <button class="facade" type="button" aria-label="Play: {e_(t)}">
              <img src="{thumb(i)}" alt="{e_(t)}" width="1280" height="720" {'fetchpriority="high"' if hero else 'loading="lazy"'}>
              {PLAY}
            </button>
          </div>
          <figcaption id="showing" aria-live="polite">{e_(t)}</figcaption>
        </figure>'''

def film(i):
    t, line, secs, *_ = VIDEOS[i]
    ln = f'<span class="len">{tc(secs)}</span>' if secs else ""
    return f'''          <a class="epc" {play_attrs(i)}>
            <span class="pic"><img src="{thumb(i, 'hqdefault' if VIDEOS[i][4] == 'hqdefault' else 'sddefault')}" alt="" width="640" height="360" loading="lazy">{PLAY}{ln}</span>
            <h3>{e_(t)}</h3>
            <p>{e_(line)}</p>
          </a>'''

GYM_PAGE = {"Arkain Grappling": "arkain-grappling", "Team Shark Saigon": "team-shark-saigon", "RAM Muay Thai": "ram-muay-thai", "Gisdio": "gisdio", "Dragon MMA": "dragon-mma", "Sói Jiu-Jitsu": "soi-jiu-jitsu", "Thao Dien BJJ": "thao-dien-jiu-jitsu",
            "BJJ Hoi An": "bjj-hoi-an", "Renzo Gracie Da Nang": "renzo-gracie-da-nang", "Vietnam Top Team": "vietnam-top-team", "C88": "jiboia-martial-arts"}      # gyms with a page of their own (vngyms.py)
def team_link(team, link): return f'<a href="/gyms/vietnam/{GYM_PAGE[team]}/">{e_(team)}</a>' if link and team in GYM_PAGE else e_(team)
def who(name, team, cls, link=True):
    n = e_(name)
    if link and name in PEOPLE: n = f'<a href="{PEOPLE[name]}">{n}</a>'
    return f'<span class="f{cls}"><b>{n}</b>' + (f"<small>{team_link(team, link)}</small>" if team else "") + "</span>"

def bout(b):
    label, red, rt, blue, bt, win, how, vid = b
    if win == "blue": red, rt, blue, bt = blue, bt, red, rt        # winner reads first
    mid = '<span class="vs"></span>' if win == "field" else '<span class="vs won">beat</span>' if win else '<span class="vs">vs</span>'
    end = (f'<span class="how">{e_(how)}</span>' if how else "") + (f'<a class="ts" {play_attrs(vid)} aria-label="Watch {e_(VIDEOS[vid][0])}">Watch</a>' if vid else "")
    return f'''            <li class="bout"><span class="lb">{e_(label)}</span>{who(red, rt, " win" if win else "")}{mid}{who(blue, bt, "")}<span class="end">{end}</span></li>'''

def ep_link(n, text):
    href = f'/vietnam-grappling-podcast/{EP_PAGES[n]["slug"]}/' if n in EP_PAGES else f"/vietnam-grappling-podcast/?ep={n}"
    return f'            <li><a href="{href}"><span class="ts">Ep. {n}</span><span>{e_(text)}</span></a></li>'

def video_node(i, page):
    t, line, secs, up, _ = VIDEOS[i]
    n = {"@type": "VideoObject", "@id": f"{page}#video-{i}", "name": t if "Superfights" in t or "Invitational" in t else f"{t} | Saigon Superfights", "description": line, "thumbnailUrl": thumb(i),
         "uploadDate": up + "T00:00:00+07:00", "embedUrl": "https://www.youtube.com/embed/" + i, "url": yt(i), "inLanguage": "en", "publisher": CHANNEL}
    if secs: n["duration"] = iso(secs)
    return n

def place(v):
    p = {"@type": "Place", "name": v["name"], "address": {"@type": "PostalAddress", **({"streetAddress": v["street"]} if v.get("street") else {}), "addressLocality": v.get("city", "Ho Chi Minh City"), "addressCountry": "VN"}}
    if v.get("url"): p["url"] = v["url"]
    return p

def event_node(e, full=True):
    st = e["date"] + (f"T{e['start']}:00+07:00" if e.get("start") else "")
    n = {"@type": "SportsEvent", "@id": url(e) + "#event", "name": e["name"], "url": url(e), "startDate": st, "sport": "Submission grappling",
         "location": place(e["venue"]), "organizer": Z, "image": og(e), "description": e["desc"]}
    if not e.get("path"): n["superEvent"] = SERIES
    if len(e["date"]) == 10: n["endDate"] = e["date"] + (f"T{e['end']}:00+07:00" if e.get("end") else "")
    if full:
        n.update({"eventStatus": "https://schema.org/EventScheduled", "eventAttendanceMode": "https://schema.org/OfflineEventAttendanceMode", "inLanguage": "en"})
        names = dict.fromkeys(x for h, bs in e["cards"] if "plan" not in h for b in bs for y in (b[1], b[3]) for x in y.split(", ") if "to be confirmed" not in (b[2] if y == b[1] else b[4]))
        n["competitor"] = [Z if x == "Zac Crush" else {"@type": "Person", "name": x} for x in names]
    return n

JS = '''    (function () {
      var screen = document.getElementById('player'), cap = document.getElementById('showing'); if (!screen) return;
      var links = [].slice.call(document.querySelectorAll('[data-play]')), calm = matchMedia('(prefers-reduced-motion: reduce)').matches;
      function play(id, title) {
        var f = document.createElement('iframe');
        f.src = 'https://www.youtube-nocookie.com/embed/' + id + '?autoplay=1&playsinline=1&rel=0&enablejsapi=1';
        f.title = title;
        f.allow = 'accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share; fullscreen';
        f.allowFullscreen = true; f.referrerPolicy = 'strict-origin-when-cross-origin';
        screen.querySelector('iframe, .facade').replaceWith(f); cap.textContent = title;
        links.forEach(function (a) { if (a.dataset.play === id) a.setAttribute('aria-current', 'true'); else a.removeAttribute('aria-current'); });
      }
      screen.querySelector('.facade').addEventListener('click', function () { play(screen.dataset.id, screen.dataset.title); });
      links.forEach(function (a) {
        a.addEventListener('click', function (e) {
          if (e.metaKey || e.ctrlKey || e.shiftKey) return;
          e.preventDefault(); play(a.dataset.play, a.dataset.title);
          screen.scrollIntoView({ behavior: calm ? 'auto' : 'smooth', block: 'center' });
        });
      });
    })();'''

def answers(qa): return "\n".join(f"          <div><h3>{e_(q)}</h3><p>{e_(a)}</p></div>" for q, a in qa)

# ---------- one page per event ----------
for k, e in enumerate(EVENTS):
    U = url(e); num = e["num"]; side = e.get("side")
    vids = list(dict.fromkeys([e["video"], *e["films"]]))
    dated = [i for i in vids if VIDEOS[i][3]]                       # only videos with a confirmed YouTube date
    ev = event_node(e)
    if dated: ev["recordedIn"] = [{"@id": f"{U}#video-{i}"} for i in dated]
    nodes = [{"@type": "WebPage", "@id": U + "#page", "url": U, "name": e["title"], "description": e["desc"], "inLanguage": "en", "isPartOf": {"@id": SITE + "/#website"},
              "datePublished": TODAY, "dateModified": TODAY, "author": Z, "mainEntity": {"@id": U + "#event"}, "breadcrumb": {"@id": U + "#breadcrumb"}, "primaryImageOfPage": og(e),
              "hasPart": {"@id": U + "#answers"}, "speakable": {"@type": "SpeakableSpecification", "cssSelector": ["#h-ev", ".ep-hero .lede"]}},
             crumbs([("Zac Crush", SITE + "/"), ("Work", W), *([] if e.get("path") else [("Saigon Superfights", BASE)]), (e["name"], U)]), ev,
             *([] if e.get("path") else [{"@type": "EventSeries", "@id": SERIES["@id"], "name": "Saigon Superfights", "url": BASE, "organizer": Z}]),
             *[video_node(i, U) for i in dated], faq(U, e["qa"]), person, website, *press]
    h1 = e.get("h1") or (f"Saigon Superfights {num}" if not side else "Thursday Night Superfights")
    trail = "" if e.get("path") else f'<a href="{HUB}">Saigon Superfights</a><span aria-hidden="true">/</span>'
    here = e["name"] if e.get("path") else "Thursday Night" if side else num
    dated_event = len(e["date"]) == 10
    m = [f'''    <section class="page-hero ep-hero {"t-mist" if e.get("path") else "t-viet"}" aria-labelledby="h-ev">
      <div class="wrap">
        <div>
          <nav class="crumbs" aria-label="Breadcrumb"><a href="/work/">Work</a><span aria-hidden="true">/</span>{trail}<span aria-current="page">{here}</span></nav>
          <h1 id="h-ev">{h1}</h1>
          <p class="lede">{e_(e['dek'])}</p>
          <div class="meta"><span>{f'<time datetime="{e["date"]}">{day(e["date"], True)}</time>' if dated_event else "Early 2025"}</span><span>{e_(e['venue']['name'])}</span>{"".join(f"<span>{e_(x)}</span>" for x in e["meta"] if x != "Early 2025")}</div>
        </div>
        {player(e['video'])}
      </div>
    </section>

    <section aria-labelledby="h-about">
      <div class="wrap two">
        <div class="prose">
          <h2 id="h-about">The story</h2>
''' + "\n".join(f"          <p>{e_(p)}</p>" for p in e["intro"]) + f'''
        </div>
        <dl class="facts">
          <div><dt>When</dt><dd>{e_(e['when'])}</dd></div>
          <div><dt>Where</dt><dd>{e_(e['venue']['name'])}, {e_(e['venue']['area'])}</dd></div>
''' + "\n".join(f"          <div><dt>{e_(a)}</dt><dd>{e_(b)}</dd></div>" for a, b in e["facts"]) + '''
        </dl>
      </div>
    </section>''']
    if e.get("short"):   # a short film about this night, on /films/
        fk, pc, hd, tx = e["short"]
        m.append(f'''    <section class="half flip t-deep" aria-labelledby="h-short">
      <div>
        <h2 id="h-short">{e_(hd)}</h2>
        <p class="lede">{e_(tx)}</p>
        <div class="btns"><a class="btn primary" href="/films/#{fk}">Watch the film</a></div>
      </div>
      <div class="pic">{pic(pc, "(max-width: 800px) 100vw, 47vw")}</div>
    </section>''')
    if e.get("photo"):
        f, w, h, alt, cap = e["photo"]
        m.append(f'''    <section class="shot" aria-label="Photo">
      <div class="wrap">
        <figure><picture><source type="image/webp" srcset="/assets/img/{f}-800.webp 800w, /assets/img/{f}.webp {w}w" sizes="(max-width: 1280px) 100vw, 1200px"><img src="/assets/img/{f}.jpg" alt="{e_(alt)}" width="{w}" height="{h}" loading="lazy"></picture><figcaption>{e_(cap)}</figcaption></figure>
      </div>
    </section>''')
    m.append(f'''    <section id="card" aria-labelledby="h-card">
      <div class="wrap">
        <h2 id="h-card">{"The matches" if e["key"] == "thursday-night" else "The fight card" if e["key"] == "v" else "Results" if e["key"] in ("i", "ii") else "Results so far"}</h2>
''' + "\n".join((f'        <h3 class="sub">{e_(h)}</h3>\n' if len(e["cards"]) > 1 or h not in ("The card", "On film", "Results") else "") + '        <ol class="bouts">\n' + "\n".join(bout(b) for b in bs) + "\n        </ol>" for h, bs in e["cards"]) + f'''
        <p class="note">{e_(e['note'])}</p>
      </div>
    </section>''')
    if e["films"]: m.append('''    <section aria-labelledby="h-film">
      <div class="wrap">
        <h2 id="h-film">More video</h2>
        <div class="eps-grid">
''' + "\n".join(film(i) for i in e["films"]) + '''
        </div>
      </div>
    </section>''')
    pull = f'''
          <figure class="pull"><blockquote>“{e_(e['quote'][0])}”</blockquote><figcaption>{e_(e['quote'][1])}</figcaption></figure>''' if e["quote"] else ""
    more = [ep_link(n, t) for n, t in e["pods"]]
    links = [f'            <li><a href="{u}"' + (' target="_blank" rel="noopener"' if u.startswith("http") else "") + f'><span class="ts">Read</span><span>{e_(t)}</span></a></li>' for u, t in e.get("links", [])]
    rel = "" if not (more or links) else ('''
          <div class="themes one"><div><h3>''' + ("Hear about it on the podcast" if more else "Keep reading") + '''</h3><ul>
''' + "\n".join(more + links) + "\n          </ul></div></div>")
    m.append(f'''    <section aria-labelledby="h-ideas">
      <div class="wrap two">
        <div>
          <h2 id="h-ideas">{e_(e['h_ideas'])}</h2>{pull}{rel}
        </div>
        <ul class="ideas">
''' + "\n".join(f"          <li><h3>{e_(a)}</h3><p>{e_(b)}</p></li>" for a, b in e["ideas"]) + '''
        </ul>
      </div>
    </section>''')
    m.append('''    <section id="answers" aria-labelledby="h-qa">
      <div class="wrap">
        <h2 id="h-qa">Quick answers</h2>
        <div class="answers">
''' + answers(e["qa"]) + '''
        </div>
        <p class="note">Were you there? Tell Zac if a name or a result needs fixing.</p>
      </div>
    </section>''')
    prev, nxt = (EVENTS[k - 1] if k else None), (EVENTS[k + 1] if k + 1 < len(EVENTS) else None)
    if e.get("near"): prev, nxt = (next(x for x in EVENTS if x["key"] == n) for n in e["near"])
    pn = (f'<a class="pv" href="{href(prev)}"><span class="dir">Previous</span><b>{e_(prev["name"])}</b></a>' if prev else "") + \
         (f'<a class="nx" href="{href(nxt)}"><span class="dir">Next</span><b>{e_(nxt["name"])}</b></a>' if nxt else "")
    m.append(f'''    <section aria-labelledby="h-next">
      <div class="wrap">
        <h2 id="h-next">More events</h2>
        <nav class="pn" aria-label="More events">{pn}</nav>
        <div class="btns"><a class="btn" href="{HUB}">All Saigon Superfights events</a></div>
      </div>
    </section>''')
    m.append(CTA)
    render(href(e).strip("/") + "/index.html", U, e["title"], e["desc"], "article", og(e), f"{e['name']}: {e['venue']['name']}, {city(e)}", nodes, "\n\n".join(m), JS, "a-viet")

# ---------- hub ----------
TITLE = "Saigon Superfights: All 5 Events, Results and Video"
DESC = "Every Saigon Superfights event, 2024 to 2025: fight cards, champions, sponsors and full video from the grappling shows Zac Crush built in Ho Chi Minh City."
LEDE = "Zac Crush started Saigon Superfights in 2024 so Vietnam’s grapplers would have somewhere to compete. Five events later it had a boxing ring, live DJs, prize money and guests from Las Vegas."
QA = [
 ("What is Saigon Superfights?", "A grassroots grappling event in Ho Chi Minh City, Vietnam. It gives local and visiting grapplers a place to compete, with cash prizes, live video and a crowd."),
 ("Who created it?", "Zac Crush, with his podcast The Saigon Saga. Rob Degle co-presented the first event. Zac has been its organiser, matchmaker and MC, and sometimes a competitor."),
 ("How many events have there been?", "Five numbered events, from May 4, 2024 to November 9, 2025. There was also a weekly spin-off, Thursday Night Superfights, in early 2025."),
 ("Where does it take place?", "The first two were at Dragon MMA in Phú Nhuận. The next three were in the ring at RAM Muay Thai in Thảo Điền."),
 ("What are the rules?", "They’ve changed over time. The second event used ADCC rules. The third moved to submission only in a boxing ring, with judges if nobody tapped. The fifth added boxing and kickboxing."),
 ("Who are the tournament champions?", "Trần Triệu Vĩ won at 66 kg at the first event. At the second, Quách Vĩ Minh won at 66 kg, Lê Hoàng Thông at 77 kg and Nguyễn Nguyên Long at 88 kg."),
 ("How much did it give back?", "Since 2024 it has put more than 250 million VND of support into Vietnamese grapplers, with sponsors including Shade Protocol and RAM Muay Thai."),
 ("Has Zac Crush competed in it?", "Yes. He faced Cory Ou in the gi at the first event, and Michael Cox and Baochimp at Thursday Night Superfights. All three are on video here."),
]
def night(e):
    return f'''          <li><a class="night" href="{HUB}{e['key']}/">
            <span class="no" aria-hidden="true">{e['num']}</span>
            <div><span class="when"><time datetime="{e['date']}">{day(e['date'], True)}</time><span>{e_(e['venue']['name'])}</span></span>
              <h3>{e_(e['name'])}</h3>
              <p>{e_(e['line'])}</p></div>
            <span class="pic"><img src="{thumb(e['video'] if e['key'] not in NIGHT_PIC else NIGHT_PIC[e['key']], None)}" alt="" width="1280" height="720" loading="lazy"></span>
          </a></li>'''
NIGHT_PIC = {"iii": "ECje4ouAGU8"}
HUB_FILMS = ["U9AjTGtJJS8", "la3lHRmBw2k", "WUjgGc3LJL4", "iDCKg2yT3FY", "eUUcM7Vgf2U", "oeg1JEVvbsg", "fgjeU__rFCA", "pXC1csavOVg", "ae7L9CmQdB4"]
tn, vgi = (next(e for e in EVENTS if e["key"] == k) for k in ("thursday-night", "vietnam-grappling-invitational"))
CHAMPS = [("Trần Triệu Vĩ", "66 kg, Saigon Superfights I"), ("Quách Vĩ Minh", "66 kg, Saigon Superfights II"), ("Lê Hoàng Thông", "77 kg, Saigon Superfights II"), ("Nguyễn Nguyên Long", "88 kg, Saigon Superfights II")]
hub_og = f"{SITE}/assets/og/saigon-superfights.jpg"
hub = f'''    <section class="page-hero hero-pic t-viet" aria-labelledby="h-hub">
      <div class="wrap">
        <div>
        <span class="star" aria-hidden="true"></span>
        <nav class="crumbs" aria-label="Breadcrumb"><a href="/work/">Work</a><span aria-hidden="true">/</span><span aria-current="page">Saigon Superfights</span></nav>
        <h1 id="h-hub">Saigon Superfights</h1>
        <p class="lede">{e_(LEDE)}</p>
        <div class="meta"><span>5 events</span><span>May 2024 to November 2025</span><span>Ho Chi Minh City</span></div>
        <div class="btns"><a class="btn primary" href="#events">See the events</a><a class="btn" href="#watch">Watch the matches</a></div>
        </div>
        {{{{pic mcring|(max-width: 960px) 100vw, 50vw||eager}}}}
      </div>
    </section>

    <section id="events" aria-labelledby="h-events">
      <div class="wrap">
        <h2 id="h-events">Every event, newest first</h2>
        <ol class="nights" reversed>
{chr(10).join(night(e) for e in reversed(NUMBERED))}
        </ol>
        <div class="btns"><a class="btn primary" href="/da-lat-superfights/">Next: Da Lat Superfights, February 20, 2027</a><a class="btn" href="https://www.fightbookmma.com/zac-crush-saigon-superfights-vietnam/" target="_blank" rel="noopener">How it started, on FightBook</a></div>
      </div>
    </section>

    <section id="watch" class="t-deep" aria-labelledby="h-watch">
      <div class="wrap">
        <h2 id="h-watch">Watch the matches</h2>
        <div class="watch">
        {player("U9AjTGtJJS8", hero=False)}
          <div class="eps-grid">
{chr(10).join(film(i) for i in HUB_FILMS[1:])}
          </div>
        </div>
        <div class="btns"><a class="btn" href="{PLAYLIST}" target="_blank" rel="noopener">The full playlist on YouTube</a></div>
      </div>
    </section>

    <section aria-labelledby="h-champs">
      <div class="wrap">
        <h2 id="h-champs">Tournament champions</h2>
        <ul class="champs">
{chr(10).join(f"          <li><b>{e_(n)}</b><span>{e_(t)}</span></li>" for n, t in CHAMPS)}
        </ul>
      </div>
    </section>

    <section aria-labelledby="h-side">
      <div class="wrap">
        <h2 id="h-side">What grew out of it</h2>
        <div class="eps-grid">
          <a class="epc" href="{HUB}thursday-night/">
            <span class="pic"><img src="{thumb('iDCKg2yT3FY', 'sddefault')}" alt="" width="640" height="360" loading="lazy"></span>
            <span class="top"><span>Early 2025</span><span>RAM Muay Thai</span></span>
            <h3>Thursday Night Superfights</h3>
            <p>{e_(tn['line'])}</p>
          </a>
          <a class="epc" href="{href(vgi)}">
            <span class="pic"><img src="/assets/img/{vgi['photo'][0]}-800.webp" alt="" width="800" height="408" loading="lazy"></span>
            <span class="top"><span>Jun 22, 2025</span><span>Hội An</span></span>
            <h3>Vietnam Grappling Invitational</h3>
            <p>{e_(vgi['line'])}</p>
          </a>
          <a class="epc" href="/cambodia/">
            <span class="pic">{{{{pic pp-laugh|(max-width: 960px) 50vw, 33vw}}}}</span>
            <span class="top"><span>Cambodia</span><span>Phnom Penh</span></span>
            <h3>Phnom Penh Superfights</h3>
            <p>Zac took the same idea to Cambodia, where he lives now.</p>
          </a>
        </div>
      </div>
    </section>

    <section aria-labelledby="h-pod">
      <div class="wrap">
        <h2 id="h-pod">Hear it being built</h2>
        <div class="themes">
          <div><h3>The first event</h3><ul>
{chr(10).join(ep_link(n, t) for n, t in EVENTS[0]['pods'])}
          </ul></div>
          <div><h3>The second event</h3><ul>
{chr(10).join(ep_link(n, t) for n, t in EVENTS[1]['pods'])}
          </ul></div>
        </div>
      </div>
    </section>

    <section id="answers" aria-labelledby="h-qa">
      <div class="wrap">
        <h2 id="h-qa">Quick answers</h2>
        <div class="answers">
{answers(QA)}
        </div>
      </div>
    </section>

{CTA}'''
series = {"@type": "EventSeries", "@id": SERIES["@id"], "name": "Saigon Superfights", "url": BASE, "description": DESC, "startDate": NUMBERED[0]["date"], "endDate": NUMBERED[-1]["date"],
          "organizer": Z, "sponsor": [{"@type": "Organization", "name": "Shade Protocol"}, {"@type": "Organization", "name": "RAM Muay Thai", "url": "https://rammuaythai.com/"}],
          "location": {"@type": "Place", "name": "Ho Chi Minh City, Vietnam"}, "sameAs": PLAYLIST, "subEvent": [{"@id": url(e) + "#event"} for e in OURS]}
nodes = [{"@type": "CollectionPage", "@id": BASE + "#page", "url": BASE, "name": TITLE, "description": DESC, "inLanguage": "en", "isPartOf": {"@id": SITE + "/#website"},
    "datePublished": TODAY, "dateModified": TODAY, "author": Z, "about": SERIES, "mainEntity": {"@id": BASE + "#list"}, "breadcrumb": {"@id": BASE + "#breadcrumb"}, "primaryImageOfPage": hub_og},
  crumbs([("Zac Crush", SITE + "/"), ("Work", W), ("Saigon Superfights", BASE)]),
  {"@type": "ItemList", "@id": BASE + "#list", "name": "Saigon Superfights events", "numberOfItems": len(OURS), "itemListElement": [{"@type": "ListItem", "position": i, "url": url(e), "name": e["name"]} for i, e in enumerate(OURS, 1)]},
  series, *[event_node(e, full=False) for e in OURS], faq(BASE, QA), person, website, *press]
render("saigon-superfights/index.html", BASE, TITLE, DESC, "website", hub_og, "Saigon Superfights: five grappling events in Ho Chi Minh City, created by Zac Crush", nodes, hub, JS, "a-viet")
print("built", len(EVENTS), "Superfights pages + hub")
