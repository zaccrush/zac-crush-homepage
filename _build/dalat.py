"""Builds /da-lat-superfights/: Zac's next grappling event, February 20, 2027, at Jiu-Jitsu Ocean Club in Tân Hà Lâm Hà, Lâm Đồng.

Facts: Zac (date and venue, Dec 23, 2026), his gym tour (assets/video/ocean-club-tour.mp4), the sign on the gym (coach Trần Đình Biển) and Google Maps (place, 53 km and a little over an hour by car from the middle of Đà Lạt).
Still open: the card, the rules, the start time and tickets. When they're set, add them to the facts, the answers and the Event data below. After the event, put the results here.
Photos: Zac's camera roll, November 27 and 28, 2026. He's happy to have the club's kids in them. No names or ages of anyone under 18.

The form and the wall (Zac, Dec 24, 2026: dead easy, show who registered, and let people say what they want: "I'm a white belt who will take a match with any purple").
#join: tap your belt, who you want and a twist, and a live card writes the sentence. Or take somebody's challenge, and choose the submission or the start if they offered that. #wall: matches Zac has confirmed, open challenges with votes, and everyone else on tape.
Words: netlify/lib/dalat-words.mjs (English and Vietnamese). Sentences: netlify/lib/dalat-say.mjs. Rules and storage: netlify/lib/dalat.mjs. Page scripts: templates/dalat.js and templates/dalat-poster.js.
"""
import json, re
from offers import low, usd
from urllib.parse import quote
from cinema import BOX, JS
from shell import CTA, HERE, PLAY, ROOT, SITE, W, Z, crumbs, day, e_, faq, iso, person, pic, press, render, website

U = f"{SITE}/da-lat-superfights/"
TITLE = "Da Lat Superfights | February 20, 2027, Lâm Đồng, Vietnam"
DESC = "Da Lat Superfights is Zac Crush’s next grappling event: Saturday, February 20, 2027, at Jiu-Jitsu Ocean Club in Tân Hà, outside Đà Lạt. Put up a challenge, or take one."
UP = "2026-12-23"; DATE = "2027-02-20"; OG = f"{SITE}/assets/og/da-lat-superfights.jpg"
MAP = "https://maps.app.goo.gl/aytCKECHLD6Q6KNk8"; LAT, LNG = 11.7449277, 108.2073105; CID = 0xebfd082b86a481f2
WA = "https://wa.me/15406180904?text="
FIGHT = WA + quote("Hi Zac, I'd like to sign up for Da Lat Superfights on February 20. My name, gym and weight:")
HELP = WA + quote("Hi Zac, I'd like to help with Da Lat Superfights.")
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
FACTS = [("When", "Saturday, February 20, 2027"), ("Where", "Jiu-Jitsu Ocean Club, Tân Hà Lâm Hà, Lâm Đồng, Vietnam"), ("What", "Grappling superfights, and you make the matches"), ("Created by", "Zac Crush, who also made Saigon Superfights"),
         ("Gym coach", "Trần Đình Biển"), ("Still to come", "The card, the rules, the start time and tickets. They’ll go up on this page.")]
QA = [("When is Da Lat Superfights?", "Saturday, February 20, 2027. The start time isn’t set yet."),
      ("Where is it?", "At Jiu-Jitsu Ocean Club in Tân Hà Lâm Hà, Lâm Đồng, in Vietnam’s Central Highlands."),
      ("Is that in the city of Đà Lạt?", "No, it’s in the hills outside it. From the middle of Đà Lạt it’s about 53 km, a little over an hour by car, so plan your ride and your hotel around that."),
      ("How do the matches get made?", "You make them. Put up a challenge on this page: your belt, who you want, and a twist if you’d like one. When somebody takes it, Zac checks it with both of you. Once you’ve both said yes, it’s on."),
      ("What kind of challenge can I put up?", "Something you’d want to watch. “I’m a white belt. I’ll take any purple belt.” Or “I’m a black belt. Anyone under brown belt can choose how I must submit them.” You can also write your own, and Zac reads those before they go up."),
      ("Can I compete?", "Yes, if you’re 18 or over: put up a challenge or take one. For anyone under 18, a parent signs up and Zac helps find them a match."),
      ("Who can come?", "Everyone. Adults, children and every gym in Vietnam are invited."),
      ("Can I just come and watch?", "Yes, come. Say hello to Zac and the jungle team. If you have a story, he’ll have a microphone."),
      ("Can my gym or business sponsor it?", f"Yes. There are three packages, from {usd(low)}. They’re all at zaccrush.com/sponsor."),
      ("Who’s behind it?", "Zac Crush. He created Saigon Superfights, which ran five times between 2024 and 2025, and Phnom Penh Superfights in Cambodia.")]
nl = "\n"
LIB = ROOT / "netlify/lib"
WORDS = json.loads(re.search(r"^export default (\{.*\});\s*$", (LIB / "dalat-words.mjs").read_text(), re.S | re.M)[1])
def ui(k): return e_(WORDS["ui"][k]["en"], quote=True)
# A tied belt: small on the buttons (tied), and just the knot on the cards, where CSS draws the rest across the card. Colours come from the b-* classes.
SHAPES = '''    <svg width="0" height="0" class="shapes" aria-hidden="true"><symbol id="tied" viewBox="0 0 120 62"><g stroke="currentColor" stroke-width="3" stroke-linejoin="round"><path class="dye" d="M52 24 30 55 45 60 66 30ZM68 24 90 55 75 60 54 30Z"/><path class="bar" stroke="none" d="M79 40 85.6 49.4 71 53 64.5 44Z"/><path class="dye" d="M3 11H117V28H3Z"/><path class="dye" d="M45 6H75L71 34H49Z"/></g></symbol>
      <symbol id="knot" viewBox="0 0 100 92"><g stroke="#0a1f3a" stroke-width="3" stroke-linejoin="round"><path class="dye" d="M36 30 8 84 28 90 54 38ZM64 30 92 84 72 90 46 38Z"/><path class="bar" stroke="none" d="M77.4 55.9 85.8 72.1 66.3 78.6 58.5 63Z"/><path class="dye" d="M26 6H74L67 40H33Z"/></g></symbol></svg>'''
main = f'''    <section class="page-hero hero-pic t-viet" aria-labelledby="h-dl">
      <div class="wrap">
        <div>
          <span class="star" aria-hidden="true"></span>
          <nav class="crumbs" aria-label="Breadcrumb"><a href="/schedule/">Schedule</a><span aria-hidden="true">/</span><span aria-current="page">Da Lat Superfights</span></nav>
          <h1 id="h-dl">Da Lat Superfights</h1>
          <p class="lede">Grappling goes up into the hills. Say who you want, and let’s see who steps up.</p>
          <div class="meta"><time datetime="{DATE}">Saturday, February 20, 2027</time><span>Jiu-Jitsu Ocean Club, Lâm Đồng</span></div>
          <div class="btns"><a class="btn primary" href="#join">Call your shot</a><a class="btn" href="#map">How to get there</a></div>
        </div>
        {pic("dl-coach", "(max-width: 960px) 100vw, 50vw", "tall", "eager")}
      </div>
    </section>

{SHAPES}
    <section class="t-deep" id="join" aria-labelledby="h-join" data-closes="2027-02-21T00:00:00+07:00">
      <div class="wrap">
        <div class="call-top"><h2 id="h-join" data-t="h">{ui("h")}</h2><div class="langs" role="group" aria-label="Language"><button type="button" data-lang="en" lang="en" aria-pressed="true">English</button><button type="button" data-lang="vi" lang="vi" aria-pressed="false">Tiếng Việt</button></div></div>
        <p class="lede" data-t="lede">{ui("lede")}</p>
        <p class="waiting" hidden><a class="lnk" href="#wall"></a></p>
        <form class="call" novalidate aria-labelledby="h-join" hidden>
          <div class="taps">
            <fieldset data-on="compete kid watch"><legend class="sr-only" data-t="kindL">{ui("kindL")}</legend><div class="opts trio">
{nl.join(f'              <label class="opt"><input type="radio" name="kind" value="{k}"{" checked" if k == "compete" else ""}><span><b data-t="{k}">{ui(k)}</b> <small data-t="{k}S">{ui(k + "S")}</small></span></label>' for k in ("compete", "kid", "watch"))}
            </div></fieldset>
            <div class="banner" data-on="take" tabindex="-1" hidden><b></b><p></p><button type="button" class="plain-btn" data-t="never">{ui("never")}</button></div>
            <fieldset data-on="compete take"><legend data-t="beltL">{ui("beltL")}</legend><div class="opts belts" data-opts="belt"></div><small class="err" id="jn-belt-e" role="alert"></small></fieldset>
            <fieldset class="picking" data-on="take" hidden><legend></legend><div class="opts pair" data-opts="pick"></div><small class="err" id="jn-pick-e" role="alert"></small></fieldset>
            <fieldset data-on="compete"><legend><span data-t="wantL">{ui("wantL")}</span> <small data-t="wantS">{ui("wantS")}</small></legend><div class="opts belts" data-opts="want"></div><label class="tick"><input type="checkbox" name="women" value="yes"><span data-t="women">{ui("women")}</span></label></fieldset>
            <fieldset data-on="compete"><legend><span data-t="twistL">{ui("twistL")}</span> <small data-t="twistS">{ui("twistS")}</small></legend><div class="opts pair" data-opts="twist"></div>
              <div class="own" hidden><label for="jn-own" data-t="ownL">{ui("ownL")}</label><textarea id="jn-own" name="own" rows="2" maxlength="140" data-tp="ownP" placeholder="{ui("ownP")}" aria-describedby="jn-own-e jn-own-s"></textarea><small class="err" id="jn-own-e"></small><small id="jn-own-s" data-t="ownS">{ui("ownS")}</small></div>
              <button type="button" class="btn dice" data-t="dice">{ui("dice")}</button></fieldset>
          </div>
          <div class="mock" data-on="compete take"><h3 class="sr-only" data-t="card">{ui("card")}</h3><div class="slot"></div><p class="sr-only said" role="status"></p></div>
          <div class="details">
            <div><label for="jn-name" data-t="name" data-t-kid="nameKid">{ui("name")}</label><input id="jn-name" name="name" type="text" autocomplete="name" maxlength="40" enterkeyhint="next" aria-describedby="jn-name-e" required><small class="err" id="jn-name-e"></small></div>
            <div><label for="jn-gym" data-t="gym">{ui("gym")}</label><input id="jn-gym" name="gym" type="text" autocomplete="organization" maxlength="50" enterkeyhint="next" data-tp="gymP" placeholder="{ui("gymP")}" aria-describedby="jn-gym-e"><small class="err" id="jn-gym-e"></small></div>
            <div data-on="compete take kid"><label for="jn-weight" data-t="weight" data-t-kid="weightKid">{ui("weight")}</label><input id="jn-weight" name="weight" type="text" inputmode="decimal" autocomplete="off" maxlength="8" enterkeyhint="next" aria-describedby="jn-weight-e"><small class="err" id="jn-weight-e"></small></div>
            <div data-on="compete take kid"><label for="jn-phone" data-t="phone" data-t-kid="phoneKid">{ui("phone")}</label><input id="jn-phone" name="phone" type="text" inputmode="tel" autocomplete="tel" maxlength="24" enterkeyhint="done" aria-describedby="jn-phone-e jn-note"><small class="err" id="jn-phone-e"></small></div>
            <div class="trap" aria-hidden="true"><label for="jn-website">Leave this empty</label><input id="jn-website" name="website" type="text" tabindex="-1" autocomplete="off"></div>
            <div class="wide"><button class="btn primary" type="submit">{ui("goCompete")}</button><p class="oops" role="alert" hidden></p><small class="note" id="jn-note">{ui("noteCompete")}</small></div>
          </div>
        </form>
        <div class="joined" tabindex="-1" hidden><div><h3></h3><p class="then"></p><p class="wait" data-t="ownWait" hidden>{ui("ownWait")}</p><div class="btns"><button class="btn primary" type="button" data-share>{ui("share")}</button><a class="btn" data-save download="da-lat-superfights.jpg" hidden>{ui("save")}</a><button class="btn" type="button" data-more data-t="more">{ui("more")}</button></div></div><div class="mine" hidden></div></div>
        <p class="nojs">The form needs JavaScript. You can also <a class="lnk" href="{e_(FIGHT)}" target="_blank" rel="noopener">sign up on WhatsApp</a>.</p>
      </div>
    </section>

    <section class="t-deep" id="wall" aria-labelledby="h-wall">
      <div class="wrap">
        <div data-part="on" hidden><h2 data-t="on">{ui("on")}</h2><div class="dares on-list"></div></div>
        <div data-part="open" hidden><div class="head-row"><h2 id="h-wall" data-t="wall">{ui("wall")}</h2><p class="tally" role="status"></p></div><p class="empty lede">{ui("loading")}</p><div class="dares open-list"></div><button class="btn" type="button" data-all hidden></button></div>
        <div data-part="also" hidden><h3 data-t="also">{ui("also")}</h3><ul class="tapes"></ul></div>
      </div>
    </section>

    <section aria-labelledby="h-gym">
      <div class="wrap two">
        <div class="prose">
          <h2 id="h-gym">In November I came to teach. In February I’m back with matches.</h2>
          <p>Jiu-Jitsu Ocean Club has a huge open mat, a row of heavy bags and whole families who train together. I taught two days of wrestling there.</p>
          <p>There’s a kitchen, a garden for the barbecue and three bunk rooms where fighters can stay. It gets cool up there at night, so bring a hoodie.</p>
          <div class="btns"><a class="btn" href="/gyms/vietnam/ocean-club/">Meet Ocean Club</a></div>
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
          <div class="btns"><a class="btn primary" href="{MAP}" target="_blank" rel="noopener">Open in Google Maps</a><a class="btn" href="{e_(HELP)}" target="_blank" rel="noopener">Help out</a></div>
        </div>
      </div>
    </section>

    <section class="t-deep" id="sponsor" aria-labelledby="h-back">
      <div class="wrap">
        <div class="head-row"><h2 id="h-back">Put your name on it</h2><p>Your banner on the wall, your name on a match, or the whole event. From {usd(low)}.</p></div>
        <div class="btns"><a class="btn primary" href="/sponsor/">See the packages</a></div>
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
         "description": "Grappling superfights in the hills outside Đà Lạt, Vietnam, created by Zac Crush. Grapplers put up their own challenges, and somebody takes them.", "image": [OG, f"{SITE}/assets/img/z/dl-coach-1600.webp"],
         "eventStatus": "https://schema.org/EventScheduled", "eventAttendanceMode": "https://schema.org/OfflineEventAttendanceMode"}
def video(c):
    n = {"@type": "VideoObject", "@id": f"{U}#{c['key']}-video", "name": c["name"], "description": c["desc"], "url": U + "#videos", "uploadDate": (UP if "src" in c else c["date"]) + "T00:00:00+07:00", "duration": iso(c["secs"]), "actor": Z, "inLanguage": "en"}
    if "id" in c: return {**n, "thumbnailUrl": f"https://i.ytimg.com/vi/{c['id']}/oar2.jpg", "embedUrl": f"https://www.youtube.com/embed/{c['id']}"}
    return {**n, "thumbnailUrl": f"{SITE}/assets/video/ocean-club-tour.jpg", "contentUrl": SITE + c["src"]}
page = {"@type": "WebPage", "@id": U + "#page", "url": U, "name": TITLE, "headline": "Da Lat Superfights, February 20, 2027", "description": DESC, "inLanguage": "en", "isPartOf": {"@id": website["@id"]}, "about": {"@id": event["@id"]}, "mainEntity": {"@id": event["@id"]}, "author": Z,
        "breadcrumb": {"@id": U + "#breadcrumb"}, "datePublished": UP, "dateModified": UP, "video": [{"@id": f"{U}#{c['key']}-video"} for c in CLIPS if "desc" in c], "hasPart": {"@id": U + "#answers"}, "primaryImageOfPage": OG}
def lib(name): return re.sub(r"^(?:import .*\n|//.*\n)", "", re.sub(r"^export ", "", (LIB / name).read_text(), flags=re.M), flags=re.M)
CALL = ("\n    (function () {\n    var WORDS = " + json.dumps(WORDS, ensure_ascii=False, separators=(",", ":")) + ";\n" + lib("dalat-say.mjs")
        + "".join((HERE / "templates" / f).read_text() for f in ("dalat-poster.js", "dalat.js")) + "    })();")
nodes = [person, website, page, event, *(video(c) for c in CLIPS if "desc" in c), faq(U, QA), *press, crumbs([("Zac Crush", SITE + "/"), ("Schedule", SITE + "/schedule/"), ("Da Lat Superfights", U)])]
render("da-lat-superfights/index.html", U, TITLE, DESC, "website", OG, "Da Lat Superfights, February 20, 2027, with Zac Crush and the coach of Jiu-Jitsu Ocean Club", nodes, main, JS + CALL, "a-viet")
print("built the Da Lat Superfights page")
