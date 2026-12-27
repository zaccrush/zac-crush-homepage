"""Builds /afc-ho-tram/: Angels Fighting Championship at The Grand Ho Tram, with Walt Power's highlights (Zac, Dec 27, 2026: "make a page for AFC at the grand ho tram, angels fighting championship, and put walt power highlights there too. AFC is korean promotion").

- The interview is ours: December 7, 2024, before the Gods of Martial Arts finals in the same building. Five highlights cut from it and the whole thing (afc-walt-*.mp4, captions beside them; no words on the picture).
- He says a Korean athlete got a UFC contract after Ho Tram and Robson got one from ONE. Those are his words: the page quotes the clip and doesn't state the UFC one as fact.
- Events: Sherdog's list for The Grand Ho Tram, up to AFC 45. AFC 43 was in Korea. Add each new night to NIGHTS.
- The fight videos are AFC's own, on their YouTube. Zac has no part in AFC: he interviewed the host. Don't say he worked for it unless he does.
"""
from cinema import BOX, JS
from interviews import answers, sources
from shell import CTA, PLAY, SITE, Z, crumbs, day, e_, faq, iso, person, pic, press, render, tc, website

nl = "\n"; U = f"{SITE}/afc-ho-tram/"; UP = "2026-12-27"; V = "/assets/video/"; D = "2024-12-07"
TITLE = "AFC in Vietnam: Angels Fighting Championship at Ho Tram | Zac Crush"
DESC = "Angels Fighting Championship, the Korean MMA promotion, at The Grand Ho Tram in Vietnam: Walt Power’s interview with Zac Crush, every AFC night there, results and videos."
OG = f"{SITE}/assets/og/afc-ho-tram.jpg"
YT, IG, FB = "https://www.youtube.com/@afc78", "https://www.instagram.com/angels_fighting_official/", "https://www.facebook.com/angelsfingtins/"
# our clips: (key, seconds, card heading, card line, title, description)
CLIPS = [("sons", 30, "“I see them as my sons.”", "He’s a fan who wants a war. Then he meets the fighters.", "Walt Power: I see the fighters as my sons", "Walt Power, CEO of The Grand Ho Tram, tells Zac Crush why he stopped wishing for wild fights once he got to know the fighters."),
         ("anxiety", 29, "What the crowd doesn’t see", "It isn’t the lights or the music.", "Walt Power on what fight fans don’t see", "Walt Power tells Zac Crush that the most important part of a fight is the nerves a fighter beats before the walk to the ring."),
         ("contracts", 32, "Fight here, get signed", "I asked him about AFC. He told me what happened to two of the fighters.", "Walt Power on Angels Fighting Championship at The Grand Ho Tram", "Walt Power tells Zac Crush about Angels Fighting Championship nights in Ho Tram and the contracts he says two fighters got afterwards."),
         ("next", 30, "A bigger building", "And the two names he’d like to work with one day.", "Walt Power’s plans for combat sports in Ho Tram", "Walt Power tells Zac Crush about a bigger facility at Ho Tram and working with the biggest promotions in the world."),
         ("why", 36, "Why he does it", "“A labor of love.” We’ve trained on the same mats, so I believe him.", "Walt Power on why he hosts fights in Vietnam", "Walt Power tells Zac Crush why The Grand Ho Tram hosts fight nights: a chance for Vietnamese athletes to show their skill.")]
WHOLE = ("whole", 256, "", "", "Walt Power, CEO of The Grand Ho Tram, interviewed by Zac Crush", "The whole interview with Walt Power, CEO of The Grand Ho Tram, filmed by Zac Crush before the Gods of Martial Arts finals on December 7, 2024: AFC, the fighters, and what comes next.")
NIGHTS = [("2022", ["AFC 21, October 29"]), ("2023", ["AFC 23, March 10", "AFC 25, June 10", "AFC 28, September 16", "AFC 29, December 9"]), ("2024", ["AFC 30, February 24", "AFC 31, May 11", "AFC 32, July 6", "AFC 33, September 14", "AFC 35, November 16"]),
          ("2025", ["AFC 37, March 22", "AFC 38, August 16", "AFC 39, December 6"]), ("2026", ["AFC 40, March 14", "AFC 41, June 20", "AFC 42, September 12", "AFC 45, December 19"])]
COUNT = sum(len(x) for _, x in NIGHTS)
LAST = [("Kazbek Salmurzaev", "beat Ítalo Freitas for the flyweight title. Arm-triangle choke, round 3"), ("Sun Gyu Jang", "beat Kouji Aoyagi for the interim bantamweight title. Kimura, round 1"), ("Mùa Thị Lý", "beat Huỳnh Ngọc Hải My. Triangle armbar, round 2"),
        ("Lê Văn Thịnh", "beat Lê Thành Đạt. Rear-naked choke, round 1"), ("A Le Thong", "beat Tran Tien Viet. Rear-naked choke, round 1"), ("Yu Min Hong", "beat Axiyitie. Rear-naked choke, round 1"), ("Tran Minh Trung", "beat Yang Ji Hwan. Decision")]
TUBE = [("yIIxe5C9KKM", "AFC 39 in seven minutes", "December 6, 2025. Start here"), ("Q900nA0N_CU", "AFC 45, the whole night", "December 19, 2026"), ("oTmtvfEgc30", "Freitas vs Salmurzaev", "AFC 45, the flyweight title"), ("gZTNRFGfFV8", "Lý Thị Mùa vs Huỳnh Ngọc Hải My", "AFC 45"),
        ("vk2TbhSMY6E", "Lê Văn Tuần vs Qubiluohua", "AFC 41"), ("2N2Y4WB8uUo", "AFC 41, the whole night", "June 20, 2026"), ("BTc2C4HehnU", "Robson Oliveira vs Rene Catalan Jr.", "AFC 25, the flyweight title"), ("rHozYDN_uAc", "Sang Wook Kim vs Lê Văn Thế Anh", "AFC 21, the first night in Vietnam")]
QA = [("What is AFC in MMA?", "Angels Fighting Championship, also written Angel’s Fighting Championship: a mixed martial arts promotion from South Korea. Its first event was in Seoul in October 2016.", None),
      ("Where does AFC fight in Vietnam?", f"At The Grand Ho Tram, a beach resort in Hồ Tràm, Vietnam. AFC first came there on October 29, 2022, and AFC 45 on December 19, 2026 was its {COUNT}th night in the building.", None),
      ("Who runs The Grand Ho Tram?", "Walt Power is the CEO. Zac Crush interviewed him there on December 7, 2024, before the Gods of Martial Arts finals.", None),
      ("Is AFC the same as Angel’s Fighting?", "Yes. AFC, Angel’s Fighting and Angels Fighting Championship are the same Korean promotion.", None),
      ("How can I watch AFC?", "On the promotion’s own YouTube channel, @afc78. Whole cards and single fights are up there for free.", None)]
SRC = [("Every AFC event and venue (Sherdog)", "https://www.sherdog.com/organizations/Angels-Fighting-Championship-11807"), ("AFC comes to Vietnam for the first time (Viet Nam News)", "https://vietnamnews.vn/sports/1349565/local-and-international-mma-fighters-to-compete-at-afc-21-in-ba-ria-vung-tau.html"),
       ("AFC 39 at The Grand Ho Tram (Lao Động)", "https://news.laodong.vn/the-thao/giai-mma-afc-39-chao-don-hai-nha-vo-dich-voi-nhung-chien-thang-kich-tinh-1621491.ldo"), ("AFC 45, the whole card (AFC on YouTube)", "https://www.youtube.com/watch?v=Q900nA0N_CU")]

def clip(x):
    k, s, h, p, t, _ = x; f = "afc-walt-" + k
    return f'''        <li id="{k}"><button type="button" data-src="{V}{f}.mp4" data-captions-src="{V}{f}.vtt" data-cc data-tall data-title="{e_(t)}"><span class="pic">{pic(f, "(max-width: 680px) 58vw, 20vw", alt="")}{PLAY}</span><b>{e_(h)}</b><span class="line">{e_(p)}</span><span class="when"><span>{tc(s)}</span></span></button></li>'''
def tube(x): i, h, p = x; return f'''        <li><button type="button" data-id="{i}" data-wide data-title="{e_(h)}"><span class="pic"><img src="https://i.ytimg.com/vi/{i}/maxresdefault.jpg" alt="" width="1280" height="720" loading="lazy" decoding="async">{PLAY}</span><b>{e_(h)}</b><span class="line">{e_(p)}</span></button></li>'''
out = lambda u, t, k="": f'<a class="btn{" " + k if k else ""}" href="{u}" target="_blank" rel="noopener">{t}</a>'

main = f'''    <section class="half t-blue latest talk afc-top" aria-labelledby="h-afc">
      <div class="pic" id="walt-power"><button class="facade" type="button" data-src="{V}afc-walt-whole.mp4" data-captions-src="{V}afc-walt-whole.vtt" data-title="{e_(WHOLE[4])}" aria-label="Play the interview with Walt Power">{pic("afc-walt-whole", "(max-width: 800px) 100vw, 50vw", "", "eager")}{PLAY}</button></div>
      <div>
        <nav class="crumbs" aria-label="Breadcrumb"><a href="/vietnam/">Vietnam</a><span aria-hidden="true">/</span><span aria-current="page">AFC in Ho Tram</span></nav>
        <h1 id="h-afc">A Korean fight show on a Vietnamese beach</h1>
        <p class="lede">Angels Fighting Championship is from South Korea. {COUNT} times now, it has put its cage in the ballroom at The Grand Ho Tram.</p>
        <p>This is Walt Power, the CEO. It’s his house. I caught him before the Gods of Martial Arts finals there and asked him why he does it.</p>
        <div class="meta"><span>The Grand Ho Tram</span><time datetime="{D}">{day(D, True)}</time><span>4 min</span></div>
        <div class="btns"><button class="btn primary" type="button" data-plays="walt-power">Play the interview</button><a class="btn" href="#highlights">Just the best bits</a></div>
      </div>
    </section>

    <section class="fresh" id="highlights" aria-labelledby="h-hi">
      <div class="wrap">
        <div class="head-row"><h2 id="h-hi">The best of Walt Power</h2><p>Five clips, half a minute each.</p></div>
      </div>
      <ul class="reels five" tabindex="0" aria-label="Highlights from the interview with Walt Power">
{nl.join(clip(x) for x in CLIPS)}
      </ul>
    </section>

    <section class="t-mist" id="nights" aria-labelledby="h-ni">
      <div class="wrap">
        <div class="head-row"><h2 id="h-ni">{COUNT} nights in Ho Tram</h2><p>The first one, in 2022, was also the first time AFC left Korea.</p></div>
        <dl class="facts big">
{nl.join(f"          <div><dt>{y}</dt><dd>{'<br>'.join(e_(n) for n in ns)}</dd></div>" for y, ns in reversed(NIGHTS))}
        </dl>
      </div>
    </section>

    <section class="fresh" id="watch" aria-labelledby="h-wa">
      <div class="wrap">
        <div class="head-row"><h2 id="h-wa">Watch the fights</h2><p>From AFC’s own YouTube channel, all filmed at Ho Tram.</p></div>
      </div>
      <ul class="reels four wide" tabindex="0" aria-label="AFC fights at The Grand Ho Tram">
{nl.join(tube(x) for x in TUBE)}
      </ul>
    </section>

    <section id="afc-45" style="padding-top:clamp(56px,6vw,104px)" aria-labelledby="h-45">
      <div class="wrap">
        <div class="head-row"><h2 id="h-45">The latest one, AFC 45</h2><p>December 19, 2026. Six of the seven winners below didn’t need the judges.</p></div>
        <dl class="facts big">
{nl.join(f"          <div><dt>{e_(a)}</dt><dd>{e_(b)}</dd></div>" for a, b in LAST)}
        </dl>
      </div>
    </section>

    <section class="half t-deep" id="robson" aria-labelledby="h-ro">
      <div class="pic">{pic("g-oliveira", "(max-width: 800px) 100vw, 47vw")}</div>
      <div>
        <h2 id="h-ro">The friend from Brazil</h2>
        <p class="lede">When Walt says “one of our friends from Brazil”, he means Robson Oliveira, the Monkey King. He won the AFC flyweight title in Ho Tram in June 2023 and went on to ONE Championship.</p>
        <p style="margin-top:18px">I had him on GMA Beyond The Fight. The man he beat for the belt, Rene Catalan Jr., was on <a class="lnk" href="/vortex-pro/">the first Vortex Pro card</a> in Phnom Penh this November.</p>
        <div class="btns"><a class="btn primary" href="/beyond-the-fight/robson-oliveira/">Watch Robson’s interview</a><a class="btn" href="/gyms/vietnam/jiboia-martial-arts/">Where he coached in Saigon</a></div>
      </div>
    </section>

    <section id="follow" aria-labelledby="h-fo">
      <div class="wrap">
        <div class="head-row"><h2 id="h-fo">Follow AFC</h2><p>Next card, tickets, all of it goes up here first.</p></div>
        <div class="btns">{out(YT, "YouTube", "primary")}{out(IG, "Instagram")}{out(FB, "Facebook")}{out("https://www.youtube.com/watch?v=Y6F8uDVPw9o", "My other talk with Walt Power")}</div>
      </div>
    </section>

{answers(QA)}

{sources(SRC)}

{CTA}
{BOX}'''
WALT = {"@type": "Person", "@id": U + "#walt-power", "name": "Walt Power", "jobTitle": "CEO, The Grand Ho Tram", "worksFor": {"@type": "Organization", "name": "The Grand Ho Tram"}}
AFC = {"@type": "SportsOrganization", "@id": U + "#afc", "name": "Angels Fighting Championship", "alternateName": ["AFC", "Angel’s Fighting Championship", "Angel’s Fighting", "엔젤스파이팅 챔피언십"], "sport": "Mixed martial arts", "foundingDate": "2016", "location": {"@type": "Country", "name": "South Korea"}, "sameAs": [YT, IG, FB]}
def video(x): k, s, _, _, t, d = x; f = "afc-walt-" + k; return {"@type": "VideoObject", "@id": f"{U}#{k}-video", "name": t, "description": d, "thumbnailUrl": f"{SITE}{V}{f}.jpg", "contentUrl": f"{SITE}{V}{f}.mp4", "url": f"{U}#{'walt-power' if k == 'whole' else k}", "uploadDate": UP + "T00:00:00+07:00", "dateCreated": D, "duration": iso(s), "inLanguage": "en", "actor": [Z, {"@id": WALT["@id"]}], "author": Z}
vids = [video(x) for x in (WHOLE, *CLIPS)]
page = {"@type": "WebPage", "@id": U + "#page", "url": U, "name": TITLE, "headline": "Angels Fighting Championship at The Grand Ho Tram", "description": DESC, "inLanguage": "en", "isPartOf": {"@id": website["@id"]}, "about": [{"@id": AFC["@id"]}, {"@id": WALT["@id"]}], "mainEntity": {"@id": AFC["@id"]}, "author": Z, "breadcrumb": {"@id": U + "#breadcrumb"},
        "datePublished": UP, "dateModified": UP, "video": [{"@id": v["@id"]} for v in vids], "hasPart": {"@id": U + "#answers"}, "primaryImageOfPage": OG}
from johnny_player import own_script
render("afc-ho-tram/index.html", U, TITLE, DESC, "article", OG, "Zac Crush interviewing Walt Power at The Grand Ho Tram",
       [person, website, page, AFC, WALT, *vids, faq(U, QA), *press, crumbs([("Zac Crush", SITE + "/"), ("Vietnam", SITE + "/vietnam/"), ("AFC in Ho Tram", U)])], main, JS + "\n" + own_script("walt-power"), "a-blue")
print("built AFC in Ho Tram:", COUNT, "nights,", len(CLIPS), "clips")
