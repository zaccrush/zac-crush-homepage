"""Builds /malaysia/: the SBG Borneo weekend in Kuching (November 2024) and Zac's tournament matches in Kuala Lumpur.

Photos from Kuching are Swee's. Videos: CLIPS plays our own files in assets/video/ (key "file") or YouTube (key "id"), in a pop-up.
Never blur or soften anything in a video or a photo (Zac, December 23, 2026: “don’t ever do it again”). If a clip can't go up as it is, leave it out or ask him.
Children stay unnamed all the same, so leave out SBG Borneo's ASJJF interview on YouTube (AopuucqKEN4).
Dates and places: smoothcomp.com/en/event/15852 (ADCC Malaysia), the ASJJF backdrop and bjjasia.com (ASJJF Malaysia), YouTube descriptions, and the folders of the weekend.
LESSON, TANK and MALL are Zac's own footage from the weekend, in .talk players. The lesson uses only the parts where the camera is in focus. The shark tank film keeps seven rounds with adults:
the whole recording names children and gives one child's age, so don't put it up as it is. The mall video is complete and in two files, because GitHub refuses files over 100 MB; ROUNDS switches between them.
Still to come: the ASJJF/ADCC matches of November 9 and 10, 2024.
"""
from cinema import BOX, JS
from interviews import box
from johnny_player import own_script
from shell import CTA, PLAY, ROOT, SITE, Z, crumbs, day, e_, faq, iso, person, pic, press, render, website

U = f"{SITE}/malaysia/"
TITLE = "Zac Crush in Malaysia | SBG Borneo Seminar, ADCC & ASJJF"
DESC = "Zac Crush taught a wrestling seminar at Straight Blast Gym Borneo in Kuching and won gold at the first ADCC Malaysia. Watch his matches from Kuala Lumpur."
UP = "2026-12-23"
CLIPS = [
    dict(key="adcc-malaysia", file="adcc-malaysia-2024-match", secs=115, date="2024-06-02", pic="my-match-adcc", b="ADCC Malaysia", line="Moments from three matches at Tropicana Gardens Mall.",
         name="Zac Crush at ADCC Malaysia 2024", desc="Moments from three of Zac Crush’s no-gi matches at the first ADCC Malaysia, at Tropicana Gardens Mall on June 2, 2024."),
    dict(key="asjjf-malaysia", file="asjjf-malaysia-2023-match", secs=98, date="2023-11-19", pic="my-match-asjjf", b="ASJJF Malaysia, the whole match", line="First grip to raised hand. EkoCheras Mall.",
         name="Zac Crush wins at ASJJF Malaysia 2023", desc="A full no-gi match from the first ASJJF Malaysia International Open, at EkoCheras Mall in Kuala Lumpur on November 19, 2023. The referee raises Zac Crush’s hand."),
    dict(key="omar", id="XE9HoJyN6cg", secs=335, date="2025-02-16", up="2025-02-24", pic="my-match-omar", b="Against Omar A Sathar", line="Grappling Industries’ first event in Southeast Asia. I wore the SBG Borneo shirt.", show="Feb 2025",
         name="Zac Crush vs Omar A Sathar, Grappling Industries Asia 2025", desc="Zac Crush (Saigon Grappling) against Omar A Sathar (Sydney Wrestling) at Grappling Industries in Kuala Lumpur, February 15 and 16, 2025."),
    dict(key="mirko", file="zac-and-mirko-mall-wrestling", secs=52, date="2023-11-18", pic="my-match-mirko", b="Mirko, the night before", line="The mats were already down. So we tried them.",
         name="Zac Crush and Mirko Horn wrestle in a Kuala Lumpur mall", desc="The night before ASJJF Malaysia, Zac Crush and Mirko Horn try out the competition mats."),
]
CLIPS = [c for c in CLIPS if "id" in c or (ROOT / f"assets/video/{c['file']}.mp4").exists()]
def film(f, secs, photo, date, title, desc, words=True): return dict(src=f"/assets/video/{f}.mp4", captions=f"/assets/video/{f}.vtt" if words else "", thumb=f"/assets/video/{f}.jpg", secs=secs, pic=photo, date=date, title=title, desc=desc)
LESSON = film("sbg-borneo-lesson", 111, "my-lesson", "2024-11-30", "Zac Crush teaches wrestling at SBG Borneo", "Two minutes from Zac Crush’s wrestling seminar at Straight Blast Gym Borneo in Kuching: the front headlock, blocking the elbow, hip pressure and the duck under.")
TANK = film("sbg-borneo-shark-tank", 336, "my-tank", "2024-11-30", "Zac Crush in the shark tank at SBG Borneo, with the gym’s own commentary", "Seven rounds from the shark tank after Zac Crush’s seminar in Kuching. A fresh opponent every round, and live commentary by the gym.")
MALL = [film("aeon-mall-takedowns-1", 610, "my-mall", "2024-12-01", "Zac Crush wrestles at Aeon Mall Kuching, rounds 1 to 4", "Takedown rounds with SBG Borneo in front of a clothes shop at Aeon Mall in Kuching, December 1, 2024. Part one of two.", False),
        film("aeon-mall-takedowns-2", 720, "my-mall", "2024-12-01", "Zac Crush wrestles at Aeon Mall Kuching, rounds 5 to 10", "Takedown rounds with SBG Borneo at Aeon Mall in Kuching, December 1, 2024. Part two of two.", False)]
ROUNDS = [(0, 37), (0, 186), (0, 322), (0, 480), (1, 37), (1, 165), (1, 230), (1, 318), (1, 462), (1, 540)]   # (file, second) where each of the ten rounds starts
ROUNDS_JS = '''    // The mall video: ten rounds in two files. A number jumps to its round, and part two follows part one by itself.
    (function () {
      var box = document.getElementById('mall-film'), files = __FILES__, list = document.querySelectorAll('.rounds button'), now = 0;
      function go(k, t) {
        var v = box.querySelector('video'); if (!v) { box.querySelector('.facade').click(); v = box.querySelector('video'); }
        if (k !== now) { now = k; v.src = files[k]; }
        if (v.readyState) v.currentTime = t; else v.addEventListener('loadedmetadata', function () { v.currentTime = t; }, { once: true });
        var p = v.play(); if (p) p.catch(function () {});
        var r = box.getBoundingClientRect(); if (r.top < 0 || r.bottom > innerHeight + 40) box.scrollIntoView({ block: 'center' });
      }
      list.forEach(function (b) { b.addEventListener('click', function () { go(+b.dataset.file, +b.dataset.at); }); });
      box.addEventListener('ended', function () { if (!now) go(1, 0); }, true);
      box.addEventListener('timeupdate', function (e) {
        var on = null; list.forEach(function (b) { if (+b.dataset.file === now && e.target.currentTime >= +b.dataset.at) on = b; });
        list.forEach(function (b) { b.setAttribute('aria-current', b === on ? 'true' : 'false'); });
      }, true);
    })();'''.replace("__FILES__", str([m["src"] for m in MALL]))
EP = dict(id="n6JFvvz1-ZY", page="/vietnam-grappling-podcast/borneo/")

def card(c):
    still = pic(c["pic"], "(max-width: 680px) 58vw, 25vw", alt="")
    src = f'data-id="{c["id"]}" data-wide' if "id" in c else f'data-src="/assets/video/{c["file"]}.mp4"'
    when = c.get("show") or day(c["date"], True)
    return f'''        <li><button type="button" {src} data-title="{e_(c['name'])}"><span class="pic">{still}{PLAY}</span><b>{e_(c['b'])}</b><span class="line">{e_(c['line'])}</span><span class="when"><time datetime="{c['date'][:7] if c.get('show') else c['date']}">{when}</time></span></button></li>'''

QA = [("Has Zac Crush taught in Malaysia?", "Yes. He taught a wrestling seminar at Straight Blast Gym Borneo in Kuching, Sarawak, on November 30, 2024. Part of it is on this page."),
      ("What is SBG Borneo?", "Straight Blast Gym Borneo, a Brazilian jiu-jitsu gym in Kuching built around families and community. It’s part of SBG International, which Matt Thornton started in Portland, Oregon."),
      ("Did he win anything there?", "Gold in the 76 kg masters division at ADCC Malaysia on June 2, 2024. It was the first ADCC event held in the country."),
      ("Why are the tournaments in shopping malls?", "That’s where the organizers put them. ASJJF Malaysia 2023 was at EkoCheras Mall, and ADCC Malaysia 2024 was at Tropicana Gardens Mall, next to the chicken rice shop."),
      ("Where is Kuching?", "It’s the capital of Sarawak, the Malaysian state on the island of Borneo."),
      ("Can I book Zac for a seminar in Malaysia?", "Yes. He teaches wrestling for grapplers and for MMA. Send your dates from the booking page.")]
SOURCES = [("ADCC Malaysia Open 2024 (Smoothcomp)", "https://smoothcomp.com/en/event/15852"),
           ("ASJJF Malaysia International No-Gi Open 2023 (BJJ Asia)", "https://bjjasia.com/event/asjjf-malaysia-international-no-gi-open-2023"),
           ("Grappling Industries Kuala Lumpur, February 2025 (YouTube)", "https://www.youtube.com/watch?v=XE9HoJyN6cg"),
           ("Four grapplers from Borneo, podcast Ep. 47 (YouTube)", "https://www.youtube.com/watch?v=n6JFvvz1-ZY")]
nl = "\n"
main = f'''    <section class="page-hero hero-pic t-blue" aria-labelledby="h-my">
      <div class="wrap">
        <div>
          <nav class="crumbs" aria-label="Breadcrumb"><a href="/travels/">Travels</a><span aria-hidden="true">/</span><span aria-current="page">Malaysia</span></nav>
          <h1 id="h-my">Malaysia puts the mats in the mall.</h1>
          <p class="lede">I’ve wrestled between a watch shop and a chicken rice shop in Kuala Lumpur. Then I flew to Borneo to teach wrestling.</p>
          <div class="btns"><a class="btn primary" href="#sbg-borneo">Three days in Borneo</a><a class="btn" href="#matches">Watch the matches</a></div>
        </div>
        {pic("my-hero", "(max-width: 960px) 100vw, 50vw", "", "eager")}
      </div>
    </section>

    <section class="half t-mist" id="sbg-borneo" aria-labelledby="h-sbg">
      <div class="pic">{pic("my-qa", "(max-width: 800px) 100vw, 47vw")}</div>
      <div>
        <span class="stamp st-malaysia" aria-hidden="true"></span>
        <h2 id="h-sbg">Three days in Kuching</h2>
        <p class="lede">Straight Blast Gym Borneo has an orangutan on the mat and a lot of people who want to learn.</p>
        <ul class="plain">
          <li>Friday: class with the team</li>
          <li>Saturday: the wrestling seminar</li>
          <li>Sunday: takedown games at Aeon Mall</li>
        </ul>
        <div class="btns"><a class="btn primary" href="/gyms/malaysia/sbg-borneo/">Meet the team</a><a class="btn" href="/interviews/doreen-wong/">Meet the boss</a></div>
      </div>
    </section>

    <section class="half flip t-blue latest talk pair" id="lesson" aria-labelledby="h-ls">
      <div>
        <h2 id="h-ls">Let him do the work.</h2>
        <p>That’s the idea. I push. He pushes back. I use it. Then I end up in one of two safe places: the front headlock, or behind him.</p>
        <p>If you’re pulling and jerking, you’re doing it wrong. It should be effortless.</p>
        <div class="meta"><span>Kuching</span><time datetime="2024-11-30">{day("2024-11-30", True)}</time><span>2 min</span></div>
        <div class="btns"><button class="btn primary" type="button" data-plays="lesson-film">Watch the lesson</button><a class="btn" href="/techniques/">Learn it step by step</a></div>
      </div>
      {box("lesson-film", LESSON, "(max-width: 800px) 100vw, 58vw", "Play: Zac teaches wrestling at SBG Borneo")}
    </section>

    <section class="flush" id="shark-tank" aria-labelledby="h-shark" style="padding-bottom:0">
      <div class="wrap head-row">
        <h2 id="h-shark">Then they threw me in the shark tank.</h2>
        <p>One of me. Somebody fresh every round. November 30, 2024. Photos by Swee.</p>
      </div>
      <div class="air">
        <figure class="lead">{pic("my-shake", "100vw")}<figcaption>Every round starts politely</figcaption></figure>
        <div class="duo">
          <figure>{pic("my-shot", "(max-width: 800px) 100vw, 50vw")}<figcaption>This one went straight for the legs</figcaption></figure>
          <figure>{pic("my-coach", "(max-width: 800px) 100vw, 50vw")}<figcaption>Next</figcaption></figure>
        </div>
        <div class="duo">
          <figure>{pic("my-red", "(max-width: 800px) 100vw, 50vw")}<figcaption>Next</figcaption></figure>
          <figure>{pic("my-tie", "(max-width: 800px) 100vw, 50vw")}<figcaption>Questions afterwards. I answered with my hands</figcaption></figure>
        </div>
      </div>
    </section>

    <section class="half t-mist latest talk" id="commentary" aria-labelledby="h-cm">
      {box("tank-film", TANK, "(max-width: 800px) 100vw, 53vw", "Play: the shark tank, with the gym’s own commentary")}
      <div>
        <h2 id="h-cm">They did the commentary too.</h2>
        <p>It was not on my side. You’ll hear who has big calves, who is the gym lawyer, and what you call a cow with no legs.</p>
        <p>That’s me applauding the man who just choked me.</p>
        <div class="meta"><time datetime="2024-11-30">{day("2024-11-30", True)}</time><span>Seven rounds</span><span>6 min</span></div>
        <div class="btns"><button class="btn primary" type="button" data-plays="tank-film">Play it with sound</button></div>
      </div>
    </section>

    <section class="half flip t-blue latest talk pair" id="aeon-mall" aria-labelledby="h-ml">
      <div>
        <h2 id="h-ml">Sunday, we went to the mall.</h2>
        <p>SBG Borneo put mats down at Aeon Mall, in front of a clothes shop. Ten rounds of takedowns, while people did their Christmas shopping. This is all 22 minutes of it.</p>
        <p id="pick">Pick a round:</p>
        <ul class="rounds" aria-labelledby="pick">
{nl.join(f'          <li><button type="button" data-file="{f}" data-at="{t}" aria-label="Play round {k}">{k}</button></li>' for k, (f, t) in enumerate(ROUNDS, 1))}
        </ul>
        <div class="meta"><span>Kuching</span><time datetime="2024-12-01">{day("2024-12-01", True)}</time></div>
      </div>
      {box("mall-film", MALL[0], "(max-width: 800px) 100vw, 58vw", "Play: ten rounds at Aeon Mall Kuching")}
    </section>

    <section class="t-deep ep-hero" id="podcast" aria-labelledby="h-ep">
      <div class="wrap">
        <div>
          <h2 id="h-ep">I brought the microphone too.</h2>
          <p class="lede"><a href="/interviews/swee/">Swee</a>, Lorna, Fatima and Ken are building grappling in Kuching. When the seminar was over, they told me how.</p>
          <div class="btns"><a class="btn" href="{EP['page']}">Read about the episode</a><a class="btn" href="/gyms/malaysia/">Where to train in Malaysia</a></div>
        </div>
        <div class="screen" id="player" data-id="{EP['id']}" data-start="0" data-title="Vietnam Grappling Podcast Ep. 47: Borneo’s grapplers">
          <button class="facade" type="button" aria-label="Play: four grapplers from Borneo, podcast episode 47">
            {pic("my-lock", "(max-width: 960px) 100vw, 55vw", alt="")}
            {PLAY}
          </button>
        </div>
      </div>
    </section>

    <section class="half flip t-blue" id="adcc-malaysia" aria-labelledby="h-gold">
      <div>
        <h2 id="h-gold">Gold at the first ADCC Malaysia</h2>
        <p class="lede">June 2, 2024, Tropicana Gardens Mall. Team Vietnam flew in from Saigon. I came home with the 76 kg masters title.</p>
        <div class="btns"><a class="btn primary" href="#matches">Watch the matches</a></div>
      </div>
      <div class="pic">{pic("my-podium", "(max-width: 800px) 100vw, 47vw")}</div>
    </section>

    <section class="fresh" id="matches" aria-labelledby="h-kl">
      <div class="wrap">
        <div class="head-row">
          <h2 id="h-kl">On the mat in Kuala Lumpur</h2>
          <p>Tap one and it plays right here.</p>
        </div>
      </div>
      <ul class="reels four" tabindex="0" aria-label="Zac Crush’s matches in Malaysia">
{nl.join(card(c) for c in CLIPS)}
      </ul>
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

{CTA}
{BOX}'''

MY = {"@type": "Country", "@id": U + "#malaysia", "name": "Malaysia", "sameAs": "https://en.wikipedia.org/wiki/Malaysia"}
KCH = {"@type": "City", "@id": U + "#kuching", "name": "Kuching", "sameAs": "https://en.wikipedia.org/wiki/Kuching", "containedInPlace": {"@id": MY["@id"]}}
KL = {"@type": "City", "@id": U + "#kuala-lumpur", "name": "Kuala Lumpur", "sameAs": "https://en.wikipedia.org/wiki/Kuala_Lumpur", "containedInPlace": {"@id": MY["@id"]}}
SBG = {"@type": ["SportsActivityLocation", "ExerciseGym"], "@id": SITE + "/gyms/malaysia/sbg-borneo/#gym", "url": SITE + "/gyms/malaysia/sbg-borneo/", "name": "SBG Borneo", "alternateName": "Straight Blast Gym Borneo", "description": "Brazilian jiu-jitsu gym in Kuching, Sarawak, Malaysia, part of SBG International.",
       "address": {"@type": "PostalAddress", "addressLocality": "Kuching", "addressRegion": "Sarawak", "addressCountry": "MY"}, "containedInPlace": {"@id": KCH["@id"]}}
def mall(name, city): return {"@type": "Place", "name": name, "address": {"@type": "PostalAddress", "addressLocality": city, "addressCountry": "MY"}}
DONE = {"eventStatus": "https://schema.org/EventScheduled", "eventAttendanceMode": "https://schema.org/OfflineEventAttendanceMode"}
seminar = {"@type": "EducationEvent", "@id": U + "#seminar", "name": "Wrestling seminar with Zac Crush at SBG Borneo", "description": "A wrestling seminar for grapplers, taught by Zac Crush in Kuching, Sarawak.", "startDate": "2024-11-30", "endDate": "2024-11-30",
           "location": {"@id": SBG["@id"]}, "performer": Z, "organizer": {"@id": SBG["@id"]}, "inLanguage": "en", "image": f"{SITE}/assets/img/z/my-hero-1680.webp", **DONE}
adcc = {"@type": "SportsEvent", "@id": U + "#adcc-malaysia-2024", "name": "ADCC Malaysia Open 2024", "sport": "Submission grappling", "startDate": "2024-06-02", "endDate": "2024-06-02", "location": mall("Tropicana Gardens Mall", "Petaling Jaya"), "competitor": Z, "sameAs": SOURCES[0][1], **DONE}
asjjf = {"@type": "SportsEvent", "@id": U + "#asjjf-malaysia-2023", "name": "ASJJF Malaysia International Open 2023", "sport": "Brazilian jiu-jitsu", "startDate": "2023-11-18", "endDate": "2023-11-19", "location": mall("EkoCheras Mall", "Kuala Lumpur"), "competitor": Z, "sameAs": SOURCES[1][1], **DONE}
def own(key, v):
    return {"@type": "VideoObject", "@id": f"{U}#{key}-video", "name": v["title"], "description": v["desc"], "url": f"{U}#{key}", "uploadDate": "2026-12-24T00:00:00+07:00", "dateCreated": v["date"], "duration": iso(v["secs"]), "actor": Z,
            "contentLocation": {"@id": KCH["@id"]}, "thumbnailUrl": SITE + v["thumb"], "contentUrl": SITE + v["src"], **({"recordedAt": {"@id": seminar["@id"]}} if v["date"] == seminar["startDate"] else {})}
OWN = [own("lesson", LESSON), own("commentary", TANK), own("aeon-mall", MALL[0]), {**own("aeon-mall", MALL[1]), "@id": U + "#aeon-mall-2-video"}]
def video(c):
    n = {"@type": "VideoObject", "@id": f"{U}#{c['key']}-video", "name": c["name"], "description": c["desc"], "url": U + "#matches", "uploadDate": c.get("up", UP) + "T00:00:00+07:00", "dateCreated": c["date"], "duration": iso(c["secs"]), "actor": Z,
         "contentLocation": {"@id": KL["@id"]}}
    if "id" in c: return {**n, "thumbnailUrl": f"https://i.ytimg.com/vi/{c['id']}/maxresdefault.jpg", "embedUrl": f"https://www.youtube.com/embed/{c['id']}"}
    return {**n, "thumbnailUrl": f"{SITE}/assets/video/{c['file']}.jpg", "contentUrl": f"{SITE}/assets/video/{c['file']}.mp4"}
page = {"@type": "WebPage", "@id": U + "#page", "url": U, "name": TITLE, "headline": "Zac Crush in Malaysia: SBG Borneo, ADCC and ASJJF", "description": DESC, "inLanguage": "en", "isPartOf": {"@id": website["@id"]}, "about": [Z, {"@id": MY["@id"]}], "mainEntity": Z, "author": Z,
        "breadcrumb": {"@id": U + "#breadcrumb"}, "datePublished": UP, "dateModified": UP, "mentions": [{"@id": x["@id"]} for x in (SBG, seminar, adcc, asjjf, KCH, KL)], "video": [{"@id": v["@id"]} for v in OWN] + [{"@id": f"{U}#{c['key']}-video"} for c in CLIPS],
        "hasPart": {"@id": U + "#answers"}, "primaryImageOfPage": f"{SITE}/assets/og/zac-crush-malaysia.jpg", "speakable": {"@type": "SpeakableSpecification", "cssSelector": ["#h-my", ".hero-pic .lede"]}}
nodes = [person, website, page, MY, KCH, KL, SBG, seminar, adcc, asjjf, *OWN, *(video(c) for c in CLIPS), faq(U, QA), *press, crumbs([("Zac Crush", SITE + "/"), ("Travels", SITE + "/travels/"), ("Malaysia", U)])]
render("malaysia/index.html", U, TITLE, DESC, "article", f"{SITE}/assets/og/zac-crush-malaysia.jpg", "Zac Crush ready to wrestle at SBG Borneo in Kuching, Malaysia", nodes, main, JS + "\n" + own_script("lesson-film") + "\n" + ROUNDS_JS, "a-blue")
print("built the Malaysia page,", len(CLIPS), "clips")
