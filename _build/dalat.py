"""Builds /da-lat-superfights/: Zac's next grappling event, February 20, 2027, at Jiu-Jitsu Ocean Club in Tân Hà Lâm Hà, Lâm Đồng.

Facts: Zac (date and venue, Dec 23, 2026), his gym tour (assets/video/ocean-club-tour.mp4), the sign on the gym (coach Trần Đình Biển) and Google Maps (place, 53 km and a little over an hour by car from the middle of Đà Lạt).
Still open: the card, the rules, the start time and tickets. When they're set, add them to the facts, the answers and the Event data below. After the event, put the results here.
Photos: Zac's camera roll, November 27 and 28, 2026. He's happy to have the club's kids in them. No names or ages of anyone under 18.
"""
from urllib.parse import quote
from cinema import BOX, JS
from shell import CTA, PLAY, SITE, W, Z, crumbs, day, e_, faq, iso, person, pic, press, render, website

U = f"{SITE}/da-lat-superfights/"
TITLE = "Da Lat Superfights | February 20, 2027, Lâm Đồng, Vietnam"
DESC = "Da Lat Superfights is Zac Crush’s next grappling event: Saturday, February 20, 2027, at Jiu-Jitsu Ocean Club in Tân Hà, outside Đà Lạt. How to get there and how to compete."
UP = "2026-12-23"; DATE = "2027-02-20"; OG = f"{SITE}/assets/og/da-lat-superfights.jpg"
MAP = "https://maps.app.goo.gl/aytCKECHLD6Q6KNk8"; LAT, LNG = 11.7449277, 108.2073105; CID = 0xebfd082b86a481f2
WA = "https://wa.me/15406180904?text="
FIGHT = WA + quote("Hi Zac, I'd like to compete at Da Lat Superfights on February 20. My name, weight and gym:")
HELP = WA + quote("Hi Zac, I'd like to talk about sponsoring or helping with Da Lat Superfights.")
CLIPS = [
    dict(key="tour", src="/assets/video/ocean-club-tour.mp4", vtt="/assets/video/ocean-club-tour.vtt", secs=97, date="2026-12-10", pic="dl-tour", b="A walk around the gym", line="Mats, bags, bunk beds, kitchen, garden.", len="1:37",
         name="A tour of Jiu-Jitsu Ocean Club with Zac Crush", desc="Zac Crush shows you around Jiu-Jitsu Ocean Club in Tân Hà, Lâm Đồng, the home of Da Lat Superfights."),
    dict(key="seminar", id="MMaup1mS_qs", secs=21, date="2026-12-01", pic="dalat", b="Two days of wrestling", line="The seminar I taught there in November.", len="0:21",
         name="From The Jungle to Da Lat, Vietnam: 2-Day Youth Grappling Highlights!", desc="Highlights of the two-day wrestling seminar Zac Crush taught at Jiu-Jitsu Ocean Club in November 2026."),
    dict(key="road", id="vz1W6jmA-0Q", secs=21, date="2026-11-30", pic="dl-pond", b="The road from Ratanakiri", line="Over the border and up into the hills.", len="0:21",
         name="Hitting the Road From Ratanakiri to Vietnam (2-Day Wrestling Seminar in Da Lat!)", desc="Zac Crush travels from Ratanakiri, Cambodia, to Đà Lạt, Vietnam, to teach a wrestling seminar."),
    dict(key="superfight", id="iDCKg2yT3FY", wide=True, pic="corner", b="What a superfight looks like", line="Me against Michael Cox in Saigon.", len="", name="Zac Crush vs Michael Cox, Thursday Night Superfights"),
]
def card(c):
    src = f'data-id="{c["id"]}"' if "id" in c else f'data-src="{c["src"]}" data-captions-src="{c["vtt"]}"'
    return f'''        <li><button type="button" {src} {"data-wide" if c.get("wide") else "data-tall"} data-title="{e_(c['name'])}"><span class="pic">{pic(c["pic"], "(max-width: 680px) 58vw, 25vw", alt="")}{PLAY}</span><b>{e_(c['b'])}</b><span class="line">{e_(c['line'])}</span>{f'<span class="when">{c["len"]}</span>' if c["len"] else ""}</button></li>'''
FACTS = [("When", "Saturday, February 20, 2027"), ("Where", "Jiu-Jitsu Ocean Club, Tân Hà Lâm Hà, Lâm Đồng, Vietnam"), ("What", "Grappling superfights"), ("Created by", "Zac Crush, who also made Saigon Superfights"),
         ("Gym coach", "Trần Đình Biển"), ("Still to come", "The card, the rules, the start time and tickets. They’ll go up on this page.")]
QA = [("When is Da Lat Superfights?", "Saturday, February 20, 2027. The start time isn’t set yet."),
      ("Where is it?", "At Jiu-Jitsu Ocean Club in Tân Hà Lâm Hà, Lâm Đồng, in Vietnam’s Central Highlands."),
      ("Is that in the city of Đà Lạt?", "No, it’s in the hills outside it. From the middle of Đà Lạt it’s about 53 km, a little over an hour by car, so plan your ride and your hotel around that."),
      ("Can I compete?", "Message Zac on WhatsApp with your name, your weight and where you train."),
      ("Can I just come and watch?", "Yes, come. Say hello to Zac and the jungle team. If you have a story, he’ll have a microphone."),
      ("Who’s behind it?", "Zac Crush. He created Saigon Superfights, which ran five times between 2024 and 2025, and Phnom Penh Superfights in Cambodia.")]
nl = "\n"
main = f'''    <section class="page-hero hero-pic t-viet" aria-labelledby="h-dl">
      <div class="wrap">
        <div>
          <span class="star" aria-hidden="true"></span>
          <nav class="crumbs" aria-label="Breadcrumb"><a href="/schedule/">Schedule</a><span aria-hidden="true">/</span><span aria-current="page">Da Lat Superfights</span></nav>
          <h1 id="h-dl">Da Lat Superfights</h1>
          <p class="lede">Grappling goes up into the hills. Come and compete, or come and watch.</p>
          <div class="meta"><time datetime="{DATE}">Saturday, February 20, 2027</time><span>Jiu-Jitsu Ocean Club, Lâm Đồng</span></div>
          <div class="btns"><a class="btn primary" href="{e_(FIGHT)}" target="_blank" rel="noopener">I want to compete</a><a class="btn" href="#map">How to get there</a></div>
        </div>
        {pic("dl-coach", "(max-width: 960px) 100vw, 50vw", "tall", "eager")}
      </div>
    </section>

    <section aria-labelledby="h-gym">
      <div class="wrap two">
        <div class="prose">
          <h2 id="h-gym">In November I came to teach. In February I’m back with matches.</h2>
          <p>Jiu-Jitsu Ocean Club has a huge open mat, a row of heavy bags and whole families who train together. I taught two days of wrestling there.</p>
          <p>There’s a kitchen, a garden for the barbecue and three bunk rooms where fighters can stay. It gets cool up there at night, so bring a hoodie.</p>
        </div>
        <dl class="facts">
{nl.join(f"          <div><dt>{e_(a)}</dt><dd>{e_(b)}</dd></div>" for a, b in FACTS)}
        </dl>
      </div>
    </section>

    <section class="air" aria-label="The team at Ocean Club">
      <figure class="team">{pic("dl-group", "100vw")}<figcaption>Ocean Club’s very serious team photo, November 28, 2026</figcaption></figure>
    </section>

    <section class="fresh" id="videos" aria-labelledby="h-vids">
      <div class="wrap">
        <div class="head-row">
          <h2 id="h-vids">See the place first</h2>
          <p>Tap one and it plays right here.</p>
        </div>
      </div>
      <ul class="reels four" tabindex="0" aria-label="Videos about Da Lat Superfights and Ocean Club">
{nl.join(card(c) for c in CLIPS)}
      </ul>
    </section>

    <section id="map" class="t-mist" aria-labelledby="h-map">
      <div class="wrap split media-left">
        <div class="map">
          <iframe title="Map: Jiu-Jitsu Ocean Club in Tân Hà Lâm Hà, Lâm Đồng, the home of Da Lat Superfights"
            src="https://maps.google.com/maps?cid={CID}&amp;z=14&amp;hl=en&amp;output=embed"
            loading="lazy" referrerpolicy="no-referrer-when-downgrade" allowfullscreen></iframe>
        </div>
        <div>
          <h2 id="h-map">It’s not in the city. That’s the good part.</h2>
          <p class="lede">Ocean Club is in Tân Hà, in the hills of Lâm Đồng. From the middle of Đà Lạt it’s about 53 km, a little over an hour by car.</p>
          <div class="btns"><a class="btn primary" href="{MAP}" target="_blank" rel="noopener">Open in Google Maps</a><a class="btn" href="{e_(HELP)}" target="_blank" rel="noopener">Sponsor or help out</a></div>
        </div>
      </div>
    </section>

    <section aria-labelledby="h-before">
      <div class="wrap">
        <div class="head-row"><h2 id="h-before">Where it comes from</h2><p>FightBook wrote <a class="lnk" href="https://www.fightbookmma.com/zac-crush-saigon-superfights-vietnam/" target="_blank" rel="noopener">the whole story</a>. Or see <a class="lnk" href="/schedule/">where I’ll be next</a>.</p></div>
        <div class="eps-grid">
          <a class="epc" href="/saigon-superfights/">
            <span class="pic">{pic("mcring", "(max-width: 960px) 100vw, 33vw", alt="")}</span>
            <span class="top"><span>2024 to 2025</span><span>Saigon</span></span>
            <h3>Saigon Superfights</h3>
            <p>Five events, with every card and video.</p>
          </a>
          <a class="epc" href="/vietnam-grappling-invitational/">
            <span class="pic">{pic("hoian", "(max-width: 960px) 100vw, 33vw", alt="")}</span>
            <span class="top"><span>June 22, 2025</span><span>Hội An</span></span>
            <h3>Vietnam Grappling Invitational</h3>
            <p>Six matches in a bamboo ring.</p>
          </a>
          <a class="epc" href="/cambodia/">
            <span class="pic">{pic("pp-laugh", "(max-width: 960px) 100vw, 33vw", alt="")}</span>
            <span class="top"><span>Cambodia</span><span>Phnom Penh</span></span>
            <h3>Phnom Penh Superfights</h3>
            <p>The same idea, across the border.</p>
          </a>
        </div>
      </div>
    </section>

    <section id="answers" aria-labelledby="h-qa">
      <div class="wrap">
        <h2 id="h-qa">Quick answers</h2>
        <div class="answers">
{nl.join(f'          <div><h3>{e_(q)}</h3><p>{e_(a)}</p></div>' for q, a in QA)}
        </div>
      </div>
    </section>

{CTA}
{BOX}'''

gym = {"@type": ["SportsActivityLocation", "ExerciseGym"], "@id": U + "#ocean-club", "name": "Jiu-Jitsu Ocean Club", "description": "Jiu-jitsu, boxing, wrestling and MMA gym in Tân Hà Lâm Hà, Lâm Đồng, Vietnam.",
       "address": {"@type": "PostalAddress", "addressLocality": "Tân Hà Lâm Hà", "addressRegion": "Lâm Đồng", "addressCountry": "VN"}, "geo": {"@type": "GeoCoordinates", "latitude": LAT, "longitude": LNG}, "hasMap": MAP}
event = {"@type": "SportsEvent", "@id": U + "#event", "name": "Da Lat Superfights", "alternateName": "Đà Lạt Superfights", "url": U, "sport": "Grappling", "startDate": DATE, "endDate": DATE, "location": gym, "organizer": Z, "inLanguage": "en",
         "description": "Grappling superfights in the hills outside Đà Lạt, Vietnam, created by Zac Crush.", "image": [OG, f"{SITE}/assets/img/z/dl-coach-1600.webp"],
         "eventStatus": "https://schema.org/EventScheduled", "eventAttendanceMode": "https://schema.org/OfflineEventAttendanceMode"}
def video(c):
    n = {"@type": "VideoObject", "@id": f"{U}#{c['key']}-video", "name": c["name"], "description": c["desc"], "url": U + "#videos", "uploadDate": (UP if "src" in c else c["date"]) + "T00:00:00+07:00", "duration": iso(c["secs"]), "actor": Z, "inLanguage": "en"}
    if "id" in c: return {**n, "thumbnailUrl": f"https://i.ytimg.com/vi/{c['id']}/oar2.jpg", "embedUrl": f"https://www.youtube.com/embed/{c['id']}"}
    return {**n, "thumbnailUrl": f"{SITE}/assets/video/ocean-club-tour.jpg", "contentUrl": SITE + c["src"]}
page = {"@type": "WebPage", "@id": U + "#page", "url": U, "name": TITLE, "headline": "Da Lat Superfights, February 20, 2027", "description": DESC, "inLanguage": "en", "isPartOf": {"@id": website["@id"]}, "about": {"@id": event["@id"]}, "mainEntity": {"@id": event["@id"]}, "author": Z,
        "breadcrumb": {"@id": U + "#breadcrumb"}, "datePublished": UP, "dateModified": UP, "video": [{"@id": f"{U}#{c['key']}-video"} for c in CLIPS if "desc" in c], "hasPart": {"@id": U + "#answers"}, "primaryImageOfPage": OG}
nodes = [person, website, page, event, *(video(c) for c in CLIPS if "desc" in c), faq(U, QA), *press, crumbs([("Zac Crush", SITE + "/"), ("Schedule", SITE + "/schedule/"), ("Da Lat Superfights", U)])]
render("da-lat-superfights/index.html", U, TITLE, DESC, "website", OG, "Da Lat Superfights, February 20, 2027, with Zac Crush and the coach of Jiu-Jitsu Ocean Club", nodes, main, JS, "a-viet")
print("built the Da Lat Superfights page")
