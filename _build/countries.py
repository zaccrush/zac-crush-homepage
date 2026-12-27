"""Builds /thailand/, /myanmar/ and /indonesia/ (Zac asked for them on December 24, 2026). Vietnam, Cambodia and Malaysia have files of their own.

Checked facts, and where they come from, are in each page's SOURCES.
Thailand: the interview with Patrick Simon and the commentary with Alex were filmed at Ninja Team Thailand (also called Ninja Academy Thailand) in Bangkok on September 19, 2026.
Myanmar: Nick Chapman's invitation was filmed in Hồ Tràm, Vietnam, on June 21, 2026; Zac filmed ringside in Yangon on August 9, 2026. Nothing here says he was at LFC 1 (November 14, 2026).
Indonesia: photos and stills from Zac's phone, November 11 to 16, 2023. Still wanted: his matches from that day.
Leave out politics, and never blur anything. When Face to Face pages exist for Patrick Simon or Nick Chapman, link to them from here.
"""
from cinema import BOX, JS
from interviews import at, box, sources, video
from johnny_player import own_script
from shell import CTA, PLAY, SITE, Z, crumbs, day, e_, faq, person, pic, press, render, website

UP = "2026-12-24"
nl = "\n"
OLD = {"eventStatus": "https://schema.org/EventScheduled", "eventAttendanceMode": "https://schema.org/OfflineEventAttendanceMode"}
def trail(name): return f'<nav class="crumbs" aria-label="Breadcrumb"><a href="/travels/">Travels</a><span aria-hidden="true">/</span><span aria-current="page">{name}</span></nav>'
def answers(qa, note): return f'''    <section id="answers" aria-labelledby="h-qa">
      <div class="wrap">
        <h2 id="h-qa">Quick answers</h2>
        <div class="answers">
{nl.join(f'          <div><h3>{e_(q)}</h3><p>{e_(a)}</p></div>' for q, a in qa)}
        </div>
        <p class="note">{note}</p>
      </div>
    </section>'''
def face(href, photo, name, line, pos=None):
    ext = ' target="_blank" rel="noopener"' if href.startswith("http") else ""
    return f'''        <li><a class="who" href="{href}"{ext}><span class="pic">{at(pic(photo, "(max-width: 680px) 50vw, 25vw", alt=""), pos)}</span><h3 class="nametape">{e_(name)}</h3><p>{e_(line)}</p></a></li>'''
YOU = '''        <li><a class="who you" href="/book/"><span class="pic"><b>You?</b></span><h3 class="nametape">Your name here</h3><p>Got something to say? I’ll bring the mic.</p></a></li>'''
def thumb(i): return f"https://i.ytimg.com/vi/{i}/maxresdefault.jpg"
def card(i, b, line, when=None): return f'''        <li><button type="button" data-id="{i}" data-wide data-title="{e_(b)}"><span class="pic"><img src="{thumb(i)}" alt="" width="1280" height="720" loading="lazy" decoding="async">{PLAY}</span><b>{e_(b)}</b><span class="line">{e_(line)}</span>{f'<span class="when"><time datetime="{when}">{day(when, True)}</time></span>' if when else ""}</button></li>'''
def film(f, secs, photo, date, title, desc, words=None): return dict(src=f"/assets/video/{f}.mp4", captions=f"/assets/video/{words or f}.vtt" if words != "" else "", thumb=f"/assets/video/{f}.jpg", secs=secs, pic=photo, title=title, desc=desc, date=date, up=UP)
def country(u, name): return {"@type": "Country", "@id": f"{u}#{name.lower()}", "name": name, "sameAs": f"https://en.wikipedia.org/wiki/{name}"}
def city(u, name, land, wiki=None): return {"@type": "City", "@id": f"{u}#{name.lower().replace(' ', '-')}", "name": name, "sameAs": "https://en.wikipedia.org/wiki/" + (wiki or name.replace(" ", "_")), "containedInPlace": {"@id": land["@id"]}}
def venue(name, town, cc): return {"@type": "Place", "name": name, "address": {"@type": "PostalAddress", "addressLocality": town, "addressCountry": cc}}
def event(u, key, name, sport, date, place, url, competed=True): return {"@type": "SportsEvent", "@id": f"{u}#{key}", "name": name, "sport": sport, "startDate": date, "endDate": date, "location": place, **({"competitor": Z} if competed else {"attendee": Z}), "sameAs": url, **OLD}
def build(slug, name, title, desc, h1, cc_nodes, qa, vids, main, script, alt):
    u = f"{SITE}/{slug}/"; og = f"{SITE}/assets/og/zac-crush-{slug}.jpg"
    page = {"@type": "WebPage", "@id": u + "#page", "url": u, "name": title, "headline": f"Zac Crush in {name}", "description": desc, "inLanguage": "en", "isPartOf": {"@id": website["@id"]}, "about": [Z, {"@id": cc_nodes[0]["@id"]}], "mainEntity": Z, "author": Z,
            "breadcrumb": {"@id": u + "#breadcrumb"}, "datePublished": UP, "dateModified": UP, "hasPart": {"@id": u + "#answers"}, "primaryImageOfPage": og, "mentions": [{"@id": n["@id"]} for n in cc_nodes[1:]],
            **({"video": [{"@id": v["@id"]} for v in vids]} if vids else {}), "speakable": {"@type": "SpeakableSpecification", "cssSelector": ["#" + h1, ".hero-pic .lede"]}}
    render(f"{slug}/index.html", u, title, desc, "article", og, alt, [person, website, page, *cc_nodes, *vids, faq(u, qa), *press, crumbs([("Zac Crush", SITE + "/"), ("Travels", SITE + "/travels/"), (name, u)])], main, script, "a-blue")

# ---------- Thailand ----------
U = f"{SITE}/thailand/"
TH = country(U, "Thailand"); BKK = city(U, "Bangkok", TH); HKT = city(U, "Phuket", TH, "Phuket_(city)")
PATRICK = {"@type": "Person", "@id": U + "#patrick-simon", "name": "Patrick Simon", "jobTitle": "Head of Ninja Team Thailand", "description": "Runs Ninja Team Thailand, also called Ninja Academy Thailand, in Bangkok."}
SIMON = film("patrick-simon-bangkok", 287, "th-patrick", "2026-09-19", "Patrick Simon of Ninja Team Thailand, with Zac Crush in Bangkok", "Patrick Simon tells Zac Crush how Ninja Team Thailand works in Bangkok: the kids’ classes pay for the professional fighters, and why he chose the name Ninja Academy.")
CALL = film("ninja-team-commentary", 88, "th-mic", "2026-09-19", "Zac Crush and Alex call a match at Ninja Team Thailand", "Zac Crush hands a microphone to Alex, a fighter at Ninja Team Thailand in Bangkok, and they call a grappling match that ends in a straight ankle lock.")
CARDS = [("KXA0V2P2c7Y", "Against Larry Marsella", "Live on UFC Fight Pass. I got the submission at 6:22.", "2024-08-31"),
         ("x8qRViODQzk", "Against Leonardo Souza", "He submitted me at 3:11. It’s on here anyway.", "2024-08-31"),
         ("OWTq0sphLlU", "No Gi Alex on ADCC Thailand", "Podcast Ep. 29. How they turn grappling into a show."),
         ("EJv2hdLlD7A", "Before the doors opened at Illuzion", "Podcast Ep. 32. I took the microphone to my own fight night.")]
QA = [("Has Zac Crush competed in Thailand?", "Yes, three times in 2024: the ADCC Phuket Open in March, the ADCC Asian Open in Bangkok on August 24, and the ADCC Thailand Superfights in Phuket on August 31."),
      ("What did he win?", "Gold at 76 kg and silver in the absolute at the ADCC Phuket Open, both in the intermediate divisions. First place in the masters pro absolute at the ADCC Asian Open."),
      ("How did his UFC Fight Pass matches go?", "One of each. He submitted Larry Marsella in 6:22, and Leonardo Souza submitted him in 3:11."),
      ("What is Ninja Team Thailand?", "Patrick Simon’s team in Bangkok, also known as Ninja Academy Thailand. Its kids’ program helps pay for its professional fighters."),
      ("Who from Thailand has been on his shows?", "Tommy Hayden, Adam “Shogun” Kayoom and Zahir Eaton on GMA Beyond The Fight, and Ridley and No Gi Alex on the Vietnam Grappling Podcast."),
      ("Can I book Zac in Thailand?", "Yes, for commentary, hosting, interviews and wrestling seminars. Send your dates from the booking page.")]
SRC = [("ADCC Thailand Phuket Open 2024, results (ADCC)", "https://adcombat.com/adcc-events/adcc-thailand-phuket-open-2024/"), ("ADCC Asian Open Thailand 2024, results (ADCC)", "https://adcombat.com/adcc-events/adcc-asian-open-thailand-2024/"),
       ("ADCC Thailand Superfights 2024, results (ADCC)", "https://adcombat.com/adcc-events/adcc-thailand-superfights-2024/"), ("ADCC Thailand Superfights, the card (Smoothcomp)", "https://smoothcomp.com/en/event/17673")]
main = f'''    <section class="page-hero hero-pic t-blue" aria-labelledby="h-th">
      <div class="wrap">
        <div>
          {trail("Thailand")}
          <h1 id="h-th">Thailand is where I get tested.</h1>
          <p class="lede">Two golds in 2024. Then two matches in a Phuket nightclub, live on UFC Fight Pass. I won one. The other one took three minutes.</p>
          <div class="btns"><a class="btn primary" href="#matches">Watch both matches</a><a class="btn" href="#ninja-team">Meet Ninja Team</a></div>
        </div>
        {pic("th-illuzion", "(max-width: 960px) 100vw, 50vw", "", "eager")}
      </div>
    </section>

    <section class="half t-mist" id="phuket" aria-labelledby="h-ph">
      <div class="pic">{pic("th-corner", "(max-width: 800px) 100vw, 47vw")}</div>
      <div>
        <span class="stamp st-thailand" aria-hidden="true"></span>
        <h2 id="h-ph">There’s always a mall.</h2>
        <p class="lede">The ADCC Phuket Open, March 9, 2024, inside Central Floresta. Gold at 76 kg and silver in the absolute, with Mirko Horn in my corner. You can tell how worried he was.</p>
      </div>
    </section>

    <section class="half flip t-blue" id="bangkok" aria-labelledby="h-bk">
      <div>
        <h2 id="h-bk">Seven days in August</h2>
        <p class="lede">On August 24, 2024 I entered the absolute at the ADCC Asian Open in Bangkok. That’s the one with no weight limit. I finished first, in the masters pros.</p>
        <p class="lede">A week later I was in Phuket.</p>
      </div>
      <div class="pic wide">{pic("th-asian-open", "(max-width: 800px) 100vw, 53vw")}</div>
    </section>

    <section class="half t-deep" id="superfights" aria-labelledby="h-sf">
      <div class="pic wide">{pic("adcc", "(max-width: 800px) 100vw, 47vw")}</div>
      <div>
        <h2 id="h-sf">They put a mat in a nightclub.</h2>
        <p class="lede">Illuzion, Bangla Road, August 31. The ADCC Thailand Superfights, on UFC Fight Pass.</p>
        <ul class="plain">
          <li>Larry Marsella: I submitted him at 6:22</li>
          <li>Leonardo Souza: he submitted me at 3:11</li>
        </ul>
      </div>
    </section>

    <section class="fresh" id="matches" aria-labelledby="h-mt">
      <div class="wrap">
        <div class="head-row">
          <h2 id="h-mt">Watch the win. Watch the loss.</h2>
          <p>Then two podcasts I recorded about it. Tap one and it plays right here.</p>
        </div>
      </div>
      <ul class="reels four wide" tabindex="0" aria-label="Zac Crush’s matches and podcasts from Thailand">
{nl.join(card(*c) for c in CARDS)}
      </ul>
    </section>

    <section class="half t-mist latest talk" id="ninja-team" aria-labelledby="h-nt">
      {box("patrick-simon", SIMON, "(max-width: 800px) 100vw, 53vw", "Play the interview with Patrick Simon")}
      <div>
        <h2 id="h-nt">He wore my shirt.</h2>
        <p>Patrick Simon runs Ninja Team Thailand in Bangkok. We know each other from my fight promoting days in Vietnam. When I finally visited, he opened his gi and there it was: Saigon Superfights. I didn’t even ask.</p>
        <p>He also told me how a gym survives. The kids’ classes pay for the pros. No kids’ program, no way to make it.</p>
        <div class="meta"><span>Bangkok</span><time datetime="2026-09-19">{day("2026-09-19", True)}</time><span>5 min</span></div>
        <div class="btns"><button class="btn primary" type="button" data-plays="patrick-simon">Play the interview</button></div>
      </div>
    </section>

    <section class="half flip t-blue latest talk pair" id="commentary" aria-labelledby="h-cm">
      <div>
        <h2 id="h-cm">Alex had never done commentary.</h2>
        <p>So I gave him a microphone. He fights for Ninja Team, he’s shy on camera, and neither of us knew anybody’s name. Then somebody grabbed an ankle.</p>
        <div class="meta"><span>Same day</span><span>88 sec</span></div>
        <div class="btns"><button class="btn primary" type="button" data-plays="alex">Play it</button></div>
      </div>
      {box("alex", CALL, "(max-width: 800px) 100vw, 53vw", "Play: Zac Crush and Alex call a match in Bangkok")}
    </section>

    <section class="more-people" id="people" aria-labelledby="h-pp">
      <div class="wrap head-row"><h2 id="h-pp">Thailand sends me good guests.</h2><p>Tap a face for the interview. There’s also <a class="lnk" href="/vietnam-grappling-podcast/ridley/">Ridley</a>, who coaches jiu-jitsu on Koh Samui and sells rash guards to help stray dogs.</p></div>
      <ul class="wall four">
{face("/beyond-the-fight/tommy-hayden/", "g-hayden", "Tommy Hayden", "Fought in the UFC. Now he builds fighters in Bangkok.")}
{face("/beyond-the-fight/adam-kayoom/", "g-kayoom", "Adam Kayoom", "Beat a Gracie in Kuala Lumpur. Coaches at Ninja Academy Thailand.")}
{face("/beyond-the-fight/zahir-eaton/", "g-eaton", "Zahir Eaton", "Left Apple for Thailand. Two days after finding a gym in Phuket, he had a fight.")}
{YOU}
      </ul>
    </section>

{answers(QA, 'Want to compete? See <a href="/grappling-events/thailand/">grappling events in Thailand</a>. Planning a trip? <a href="/articles/muay-thai-camp-thailand-cost/">What a month at a Muay Thai camp costs</a>. More places: <a href="/vietnam/">Vietnam</a>, <a href="/cambodia/">Cambodia</a>, <a href="/malaysia/">Malaysia</a>, <a href="/indonesia/">Indonesia</a> and <a href="/myanmar/">Myanmar</a>.')}

{sources(SRC)}

{CTA}
{BOX}'''
vids = [video(U, "patrick-simon", SIMON, {"@id": PATRICK["@id"]}), video(U, "alex", CALL, TH and {"@type": "Person", "name": "Alex", "affiliation": "Ninja Team Thailand"})]
for v in vids: v["contentLocation"] = {"@id": BKK["@id"]}; v["author"] = Z
nodes = [TH, BKK, HKT, PATRICK, event(U, "adcc-phuket-open-2024", "ADCC Thailand Phuket Open 2024", "Submission grappling", "2024-03-09", venue("Central Floresta", "Phuket", "TH"), SRC[0][1]),
         event(U, "adcc-asian-open-2024", "ADCC Asian Open Thailand 2024", "Submission grappling", "2024-08-24", venue("True Digital Park West", "Bangkok", "TH"), SRC[1][1]),
         event(U, "adcc-thailand-superfights-2024", "ADCC Thailand Superfights 2024", "Submission grappling", "2024-08-31", venue("Illuzion Phuket", "Patong", "TH"), SRC[2][1])]
build("thailand", "Thailand", "Zac Crush in Thailand | ADCC Gold, UFC Fight Pass & Bangkok", "Zac Crush in Thailand: gold at the ADCC Phuket Open, first at the ADCC Asian Open in Bangkok, two matches on UFC Fight Pass, and the people he interviewed there.",
      "h-th", nodes, QA, vids, main, JS + "\n" + own_script("patrick-simon"), "Zac Crush beside the mat at Illuzion in Phuket, Thailand")

# ---------- Myanmar ----------
U = f"{SITE}/myanmar/"
MM = country(U, "Myanmar"); YGN = city(U, "Yangon", MM)
NICK = {"@type": "Person", "@id": U + "#nick-chapman", "name": "Nick Chapman", "jobTitle": "Founder, Lethwei Fighting Championship"}
LETHWEI = {"@type": "Thing", "@id": U + "#lethwei", "name": "Lethwei", "description": "Myanmar’s traditional bare-knuckle boxing, which allows headbutts.", "sameAs": "https://en.wikipedia.org/wiki/Lethwei"}
INVITE = film("nick-chapman-yangon-invite", 65, "mm-nick", "2026-06-21", "Nick Chapman invites Zac Crush to the Lethwei world championship", "Nick Chapman, founder of Lethwei Fighting Championship, explains Lethwei to Zac Crush on a sofa in Hồ Tràm, Vietnam, and invites him to the world championship in Yangon.")
RING = film("yangon-lethwei-ringside", 28, "mm-punch", "2026-08-09", "Zac Crush ringside at the Lethwei world championship in Yangon", "Zac Crush films from the edge of the ring at the 11th Myanmar Lethwei World Championship, at Thein Phyu Stadium in Yangon on August 9, 2026.", "")
F = "https://www.fightbookmma.com/"
QA = [("What is Lethwei?", "Myanmar’s traditional boxing. The hands are bare apart from gauze and tape, and fighters use punches, elbows, knees, kicks and headbutts."),
      ("How do you win a Lethwei fight?", "By stopping the other fighter. Under the traditional rules there are no points, so if both are standing at the end, it’s a draw."),
      ("What did Zac Crush do in Myanmar?", "He was ringside at the 11th Myanmar Lethwei World Championship, at Thein Phyu Stadium in Yangon on August 9, 2026. It had six fights, five draws and one winner."),
      ("Who is Nick Chapman?", "The founder of Lethwei Fighting Championship, LFC for short. He invited Zac to Yangon during an interview in Vietnam."),
      ("When was the first LFC event?", "LFC 1, The Legacy Begins, was held at the Hexagon Complex in Yangon on November 14, 2026."),
      ("How is Lethwei different from Muay Thai and Kun Khmer?", "Headbutts and bare knuckles are the big differences. Coach Zahir Eaton compares all three on GMA Beyond The Fight, starting at 37:36.")]
SRC = [("MLWC 11 ends with five draws and one winner (Lethwei World)", "https://lethweiworld.com/mlwc-11-ends-with-five-draws-and-one-winner/"), ("Lethwei Fighting Championship", "https://lethweifc.com/"),
       ("Inside LFC’s plan for Lethwei (FightBook MMA)", F + "lfc-lethwei-global-expansion-bare-knuckle-boxing/"), ("Khun Sa and the fight road between Saigon and Phnom Penh (FightBook MMA)", F + "cambodia-vietnam-mma-fight-road/"), ("Khun Sa on Beyond The Fight Ep. 9 (YouTube)", "https://www.youtube.com/watch?v=4VxOQbrOIyU")]
main = f'''    <section class="page-hero hero-pic t-blue" aria-labelledby="h-mm">
      <div class="wrap">
        <div>
          {trail("Myanmar")}
          <h1 id="h-mm">In Myanmar, nobody wins on points.</h1>
          <p class="lede">Lethwei is boxing with bare knuckles, elbows, knees and headbutts. If nobody goes down, it’s a draw. I flew to Yangon to see it from the edge of the ring.</p>
          <div class="btns"><a class="btn primary" href="#yangon">Come ringside</a><a class="btn" href="#rules">The rules</a></div>
        </div>
        {pic("mm-yangon", "(max-width: 960px) 100vw, 50vw", "", "eager")}
      </div>
    </section>

    <section class="half flip t-mist latest talk pair" id="invitation" aria-labelledby="h-in">
      <div>
        <h2 id="h-in">It started on a sofa.</h2>
        <p>Nick Chapman founded Lethwei Fighting Championship. I sat down with him in Hồ Tràm, Vietnam, to talk about it. Watch how long it takes him to invite me to a world championship, and how long it takes me to say yes.</p>
        <div class="meta"><time datetime="2026-06-21">{day("2026-06-21", True)}</time><span>1 min</span></div>
        <div class="btns"><button class="btn primary" type="button" data-plays="nick">Play it</button><a class="btn" href="{F}lfc-lethwei-global-expansion-bare-knuckle-boxing/" target="_blank" rel="noopener">Read the story on FightBook</a></div>
      </div>
      {box("nick", INVITE, "(max-width: 800px) 100vw, 53vw", "Play: Nick Chapman invites Zac to Yangon")}
    </section>

    <section class="half t-blue latest talk" id="yangon" aria-labelledby="h-yg">
      {box("ringside", RING, "(max-width: 800px) 100vw, 53vw", "Play: ringside at the Lethwei world championship in Yangon")}
      <div>
        <span class="stamp st-myanmar" aria-hidden="true"></span>
        <h2 id="h-yg">Then I was ringside.</h2>
        <p>Seven weeks after that sofa: the 11th Myanmar Lethwei World Championship, at Thein Phyu Stadium. Six fights, five draws, one winner. That’s how hard it is to put a Lethwei fighter down.</p>
        <div class="meta"><span>Yangon</span><time datetime="2026-08-09">{day("2026-08-09", True)}</time><span>28 sec</span></div>
        <div class="btns"><button class="btn primary" type="button" data-plays="ringside">Play it</button></div>
      </div>
    </section>

    <section class="half flip t-mist" id="rules" aria-labelledby="h-rl">
      <div>
        <h2 id="h-rl">It’s a short rulebook.</h2>
        <ul class="plain">
          <li>Bare knuckles, with gauze and tape</li>
          <li>Headbutts are allowed. Encouraged, even</li>
          <li>No points</li>
          <li>If you’re hurt, your corner can ask for two minutes, once</li>
          <li>Both still standing at the end? Draw</li>
        </ul>
      </div>
      <div class="pic">{pic("mm-ring", "(max-width: 800px) 100vw, 47vw")}</div>
    </section>

    <section class="t-deep ep-hero" id="khun-sa" aria-labelledby="h-ks">
      <div class="wrap">
        <div>
          <h2 id="h-ks">Khun Sa told me first.</h2>
          <p class="lede">He had more than 40 Lethwei fights and retired at 20. In June 2025 he flew to Vietnam on his own to see Gods of Martial Arts, and stayed to talk to me for 88 minutes. The rules, the pay, the bouts with no time limit.</p>
          <div class="btns"><a class="btn" href="/beyond-the-fight/khun-sa/">Chapters and answers</a><a class="btn" href="/beyond-the-fight/zahir-eaton/?t=2256">Muay Thai, Kun Khmer and Lethwei compared</a></div>
        </div>
        <div class="screen" id="player" data-id="4VxOQbrOIyU" data-start="0" data-title="GMA Beyond The Fight Ep. 9: Khun Sa on Lethwei">
          <button class="facade" type="button" aria-label="Play: Khun Sa on GMA Beyond The Fight, episode 9">
            {at(pic("g-khunsa", "(max-width: 960px) 100vw, 55vw", alt=""), "50% 14%")}
            {PLAY}
          </button>
        </div>
      </div>
    </section>

    <section class="more-people" id="people" aria-labelledby="h-pp">
      <div class="wrap head-row"><h2 id="h-pp">The Lethwei people I know</h2><p>None of them have headbutted me. Yet.</p></div>
      <ul class="wall four">
{face("/beyond-the-fight/khun-sa/", "g-khunsa", "Khun Sa", "First guest from Myanmar on my show. 88 minutes, my longest episode.")}
{face(F + "nick-chapman-kf-arena-01-kun-khmer-lethwei-fighting-championship/", "mm-nick", "Nick Chapman", "Founder of LFC. Wants the whole world to watch Lethwei.", "82% 40%")}
{face(F + "no-bridge-just-brawlers-dave-leduc-kong-mma/", "mm-leduc", "Dave Leduc", "Lethwei champion. Walked me around the gym he was building on Koh Rong.")}
{face("https://www.instagram.com/p/DVQoQZgEqdT/", "mm-saw", "Saw Jedidiah", "We got on the mat together in February 2026. I’m the one on the left.")}
      </ul>
    </section>

{answers(QA, 'Read more: <a href="/articles/what-is-lethwei/">What is Lethwei?</a> and <a href="/articles/lethwei-vs-muay-thai/">Lethwei vs Muay Thai</a>. More places: <a href="/thailand/">Thailand</a>, <a href="/cambodia/">Cambodia</a>, <a href="/vietnam/">Vietnam</a>, <a href="/malaysia/">Malaysia</a> and <a href="/indonesia/">Indonesia</a>.')}

{sources(SRC)}

{CTA}'''
vids = [video(U, "nick", INVITE, {"@id": NICK["@id"]}), video(U, "ringside", RING, {"@id": LETHWEI["@id"]})]
vids[0]["about"] = [{"@id": NICK["@id"]}, {"@id": LETHWEI["@id"]}]; vids[1]["actor"] = Z; vids[1]["contentLocation"] = {"@id": YGN["@id"]}
nodes = [MM, YGN, LETHWEI, NICK, event(U, "mlwc-11", "11th Myanmar Lethwei World Championship", "Lethwei", "2026-08-09", venue("Thein Phyu Stadium", "Yangon", "MM"), SRC[0][1], False)]
build("myanmar", "Myanmar", "Zac Crush in Myanmar | Lethwei Ringside in Yangon", "Zac Crush went to Yangon for the Lethwei world championship. Watch from ringside, learn the rules, and meet Khun Sa, Nick Chapman and Dave Leduc.",
      "h-mm", nodes, QA, vids, main, JS + "\n" + own_script("nick"), "Zac Crush outside Thein Phyu Stadium in Yangon, Myanmar")

# ---------- Indonesia ----------
U = f"{SITE}/indonesia/"
ID = country(U, "Indonesia"); BALI = {"@type": "Place", "@id": U + "#bali", "name": "Bali", "sameAs": "https://en.wikipedia.org/wiki/Bali", "containedInPlace": {"@id": ID["@id"]}}
GYM = {"@type": ["SportsActivityLocation", "ExerciseGym"], "@id": U + "#bali-mma", "name": "Bali MMA", "url": "https://balimma.com/", "address": {"@type": "PostalAddress", "addressLocality": "Canggu", "addressRegion": "Bali", "addressCountry": "ID"}}
QA = [("Has Zac Crush competed in Indonesia?", "Yes, at the ADCC Indonesian Open in Denpasar, Bali, on November 11, 2023."),
      ("What did he win in Bali?", "Gold in the intermediate division at 76 kg, and bronze in the intermediate absolute."),
      ("Where did he train in Bali?", "At Bali MMA in Canggu, for the rest of that week."),
      ("Where should I train in Indonesia?", "Start with Bali MMA. The Where to train page also has Soma Fight Club, Lions MMA and Woven Jiu-Jitsu around Canggu, and Alliance Sattva in Jakarta."),
      ("Is there a podcast episode about Indonesia?", "Yes, episode 25 of the Vietnam Grappling Podcast with Theo, a grappler from Jakarta who works in tech from Bali."),
      ("Can I book Zac in Indonesia?", "Yes, for commentary, hosting, interviews and wrestling seminars. Send your dates from the booking page.")]
SRC = [("ADCC Indonesian Open 2023, results (ADCC)", "https://adcombat.com/adcc-events/adcc-indonesian-open-2023/"), ("ADCC Indonesian Open 2023 (BJJ Asia)", "https://bjjasia.com/event/adcc-indonesian-open-2023/"), ("Bali MMA", "https://balimma.com/"),
       ("Theo on the podcast, Ep. 25 (YouTube)", "https://www.youtube.com/watch?v=YkHk_kd78p8")]
main = f'''    <section class="page-hero hero-pic t-blue" aria-labelledby="h-id">
      <div class="wrap">
        <div>
          {trail("Indonesia")}
          <h1 id="h-id">Bali gave me a gold medal and a scooter.</h1>
          <p class="lede">I had to give the scooter back.</p>
          <p class="lede">I came for the ADCC Indonesian Open in November 2023, won my division, and stayed the week to train.</p>
          <div class="btns"><a class="btn primary" href="#adcc">How it went</a><a class="btn" href="/gyms/indonesia/">Where to train</a></div>
        </div>
        {pic("id-podium", "(max-width: 960px) 100vw, 50vw", "", "eager")}
      </div>
    </section>

    <section class="half t-mist" id="adcc" aria-labelledby="h-ad">
      <div class="pic">{pic("id-gate", "(max-width: 800px) 100vw, 47vw")}</div>
      <div>
        <span class="stamp st-indonesia" aria-hidden="true"></span>
        <h2 id="h-ad">Nice gate.</h2>
        <p class="lede">Ligabali Arena, Denpasar. I took gold at 76 kg, then bronze in the absolute, where nobody asks what you weigh.</p>
        <p class="lede">Gary Chow of Malaysia took silver in my division. A year and a half later he came to Saigon to wrestle at <a class="lnk" href="/saigon-superfights/iv/">my event</a>.</p>
      </div>
    </section>

    <section class="flush" id="bali-mma" aria-labelledby="h-bm" style="padding-bottom:0">
      <div class="wrap head-row">
        <h2 id="h-bm">Then a week at Bali MMA</h2>
        <p>Canggu, November 2023. The wall has a very good mask painted on it. I got a close look. <a class="lnk" href="/gyms/indonesia/#bali-mma">More about the gym</a></p>
      </div>
      <div class="air">
        <figure class="lead">{pic("id-wall", "100vw")}<figcaption>That’s me behind him, not letting go</figcaption></figure>
        <div class="duo">
          <figure>{pic("id-mat", "(max-width: 800px) 100vw, 50vw")}<figcaption>My friends had the same idea</figcaption></figure>
          <figure>{at(pic("id-bronze", "(max-width: 800px) 100vw, 50vw"), "80% 21%")}<figcaption>Third in the absolute. That’s my listening face</figcaption></figure>
        </div>
      </div>
    </section>

    <section class="t-deep ep-hero" id="theo" aria-labelledby="h-theo">
      <div class="wrap">
        <div>
          <h2 id="h-theo">Theo moved there. Smart man.</h2>
          <p class="lede">He’s from Jakarta, works in tech from Bali and flies to Saigon to grapple. We talked about work, heel hooks and a nine-hour trek in Myanmar.</p>
          <div class="btns"><a class="btn" href="/vietnam-grappling-podcast/theo/">Read about the episode</a><a class="btn" href="https://www.youtube.com/watch?v=fgjeU__rFCA" target="_blank" rel="noopener">His match at Saigon Superfights II</a></div>
        </div>
        <div class="screen" id="player" data-id="YkHk_kd78p8" data-start="0" data-title="Vietnam Grappling Podcast Ep. 25: Theo">
          <button class="facade" type="button" aria-label="Play: Theo on the Vietnam Grappling Podcast, episode 25">
            <img src="{thumb("YkHk_kd78p8")}" alt="" width="1280" height="720" loading="lazy" decoding="async">
            {PLAY}
          </button>
        </div>
      </div>
    </section>

    <section class="half flip t-blue" id="scooter" aria-labelledby="h-sc">
      <div>
        <h2 id="h-sc">And the scooter</h2>
        <p class="lede">Black shirt, black helmet, Bali sun. Nobody accused me of planning ahead.</p>
        <div class="btns"><a class="btn primary" href="/travels/">More of the road</a></div>
      </div>
      <div class="pic">{pic("id-bike", "(max-width: 800px) 100vw, 53vw")}</div>
    </section>

{answers(QA, 'More places: <a href="/malaysia/">Malaysia</a>, <a href="/thailand/">Thailand</a>, <a href="/vietnam/">Vietnam</a>, <a href="/cambodia/">Cambodia</a> and <a href="/myanmar/">Myanmar</a>.')}

{sources(SRC)}

{CTA}'''
nodes = [ID, BALI, GYM, event(U, "adcc-indonesian-open-2023", "ADCC Indonesian Open 2023", "Submission grappling", "2023-11-11", venue("Ligabali Arena", "Denpasar", "ID"), SRC[0][1])]
build("indonesia", "Indonesia", "Zac Crush in Indonesia | ADCC Gold in Bali & Bali MMA", "Zac Crush won gold at the ADCC Indonesian Open in Bali in November 2023, then trained at Bali MMA in Canggu. Photos, results and where to train in Indonesia.",
      "h-id", nodes, QA, [], main, JS, "Zac Crush on top of the podium at the ADCC Indonesian Open in Bali")
print("built Thailand, Myanmar and Indonesia")
