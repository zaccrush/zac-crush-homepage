"""Builds /crush-combat/: what Crush Combat does for fighters, and why a brand would want to be part of it (Zac asked for it, Dec 26, 2026).

Zac’s answers that day, which this page follows:
- It speaks as “we”, the agency. Every other page on the site is “I”.
- Four things a fighter gets: matches on our cards, media and storytelling, sponsor money, training and cards abroad.
- The events shown as ours: Saigon Superfights I to V, Da Lat Superfights and Fights by Request. Not the Đà Nẵng plans.
- What a sponsor is asked for: a partnership with the agency, a year at a time, with no price on the page. The Da Lat packages and their prices stay on /sponsor/.
- A partner gets four things: their logo on every event, video content, a sponsored fighter, and Zac as host.
- Bam Bam’s story is in Zac’s words: BAM Media sponsors him; Kiri Super Fights and Road to Vortex (December 28, 2026) both came through Zac; the island fight with Bong Ah Run
  was created by BAM Media; and he was given the opportunity to double his income within two months. Say “the opportunity to”: it is an opportunity, not a result.
  Bam Bam went three rounds at Road to Vortex and lost the decision (Zac, Dec 29, 2026).
- Partners he named for this page: Combat Matrix, FightBook MMA, BAM Media and Vortex, Phòng Khám Evolve.

The film (0:44, 4:5): assets/video/crush-combat-reel.mp4 with sound, crush-combat-loop.mp4 silent for the top of the page, crush-combat-reel.jpg.
Real footage and the event photographer’s photos only, nothing blurred, no captions on the picture: the words on it are labels. Its builder and cut list are in the claude.ai project, not here.
The numbers come from /sponsor/ (250 million+ VND, 1 million+ views) and /the-jungle-grind/bam/ (BAM’s views), so change them there first.
"""
import hashlib
from offers import PAID, WRITES_JS, choices, evolve, field, nl, writes
from shell import CTA, ROOT, SITE, W, Z, crumbs, e_, faq, person, pic, press, render, website
import bam

U = f"{SITE}/crush-combat/"
TITLE = "Crush Combat: Fights, Film and Sponsors for Fighters | Zac Crush"
DESC = "Crush Combat puts Southeast Asian fighters on cards, on camera and in front of sponsors. See what it did for Bam Bam, the events behind it, and how a brand becomes a partner."
UP = "2026-12-26"; OG = f"{SITE}/assets/og/zac-crush-crush-combat.jpg"
V = "/assets/video/"
def ver(name):
    """?v= from the file itself, so a new cut shows at once."""
    f = ROOT / "assets/video" / name; return f"{V}{name}?v={hashlib.sha1(f.read_bytes()).hexdigest()[:8]}" if f.exists() else V + name
SECS = 44
FILM = dict(name="Crush Combat", desc="Forty-four seconds on what Crush Combat does: Bam Bam’s first two months, five Saigon Superfights, and the sponsors behind them.")

# what a fighter gets: (key, heading, line, links)
DOORS = [
    ("match", "A match", "A place on our cards: five Saigon Superfights so far, Da Lat Superfights next, and fights we set up because somebody asked. Winners have earned entries to ADCC Malaysia and ASJJF Malaysia.",
     [("/saigon-superfights/", "Saigon Superfights"), ("/da-lat-superfights/", "Da Lat Superfights"), ("/fights-by-request/", "Fights by Request")]),
    ("camera", "A camera", "Interviews, short films and The Jungle Grind’s videos, which passed a million views in two months. FightBook MMA, our media partner in the United States, writes about them.",
     [("/interviews/", "Face to Face"), ("/the-jungle-grind/", "The Jungle Grind"), ("/fightbook-mma/", "FightBook MMA")]),
    ("sponsor", "A sponsor", "More than 250 million VND in sponsorship has gone into Saigon Superfights. At the third one, every winner was paid in cash straight after the match. Combat Matrix, a partner, puts money in fighters’ pockets through their own social media.",
     [("/sponsor/", "Who has backed us"), ("/combat-matrix/", "Combat Matrix")]),
    ("gym", "A gym", "The Jungle Grind in Ratanakiri trains local Cambodians for free. Bam Bam trains as much as he wants, in Cambodia and in Vietnam.",
     [("/the-jungle-grind/", "The gym"), ("/gyms/", "Where we train")]),
]
BAM = ["BAM Media sponsors him, in full",
       "He trains as much as he wants, in Cambodia and in Vietnam",
       "He grappled at Kiri Super Fights in Phnom Penh and went three rounds in his first professional fight, at Road to Vortex on December 28, 2026. Both came through us",
       "BAM Media created his island fight with Bong Ah Run",
       "People have watched him across Cambodia, Southeast Asia and the United States",
       "He has the opportunity to double his income within two months, from training and fighting"]
FACTS = [("250 million+ VND", "In sponsorship for Saigon Superfights, from backers like Shade Protocol, Euclid Protocol and RAM Muay Thai."),
         ("5 Saigon Superfights", "Since May 2024, with more than 200 people in the gym for the second one. Da Lat Superfights is next, on February 20, 2027."),
         ("1 million+ views", "On The Jungle Grind’s videos, across every platform, since the channel started in late October 2026. Counted December 25, 2026."),
         (f"{bam.total // 100000 * 100000:,}+ views", "On the TikToks BAM Media made about Zac, Bam Bam and the gym. Counted December 23, 2026.")]
# what a partner gets: (key, heading, line)
GETS = [("logo", "Your logo on every event", "On the banners, the mats, the posters and the streams, at Da Lat Superfights and at each Superfights card after it."),
        ("video", "Your brand in the videos", "In The Jungle Grind’s videos and in the stories we film about our fighters."),
        ("fighter", "A fighter in your colours", "Bam Bam or the whole team wears your name, and tells people about you."),
        ("host", "Zac on your mic", "He hosts or commentates your own event, or films something for you.")]
EVENTS = [("Saigon Superfights I", "May 4, 2024", "/saigon-superfights/i/"), ("Saigon Superfights II", "September 21, 2024", "/saigon-superfights/ii/"), ("Saigon Superfights III", "March 16, 2025", "/saigon-superfights/iii/"),
          ("Saigon Superfights IV", "June 15, 2025", "/saigon-superfights/iv/"), ("Saigon Superfights V", "November 9, 2025", "/saigon-superfights/v/"), ("Da Lat Superfights", "February 20, 2027. The next one", "/da-lat-superfights/"),
          ("Fights by Request", "When somebody asks", "/fights-by-request/")]
WITH = [('<a class="lnk" href="/the-jungle-grind/bam/">BAM Media</a>', "Media partner in Cambodia. Bam Bam’s sponsor"), ('<a class="lnk" href="/fightbook-mma/">FightBook MMA</a>', "Media partner in the United States"),
        ('<a class="lnk" href="/combat-matrix/">Combat Matrix</a>', "Tommy Hayden’s platform. Puts money in fighters’ pockets"), ('<a class="lnk" href="/road-to-vortex/">Vortex</a>', "MMA promotion in Cambodia. The Jungle Grind is a partner gym"),
        ("Shade Protocol", "Main sponsor, Saigon Superfights II. Back again for III"), ("Euclid Protocol", "Saigon Superfights III, IV and V. Main sponsor of V"), ("RAM Muay Thai", "Sponsor of Saigon Superfights II, home of III, IV and V")]
QA = [("What is Crush Combat?", "Crush Combat is Zac Crush’s combat sports agency in Southeast Asia. It puts fighters on cards, films their stories and brings sponsors to them."),
      ("What does Crush Combat do for a fighter?", "Four things: a match on a real card, a camera on their story, a sponsor, and a gym to train in. Bam Bam, a fighter from The Jungle Grind in Cambodia, has all four."),
      ("Which events has Crush Combat put on?", "Five Saigon Superfights between May 2024 and November 2025, and fights set up by request. Da Lat Superfights is next, on February 20, 2027."),
      ("How much does a Crush Combat partnership cost?", "There is no price list. A partnership runs a year at a time and is built around what the brand wants. Send a message and you get an answer within two days."),
      ("What does a Crush Combat partner get?", "Their logo on every event, their brand in the videos, a fighter or the team in their colours, and Zac Crush as host or commentator for something of their own."),
      ("Who has sponsored Crush Combat’s events?", "Shade Protocol, Euclid Protocol, RAM Muay Thai and other businesses in Ho Chi Minh City. Together they put more than 250 million VND into Saigon Superfights."),
      ("Can a business sponsor one event instead of a whole year with Crush Combat?", "Yes. Da Lat Superfights has three packages with prices, from the gym wall to the whole event. They are on the sponsor page.")]
rows = [choices("want", "What you’d like", [("year", "A year as a partner"), ("fighter", "To back a fighter"), ("events", "My logo on the events"), ("video", "Videos with my brand"), ("host", "Zac to host for us")]),
        field("cc-name", "Your name", auto="name", need=True), field("cc-biz", "Your business", auto="organization", need=True), field("cc-link", "Your website or page"), field("cc-where", "Where you are"),
        field("cc-more", "What you want out of it", wide=True, area=True, hint="More customers, good videos, backing the sport. Any answer is fine.")]
def door(d):
    k, h, line, links = d
    return f'''          <article class="svc t-mist" id="{k}">
            <div><h3>{e_(h)}</h3><p>{e_(line)}</p></div>
            <p class="go">{" ".join(f'<a class="lnk" href="{u}">{e_(t)}</a>' for u, t in links)}</p>
          </article>'''
def get(g, i):
    k, h, line = g
    return f'''          <article class="svc {'t-deep' if i == 0 else 't-mist'}" id="get-{k}">
            <div><h3>{e_(h)}</h3><p>{e_(line)}</p></div>
            <a class="btn{' primary' if i == 0 else ''}" href="#ask" data-pick="{'events' if k == 'logo' else k}">Ask about this</a>
          </article>'''
main = f'''    <section class="page-hero hero-pic t-deep cc-hero" aria-labelledby="h-cc">
      <div class="wrap">
        <div>
          <nav class="crumbs" aria-label="Breadcrumb"><a href="/work/">Work</a><span aria-hidden="true">/</span><span aria-current="page">Crush Combat</span></nav>
          <h1 id="h-cc">We open doors for fighters.</h1>
          <p class="lede">Crush Combat puts fighters in Southeast Asia on cards, on camera and in front of sponsors. Your name can be the reason the next one gets a shot.</p>
          <div class="btns"><a class="btn primary" href="#partner">Become a partner</a><button class="btn" type="button" id="cc-sound">Play it with sound</button></div>
        </div>
        <div class="pic cc-film" id="film"><video muted loop playsinline preload="metadata" width="1080" height="1350" poster="{ver("crush-combat-reel.jpg")}" data-loop="{ver("crush-combat-loop.mp4")}" data-full="{ver("crush-combat-reel.mp4")}" aria-label="The Crush Combat film: Bam Bam training and fighting, Saigon Superfights and its sponsors’ banners"></video></div>
      </div>
    </section>

    <section id="numbers" aria-labelledby="h-num">
      <div class="wrap two">
        <div class="prose">
          <h2 id="h-num">What’s happened so far</h2>
          <p>We’ve put on fight nights since May 2024 and filmed The Jungle Grind since late October 2026. These are the real numbers, and each one has a page behind it: <a class="lnk" href="/saigon-superfights/">Saigon Superfights</a>, <a class="lnk" href="/the-jungle-grind/">The Jungle Grind</a> and <a class="lnk" href="/the-jungle-grind/bam/">BAM’s videos</a>.</p>
        </div>
        <dl class="facts big">
{nl.join(f"          <div><dt>{e_(a)}</dt><dd>{e_(b)}</dd></div>" for a, b in FACTS)}
        </dl>
      </div>
    </section>

    <section id="fighters" aria-labelledby="h-doors">
      <div class="wrap">
        <div class="head-row"><h2 id="h-doors">What a fighter gets</h2><p>Talent is everywhere out here. A way in is not. These are the four things we bring.</p></div>
        <div class="svcs four">
{nl.join(door(d) for d in DOORS)}
        </div>
      </div>
    </section>

    <section class="half t-blue" id="bam-bam" aria-labelledby="h-bam">
      {pic("cc-bam", "(max-width: 800px) 100vw, 47vw", "up")}
      <div>
        <h2 id="h-bam">Ask Bam Bam.</h2>
        <p class="lede">He trains at The Jungle Grind in Ratanakiri, Cambodia. This is what working with us has looked like so far.</p>
        <ul class="plain">
{nl.join(f"          <li>{e_(b)}</li>" for b in BAM)}
        </ul>
        <div class="btns"><a class="btn primary" href="/the-jungle-grind/bam/">Watch BAM’s videos</a><a class="btn" href="/fights-by-request/">The island fight</a></div>
      </div>
    </section>

    <section class="air" aria-label="A winner at Saigon Superfights">
      <figure class="team whole">{pic("cc-hand", "100vw")}<figcaption>Saigon Superfights II. Every banner behind them is a sponsor</figcaption></figure>
      <div class="duo">
        <figure>{pic("cc-ring", "(max-width: 800px) 100vw, 50vw")}<figcaption>Saigon Superfights III</figcaption></figure>
        <figure>{pic("cc-shade", "(max-width: 800px) 100vw, 50vw")}<figcaption>Shade Protocol, main sponsor</figcaption></figure>
      </div>
    </section>

    <section id="events" aria-labelledby="h-ev">
      <div class="wrap">
        <div class="head-row"><h2 id="h-ev">The stage</h2><p>Every one of these has its own page, with the card, the results and the video.</p></div>
        <ul class="crew">
{nl.join(f'          <li><b><a class="lnk" href="{u}">{e_(a)}</a></b><span>{e_(b)}</span></li>' for a, b, u in EVENTS)}
        </ul>
      </div>
    </section>

    <section class="t-mist" id="partner" aria-labelledby="h-get">
      <div class="wrap">
        <div class="head-row"><h2 id="h-get">What a partner gets</h2><p>One partnership, a year at a time, built around what you want people to know about you. There is no price list: tell us what you have in mind.</p></div>
        <div class="svcs four">
{nl.join(get(g, i) for i, g in enumerate(GETS))}
        </div>
        <p class="note">Only want one event? <a href="/sponsor/">Da Lat Superfights has three packages with prices</a>.</p>
      </div>
    </section>

    <section class="half flip" id="story" aria-labelledby="h-story">
      <div>
        <h2 id="h-story">Then we tell people.</h2>
        <p class="lede">A fight nobody sees helps nobody. Zac Crush is a broadcaster first: host, commentator and interviewer. The fighters we work with get their story told.</p>
        <div class="btns"><a class="btn primary" href="/interviews/">Watch the interviews</a><a class="btn" href="/films/">The short films</a></div>
      </div>
      {pic("cc-winner", "(max-width: 800px) 100vw, 53vw", "up")}
    </section>

    <section id="backed" aria-labelledby="h-backed">
      <div class="wrap">
        <h2 id="h-backed">Who’s with us</h2>
        <ul class="crew">
{nl.join(f"          <li><b>{a}</b><span>{e_(b)}</span></li>" for a, b in WITH)}
          <li><b>{evolve("crush-combat")}</b><span>Zac’s physio clinic in Ho Chi Minh City</span></li>
        </ul>
        <p class="note">{PAID.replace("sponsors me, and I earn", "sponsors Zac, and he earns").replace("my link", "his link")}</p>
      </div>
    </section>

    <section class="t-red" id="ask" aria-labelledby="h-ask">
      <div class="wrap split asking calm">
{writes("Hi Zac, I’d like to talk about a partnership with Crush Combat.", "Let’s talk.", "We answer within two days. Tell us who you are and what you’d like.", rows, "h-ask")}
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

{CTA}'''
SCRIPT = WRITES_JS + '''
    // The film. It plays silently by itself at the top of the page (not with data saver or Reduce Motion: then it waits for a tap) and stops when it's off screen.
    // "Play it with sound" loads the full cut and starts it from the beginning.
    (function () {
      var v = document.querySelector('#film video'), b = document.getElementById('cc-sound'); if (!v) return;
      var slow = (navigator.connection && navigator.connection.saveData) || matchMedia('(prefers-reduced-motion: reduce)').matches, loud = false;
      function go() { var p = v.play(); if (p) p.catch(function () {}); }
      if (!slow) {
        v.src = v.dataset.loop;
        if ('IntersectionObserver' in window) new IntersectionObserver(function (e) { if (loud) return; if (e[0].isIntersecting) go(); else v.pause(); }, { threshold: .25 }).observe(v); else go();
      }
      function sound() {
        if (loud) { v.paused ? go() : v.pause(); return; }
        loud = true; v.loop = false; v.muted = false; v.removeAttribute('muted'); v.controls = true; v.src = v.dataset.full; v.currentTime = 0; go();
        b.textContent = 'Pause the film'; v.scrollIntoView({ behavior: matchMedia('(prefers-reduced-motion: reduce)').matches ? 'auto' : 'smooth', block: 'center' });
      }
      v.addEventListener('pause', function () { if (loud) b.textContent = 'Play the film'; }); v.addEventListener('play', function () { if (loud) b.textContent = 'Pause the film'; });
      b.addEventListener('click', sound); v.addEventListener('click', function () { if (!loud) sound(); });
    })();'''
video = {"@type": "VideoObject", "@id": U + "#film-video", "name": "Crush Combat: fights, film and sponsors for fighters", "description": FILM["desc"], "thumbnailUrl": f"{SITE}{V}crush-combat-reel.jpg",
         "contentUrl": f"{SITE}{V}crush-combat-reel.mp4", "url": U + "#film", "uploadDate": UP + "T00:00:00+07:00", "duration": f"PT{SECS}S", "inLanguage": "en", "isFamilyFriendly": True, "creator": Z, "publisher": Z}
org = {"@type": "Organization", "@id": U + "#org", "name": "Crush Combat", "alternateName": "Crush Combat Agency", "url": U, "founder": Z, "description": "Zac Crush’s combat sports agency in Southeast Asia: fight nights, fighter stories and sponsorship.",
       "areaServed": [{"@type": "Country", "name": "Vietnam"}, {"@type": "Country", "name": "Cambodia"}], "sameAs": ["https://www.linkedin.com/company/crush-combat-agency/", "https://www.facebook.com/crushcombat"]}
service = {"@type": "Service", "@id": U + "#service", "name": "Partnership with Crush Combat", "serviceType": "Event, media and athlete sponsorship", "provider": {"@id": org["@id"]}, "url": U + "#partner",
           "areaServed": org["areaServed"], "description": "A yearly partnership: the partner’s logo on every event, their brand in the videos, a sponsored fighter, and Zac Crush as host."}
page = {"@type": "WebPage", "@id": U + "#page", "url": U, "name": TITLE, "headline": "We open doors for fighters", "description": DESC, "inLanguage": "en", "isPartOf": {"@id": website["@id"]}, "about": {"@id": org["@id"]}, "mainEntity": {"@id": org["@id"]}, "author": Z,
        "breadcrumb": {"@id": U + "#breadcrumb"}, "datePublished": UP, "dateModified": UP, "hasPart": {"@id": U + "#answers"}, "primaryImageOfPage": OG, "video": {"@id": video["@id"]}}
render("crush-combat/index.html", U, TITLE, DESC, "website", OG, "Crush Combat: a referee raises the winner’s hand at Saigon Superfights, in front of the sponsors’ banners",
       [person, website, page, org, service, video, faq(U, QA), *press, crumbs([("Zac Crush", SITE + "/"), ("Work", W), ("Crush Combat", U)])], main, SCRIPT, "a-red")
print("built the Crush Combat page")
