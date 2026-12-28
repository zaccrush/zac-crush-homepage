"""Builds /schedule/ (where Zac and the jungle team will be) and its calendar file from data/next_dates.py. Also stops(), the band on the homepage.

Sources: Zac, Dec 23, 2026. Jasper Paas, the federation and the 230 entries: khmertimeskh.com. Road to Vortex: Hun Chanreach’s post of Dec 18, 2026 and thejunglegrind.com/bam-bam. Street Jiu Jitsu: street-jiujitsu.com.
"""
import datetime, re, sys
from urllib.parse import quote
from shell import CTA, DATA, ROOT, SITE, Z, crumbs, e_, faq, person, pic, press, render, website
sys.path.insert(0, str(DATA))
import prices as P
from next_dates import DATES, WA, hours

U = f"{SITE}/schedule/"
TITLE = "Competition Schedule | Where to Meet Zac Crush"
DESC = "Where Zac Crush and the Jungle Grind team will be next in Cambodia and Vietnam, including Da Lat Superfights on February 20, 2027. Come and tell your story."
UP = "2026-12-23"
nl = "\n"
HIDE = '''    // A date goes away by itself the day after (Vietnam time).
    document.querySelectorAll('[data-ends]').forEach(function (li) { if (Date.now() > Date.parse(li.dataset.ends + 'T23:59:59+07:00')) li.hidden = true; });'''

def when(d): return f'<time class="day{"" if d["fixed"] else " soon"}" datetime="{d["start"]}"><b>{d["big"]}</b> <span>{d["rest"]}</span>' + (f"<span>{d['weekday']}</span>" if d["weekday"] else "") + "</time>"
def link(t, u):
    out = ' target="_blank" rel="noopener"' if u.startswith("http") else ""
    return f'<a class="btn" href="{e_(u)}"{out}>{e_(t)}</a>'
def nb(t): return re.sub(r"(Jiu[- ]Jitsu)", r'<span class="jj">\1</span>', e_(t))      # never break "Jiu-Jitsu" over two lines
def mark(d):
    if "logo" not in d: return ""
    f, w, h, whose = d["logo"]; return f'<img class="date-logo" src="{f}" alt="{e_(whose)} logo" width="{w}" height="{h}" loading="lazy" decoding="async">\n            '
def row(d):
    return f'''        <li class="date {d['tone']}" id="{d['key']}" data-ends="{d['ends']}">
          {when(d)}
          <div>
            {mark(d)}<h3>{nb(d['name'])}</h3>
            <p class="at">{e_(d['place'])}{"<br>" + hours(d) if hours(d) else ""}</p>
            <p>{e_(d['words'])}</p>
            <div class="btns">{"".join(link(*x) for x in d['links'])}</div>
          </div>
          <div class="pic" style="--at:{d['pos']}">{pic(d['pic'], "(max-width: 800px) 100vw, 40vw")}</div>
        </li>'''
def stops():
    """The band on the homepage."""
    def one(d):
        href = "/da-lat-superfights/" if d["key"] == "da-lat-superfights" else f"/schedule/#{d['key']}"
        return f'''          <li data-ends="{d['ends']}"><a class="next{' mine' if d['key'] == 'da-lat-superfights' else ''}" href="{href}"><time datetime="{d['start']}">{d['short']}</time><b>{nb(d['name'])}</b><span>{e_(d['line'])}</span></a></li>'''
    return f'''    <section class="t-deep" id="next-stops" aria-labelledby="h-stops">
      <div class="wrap">
        <div class="head-row"><h2 id="h-stops">Next stops</h2><p>The jungle team and I will be at all of these. Come and tell me your story, and you could be on this site. <a class="lnk" href="/schedule/">The whole schedule</a></p></div>
        <ol class="nexts">
{nl.join(one(d) for d in DATES)}
        </ol>
        <p class="lede" style="margin-top:32px">Coming out here to train or compete? I made lists: <a class="lnk" href="/gyms/vietnam/">BJJ and MMA gyms in Vietnam</a>, <a class="lnk" href="/gyms/cambodia/">Cambodia</a>, <a class="lnk" href="/gyms/malaysia/">Malaysia</a> and <a class="lnk" href="/gyms/indonesia/">Bali</a>, and the <a class="lnk" href="/grappling-events/">grappling events coming up in 2027</a>.</p>
      </div>
    </section>'''

QA = [("Where can I meet Zac Crush?", "At Road to Vortex in Phnom Penh on December 28, 2026, at Cambodia’s jiu-jitsu nationals in early February 2027, at Da Lat Superfights on February 20, 2027 and at Street Jiu Jitsu in Saigon on February 27, 2027."),
      ("How do I get my story on this site?", "Come and talk to him at an event, or message him on WhatsApp first. He interviews fighters, coaches, promoters and anyone else with something to tell."),
      ("Who are the jungle team?", "The fighters who train at Zac’s gym, Jungle Grind MMA, in Banlung, Ratanakiri. Local Cambodians train there for free. Bam Bam was the first to fight."),
      ("What time does Road to Vortex start?", "The gates open at 6:30 pm and it goes live at 7:30 pm, on Monday, December 28, 2026, at MPL Arena in Phnom Penh. Entry is free for everyone."),
      ("Who organizes Road to Vortex?", "Hun Chanreach, the CEO of Cambodian Top Team, the MMA gym in Phnom Penh."),
      ("What is Street Jiu Jitsu?", "A Korean jiu-jitsu promotion that runs tournaments across South Korea. Alex Jung and Team Shark are hosting it in Saigon on February 27, 2027."),
      ("Who runs Cambodia’s jiu-jitsu nationals?", "Jasper Paas. He founded Kiri Jiu Jitsu in Phnom Penh and is vice-president of the Ju-Jitsu Federation of Cambodia."),
      ("Can I compete at Da Lat Superfights?", "Yes. Any belt, or no belt at all. Sign up at zaccrush.com/da-lat-superfights with your name, belt, weight, gym and phone number. If you’re under 18, a parent signs you up.")]
SOURCES = [("Road to Vortex and its nine fights (FightBook MMA)", "https://www.fightbookmma.com/road-to-vortex-december-28-2026-fight-card/"),
           ("How Road to Vortex leads to the Vortex Pro League (FightBook MMA)", "https://www.fightbookmma.com/how-to-fight-cambodia-road-to-vortex/"),
           ("Hun ChanReach, from Brooklyn to Phnom Penh (FightBook MMA)", "https://www.fightbookmma.com/hun-chanreach-cambodia-vortex-mma/"),
           ("The Road to Vortex fight card, posted by Hun Chanreach (Facebook)", "https://www.facebook.com/kun.khmer.3/posts/the-official-road-to-vortex-fight-card-rtv-dont-forget-to-come-and-join-our-even/29531036316553947/"),
           ("Record entries for Cambodia’s 4th Ju-Jitsu National Championship (Khmer Times)", "https://www.khmertimeskh.com/501855205/record-entries-give-a-fillip-to-upcoming-ju-jitsu-championship/"),
           ("Street Jiu Jitsu’s tournament schedule, in Korean", "https://www.street-jiujitsu.com/"),
           ("Bam Bam’s fighter page (The Jungle Grind)", "https://thejunglegrind.com/bam-bam")]
HELLO = WA + quote("Hi Zac, I'm coming to one of your events and I have a story for you.")
main = f'''    <section class="page-hero hero-pic t-mist" aria-labelledby="h-sch">
      <div class="wrap">
        <div>
          <h1 id="h-sch">Come and find me.</h1>
          <p class="lede">This is where the jungle team and I will be next. If you’re there, say hello. Bring your story too, because it could end up on this site.</p>
          <div class="btns"><a class="btn primary" href="#dates">See the dates</a><a class="btn" href="/schedule/zac-crush.ics">Add them to your calendar</a></div>
        </div>
        {pic("medal", "(max-width: 960px) 100vw, 50vw", "", "eager")}
      </div>
    </section>

    <section class="dates" id="dates" aria-labelledby="h-dates">
      <h2 class="sr-only" id="h-dates">Competition schedule</h2>
      <ol>
{nl.join(row(d) for d in DATES)}
      </ol>
    </section>

    <section class="snug" aria-label="More events">
      <div class="wrap"><div class="site-cta top"><p>Looking for a match of your own? Here’s who runs grappling in Vietnam, Cambodia, Thailand and Malaysia.</p><div class="btns"><a class="btn primary" href="/grappling-events/">See every event</a></div></div></div>
    </section>

    <section class="snug" data-ends="{P.CAMP_WHEN[1]}" aria-label="Train first">
      <div class="wrap"><div class="site-cta top"><p>Want to get ready first? Train with me in Banlung, {P.CAMP_WHEN[0]}, from ${P.CAMPS[0][2]}.</p><div class="btns"><a class="btn primary" href="/the-jungle-grind/#camp">See the trips</a></div></div></div>
    </section>

    <section class="snug" aria-label="Sponsors">
      <div class="wrap"><div class="site-cta top"><p>Want your business’s name on the next fight night?</p><div class="btns"><a class="btn primary" href="/sponsor/">Sponsor Da Lat Superfights</a></div></div></div>
    </section>

    <section class="half flip t-mist" id="your-story" aria-labelledby="h-you">
      <div>
        <h2 id="h-you">Got a story? I’ve got a mic.</h2>
        <p class="lede">Fighter, coach, referee, somebody’s mom. Find me between matches and tell me how you got here.</p>
        <ul class="plain">
          <li>Tell me you’re coming, or just walk up</li>
          <li>We talk, on camera if you like</li>
          <li>You join the people on this site</li>
        </ul>
        <div class="btns"><a class="btn primary" href="{e_(HELLO)}" target="_blank" rel="noopener">Tell me you’re coming</a><a class="btn" href="/#people">Meet the people so far</a></div>
      </div>
      <div class="pic wide">{pic("on-set-smile", "(max-width: 800px) 100vw, 53vw")}</div>
    </section>

    <section id="answers" aria-labelledby="h-qa">
      <div class="wrap">
        <h2 id="h-qa">Quick answers</h2>
        <div class="answers">
{nl.join(f'          <div><h3>{e_(q)}</h3><p>{e_(a)}</p></div>' for q, a in QA)}
        </div>
      </div>
    </section>

    <section aria-labelledby="h-src">
      <div class="wrap">
        <h2 id="h-src">Sources</h2>
        <ul class="srcs">
{nl.join(f'          <li><a href="{e_(u)}" target="_blank" rel="noopener">{e_(t)}</a></li>' for t, u in SOURCES)}
        </ul>
      </div>
    </section>

{CTA}'''

LIVE = {"eventStatus": "https://schema.org/EventScheduled", "eventAttendanceMode": "https://schema.org/OfflineEventAttendanceMode"}
def who(n, **k): return {"@type": "Person", "name": n, **k}
HOSTS = {"road-to-vortex": [who("Hun Chanreach", jobTitle="CEO", worksFor={"@type": "SportsOrganization", "name": "Cambodian Top Team"}), {"@type": "SportsOrganization", "name": "Vortex"}],
         "cambodia-nationals": {"@type": "SportsOrganization", "name": "Ju-Jitsu Federation of Cambodia", "member": who("Jasper Paas")},
         "street-jiu-jitsu-saigon": [who("Alex Jung"), {"@type": "SportsTeam", "name": "Team Shark"}, {"@type": "SportsOrganization", "@id": f"{SITE}/grappling-events/street-jiu-jitsu/#org", "name": "Street Jiu-Jitsu", "url": "https://www.street-jiujitsu.com/"}]}
def event(d):
    if d["key"] == "da-lat-superfights": return {"@id": f"{SITE}/da-lat-superfights/#event"}
    land = {"KH": "Cambodia", "VN": "Vietnam"}[d["country"]]
    n = {"@type": "SportsEvent", "@id": U + "#" + d["key"], "name": d["name"], "url": U + "#" + d["key"], "startDate": d["start"], "sport": d["sport"], "description": d["words"], "image": f"{SITE}/assets/og/zac-crush-schedule.jpg",
         "location": {"@type": "Place", "name": d["venue"] or d["city"] or land, "address": {"@type": "PostalAddress", **({"addressLocality": d["city"]} if d["city"] else {}), "addressCountry": d["country"]}}, "organizer": HOSTS[d["key"]], "attendee": Z, **LIVE}
    if d["fixed"]: n["endDate"] = d["ends"]
    if d.get("free"): n["isAccessibleForFree"] = True
    if "live" in d: n["startDate"] = f"{d['start']}T{d['live']}:00+07:00"
    if "gates" in d: n["doorTime"] = f"{d['start']}T{d['gates']}:00+07:00"
    return n
events = [event(d) for d in DATES]
page = {"@type": "CollectionPage", "@id": U + "#page", "url": U, "name": TITLE, "headline": "Where to meet Zac Crush and the Jungle Grind team", "description": DESC, "inLanguage": "en", "isPartOf": {"@id": website["@id"]}, "about": Z, "author": Z,
        "mainEntity": {"@id": U + "#list"}, "breadcrumb": {"@id": U + "#breadcrumb"}, "datePublished": UP, "dateModified": UP, "primaryImageOfPage": f"{SITE}/assets/og/zac-crush-schedule.jpg",
        "speakable": {"@type": "SpeakableSpecification", "cssSelector": ["#h-sch", ".hero-pic .lede", ".date h3", ".date .at"]}}
items = {"@type": "ItemList", "@id": U + "#list", "name": "Zac Crush’s competition schedule", "numberOfItems": len(DATES), "itemListElement": [{"@type": "ListItem", "position": i, "name": d["name"], "item": {"@id": n["@id"]}} for i, (d, n) in enumerate(zip(DATES, events), 1)]}
import dalat                                           # builds /da-lat-superfights/ and holds that event's full details
nodes = [person, website, page, items, *(n for n in events if len(n) > 1), dalat.event, faq(U, QA), *press, crumbs([("Zac Crush", SITE + "/"), ("Schedule", U)])]
render("schedule/index.html", U, TITLE, DESC, "website", f"{SITE}/assets/og/zac-crush-schedule.jpg", "Where to meet Zac Crush next: dates in Cambodia and Vietnam", nodes, main, HIDE, "a-red")

# ---------- the calendar file: the dates that are fixed ----------
def esc(t): return t.replace("\\", "\\\\").replace(",", "\\,").replace(";", "\\;")
def fold(l):
    b, out = l.encode(), []
    while len(b) > 73:
        k = 73
        while b[k] & 0xC0 == 0x80: k -= 1
        out.append(b[:k]); b = b" " + b[k:]
    return b"\r\n".join([*out, b])
def first(d, end):
    """All day, or from the moment the gates open when we know it. Vietnam and Cambodia are both UTC+7."""
    t = d.get("gates") or d.get("live")
    if not t: return [f"DTSTART;VALUE=DATE:{d['start'].replace('-', '')}", f"DTEND;VALUE=DATE:{end:%Y%m%d}"]
    return [f"DTSTART:{datetime.datetime.fromisoformat(f'{d['start']}T{t}') - datetime.timedelta(hours=7):%Y%m%dT%H%M%SZ}"]
L = ["BEGIN:VCALENDAR", "VERSION:2.0", "PRODID:-//zaccrush.com//schedule//EN", "CALSCALE:GREGORIAN", "METHOD:PUBLISH", "X-WR-CALNAME:Zac Crush"]
for d in DATES:
    if not d["fixed"]: continue
    end = datetime.date.fromisoformat(d["ends"]) + datetime.timedelta(days=1)
    L += ["BEGIN:VEVENT", f"UID:{d['key']}@zaccrush.com", "DTSTAMP:20261223T000000Z", *first(d, end),
          "SUMMARY:" + esc(d["name"]), "LOCATION:" + esc(d["place"].replace(". Venue to come", "")), "DESCRIPTION:" + esc((hours(d).replace("\u00a0", " ") + " " + d.get("plain", d["words"])).strip()), f"URL:{U}#{d['key']}", "END:VEVENT"]
(ROOT / "schedule/zac-crush.ics").write_bytes(b"\r\n".join(fold(x) for x in [*L, "END:VCALENDAR"]) + b"\r\n")
print("built the schedule,", len(DATES), "dates")
