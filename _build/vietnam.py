"""Builds /vietnam/: Zac Crush in Vietnam (target query "Zac Crush Vietnam"; Zac asked for it on December 23, 2026).

Everything here is already told elsewhere on the site (story, work, travels, Superfights, podcast, Johnny, Da Lat), so change facts there first.
He lives in Banlung, Cambodia now, and still works in Vietnam. MATCHES play from YouTube in a pop-up.
"""
from cinema import BOX, JS
from interviews import at
from shell import CTA, PLAY, SITE, Z, crumbs, e_, faq, person, pic, press, render, website

U = f"{SITE}/vietnam/"
TITLE = "Zac Crush in Vietnam | Grappling, MMA & Saigon Superfights"
DESC = "Zac Crush’s years in Vietnam: Saigon Superfights, the Vietnam Grappling Podcast, Gods of Martial Arts with Johnny Tri Nguyen, matches, motorbikes and what’s next."
UP = "2026-12-23"
MATCHES = [("MOakDTVDxVM", "Against Vietnam’s champion", "No-gi, any weight. I won.", "Zac Crush beats Vietnam’s champion"),
           ("wNddH1HgB14", "Against Rafael Raimond", "Main event at Saigon Fight Factory 008.", "Zac Crush vs Rafael Raimond, Saigon Fight Factory 008"),
           ("iDCKg2yT3FY", "Against Michael Cox", "A Thursday night at RAM Muay Thai, in a boxing ring.", "Zac Crush vs Michael Cox, Thursday Night Superfights"),
           ("pXC1csavOVg", "Against Cory Ou", "In the gi, at the first Saigon Superfights.", "Zac Crush vs Cory Ou, Saigon Superfights")]
def card(m):
    i, b, line, title = m
    return f'''        <li><button type="button" data-id="{i}" data-wide data-title="{e_(title)}"><span class="pic"><img src="https://i.ytimg.com/vi/{i}/maxresdefault.jpg" alt="" width="1280" height="720" loading="lazy" decoding="async">{PLAY}</span><b>{e_(b)}</b><span class="line">{e_(line)}</span></button></li>'''
FACES = [("/johnny-tri-nguyen/", "jtn", None, "Johnny Tri Nguyen", "Star of The Rebel. Founder of Gods of Martial Arts. He gave me the mic."),
         ("/interviews/michael-hillebrand/", "iv-hillebrand", None, "Michael Hillebrand", "Came from Oakland to teach us. Terrified of our traffic."),
         ("/beyond-the-fight/johnathan-lytle/", "g-lytle", None, "Johnathan Lytle", "Landed in Vietnam. Four days later, at 42, he had his first MMA fight."),
         ("/beyond-the-fight/carey-wass/", "g-wass", None, "Carey Wass", "Came to teach drama. Became the ring announcer at Vietnam Pro Wrestling.")]
def face(f): return f'''        <li><a class="who" href="{f[0]}"><span class="pic">{at(pic(f[1], "(max-width: 680px) 50vw, 25vw", alt=""), f[2])}</span><h3 class="nametape">{e_(f[3])}</h3><p>{e_(f[4])}</p></a></li>'''
QA = [("What did Zac Crush do in Vietnam?", "He competed, coached at Saga Grappling Academy in Saigon, started the Vietnam Grappling Podcast, created Saigon Superfights and became the first English commentator for Gods of Martial Arts."),
      ("Does Zac Crush live in Vietnam?", "Not now. He lives in Banlung, Cambodia, near the Vietnamese border, and keeps coming back for events. He calls Vietnam his favorite country in Southeast Asia."),
      ("What are Saigon Superfights?", "Grappling events Zac created in Ho Chi Minh City in 2024. There have been five numbered ones, plus Thursday nights at RAM Muay Thai."),
      ("Is there a podcast about grappling in Vietnam?", "Yes, the Vietnam Grappling Podcast. Zac started it in 2024 as The Saigon Saga, and it has 54 episodes in English."),
      ("What is his next event in Vietnam?", "Da Lat Superfights on February 20, 2027, at Jiu-Jitsu Ocean Club in Lâm Đồng. A week later he’ll be at Street Jiu Jitsu in Saigon."),
      ("Can I book Zac Crush in Vietnam?", "Yes, for commentary, hosting, matchmaking and wrestling seminars. Send your dates from the booking page.")]
nl = "\n"
main = f'''    <section class="page-hero hero-pic t-blue" aria-labelledby="h-vn">
      <div class="wrap">
        <div>
          <nav class="crumbs" aria-label="Breadcrumb"><a href="/travels/">Travels</a><span aria-hidden="true">/</span><span aria-current="page">Vietnam</span></nav>
          <h1 id="h-vn">Vietnam is still my favorite.</h1>
          <p class="lede">I came to Southeast Asia to compete, and I stayed because I fell in love with it. Vietnam is where I picked up a microphone, put on my first fight night and learned to cross the street.</p>
          <div class="btns"><a class="btn primary" href="#saigon">Start in Saigon</a><a class="btn" href="#next">What’s next</a></div>
        </div>
        {pic("helmet", "(max-width: 960px) 100vw, 50vw", "tall", "eager")}
      </div>
    </section>

    <section class="half t-mist" id="saigon" aria-labelledby="h-sg">
      <div class="pic">{pic("mic", "(max-width: 800px) 100vw, 47vw")}</div>
      <div>
        <span class="stamp st-saigon" aria-hidden="true"></span>
        <h2 id="h-sg">Nobody was telling the stories.</h2>
        <p class="lede">Saigon was full of grapplers with great ones, and none of it was in English. So I started the Vietnam Grappling Podcast. 54 episodes later, I’m still not bored.</p>
        <div class="btns"><a class="btn primary" href="/vietnam-grappling-podcast/">Listen to the podcast</a></div>
      </div>
    </section>

    <section class="half flip t-viet" id="superfights" aria-labelledby="h-ssf">
      <div>
        <h2 id="h-ssf">Then I put on a fight night.</h2>
        <p class="lede">Saigon Superfights started on May 4, 2024 at Dragon MMA. Five of them so far, plus Thursday nights in a Muay Thai ring. Since then we’ve put more than 250 million dong into Vietnam’s grapplers.</p>
        <div class="btns"><a class="btn primary" href="/saigon-superfights/">See every event</a><a class="btn" href="https://www.fightbookmma.com/zac-crush-saigon-superfights-vietnam/" target="_blank" rel="noopener">The story on FightBook</a></div>
      </div>
      <div class="pic wide">{pic("mcring", "(max-width: 800px) 100vw, 53vw")}</div>
    </section>

    <section class="half t-deep" id="gods-of-martial-arts" aria-labelledby="h-gma">
      <div class="pic wide">{pic("gma-stage", "(max-width: 800px) 100vw, 47vw")}</div>
      <div>
        <h2 id="h-gma">Then Johnny noticed.</h2>
        <p class="lede">The podcast got me noticed by Johnny Tri Nguyen. He brought me into Gods of Martial Arts, and I became its first English commentator. It’s still my favorite work I’ve ever done.</p>
        <div class="btns"><a class="btn primary" href="/johnny-tri-nguyen/">My interviews with Johnny</a><a class="btn" href="/beyond-the-fight/">GMA Beyond The Fight</a><a class="btn" href="https://www.fightbookmma.com/cambodia-vietnam-mma-fight-road/" target="_blank" rel="noopener">Saigon to Phnom Penh, on FightBook</a></div>
      </div>
    </section>

    <section class="more-people" id="people" aria-labelledby="h-faces">
      <div class="wrap head-row"><h2 id="h-faces">People I met in Saigon</h2><p>Four out of dozens. Tap a face for the interview. Out on the coast I met another one: <a class="lnk" href="/afc-ho-tram/">Walt Power, who hosts the Korean promotion AFC</a>.</p></div>
      <ul class="wall four">
{nl.join(face(f) for f in FACES)}
      </ul>
    </section>

    <section class="fresh" id="matches" aria-labelledby="h-mt">
      <div class="wrap">
        <div class="head-row">
          <h2 id="h-mt">I wrestled here too.</h2>
          <p>Tap one and it plays right here.</p>
        </div>
      </div>
      <ul class="reels four wide" tabindex="0" aria-label="Zac Crush’s matches in Vietnam">
{nl.join(card(m) for m in MATCHES)}
      </ul>
    </section>

    <section class="half t-mist" id="hoi-an" aria-labelledby="h-ha">
      <div class="pic wide">{pic("hoian", "(max-width: 800px) 100vw, 47vw")}</div>
      <div>
        <span class="stamp st-hoi-an" aria-hidden="true"></span>
        <h2 id="h-ha">A bamboo ring in Hội An</h2>
        <p class="lede">June 22, 2025. We set up under the trees at BJJ Hoi An and held the first Vietnam Grappling Invitational.</p>
        <div class="btns"><a class="btn primary" href="/vietnam-grappling-invitational/">See the matches</a></div>
      </div>
    </section>

    <section class="flush" id="on-the-road" aria-labelledby="h-road" style="padding-bottom:0">
      <div class="wrap head-row">
        <h2 id="h-road">In between, I rode.</h2>
        <p>Hà Giang in the north. A week on Highway&nbsp;1 with a drone. Mom and Dad on the back of a motorbike. <a class="lnk" href="/travels/">All the travels</a></p>
      </div>
      <div class="air">
        <figure class="lead">{pic("highway", "100vw")}<figcaption>Highway 1 at Bồng Sơn</figcaption></figure>
        <div class="duo">
          <figure>{pic("farms", "(max-width: 800px) 100vw, 50vw")}<figcaption>Lobster farms in Vũng Rô Bay</figcaption></figure>
          <figure>{pic("family", "(max-width: 800px) 100vw, 50vw")}<figcaption>Mom and Dad’s first trip out of America</figcaption></figure>
        </div>
      </div>
    </section>

    <section class="half flip t-viet" id="next" aria-labelledby="h-next">
      <div>
        <h2 id="h-next">I’m coming back.</h2>
        <p class="lede">Da Lat Superfights is on February 20, 2027, in the hills of Lâm Đồng. A week later I’ll be at Street Jiu Jitsu in Saigon. Come and say hello.</p>
        <div class="btns"><a class="btn primary" href="/da-lat-superfights/">Da Lat Superfights</a><a class="btn" href="/schedule/">All my dates</a></div>
      </div>
      <div class="pic">{pic("dl-group", "(max-width: 800px) 100vw, 53vw")}</div>
    </section>

    <section id="answers" aria-labelledby="h-qa">
      <div class="wrap">
        <h2 id="h-qa">Quick answers</h2>
        <div class="answers">
{nl.join(f'          <div><h3>{e_(q)}</h3><p>{e_(a)}</p></div>' for q, a in QA)}
        </div>
        <p class="note">Want to compete here? See <a href="/grappling-events/vietnam/">grappling events in Vietnam</a>. Want to train here? See <a href="/gyms/vietnam/">the gyms I know in Vietnam</a>. Here to watch or fight? Read <a href="/articles/mma-in-vietnam/">MMA in Vietnam</a>. More places: <a href="/cambodia/">Cambodia</a>, <a href="/thailand/">Thailand</a>, <a href="/malaysia/">Malaysia</a>, <a href="/indonesia/">Indonesia</a> and <a href="/myanmar/">Myanmar</a>.</p>
      </div>
    </section>

{CTA}
{BOX}'''
VN = {"@type": "Country", "@id": U + "#vietnam", "name": "Vietnam", "sameAs": "https://en.wikipedia.org/wiki/Vietnam"}
HCM = {"@type": "City", "@id": U + "#ho-chi-minh-city", "name": "Ho Chi Minh City", "alternateName": "Saigon", "sameAs": "https://en.wikipedia.org/wiki/Ho_Chi_Minh_City", "containedInPlace": {"@id": VN["@id"]}}
page = {"@type": "WebPage", "@id": U + "#page", "url": U, "name": TITLE, "headline": "Zac Crush in Vietnam", "description": DESC, "inLanguage": "en", "isPartOf": {"@id": website["@id"]}, "about": [Z, {"@id": VN["@id"]}], "mainEntity": Z, "author": Z,
        "breadcrumb": {"@id": U + "#breadcrumb"}, "datePublished": UP, "dateModified": UP, "hasPart": {"@id": U + "#answers"}, "primaryImageOfPage": f"{SITE}/assets/og/zac-crush-vietnam.jpg",
        "mentions": [{"@id": HCM["@id"]}, {"@type": "EventSeries", "@id": SITE + "/work/#saigon-superfights", "name": "Saigon Superfights"}, {"@type": "PodcastSeries", "@id": SITE + "/work/#vietnam-grappling-podcast", "name": "Vietnam Grappling Podcast"},
                     {"@type": "Person", "@id": SITE + "/johnny-tri-nguyen/#johnny", "name": "Johnny Tri Nguyen"}], "speakable": {"@type": "SpeakableSpecification", "cssSelector": ["#h-vn", ".hero-pic .lede"]}}
nodes = [person, website, page, VN, HCM, faq(U, QA), *press, crumbs([("Zac Crush", SITE + "/"), ("Travels", SITE + "/travels/"), ("Vietnam", U)])]
render("vietnam/index.html", U, TITLE, DESC, "article", f"{SITE}/assets/og/zac-crush-vietnam.jpg", "Zac Crush in a motorbike helmet in the mountains of Hà Giang, Vietnam", nodes, main, JS, "a-blue")
print("built the Vietnam page")
