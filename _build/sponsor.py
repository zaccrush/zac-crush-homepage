"""Builds /sponsor/: what a business gets for backing Da Lat Superfights, a fighter or a video series (Zac asked for it, Dec 25, 2026).

Packages and prices: data/prices.py. The past sponsors, the crowd and BAM’s views come from the Saigon Superfights pages and /the-jungle-grind/bam/, so change them there first.
Two numbers are Zac’s own (Dec 25, 2026): 250 million+ VND in sponsorship for Saigon Superfights, and over 1 million views on The Jungle Grind across platforms since late October 2026.
The older line, “150 million VND in 2024”, is gone from every page at Zac’s request (Dec 25, 2026): the other pages now say more than 250 million since 2024. Don’t bring 150 back.
Only say what has happened. Da Lat Superfights is new, so there's no crowd figure for it until it's over.
Euclid Protocol sponsored Saigon Superfights III, IV and V (Zac, Dec 25, 2026) and was the main sponsor of V (his own recap of that event). The pages for III, IV and V don’t name it yet.
The banner photo (ssf2-banners) is from the photographer’s set of Saigon Superfights II, September 21, 2024. Zac asked for a clear shot of the sponsors’ banners (Dec 25, 2026).
"""
from datetime import date
from offers import PAID, P, WRITES_JS, choices, evolve, field, low, nl, usd, writes
from shell import CTA, SITE, W, Z, crumbs, e_, faq, person, pic, press, render, website
import bam

U = f"{SITE}/sponsor/"; DL = f"{SITE}/da-lat-superfights/"
TITLE = "Sponsor Da Lat Superfights, a Fighter or a Show | Zac Crush"
DESC = f"Put your name on Da Lat Superfights, February 20, 2027, from {usd(low)}. Three packages with prices, who has sponsored Zac Crush’s events before, and how to ask."
UP = "2026-12-25"; OG = f"{SITE}/assets/og/zac-crush-sponsor.jpg"
gym, match, title = P.PACKAGES
def pack(p):
    k, name, price, who, gets = p
    return f'''          <article class="svc pack {'t-deep' if k == 'title' else 't-mist'}" id="{k}">
            <div><h3>{e_(name)}</h3><p class="price"><b>{usd(price)}</b> <span>{e_(who)}</span></p></div>
            <ul class="plain">
{nl.join(f"              <li>{e_(g)}</li>" for g in gets)}
            </ul>
            <a class="btn{' primary' if k == 'title' else ''}" href="#ask" data-pick="{k}">Ask for this one</a>
          </article>'''
FACTS = [("250 million+ VND", "In sponsorship for Saigon Superfights, from backers like Shade Protocol, Euclid Protocol and RAM Muay Thai."),
         ("200+ people", "In the gym for Saigon Superfights II. The stream passed 3,000 views."),
         ("1 million+ views", "On The Jungle Grind’s videos, across every platform, since the channel started in late October 2026. Counted December 25, 2026."),
         (f"{bam.total // 100000 * 100000:,}+ views", "On the TikToks BAM Media made about me, Bam Bam and the gym. Counted December 23, 2026.")]
BACKED = [("Shade Protocol", "Main sponsor, Saigon Superfights II. Back again for III"), ("Euclid Protocol", "Saigon Superfights III, IV and V. Main sponsor of V"), ("Pure Bowls", "Saigon Superfights III"), ("RAM Muay Thai", "Saigon Superfights II"), ("Eddie’s Diner", "Saigon Superfights II"),
          ("Recover Thao Dien", "Saigon Superfights II"), ("Acai Bliss", "Saigon Superfights II"), ("PowerBitez", "Saigon Superfights II"), ("Develhope", "Saigon Superfights II"), ("Miocen", "Saigon Superfights II")]
QA = [("How much does it cost to sponsor Da Lat Superfights?", f"{usd(gym[2])} for the gym wall, {usd(match[2])} for a match and {usd(title[2])} for the whole event. Only one sponsor gets the whole event."),
      ("When do I have to decide?", f"Send your logo by {P.LOGO_BY}. Tết is February 6, so printing it later is a gamble."),
      ("How many people will be there?", "Da Lat Superfights is new, so Zac won’t guess. For comparison, Saigon Superfights II had more than 200 people in the gym."),
      ("Can I give prizes instead of money?", "Ask. At Saigon Superfights II the prizes included 50 million VND in goods and vouchers, on top of the cash."),
      ("Can I sponsor a fighter or a show instead?", "Yes. You can back a fighter at The Jungle Grind, the gym or a video series. The price depends on what you want, so tell Zac what you have in mind."),
      ("How do I pay?", "Zac sends you the payment details once you’ve both agreed on the package.")]
rows = [choices("pack", "What you’d like", [*((k, f"{n}, {usd(c)}") for k, n, c, *_ in P.PACKAGES), ("fighter", "A fighter or a show")]),
        field("sp-name", "Your name", auto="name", need=True), field("sp-biz", "Your business", auto="organization", need=True), field("sp-link", "Your website or page"), field("sp-where", "Where you are"),
        field("sp-more", "What you want out of it", wide=True, area=True, hint="More customers, good videos, backing the sport. Any answer is fine.")]
main = f'''    <section class="page-hero hero-pic t-blue" aria-labelledby="h-sp">
      <div class="wrap">
        <div>
          <nav class="crumbs" aria-label="Breadcrumb"><a href="/work/">Work</a><span aria-hidden="true">/</span><span aria-current="page">Sponsor</span></nav>
          <h1 id="h-sp">Put your name on the fights.</h1>
          <p class="lede">Every gym in Vietnam is invited to Da Lat Superfights on February 20. Your business can be part of it from {usd(low)}.</p>
          <div class="btns"><a class="btn primary" href="#packages">See the packages</a><a class="btn" href="/da-lat-superfights/">About the event</a></div>
        </div>
        {pic("mcring", "(max-width: 960px) 100vw, 50vw", "", "eager")}
      </div>
    </section>

    <section id="packages" aria-labelledby="h-packs">
      <div class="wrap">
        <div class="head-row"><h2 id="h-packs">Three ways in</h2><p>All for Da Lat Superfights, February 20, 2027. Send your logo by {P.LOGO_BY}, before Tết shuts the printers.</p></div>
        <div class="svcs">
{nl.join(pack(p) for p in P.PACKAGES)}
        </div>
      </div>
    </section>

    <section class="air" aria-label="Sponsors at Saigon Superfights">
      <figure class="team whole">{pic("ssf2-banners", "100vw")}<figcaption>Sponsors at Saigon Superfights II</figcaption></figure>
    </section>

    <section aria-labelledby="h-proof">
      <div class="wrap two">
        <div class="prose">
          <h2 id="h-proof">What’s happened so far</h2>
          <p>I’ve put on grappling events since May 2024 and filmed The Jungle Grind since late October 2026. These are the real numbers. See <a class="lnk" href="/saigon-superfights/">Saigon Superfights</a>, <a class="lnk" href="/the-jungle-grind/">The Jungle Grind</a> and <a class="lnk" href="/the-jungle-grind/bam/">BAM’s videos</a>.</p>
        </div>
        <dl class="facts big">
{nl.join(f"          <div><dt>{e_(a)}</dt><dd>{e_(b)}</dd></div>" for a, b in FACTS)}
        </dl>
      </div>
    </section>

    <section class="half t-mist" id="fighters" aria-labelledby="h-fight">
      {pic("kayak", "(max-width: 800px) 100vw, 47vw", "up")}
      <div>
        <h2 id="h-fight">Or back a fighter.</h2>
        <p class="lede">The Jungle Grind trains local Cambodians for free. You can back a fighter, the gym or a video series, and people see it on YouTube, TikTok, Instagram and Facebook.</p>
        <div class="btns"><a class="btn primary" href="#ask" data-pick="fighter">Ask about it</a><a class="btn" href="/the-jungle-grind/">Meet The Jungle Grind</a></div>
      </div>
    </section>

    <section id="backed" aria-labelledby="h-backed">
      <div class="wrap">
        <h2 id="h-backed">Who’s backed me</h2>
        <ul class="crew">
          <li><b>{evolve("sponsor")}</b><span>My physio clinic in Ho Chi Minh City</span></li>
{nl.join(f"          <li><b>{e_(a)}</b><span>{e_(b)}</span></li>" for a, b in BACKED)}
        </ul>
        <p class="note">{PAID}</p>
      </div>
    </section>

    <section class="t-red" id="ask" aria-labelledby="h-ask">
      <div class="wrap split asking calm">
{writes("Hi Zac, I’d like to sponsor you.", "Let’s talk.", f"{P.REPLY} Tell me who you are and what you’d like.", rows, "h-ask")}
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
offers = [{"@type": "Offer", "@id": f"{U}#{k}-offer", "name": f"{n}, Da Lat Superfights", "description": ". ".join(g) + ".", "price": c, "priceCurrency": "USD", "url": f"{U}#{k}", "availability": "https://schema.org/InStock", "availabilityEnds": date(2027, 2, 20).isoformat()} for k, n, c, _, g in P.PACKAGES]
service = {"@type": "Service", "@id": U + "#service", "name": "Sponsorship with Zac Crush", "serviceType": "Event and athlete sponsorship", "provider": Z, "url": U, "areaServed": [{"@type": "Country", "name": "Vietnam"}, {"@type": "Country", "name": "Cambodia"}], "description": DESC, "offers": [{"@id": o["@id"]} for o in offers]}
page = {"@type": "WebPage", "@id": U + "#page", "url": U, "name": TITLE, "headline": "Put your name on the fights", "description": DESC, "inLanguage": "en", "isPartOf": {"@id": website["@id"]}, "about": {"@id": service["@id"]}, "mainEntity": {"@id": service["@id"]}, "author": Z,
        "breadcrumb": {"@id": U + "#breadcrumb"}, "datePublished": UP, "dateModified": UP, "hasPart": {"@id": U + "#answers"}, "primaryImageOfPage": OG}
render("sponsor/index.html", U, TITLE, DESC, "website", OG, "Sponsor Zac Crush’s events: Zac on the microphone between two fighters at Saigon Superfights", [person, website, page, service, *offers, faq(U, QA), *press, crumbs([("Zac Crush", SITE + "/"), ("Work", W), ("Sponsor", U)])], main, WRITES_JS, "a-blue")
print("built the sponsor page")
