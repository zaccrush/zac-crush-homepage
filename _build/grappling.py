"""Builds /grappling-events/ (Southeast Asia's grappling promotions), one page for Vietnam under it, a section for each other country, and /grappling-events/street-jiu-jitsu/ (Zac asked, Dec 27, 2026).

Words, dates and links: data/grappling_data.py. The Street Jiu-Jitsu logo is theirs (assets/img/street-jiu-jitsu-graffiti.webp, cut out of the one on street-jiujitsu.com): never recolour or redraw it.
The match videos on the Street page are theirs too and play from their own channel.
"""
import re, sys
from urllib.parse import quote
from shell import CTA, DATA, PLAY, SITE, Z, crumbs, day, e_, faq, iso, person, pic, press, render, website
sys.path.insert(0, str(DATA))
from grappling_data import ACCOUNTS, CHECKED, COMING, COUNTRIES, FIGHTS, HUB_QA, STREET_QA, STREET_SRC
from cinema import JS
from countries import CARDS as TH_CARDS, card as tube
from interviews import answers, sources
from malaysia import CLIPS as MY, card as my_card
from next_dates import WA

nl = "\n"; HUB = f"{SITE}/grappling-events/"; UP = "2026-12-27"
SJ = "/grappling-events/street-jiu-jitsu/"
LOGO = "/assets/img/street-jiu-jitsu-graffiti.webp"
HIDE = '''    // A date goes away by itself the day after.
    document.querySelectorAll('[data-ends]').forEach(function (r) { if (Date.now() > Date.parse(r.dataset.ends + 'T23:59:59+07:00')) r.hidden = true; });'''
OWN = ("vietnam",)   # the only country with a page of its own since Dec 29, 2026; the others are sections of the hub
NAMES = {c["key"]: c["name"] for c in COUNTRIES}
LIST = HUB + "#promotions"
def logo(cls="", w=572): return f'<img class="sj-logo{" " + cls if cls else ""}" src="{LOGO}" alt="Street Jiu-Jitsu’s logo, graffiti letters in rainbow colors" width="572" height="323">'
def a(u, t, k=""): x = ' target="_blank" rel="noopener"' if u.startswith("http") else ""; return f'<a class="btn{" " + k if k else ""}" href="{e_(u)}"{x}>{e_(t)}</a>'
def trail(name): return f'<nav class="crumbs" aria-label="Breadcrumb"><a href="/grappling-events/">Grappling events</a><span aria-hidden="true">/</span><span aria-current="page">{name}</span></nav>'
def rich(t): return re.sub(r"\[([^\]]+)\]\(([^)]+)\)", lambda m: f'<a href="{m[2]}"' + (' target="_blank" rel="noopener"' if m[2].startswith("http") else "") + f">{m[1]}</a>", e_(t))
def qa3(qa): return answers([(q, x, None) for q, x in qa])
def dates(key=None):
    def row(d):
        c, when, ends, name, place, u, mine = d; x = ' target="_blank" rel="noopener"' if u.startswith("http") else ""
        land = "" if key or NAMES[c] in place else f", {NAMES[c]}"
        first, _, more = place.partition(". ")
        where = (f"{NAMES[c]}. {place}" if not key else place) if place.startswith("Venue") else first + land + (f". {more}" if more else "")
        return f'''          <div data-ends="{ends}"><dt>{when}</dt><dd><a href="{e_(u)}"{x}><b>{e_(name)}</b></a><br>{e_(where)}{". I’ll be there" if mine else ""}</dd></div>'''
    return nl.join(row(d) for d in COMING if key in (None, d[0]))
def coming(head, key=None): return f'''    <section class="t-mist" id="dates" aria-labelledby="h-da">
      <div class="wrap">
        <div class="head-row"><h2 id="h-da">{head}</h2><p>Checked on {day(CHECKED)}. Ask the organizer before you book a flight.</p></div>
        <dl class="facts big gp">
{dates(key)}
        </dl>
      </div>
    </section>'''
HOST = f'''    <section class="half flip t-red" id="add-yours" aria-labelledby="h-add">
      <div>
        <h2 id="h-add">Running an event? Tell me.</h2>
        <p class="lede">Send me the name, the date, the city and a link, and I’ll put it on this page. It’s free. The more places people have to compete, the better for all of us.</p>
        <div class="btns">{a(WA + quote("Hi Zac, I have a grappling event for your page. Name, date, city and link:"), "Send me your event", "primary")}{a("/book/", "Book me to host it")}</div>
      </div>
      <div class="pic wide">{pic("pp-laugh", "(max-width: 800px) 100vw, 53vw")}</div>
    </section>'''
def where(c): return f"/grappling-events/{c['key']}/" if c["key"] in OWN else f"/grappling-events/#{c['key']}"
def place_tile(c): return f'''        <li><a class="who" href="{where(c)}"><span class="pic">{pic(c['pic'], "(max-width: 680px) 50vw, 25vw", alt="")}</span><h3>{c['name']}</h3><p>{e_(c['card'])}</p></a></li>'''
def pg(u, title, head, desc, og, extra=None): return {"@type": "CollectionPage", "@id": u + "#page", "url": u, "name": title, "headline": head, "description": desc, "inLanguage": "en", "isPartOf": {"@id": website["@id"]}, "author": Z, "breadcrumb": {"@id": u + "#breadcrumb"}, "datePublished": UP, "dateModified": UP, "hasPart": {"@id": u + "#answers"}, "primaryImageOfPage": og, **(extra or {})}

def own(src, title, still, b, line, shape=""): return f'''        <li><button type="button" data-src="/assets/video/{src}.mp4"{shape} data-title="{e_(title)}"><span class="pic">{pic(still, "(max-width: 680px) 58vw, 33vw", alt="")}{PLAY}</span><b>{e_(b)}</b><span class="line">{e_(line)}</span></button></li>'''
def onyt(i, title, still, b, line): return f'''        <li><button type="button" data-id="{i}" data-wide data-title="{e_(title)}"><span class="pic">{pic(still, "(max-width: 680px) 58vw, 33vw", alt="")}{PLAY}</span><b>{e_(b)}</b><span class="line">{e_(line)}</span></button></li>'''
WATCH = {
 "vietnam": ("four wide", [tube("U9AjTGtJJS8", "Saigon Superfights V", "The whole night at RAM Muay Thai."), tube("VvF_l10zoZg", "Pato vs Jang Byungil", "The first Street Jiu Jitsu Saigon Open."), tube("_kTdlWF3VBk", "Me against Hiep Nguyen", "C88 Championship, no-gi, 77 kg."), tube("z4XI1MNfCf8", "Hiep again, on the beach", "NoGi Beach Battle, Vũng Tàu.")]),
 "cambodia": ("four three", [own("kiri-lets-wrestle", "Zac Crush wrestles at Kiri Jiu Jitsu in Phnom Penh", "kiri-wrestle", "“Ok, let’s wrestle.”", "Me and a training partner at Kiri. 15 seconds.", " data-tall"), own("kiri-the-room", "The people of Kiri Jiu Jitsu, Phnom Penh", "kiri-room", "The people of Kiri", "Faces and rolls from one night on the mats.", " data-tall"), onyt("XkybGAmyO38", "Jasper Paas interviewed by Zac Crush", "sch-jasper", "Jasper Paas", "I asked him how he built the place.")]),
 "thailand": ("four wide", [tube(*c) for c in TH_CARDS]),
 "malaysia": ("four three", [my_card(c) for c in MY if c["key"] in ("adcc-malaysia", "asjjf-malaysia", "omar")]),
}
def land(c):
    k, cards = WATCH[c["key"]]
    return f'''    <section id="{c['key']}" aria-labelledby="h-{c['key']}">
      <div class="wrap">
        <h2 id="h-{c['key']}">{c['h1']}</h2>
        <p class="lede">{e_(c['lede'])}</p>
        <dl class="facts big gp" style="margin-top:32px">
{nl.join(f"          <div><dt>{e_(n)}</dt><dd>{rich(t)}</dd></div>" for n, t in c['rows'])}
        </dl>
      </div>
      <ul class="reels {k}" tabindex="0" aria-label="Grappling videos from {c['name']}" style="margin-top:44px">
{nl.join(cards)}
      </ul>
      <div class="wrap"><div class="btns" style="margin-top:28px">{"".join(a(*x) for x in c['more'])}</div></div>
    </section>'''
HERE = [c for c in COUNTRIES if c["key"] not in OWN]
QAS = HUB_QA + [x for c in HERE for x in c["qa"]]
SRC = list({u: (n, u) for c in HERE for n, u in c["src"]}.values())

# ---------- the hub ----------
TITLE = "Grappling & BJJ Tournaments in Southeast Asia 2027 | Zac Crush"
DESC = "Who puts on grappling and jiu-jitsu events in Vietnam, Cambodia, Thailand and Malaysia, with 2027 dates, match videos and the people behind them. Kept by Zac Crush."
OG = f"{SITE}/assets/og/grappling-events.jpg"
main = f'''    <section class="page-hero hero-pic t-blue" aria-labelledby="h-ge">
      <div class="wrap">
        <div>
          <h1 id="h-ge">Grappling events in Southeast Asia</h1>
          <p class="lede">Find your next match. I’ve competed at these events, called them on the mic and put on a few myself. Here’s who runs grappling in Southeast Asia, and when they’re on next.</p>
          <div class="btns"><a class="btn primary" href="#dates">See the 2027 dates</a><a class="btn" href="#promotions">Pick a country</a></div>
        </div>
        {pic("champion", "(max-width: 960px) 100vw, 50vw", "", "eager")}
      </div>
    </section>

{coming("Coming up in 2027")}

    <section class="more-people places-to-train" id="promotions" aria-labelledby="h-pr">
      <div class="wrap head-row"><h2 id="h-pr">Where do you want to compete?</h2><p>The promotions, the people who run them and something to watch.</p></div>
      <ul class="wall four">
{nl.join(place_tile(c) for c in COUNTRIES)}
      </ul>
    </section>

{(nl + nl).join(land(c) for c in HERE)}

    <section class="half t-deep" id="street-jiu-jitsu" aria-labelledby="h-sj">
      <div class="pic sj-plate">{logo()}</div>
      <div>
        <h2 id="h-sj">Korea comes to Saigon</h2>
        <p class="lede">Street Jiu Jitsu runs tournaments all over South Korea. On February 27, 2027 it’s in Ho Chi Minh City, with Alex Jung and Team Shark hosting.</p>
        <div class="btns">{a(SJ, "Meet Street Jiu Jitsu", "primary")}</div>
      </div>
    </section>

{HOST}

{qa3(QAS)}

{sources(SRC)}

{CTA}'''
items = {"@type": "ItemList", "@id": LIST, "name": "Grappling promotions in Southeast Asia, by country", "numberOfItems": len(COUNTRIES) + 1, "itemListElement": [{"@type": "ListItem", "position": i, "name": n, "url": u} for i, (n, u) in enumerate([*((c["h1"], SITE + where(c)) for c in COUNTRIES), ("Street Jiu Jitsu", SITE + SJ)], 1)]}
render("grappling-events/index.html", HUB, TITLE, DESC, "website", OG, "Zac Crush wrestling on an outdoor mat", [person, website, pg(HUB, TITLE, "Grappling promotions and events in Southeast Asia", DESC, OG, {"mainEntity": {"@id": LIST}}), items, faq(HUB, QAS), *press, crumbs([("Zac Crush", SITE + "/"), ("Grappling events", HUB)])], main, HIDE, "a-blue")

# ---------- one page per country ----------
def build(c):
    u = f"{HUB}{c['key']}/"; og = f"{SITE}/assets/og/grappling-{c['key']}.jpg"; k, cards = WATCH[c["key"]]; tone = "t-deep" if c["key"] == "thailand" else "t-blue"
    rest = [x for x in COUNTRIES if x is not c]
    m = f'''    <section class="page-hero hero-pic {tone}" aria-labelledby="h-co">
      <div class="wrap">
        <div>
          {trail(c['name'])}
          <h1 id="h-co">{c['h1']}</h1>
          <p class="lede">{e_(c['lede'])}</p>
          <div class="btns"><a class="btn primary" href="#dates">See the 2027 dates</a><a class="btn" href="#who">Who runs them</a></div>
        </div>
        {pic(c['pic'], "(max-width: 960px) 100vw, 50vw", "", "eager")}
      </div>
    </section>

{coming("Coming up in " + c['name'], c['key'])}

    <section id="who" aria-labelledby="h-wh" style="padding-top:clamp(56px,6vw,104px)">
      <div class="wrap">
        <h2 id="h-wh">Who puts them on</h2>
        <dl class="facts big gp">
{nl.join(f"          <div><dt>{e_(n)}</dt><dd>{rich(t)}</dd></div>" for n, t in c['rows'])}
        </dl>
      </div>
    </section>

    <section class="fresh" id="watch" aria-labelledby="h-wt">
      <div class="wrap"><div class="head-row"><h2 id="h-wt">{e_(c['watch_h'])}</h2><p>{e_(c['watch_p'])}</p></div></div>
      <ul class="reels {k}" tabindex="0" aria-label="Grappling videos from {c['name']}">
{nl.join(cards)}
      </ul>
    </section>

{HOST}

{qa3(c['qa'])}

    <section aria-labelledby="h-nx">
      <div class="wrap">
        <h2 id="h-nx">Keep going</h2>
        <div class="btns" style="margin-top:28px">{"".join(a(*x) for x in c['more'])}{"".join(a(where(x), "Events in " + x['name']) for x in rest)}</div>
      </div>
    </section>

{sources(c['src'])}

{CTA}'''
    land = {"@type": "Country", "name": c["name"], "sameAs": f"https://en.wikipedia.org/wiki/{c['name']}"}
    render(f"grappling-events/{c['key']}/index.html", u, c["title"], c["desc"], "article", og, f"{c['h1']}: events and dates, by Zac Crush", [person, website, pg(u, c["title"], c["h1"], c["desc"], og, {"about": land}), faq(u, c["qa"]), *press, crumbs([("Zac Crush", SITE + "/"), ("Grappling events", HUB), (c["name"], u)])], m, JS + "\n" + HIDE, "a-blue")
for c in COUNTRIES:
    if c["key"] in OWN: build(c)

# ---------- Street Jiu Jitsu ----------
U = SITE + SJ; OG2 = f"{SITE}/assets/og/street-jiu-jitsu.jpg"
T2 = "Street Jiu Jitsu Saigon 2027: Who Runs It, Date, Videos | Zac Crush"
D2 = "Street Jiu Jitsu, the Korean promotion, is in Ho Chi Minh City on February 27, 2027. Meet Mun Bongjin and Alex Jung, and watch six matches from the first Saigon Open."
def face(href, inner, name, line):
    x = ' target="_blank" rel="noopener"' if href.startswith("http") else ""
    return f'''        <li><a class="who" href="{href}"{x}><span class="pic">{inner}</span><h3 class="nametape">{name}</h3><p>{e_(line)}</p></a></li>'''
P = lambda n: pic(n, "(max-width: 680px) 50vw, 25vw", alt="")
main = f'''    <section class="half t-deep sj-top" aria-labelledby="h-st">
      <div class="pic sj-plate">{logo()}</div>
      <div>
        {trail("Street Jiu Jitsu")}
        <h1 id="h-st">Street Jiu Jitsu is coming back to Saigon.</h1>
        <p class="lede">The Korean promotion lands in Ho Chi Minh City on Saturday, February 27, 2027. Alex Jung and Team Shark are hosting. Korea, Vietnam and Cambodia will be on one mat, and my jungle team is going too.</p>
        <div class="btns"><a class="btn primary" href="#watch">Watch the first one</a><a class="btn" href="/schedule/#street-jiu-jitsu-saigon">See it on my calendar</a></div>
      </div>
    </section>

    <section class="more-people" id="people" aria-labelledby="h-pe">
      <div class="wrap head-row"><h2 id="h-pe">The people behind it</h2><p>One runs it, one hosts it, one is bringing his team, and one was on the first card.</p></div>
      <ul class="wall four">
{face("https://www.street-jiujitsu.com/", '<b lang="ko">문봉진</b>', "Mun Bongjin", "Runs Street Jiu-Jitsu in Korea.").replace('class="who"', 'class="who you ko"')}
{face("/gyms/vietnam/team-shark-saigon/", P("vn-shark-mic"), "Alex Jung", "Founder of Team Shark Saigon, and the host in February.")}
{face("/interviews/jasper-paas/", P("sch-jasper"), "Jasper Paas", "Founder of Kiri in Phnom Penh. He’s bringing Cambodia.")}
{face("/interviews/pato/", P("iv-pato"), "Pato", "Head coach of Arkain. He fought on the first Saigon card.")}
      </ul>
    </section>

    <section class="fresh" id="watch" aria-labelledby="h-wa">
      <div class="wrap">
        <div class="head-row"><h2 id="h-wa">Saigon against Korea, 2023</h2><p>Six superfights from the first Saigon Open, December 2, 2023. I won’t tell you who won.</p></div>
      </div>
      <ul class="reels three wide" tabindex="0" aria-label="Superfights from the first Street Jiu-Jitsu Saigon Open">
{nl.join(tube(i, n, line) for i, n, line, *_ in FIGHTS)}
      </ul>
      <div class="wrap mo-more"><div class="btns">{a(ACCOUNTS[0][1], "All their matches on YouTube", "primary")}</div></div>
    </section>

    <section class="t-blue" id="how" aria-labelledby="h-ho">
      <div class="wrap">
        <h2 id="h-ho">How Street works</h2>
        <dl class="facts big gp">
          <div><dt>It’s big in Korea</dt><dd>In 2024 Street planned more than 30 tournaments in one year, all over the country. Number 200 is in Bucheon on February 20, 2027. Saigon is a week later.</dd></div>
          <div><dt>Nobody goes home on a tie</dt><dd>They use IBJJF rules, plus one of their own. If it’s level at the end, you go to overtime with no clock, and the first person to score wins.</dd></div>
          <div><dt>Points all year</dt><dd>Medalists at the Korean opens earn ranking points, and the people with the most get into the championship at the end of the year.</dd></div>
          <div><dt>Where they started here</dt><dd>The first International Saigon Open was at the District 7 Sport Complex, in the gi and without it, for kids and adults.</dd></div>
        </dl>
      </div>
    </section>

    <section id="follow" aria-labelledby="h-fo">
      <div class="wrap">
        <div class="head-row"><h2 id="h-fo">Follow Street Jiu Jitsu</h2><p>The venue and sign-up for February aren’t out yet. When Alex tells me, they go here.</p></div>
        <div class="btns">{"".join(a(u, n) for n, u in ACCOUNTS)}{a("https://www.instagram.com/bjj_teamsharksaigon/", "Team Shark Saigon")}</div>
      </div>
    </section>

{qa3(STREET_QA)}

{sources(STREET_SRC)}

{CTA}'''
ORG = {"@type": "SportsOrganization", "@id": U + "#org", "name": "Street Jiu-Jitsu", "alternateName": ["Street Jiu Jitsu", "Street Jiu-Jitsu Championship", "스트릿 주짓수"], "sport": "Brazilian jiu-jitsu", "url": "https://www.street-jiujitsu.com/", "logo": SITE + LOGO, "location": {"@type": "Country", "name": "South Korea"}, "sameAs": [u for _, u in ACCOUNTS if "street-jiujitsu.com" not in u], "employee": {"@type": "Person", "name": "Mun Bongjin", "alternateName": "문봉진"}}
vids = [{"@type": "VideoObject", "@id": f"{U}#{i}", "name": f"{n}, Street Jiu-Jitsu Saigon Open 2023", "description": f"{line} A superfight at the first Street Jiu-Jitsu International Saigon Open, December 2, 2023.", "thumbnailUrl": f"https://i.ytimg.com/vi/{i}/maxresdefault.jpg", "embedUrl": f"https://www.youtube.com/embed/{i}", "url": f"https://www.youtube.com/watch?v={i}", "uploadDate": up, "dateCreated": "2023-12-02", "duration": iso(s), "publisher": {"@id": ORG["@id"]}} for i, n, line, s, up in FIGHTS]
page = {**pg(U, T2, "Street Jiu Jitsu in Saigon", D2, OG2, {"mainEntity": {"@id": ORG["@id"]}, "about": [{"@id": ORG["@id"]}, {"@id": f"{SITE}/schedule/#street-jiu-jitsu-saigon"}], "video": [{"@id": v["@id"]} for v in vids]}), "@type": "WebPage"}
render("grappling-events/street-jiu-jitsu/index.html", U, T2, D2, "article", OG2, "Street Jiu-Jitsu’s logo beside the date of the 2027 Saigon event", [person, website, page, ORG, *vids, faq(U, STREET_QA), *press, crumbs([("Zac Crush", SITE + "/"), ("Grappling events", HUB), ("Street Jiu Jitsu", U)])], main, JS, "a-blue")
print("built grappling events:", len(COUNTRIES), "countries,", len(COMING), "dates, and Street Jiu Jitsu")
