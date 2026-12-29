"""Builds /vortex-pro/, the Vortex Pro MMA League (Zac, Dec 27, 2026: "make a vortex pro page and do the same": the fighters, their social profiles, the same look as Road to Vortex).

- Same black, red and gold as /road-to-vortex/ (body.vx), and the same rules: accounts only when they are clearly the fighter's own (WHO here), no results unless a source is linked or Zac gives them.
- The card, weights and pictures come from the official VPL 1 poster (assets/img/z/vp-poster-*, cutouts vp-f-*). The poster prints "Deyson Sapalo" twice: the woman who fought Chakora is Brookshield Imperial (the videos' own titles).
- Amir Abdoli is from Iran (poster flag). Abolfes: his country isn't confirmed, so it isn't printed.
- Only one result is sourced: Koromak beat Abdoli in round 1 (Kampuchea Thmey). The other fights are here to watch.
- The videos belong to the channels named under them. Next: January 29, 2027. No fighters or venue announced: add them to NEXT when they are.
"""
import json
from interviews import answers, sources
from shell import DATA, PLAY, SITE, Z, crumbs, e_, faq, iso, person, pic, press, render, website
from vortex import CHAN as _C, FB_CHAN, FB_CTT, FBK, IG_CTT, KMBTN, SCRIPT, btn, who

nl = "\n"; U = f"{SITE}/vortex-pro/"; UP = "2026-12-27"; RTV = SITE + "/road-to-vortex/"
TITLE = "Vortex Pro MMA League: Fighters, First Card & Videos | Zac Crush"
DESC = "Vortex Pro MMA League in Phnom Penh, Cambodia: every fighter on the first card with their social pages, videos of the fights, and the next card on January 29, 2027."
OG = f"{SITE}/assets/og/vortex-pro.jpg"
# (weight, left, country, right, country, pictures), main event first
BOUTS = [("63.5 kg", "Rin Saroth", "Cambodia", "Iboyaima", "India", "saroth", "iboyaima"), ("61 kg", "Koromak Chanreach", "Cambodia", "Amir Abdoli", "Iran", "koromak", "abdoli"), ("61 kg", "Athichey Chanreach", "Cambodia", "Netajit", "India", "athichey", "netajit"),
         ("77 kg", "Abolfes", "", "Deyson Sapalo", "Angola", "abolfes", "sapalo"), ("61 kg", "Mohammad Reza", "Iran", "Rene Catalan Jr.", "Philippines", "reza", "catalan"),
         ("63 kg", "Chakora Chanreach", "Cambodia", "Brookshield Imperial", "Philippines", "chakora", "imperial"), ("45 kg", "Harani Chanreach", "Cambodia", "Jerlen Amandoran", "Philippines", "harani", "amandoran")]
CTT = [("Cambodian Top Team", FB_CTT)]
WHO = [("saroth", "Rin Saroth", "The main event. Cambodia", [("Instagram", "https://www.instagram.com/rinsaroth/"), ("His record", "https://www.tapology.com/fightcenter/fighters/79040-ren-sarith")]),
       ("athichey", "Athichey Chanreach", "Won in LION Championship on December 19", [("Facebook", "https://www.facebook.com/people/Athichey-Chanreach/100064550450741/"), ("His record", "https://www.tapology.com/fightcenter/fighters/499876-atchey-chanreach")]),
       ("koromak", "Koromak Chanreach", "The co-main event. Cambodia", [("My Kun Khmer", "https://mykunkhmer.com/koramak-chanreach/"), *CTT]),
       ("netajit", "Netajit", "Takhellambam Netajit. India", [("Facebook", "https://www.facebook.com/netatakhellambam.enaobatakhellambam")]),
       ("catalan", "Rene Catalan Jr.", "Philippines", [("Instagram", "https://www.instagram.com/theisraelcatalan/"), ("His record", "https://www.sherdog.com/fighter/Rene-Catalan-Jr-337611")]),
       ("sapalo", "Deyson Sapalo", "Angola", [("YouTube", "https://www.youtube.com/watch?v=iniFLqKl4n0"), ("His record", "https://www.tapology.com/fightcenter/fighters/591719-deizon-b-k-sapalo")]),
       ("amandoran", "Jerlen Amandoran", "Philippines", [("Her record", "https://www.tapology.com/fightcenter/fighters/524575-jerlen-amandoron")]),
       ("chakora", "Chakora Chanreach", "Cambodia", CTT), ("harani", "Harani Chanreach", "Cambodia", CTT),
       ("iboyaima", "Iboyaima", "The main event. India", []), ("abdoli", "Amir Abdoli", "The co-main event. Iran", []), ("reza", "Mohammad Reza", "Iran", []), ("abolfes", "Abolfes", "77 kg", []), ("imperial", "Brookshield Imperial", "Philippines", [])]
# (YouTube id, title, channel)
TUBE = [("ASHdl7N-8jU", "Rin Saroth vs Iboyaima", "RADY Kun Khmer"), ("yjRRoojry9o", "Koromak Chanreach vs Amir Abdoli", "Kun Khmer KH II"), ("HM_bFtSrXa8", "Athichey Chanreach vs Netajit", "RADY Kun Khmer"),
        ("IoQsCiZPvJY", "Mohammad Reza vs Rene Catalan Jr.", "RADY Kun Khmer"), ("sytMrqo1lZc", "Chakora Chanreach vs Brookshield Imperial", "RADY Kun Khmer"), ("DWHmdUyd608", "Harani Chanreach vs Jerlen Amandoran", "RADY Kun Khmer")]
LEAD = ("5ksqc1iQSpo", "The weigh-in and every face-off", "@AsiaWillTheKill")
FOLLOW = [("big", "Facebook", "Hun ChanReach, the founder", FB_CHAN), ("big", "Facebook", "Cambodian Top Team", FB_CTT), ("", "Instagram", "Cambodian Top Team", IG_CTT), ("", "TikTok", "Cambodian Top Team", "https://www.tiktok.com/@cambodiantopteam"),
          ("", "YouTube", "AsiaWillTheKill", "https://www.youtube.com/@AsiaWillTheKill"), ("", "Facebook", "FightBook MMA", "https://www.facebook.com/FightBookMMA")]
SRC = [("Hun ChanReach’s story, with the VPL 1 poster (FightBook MMA)", FBK + "hun-chanreach-cambodia-vortex-mma/"), ("How Road to Vortex leads to Vortex Pro League (FightBook MMA)", FBK + "how-to-fight-cambodia-road-to-vortex/"), ("Before the first Vortex card (Kampuchea Thmey, in Khmer)", "https://www.kampucheathmey.com/sports/1220368"),
       ("Koromak Chanreach’s first-round win (Kampuchea Thmey, in Khmer)", "https://www.kampucheathmey.com/sports/1221596"), ("Rin Saroth’s GMA title (My Kun Khmer)", "https://mykunkhmer.com/rin-saroth/")]
QA = [("What is Vortex Pro MMA League?", "Cambodia’s professional MMA league, started in 2026 by Hun ChanReach, who founded Cambodian Top Team in Phnom Penh. It puts Cambodian fighters against fighters from abroad.", None),
      ("Who fought on the first Vortex Pro card?", "VPL 1, “The Beginning”, had seven fights on November 28, 2026 in Phnom Penh: " + "; ".join(f"{b[1]} against {b[3]} at {b[0]}" for b in BOUTS) + ".", None),
      ("When is the next Vortex Pro League card?", "January 29, 2027. The fighters and the venue haven’t been announced yet.", None),
      ("What does VPL stand for?", "Vortex Pro League. VPL 1 was the first card.", None),
      ("How does a fighter get on Vortex Pro League?", "Do well at Road to Vortex, the local card that feeds it, or message Hun ChanReach. Joining a partner gym helps: The Jungle Grind in Ratanakiri is one, and training there is free for locals.", None)]

W = json.loads((DATA / "vortexpro_faces.json").read_text()); H = {"saroth": (504, 458), "iboyaima": (495, 463)}
def bout(b, main=False):
    kg, x, cx, y, cy, a, c = b; img = lambda n, k: f'<img class="{k}" src="/assets/img/z/vp-f-{n}.webp" alt="" width="{W[n]}" height="420" loading="lazy" decoding="async">'; nm = lambda n, co: f'<span class="vx-name">{e_(n)}{f"<small>{co}</small>" if co else ""}</span>'
    return f'          <li class="vx-bout vp{" ours" if main else ""}"><span class="kg"><span>{"Main event, " if main else ""}{kg}</span></span>{img(a, "a")}{nm(x, cx)}<span class="vs" aria-label="against">VS</span>{nm(y, cy)}{img(c, "b")}</li>'
def tube(x, k=""): i, t, c = x; return f'          <li{k}><div class="screen9"><button class="facade" type="button" data-id="{i}" data-title="{e_(t)}" aria-label="Play: {e_(t)}"><img src="https://i.ytimg.com/vi/{i}/maxresdefault.jpg" alt="" width="1280" height="720" loading="lazy" decoding="async">{PLAY}</button></div><h3>{e_(t)}</h3><p>Filmed by {e_(c)}</p></li>'
big = lambda n, k: f'<img class="{k}" src="/assets/img/z/vp-h-{n}.webp" alt="" width="{H[n][0]}" height="{H[n][1]}" fetchpriority="high">'

main = f'''    <section class="vx-hero vp" aria-labelledby="h-vp">
      <canvas id="vx-swirl" aria-hidden="true"></canvas>
      <div class="wrap">
        <div class="words">
          <nav class="crumbs" aria-label="Breadcrumb"><a href="/schedule/">Schedule</a><span aria-hidden="true">/</span><a href="/road-to-vortex/">Road to Vortex</a><span aria-hidden="true">/</span><span aria-current="page">Vortex Pro</span></nav>
          <h1 id="h-vp"><span>Vortex</span><span>Pro MMA League</span></h1>
          <p class="lede">Cambodia has its own pro MMA league. The first card brought in fighters from India, Iran, Angola and the Philippines.</p>
          <ul class="vx-when"><li><b>Next card: Friday, January 29, 2027</b></li><li>Fighters and venue still to be announced</li></ul>
          <div class="btns">{btn("#watch", "Watch the first card", "primary")}{btn("#fighters", "Follow the fighters")}{KMBTN("vortex-pro")}</div>
        </div>
        <div class="vp-two" aria-hidden="true">{big("iboyaima", "a")}{big("saroth", "b")}</div>
      </div>
    </section>

    <section class="vx-glow" id="card" aria-labelledby="h-card">
      <div class="wrap">
        <div class="head-row"><h2 id="h-card">VPL 1, The Beginning</h2><p>November 28, 2026, MPL Cambodia Arena in Phnom Penh. Seven fights.</p></div>
        <ul class="vx-card">
{nl.join(bout(b, i == 0) for i, b in enumerate(BOUTS))}
        </ul>
        <div class="vx-sub" id="fighters"><h3>Follow the fighters</h3><p>Every fighter we could find. If one is missing and you know the page, tap it and send it to me.</p>
{who(WHO, "Vortex Pro League", "vortexpro_faces.json", "vp-f-")}
        </div>
      </div>
    </section>

    <section id="watch" aria-labelledby="h-wa">
      <div class="wrap">
        <div class="head-row"><h2 id="h-wa">Watch it</h2><p>I won’t tell you who won. Pick a fight and find out.</p></div>
        <ul class="vx-wide">
{tube(LEAD, ' class="lead"')}
{nl.join(tube(x) for x in TUBE)}
        </ul>
      </div>
    </section>

    <section class="vx-glow" id="poster" aria-labelledby="h-ch">
      <div class="wrap vx-two">
        <div class="vx-pic">{pic("vp-poster", "(max-width: 760px) 100vw, 47vw")}</div>
        <div>
          <h2 id="h-ch">How it started</h2>
          <p class="lede">Hun ChanReach was born in Brooklyn and moved to Cambodia in 2011. First he built the gym. Then he built the league.</p>
          <p>There are two kinds of card. Road to Vortex is the local one, for new Cambodian fighters. Do well there and you can end up on Vortex Pro, against somebody who flew in to beat you.</p>
          <p>The poster has a mistake, by the way. The woman who fought Chakora is Brookshield Imperial. They printed somebody else’s name under her.</p>
          <div class="btns">{btn("/road-to-vortex/", "See Road to Vortex", "primary")}{btn("/road-to-vortex/#chanreach", "Meet ChanReach")}</div>
        </div>
      </div>
    </section>

    <section id="next" aria-labelledby="h-nx">
      <div class="wrap">
        <div class="head-row"><h2 id="h-nx">What’s next</h2><p>One card a month: local, then international.</p></div>
        <ol class="vx-road">
          <li><time datetime="2026-11-28">Nov 28</time><h3>VPL 1, The Beginning</h3><p>Seven fights. The videos are up there.</p></li>
          <li><time datetime="2026-12-28">Dec 28</time><h3><a class="lnk" href="/road-to-vortex/">Road to Vortex</a></h3><p>Nine fights for new Cambodian talent, with our own Bam Bam. He went three rounds and lost the decision.</p></li>
          <li class="here"><time datetime="2027-01-29">Jan 29</time><h3>Vortex Pro League</h3><p>Back to the international card. The names go here as soon as they’re out.</p></li>
        </ol>
        <div class="vx-sub"><h3>Follow the league</h3>
        <ul class="vx-follow" style="margin-top:24px">
{nl.join(f'          <li{" class=" + chr(34) + c + chr(34) if c else ""}><a href="{u}" target="_blank" rel="noopener"><span class="net">{n}</span><b>{e_(w)}</b></a></li>' for c, n, w, u in FOLLOW)}
        </ul></div>
      </div>
    </section>

{answers(QA)}

{sources(SRC)}'''

ORG = {"@type": "SportsOrganization", "@id": RTV + "#vortex", "name": "Vortex Pro MMA League", "alternateName": ["Vortex", "Vortex Pro League", "VPL"], "sport": "Mixed martial arts", "url": U, "founder": {"@id": _C["@id"]}, "foundingDate": "2026", "location": {"@type": "Place", "name": "Phnom Penh, Cambodia"}}
SAME = {n: [u for t, u in ls if t != "Cambodian Top Team"] for _, n, _, ls in WHO}
event = {"@type": "SportsEvent", "@id": U + "#vpl-1", "name": "VPL 1: The Beginning", "description": "The first Vortex Pro MMA League card, with seven fights.", "sport": "Mixed martial arts", "startDate": "2026-11-28T17:30:00+07:00", "eventStatus": "https://schema.org/EventScheduled", "eventAttendanceMode": "https://schema.org/OfflineEventAttendanceMode", "url": U + "#card",
         "image": f"{SITE}/assets/img/z/vp-poster-1350.webp", "organizer": {"@id": ORG["@id"]}, "location": {"@type": "Place", "name": "MPL Cambodia Arena", "address": {"@type": "PostalAddress", "streetAddress": "60 Metre Road", "addressLocality": "Phnom Penh", "addressCountry": "KH"}},
         "competitor": [{"@type": "Person", "name": n, **({"sameAs": SAME[n]} if SAME.get(n) else {})} for b in BOUTS for n in (b[1], b[3])]}
page = {"@type": "WebPage", "@id": U + "#page", "url": U, "name": TITLE, "headline": "Vortex Pro MMA League", "description": DESC, "inLanguage": "en", "isPartOf": {"@id": website["@id"]}, "about": {"@id": ORG["@id"]}, "mainEntity": {"@id": ORG["@id"]}, "author": Z, "breadcrumb": {"@id": U + "#breadcrumb"}, "datePublished": UP, "dateModified": UP, "hasPart": {"@id": U + "#answers"}, "primaryImageOfPage": OG}
render("vortex-pro/index.html", U, TITLE, DESC, "website", OG, "Rin Saroth in the Cambodian flag and Iboyaima in the Indian flag, from the first Vortex Pro card",
       [person, website, page, ORG, _C, event, faq(U, QA), *press, crumbs([("Zac Crush", SITE + "/"), ("Schedule", SITE + "/schedule/"), ("Road to Vortex", RTV), ("Vortex Pro", U)])], main, SCRIPT, "vx")
print("built Vortex Pro")
