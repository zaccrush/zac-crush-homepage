"""Builds Da Lat Superfights twice: /da-lat-superfights/ in English and /da-lat-superfights/vi/ in Vietnamese (Zac asked for both, Dec 25, 2026). February 20, 2027, at Jiu-Jitsu Ocean Club in Tân Hà Lâm Hà, Lâm Đồng.

Facts: Zac (date and venue, Dec 23, 2026), his gym tour (assets/video/ocean-club-tour.mp4), the sign on the gym (coach Trần Đình Biển) and Google Maps (place, 53 km and a little over an hour by car from the middle of Đà Lạt).
Still open: the card, the rules, the start time and tickets. When they're set, add them to both languages in data/dalat_text.py and to the Event data below. After the event, put the results here.
Photos: Zac's camera roll, November 27 and 28, 2026. He's happy to have the club's kids in them. No names or ages of anyone under 18.

Which language: a phone set to Vietnamese goes to the Vietnamese page by itself (SWITCH, in the English page's head) until somebody taps “English”. Each page has its own title, description and share card, so a link in Zalo or Facebook reads right.
The form and the wall (Zac, Dec 24 and 25, 2026: dead easy, show who registered, and let people say what they want):
#join: belt, name, gym, weight, phone, done. Afterwards, for whoever wants it, “call your shot”: who you want and a twist. Or take somebody's challenge. #wall: matches Zac has confirmed, challenges with votes, and everybody else's name on tape; tapping a name asks for that match.
Words: data/dalat_text.py (the page), netlify/lib/dalat-words.mjs (the form and the wall). Sentences: netlify/lib/dalat-say.mjs. Rules and storage: netlify/lib/dalat.mjs. Page scripts: templates/dalat.js and templates/dalat-poster.js.
"""
import json, re, sys
from urllib.parse import quote
from cinema import BOX, JS
from shell import CTA, DATA, HERE, PLAY, ROOT, SITE, Z, crumbs, e_, faq, iso, person, pic, press, render, website
sys.path.insert(0, str(DATA))
from dalat_text import BAND, EN, VI

PATH = "/da-lat-superfights/"; U = SITE + PATH; UV = U + "vi/"
UP = "2026-12-23"; DATE = "2027-02-20"
MAP = "https://maps.app.goo.gl/aytCKECHLD6Q6KNk8"; LAT, LNG = 11.7449277, 108.2073105; CID = 0xebfd082b86a481f2
WA = "https://wa.me/15406180904?text="
CLIPS = [
    dict(key="tour", src="/assets/video/ocean-club-tour.mp4", vtt="/assets/video/ocean-club-tour.vtt", secs=97, date="2026-12-10", pic="dl-tour", len="1:37",
         name="A tour of Jiu-Jitsu Ocean Club with Zac Crush", desc="Zac Crush shows you around Jiu-Jitsu Ocean Club in Tân Hà, Lâm Đồng, the home of Da Lat Superfights."),
    dict(key="seminar", id="MMaup1mS_qs", secs=21, date="2026-12-01", pic="dalat", len="0:21",
         name="From The Jungle to Da Lat, Vietnam: 2-Day Youth Grappling Highlights!", desc="Highlights of the two-day wrestling seminar Zac Crush taught at Jiu-Jitsu Ocean Club in November 2026."),
    dict(key="road", id="vz1W6jmA-0Q", secs=21, date="2026-11-30", pic="dl-pond", len="0:21",
         name="Hitting the Road From Ratanakiri to Vietnam (2-Day Wrestling Seminar in Da Lat!)", desc="Zac Crush travels from Ratanakiri, Cambodia, to Đà Lạt, Vietnam, to teach a wrestling seminar."),
    dict(key="superfight", id="iDCKg2yT3FY", wide=True, pic="corner", len="", name="Zac Crush vs Michael Cox, Thursday Night Superfights"),
]
nl = "\n"
LIB = ROOT / "netlify/lib"
WORDS = json.loads(re.search(r"^export default (\{.*\});\s*$", (LIB / "dalat-words.mjs").read_text(), re.S | re.M)[1])
def only(w, lang):
    """The words in one language, so each page carries only its own."""
    return {lang: w[lang]} if isinstance(w, dict) and set(w) == {"en", "vi"} else {k: only(x, lang) for k, x in w.items()} if isinstance(w, dict) else w
def rich(t): return re.sub(r"\[([^\]]+)\]\(([^)]+)\)", lambda m: f'<a class="lnk" href="{m[2]}"' + (' target="_blank" rel="noopener"' if m[2].startswith("http") else "") + f">{m[1]}</a>", e_(t))
# A tied belt: small on the buttons and beside names (tied), and just the knot on the cards, where CSS draws the rest across the card. Colours come from the b-* classes.
SHAPES = '''    <svg width="0" height="0" class="shapes" aria-hidden="true"><symbol id="tied" viewBox="0 0 120 62"><g stroke="currentColor" stroke-width="3" stroke-linejoin="round"><path class="dye" d="M52 24 30 55 45 60 66 30ZM68 24 90 55 75 60 54 30Z"/><path class="bar" stroke="none" d="M79 40 85.6 49.4 71 53 64.5 44Z"/><path class="dye" d="M3 11H117V28H3Z"/><path class="dye" d="M45 6H75L71 34H49Z"/></g></symbol>
      <symbol id="knot" viewBox="0 0 100 92"><g stroke="#0a1f3a" stroke-width="3" stroke-linejoin="round"><path class="dye" d="M36 30 8 84 28 90 54 38ZM64 30 92 84 72 90 46 38Z"/><path class="bar" stroke="none" d="M77.4 55.9 85.8 72.1 66.3 78.6 58.5 63Z"/><path class="dye" d="M26 6H74L67 40H33Z"/></g></symbol></svg>'''
# In the head of the English page, so nobody sees it flash by. #en is the switch's own link: it always stays in English.
SWITCH = "<script>(function(){var l='';try{l=localStorage.getItem('dl-lang')}catch(e){}if(location.hash!=='#en'&&l!=='en'&&(l==='vi'||/^vi\\b/i.test(navigator.language||'')))location.replace('" + PATH + "vi/'+location.hash)})()</script>"
def lib(name): return re.sub(r"^(?:import .*\n|//.*\n)", "", re.sub(r"^export ", "", (LIB / name).read_text(), flags=re.M), flags=re.M)

def build(lang, T, out, url, og):
    vi = lang == "vi"
    def ui(k): return e_(WORDS["ui"][k][lang], quote=True)
    def wa(k): return e_(WA + quote(T[k]))
    def card(c):
        src = f'data-id="{c["id"]}"' if "id" in c else f'data-src="{c["src"]}" data-captions-src="{c["vtt"]}"'; b, line = T["clips"][c["key"]]
        return f'''        <li><button type="button" {src} {"data-wide" if c.get("wide") else "data-tall"} data-title="{e_(b if vi else c['name'])}"><span class="pic">{pic(c["pic"], "(max-width: 680px) 58vw, 25vw", alt="")}{PLAY}</span><b>{e_(b)}</b><span class="line">{e_(line)}</span>{f'<span class="when">{c["len"]}</span>' if c["len"] else ""}</button></li>'''
    def text(k, **a): return f'''<input id="jn-{k}" name="{k}" {" ".join(f'{n.replace("_", "-")}="{x}"' for n, x in a.items())} aria-describedby="jn-{k}-e"><small class="err" id="jn-{k}-e"></small>'''
    band = CTA
    if vi:
        for a, b in BAND: assert a in band, a; band = band.replace(a, b)
    here, there = ' aria-current="true"', ""
    main = f'''    <section class="page-hero hero-pic t-viet dl-hero" id="{lang}" aria-labelledby="h-dl">
      <div class="wrap">
        <div>
          <span class="star" aria-hidden="true"></span>
          <nav class="langs" aria-label="{T["langs"]}"><a href="{PATH}vi/" lang="vi" hreflang="vi"{here if vi else there}>Tiếng Việt</a><a href="{PATH}#en" lang="en" hreflang="en"{there if vi else here}>English</a></nav>
          <h1 id="h-dl">Da Lat Superfights</h1>
          <div class="meta"><time datetime="{DATE}">{T["date"]}</time><span>Jiu-Jitsu Ocean Club, Lâm Đồng</span></div>
          <p class="lede">{e_(T["lede"])}</p>
          <div class="btns"><a class="btn primary" href="#join">{T["signup"]}</a><a class="btn" href="#map">{T["way"]}</a></div>
        </div>
        {pic("dl-coach", "(max-width: 960px) 100vw, 50vw", "", "eager")}
      </div>
    </section>

{SHAPES}
    <section class="t-deep" id="join" aria-labelledby="h-join" data-closes="2027-02-21T00:00:00+07:00">
      <div class="wrap">
        <div class="call-top"><h2 id="h-join">{ui("h")}</h2><p class="lede">{ui("lede")}</p></div>
        <form class="call" novalidate aria-labelledby="h-join" hidden>
          <div class="taps">
            <fieldset data-on="compete kid"><legend class="sr-only">{ui("kindL")}</legend><div class="opts pair kinds">
{nl.join(f'              <label class="opt"><input type="radio" name="kind" value="{k}"{" checked" if k == "compete" else ""}><span>{ui(k)}</span></label>' for k in ("compete", "kid"))}
            </div></fieldset>
            <div class="banner" data-on="take call" tabindex="-1" hidden><b></b><p></p><button type="button" class="plain-btn">{ui("never")}</button></div>
            <fieldset class="picking" data-on="take" hidden><legend></legend><div class="opts pair" data-opts="pick"></div><small class="err" id="jn-pick-e" role="alert"></small></fieldset>
            <fieldset data-on="compete take"><legend>{ui("beltL")}</legend><div class="opts belts" data-opts="belt"></div><small class="err" id="jn-belt-e" role="alert"></small></fieldset>
            <fieldset data-on="call" hidden><legend><span>{ui("wantL")}</span> <small>{ui("wantS")}</small></legend><div class="opts belts" data-opts="want"></div><label class="tick"><input type="checkbox" name="women" value="yes"><span>{ui("women")}</span></label></fieldset>
            <fieldset data-on="call" hidden><legend><span>{ui("twistL")}</span> <small>{ui("twistS")}</small></legend><div class="opts pair" data-opts="twist"></div>
              <div class="own" hidden><label for="jn-own">{ui("ownL")}</label><textarea id="jn-own" name="own" rows="2" maxlength="140" placeholder="{ui("ownP")}" aria-describedby="jn-own-e jn-own-s"></textarea><small class="err" id="jn-own-e"></small><small id="jn-own-s">{ui("ownS")}</small></div>
              <button type="button" class="btn dice">{ui("dice")}</button></fieldset>
          </div>
          <div class="mock" data-on="compete take call"><p class="sr-only">{ui("card")}</p><div class="slot"></div><p class="sr-only said" role="status"></p></div>
          <div class="details">
            <div data-on="compete take kid"><label for="jn-name" data-t="name" data-t-kid="nameKid">{ui("name")}</label>{text("name", type="text", autocomplete="name", maxlength=40, enterkeyhint="next", required="")}</div>
            <div data-on="compete take kid"><label for="jn-gym">{ui("gym")}</label>{text("gym", type="text", autocomplete="organization", maxlength=50, enterkeyhint="next", placeholder=ui("gymP"))}</div>
            <div data-on="compete take kid"><label for="jn-weight" data-t="weight" data-t-kid="weightKid">{ui("weight")}</label>{text("weight", type="text", inputmode="decimal", autocomplete="off", maxlength=8, enterkeyhint="next")}</div>
            <div data-on="compete take kid"><label for="jn-phone" data-t="phone" data-t-kid="phoneKid">{ui("phone")}</label>{text("phone", type="text", inputmode="tel", autocomplete="tel", maxlength=24, enterkeyhint="done")}</div>
            <div class="trap" aria-hidden="true"><label for="jn-website">Leave this empty</label><input id="jn-website" name="website" type="text" tabindex="-1" autocomplete="off"></div>
            <div class="wide"><button class="btn primary" type="submit">{ui("goCompete")}</button><p class="oops" role="alert" hidden></p><small class="note">{ui("noteCompete")}</small><small class="note spect" data-on="compete">{ui("spect")}</small></div>
          </div>
        </form>
        <div class="joined" tabindex="-1" hidden><div><h2></h2><p class="then"></p><p class="wait" hidden>{ui("ownWait")}</p><p class="ownmatch">{ui("callAsk")}</p><div class="btns"><button class="btn primary" type="button" data-call>{ui("call")}</button><button class="btn" type="button" data-share>{ui("share")}</button><a class="btn" data-save download="da-lat-superfights.jpg" hidden>{ui("save")}</a></div><p class="after"><button class="plain-btn" type="button" data-more>{ui("more")}</button><span>{ui("fix")} <a class="lnk" href="{wa("wa_fix")}" target="_blank" rel="noopener">{ui("fixA")}</a></span></p></div><div class="mine" hidden></div></div>
        <p class="nojs">{e_(T["nojs"]).replace("{a}", f'<a class="lnk" href="{wa("wa")}" target="_blank" rel="noopener">').replace("{z}", "</a>")}</p>
      </div>
    </section>

    <section class="t-deep" id="wall" aria-labelledby="h-in">
      <div class="wrap">
        <div data-part="on" hidden><h2>{ui("on")}</h2><div class="dares on-list"></div></div>
        <div data-part="open" hidden><h2>{ui("wall")}</h2><div class="dares open-list"></div><button class="btn" type="button" data-all hidden></button></div>
        <div class="head-row"><h2 id="h-in">{ui("in")}</h2><p class="tally" role="status"></p></div>
        <p class="empty">{ui("loading")}</p>
        <div data-part="in" hidden><p class="tip" hidden>{ui("tap")}</p><ul class="tapes"></ul><button class="btn" type="button" data-all hidden></button></div>
      </div>
    </section>

    <section id="map" aria-labelledby="h-map">
      <div class="wrap two">
        <div>
          <h2 id="h-map">{T["know"]}</h2>
          <dl class="facts">
{nl.join(f"            <div><dt>{e_(a)}</dt><dd>{e_(b)}</dd></div>" for a, b in T["facts"])}
          </dl>
        </div>
        <div>
          <div class="map">
            <iframe title="{e_(T["map"])}"
              src="https://maps.google.com/maps?cid={CID}&amp;z=14&amp;hl={lang}&amp;output=embed"
              loading="lazy" referrerpolicy="no-referrer-when-downgrade" allowfullscreen></iframe>
          </div>
          <div class="btns"><a class="btn primary" href="{MAP}" target="_blank" rel="noopener">{T["maps"]}</a><a class="btn" href="{wa("wa_help")}" target="_blank" rel="noopener">{T["help"]}</a></div>
        </div>
      </div>
    </section>

    <section class="air" aria-label="{e_(T["team"])}">
      <figure class="team">{pic("dl-group", "100vw")}<figcaption>{e_(T["caption"])}</figcaption></figure>
    </section>

    <section class="fresh" id="videos" aria-labelledby="h-vids">
      <div class="wrap">
        <div class="head-row">
          <h2 id="h-vids">{T["see"]}</h2>
          <p>{e_(T["tap"])}</p>
        </div>
      </div>
      <ul class="reels four" tabindex="0" aria-label="{e_(T["videos"])}">
{nl.join(card(c) for c in CLIPS)}
      </ul>
      <div class="wrap"><div class="btns"><a class="btn" href="/gyms/vietnam/ocean-club/">{T["club"]}</a></div></div>
    </section>

    <section id="answers" aria-labelledby="h-qa">
      <div class="wrap faq-wrap">
        <div class="faq-side">
          <h2 id="h-qa">{T["answers"]}</h2>
          <p class="lede">{rich(T["before"])}</p>
        </div>
        <div class="faq-list">
{nl.join(f'          <details class="qa"><summary><h3>{e_(q)}</h3><span class="pm" aria-hidden="true"></span></summary><div class="ans"><p>{e_(a)}</p></div></details>' for q, a in T["qa"])}
        </div>
      </div>
    </section>

    <section class="t-mist" id="sponsor" aria-labelledby="h-back">
      <div class="wrap">
        <div class="head-row"><h2 id="h-back">{T["sponsor"][0]}</h2><p>{e_(T["sponsor"][1])}</p></div>
        <div class="btns"><a class="btn primary" href="/sponsor/{'vi/' if lang == 'vi' else ''}">{T["sponsor"][2]}</a></div>
      </div>
    </section>

{band}
{BOX.replace(">Close<", ">Đóng<") if vi else BOX}'''

    share = f"{SITE}/assets/og/{og}.jpg"
    gym = {"@type": ["SportsActivityLocation", "ExerciseGym"], "@id": U + "#ocean-club", "name": "Jiu-Jitsu Ocean Club", "description": "Jiu-jitsu, boxing, wrestling and MMA gym in Tân Hà Lâm Hà, Lâm Đồng, Vietnam.",
           "address": {"@type": "PostalAddress", "addressLocality": "Tân Hà Lâm Hà", "addressRegion": "Lâm Đồng", "addressCountry": "VN"}, "geo": {"@type": "GeoCoordinates", "latitude": LAT, "longitude": LNG}, "hasMap": MAP}
    event = {"@type": "SportsEvent", "@id": U + "#event", "name": "Da Lat Superfights", "alternateName": "Đà Lạt Superfights", "url": U, "sport": "Grappling", "startDate": DATE, "endDate": DATE, "location": gym, "organizer": Z, "inLanguage": ["en", "vi"],
             "description": T["about"], "image": [share, f"{SITE}/assets/img/z/dl-coach-1600.webp"], "eventStatus": "https://schema.org/EventScheduled", "eventAttendanceMode": "https://schema.org/OfflineEventAttendanceMode"}
    def video(c):
        n = {"@type": "VideoObject", "@id": f"{U}#{c['key']}-video", "name": c["name"], "description": c["desc"], "url": U + "#videos", "uploadDate": (UP if "src" in c else c["date"]) + "T00:00:00+07:00", "duration": iso(c["secs"]), "actor": Z, "inLanguage": "en"}
        if "id" in c: return {**n, "thumbnailUrl": f"https://i.ytimg.com/vi/{c['id']}/oar2.jpg", "embedUrl": f"https://www.youtube.com/embed/{c['id']}"}
        return {**n, "thumbnailUrl": f"{SITE}/assets/video/ocean-club-tour.jpg", "contentUrl": SITE + c["src"]}
    # The videos are in English, so only the English page describes them to Google.
    videos = [] if vi else [video(c) for c in CLIPS if "desc" in c]
    page = {"@type": "WebPage", "@id": url + "#page", "url": url, "name": T["title"], "headline": T["headline"], "description": T["desc"], "inLanguage": lang, "isPartOf": {"@id": website["@id"]}, "about": {"@id": event["@id"]}, "mainEntity": {"@id": event["@id"]}, "author": Z,
            "breadcrumb": {"@id": url + "#breadcrumb"}, "datePublished": "2026-12-25" if vi else UP, "dateModified": UP, **({"video": [{"@id": x["@id"]} for x in videos]} if videos else {}), **({"translationOfWork": {"@id": U + "#page"}} if vi else {"workTranslation": {"@id": UV + "#page"}}), "hasPart": {"@id": url + "#answers"}, "primaryImageOfPage": share}
    trail = [("Zac Crush", SITE + "/"), (T["schedule"], SITE + "/schedule/"), ("Da Lat Superfights", U)] + ([("Tiếng Việt", UV)] if vi else [])
    script = ("\n    (function () {\n    var WORDS = " + json.dumps(only({k: x for k, x in WORDS.items() if k != "zac"}, lang), ensure_ascii=False, separators=(",", ":")) + ";\n" + lib("dalat-say.mjs")
              + "".join((HERE / "templates" / f).read_text() for f in ("dalat-poster.js", "dalat.js")) + "    })();")
    render(out, url, T["title"], T["desc"], "website", share, T["ogalt"], [person, website, page, event, *videos, {**faq(url, T["qa"]), "inLanguage": lang}, *press, crumbs(trail)], main, JS + script, "a-viet")
    f = ROOT / out; s = f.read_text(); canon = f'<link rel="canonical" href="{url}">'; assert s.count(canon) == 1
    s = s.replace(canon, canon + "".join(f'\n  <link rel="alternate" hreflang="{h}" href="{x}">' for h, x in (("en", U), ("vi", UV), ("x-default", U))))
    if vi: s = s.replace('<html lang="en">', '<html lang="vi">', 1).replace('<meta property="og:locale" content="en_US">', '<meta property="og:locale" content="vi_VN">\n  <meta property="og:locale:alternate" content="en_US">', 1)
    else: s = s.replace('<meta charset="utf-8">', '<meta charset="utf-8">\n  ' + SWITCH, 1).replace('<meta property="og:locale" content="en_US">', '<meta property="og:locale" content="en_US">\n  <meta property="og:locale:alternate" content="vi_VN">', 1)
    f.write_text(s); return event

event = build("en", EN, "da-lat-superfights/index.html", U, "da-lat-superfights")
build("vi", VI, "da-lat-superfights/vi/index.html", UV, "da-lat-superfights-vi")
print("built Da Lat Superfights in English and Vietnamese")
