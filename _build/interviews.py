"""Builds Face to Face: /interviews/ and the pages for Mirko Horn, Michael Hillebrand, Jasper Paas, Chris Kennedy and Pato. Johnny Tri Nguyen's page is johnny.py.

The people with a page of their own are listed in data/people.py; the short talks that play on /interviews/ itself are in data/talks.py. Two kinds of page: our own video files (own_page, with captions and chapters) and YouTube (Jasper, Pato).
Michael: two takes filmed January 11, 2025 after his seminar in Saigon. The full interview is the second; two short bits come from the first. One swear word is silenced.
Jasper: we have no transcript, so the page only says who he is, from the sources listed on it. Add chapters once we have the file.
Pato: filmed at Gisdio's Summer Gathering in Saigon (Zac, Dec 23, 2026: he is head coach of Arkain). It went up around June 5, 2024, but the exact day isn't confirmed, so there is no VideoObject. No transcript either. The short about Arkain's kids is left out because its captions are burned in; Zac wants clean footage. Swap in our own file when he finds the original.
"""
import re, sys
from shell import CTA, DATA, PLAY, ROOT, SCRIPT as YT_SCRIPT, SITE, Z, crumbs, day, e_, faq, iso, person, pic, press, render, tc, website
sys.path.insert(0, str(DATA))
from people import PEOPLE
from latest import LATEST, LESSON
from talks import GROUPS
from cinema import BOX, JS as REELS

HUB = f"{SITE}/interviews/"
nl = "\n"
WALL = "(max-width: 680px) 50vw, 25vw"
def at(html, pos): return re.sub(r' style="object-position:[^"]*"', "", html).replace("<img ", f'<img style="object-position:{pos}" ', 1) if pos else html   # a tighter crop just for the card
def tile(p): return f'''        <li><a class="who" href="{p['url']}"><span class="pic">{at(pic(p['pic'], WALL, alt=""), p.get("pos"))}</span><h3 class="nametape">{e_(p['name'])}</h3><p>{e_(p['line'])}</p></a></li>'''
def others(key, first=()):
    """The strip at the end of each interview: three of the others, and the way to the whole section."""
    return f'''    <section class="more-people" id="more" aria-labelledby="h-more">
      <div class="wrap head-row"><h2 id="h-more">Face to Face</h2><p>More people I’ve sat down with, or stood next to. <a class="lnk" href="/interviews/">All the interviews</a></p></div>
      <ul class="wall four">
{nl.join(tile(p) for p in sorted((p for p in PEOPLE if p["key"] != key), key=lambda p: p["key"] not in first)[:3])}
        <li><a class="who you" href="/book/"><span class="pic"><b>You?</b></span><h3 class="nametape">Your name here</h3><p>Got something to say? I’ll bring the mic.</p></a></li>
      </ul>
    </section>'''
def trail(name, u): return crumbs([("Zac Crush", SITE + "/"), ("Interviews", HUB), (name, u)])
def nav(name): return f'<nav class="crumbs" aria-label="Breadcrumb"><a href="/interviews/">Face to Face</a><span aria-hidden="true">/</span><span aria-current="page">{name}</span></nav>'
def ts(s): return f'<a class="ts" href="?t={s}" data-t="{s}" aria-label="Play from {tc(s)}">{tc(s)}</a>'
def box(key, v, sizes, label, eager=""):
    vtt = f' data-captions-src="{v["captions"]}"' if v.get("captions") else ""
    return f'''<div class="pic" id="{key}"><button class="facade" type="button" data-src="{v['src']}"{vtt} data-title="{e_(v['title'])}" aria-label="{e_(label)}">{pic(v['pic'], sizes, "", eager)}{PLAY}</button></div>'''
def answers(qa): return f'''    <section id="answers" aria-labelledby="h-qa">
      <div class="wrap">
        <h2 id="h-qa">Quick answers</h2>
        <div class="answers">
{nl.join(f'          <div><h3>{e_(q)}</h3><p>{e_(a)}{(" " + ts(s)) if s is not None else ""}</p></div>' for q, a, s in qa)}
        </div>
      </div>
    </section>'''
def sources(rows): return f'''    <section aria-labelledby="h-src">
      <div class="wrap">
        <h2 id="h-src">Sources</h2>
        <ul class="srcs">
{nl.join(f'          <li><a href="{e_(u)}" target="_blank" rel="noopener">{e_(t)}</a></li>' for t, u in rows)}
        </ul>
      </div>
    </section>''' if rows else ""
def chapters(ms, quote, who, at): return f'''    <section aria-labelledby="h-ch">
      <div class="wrap">
        <h2 id="h-ch">Jump to a moment</h2>
        <ol class="chapters">
{nl.join(f'          <li><a href="?t={s}" data-t="{s}"><span class="ts">{tc(s)}</span><span>{e_(t)}</span></a></li>' for s, t in ms)}
        </ol>
        <figure class="pull"><blockquote>“{e_(quote)}”</blockquote><figcaption>{e_(who)} {ts(at)}</figcaption></figure>
      </div>
    </section>'''
def about(h, paras, facts): return f'''    <section id="who" aria-labelledby="h-who">
      <div class="wrap two">
        <div class="prose">
          <h2 id="h-who">{e_(h)}</h2>
{nl.join(f"          <p>{p}</p>" for p in paras)}
        </div>
        <dl class="facts">
{nl.join(f"          <div><dt>{e_(a)}</dt><dd>{e_(b)}</dd></div>" for a, b in facts)}
        </dl>
      </div>
    </section>'''
def video(u, key, v, guest, clips=None):
    n = {"@type": "VideoObject", "@id": f"{u}#{key}-video", "name": v["title"], "description": v["desc"], "thumbnailUrl": SITE + v["thumb"], "contentUrl": SITE + v["src"], "url": u if clips else f"{u}#{key}",
         "uploadDate": v["up"] + "T00:00:00+07:00", "dateCreated": v["date"], "duration": iso(v["secs"]), "inLanguage": "en", "actor": [Z, guest], "about": guest, "author": Z}
    if clips: n["hasPart"] = [{"@type": "Clip", "name": t, "startOffset": s, "endOffset": clips[k + 1][0] if k + 1 < len(clips) else v["secs"], "url": f"{u}?t={s}"} for k, (s, t) in enumerate(clips)]
    return n
def nodes(u, title, desc, name, guest, qa, vids, up):
    page = {"@type": "WebPage", "@id": u + "#page", "url": u, "name": title, "description": desc, "inLanguage": "en", "isPartOf": {"@id": website["@id"]}, "about": {"@id": guest["@id"]}, "author": Z, "breadcrumb": {"@id": u + "#breadcrumb"},
            "datePublished": up, "dateModified": up, "mainEntity": {"@id": guest["@id"]}, "video": [{"@id": v["@id"]} for v in vids], "hasPart": {"@id": u + "#answers"}}
    return [person, website, page, guest, *vids, faq(u, qa), *press, trail(name, u)]
# Our own files, in the .talk blocks: the same player as Johnny's page. The first video in a page is the one that chapters and ?t= links move.
from johnny_player import own_script

# ---------- Michael Hillebrand ----------
U = HUB + "michael-hillebrand/"; G = {"@id": U + "#michael-hillebrand"}
V = lambda f, secs, p, title, desc: dict(src=f"/assets/video/{f}.mp4", captions=f"/assets/video/{f}.vtt", thumb=f"/assets/video/{f}.jpg", secs=secs, pic=p, title=title, desc=desc, date="2025-01-11", up="2026-12-23")
MAIN = V("michael-hillebrand", 493, "iv-hillebrand", "Michael Hillebrand on coaching jiu-jitsu, with Zac Crush in Saigon",
         "After his no-gi seminar in Saigon, 10th Planet Oakland’s Michael Hillebrand tells Zac Crush how he breaks a move down, how he went from fire academy to jiu-jitsu, and what a gym needs before it needs money.")
STREET = V("michael-hillebrand-street", 22, "iv-street", "Michael Hillebrand on crossing the street in Saigon", "Michael Hillebrand of 10th Planet Oakland tells Zac Crush what scares him in Saigon: the traffic.")
PIZZA = V("michael-hillebrand-pizza", 24, "iv-pizza", "Michael Hillebrand: make the pizza bigger", "Michael Hillebrand of 10th Planet Oakland explains to Zac Crush why gyms should train together, with a pizza.")
MOMENTS = [(0, "Two days into his first trip to Asia"), (21, "“I’m just a nerd, man”: how he takes a move apart"), (102, "From fire academy to a storage unit with mats"), (203, "The student who didn’t think he could be a world champion"),
           (301, "Before you open a gym"), (384, "What he saw in Saigon"), (478, "Should you come and train in Vietnam?")]
QA = [("Who is Michael Hillebrand?", "The founder and head coach of 10th Planet Oakland in California. He’s a third-degree black belt, and he got his black belt from Denny Prokopos, Eddie Bravo’s first black belt.", None),
      ("How did he start jiu-jitsu?", "He was going through fire academy when somebody asked if he wanted to try cage fighting. The gym was a storage unit and the instructor was a purple belt. He got beaten up, and came back to learn how.", 108),
      ("How does he think about technique?", "He wants to know why it works, down to which ligament and which grip. He says it comes from his dad, who made him explain his math answers.", 38),
      ("What’s his advice for opening a gym?", "Do it because you love it. Students can tell when a coach teaches a move and leaves. He puts culture ahead of everything.", 316),
      ("What did he think of grappling in Saigon?", "That the gyms working together puts the city a step ahead. When he came up in America, training at another gym made you a traitor.", 400),
      ("When was this filmed?", "January 11, 2025, after his no-gi seminar in Ho Chi Minh City. It was his second day in Asia.", None)]
TITLE = "Michael Hillebrand Interview in Saigon | Zac Crush"
DESC = "10th Planet Oakland’s Michael Hillebrand talks to Zac Crush after his January 2025 seminar in Saigon: technique, coaching, opening a gym and Vietnam’s grappling."
main = f'''    <section class="half t-deep latest talk" aria-labelledby="h-iv">
      {box("interview", MAIN, "(max-width: 800px) 100vw, 53vw", "Play the interview with Michael Hillebrand", "eager")}
      <div>
        {nav("Michael Hillebrand")}
        <h1 id="h-iv">Michael Hillebrand traveled 20 hours for this.</h1>
        <p class="lede">He came from Oakland to teach a seminar for us in Saigon. It was his second day in Asia, ever. When class was over I got him against the wall and asked how his brain works.</p>
        <div class="meta"><span>Saigon</span><time datetime="2025-01-11">{day("2025-01-11", True)}</time><span>8 min</span></div>
        <div class="btns"><button class="btn primary" type="button" data-plays="interview">Play the interview</button><a class="btn" href="#first-take">The first take</a></div>
      </div>
    </section>

{chapters(MOMENTS, "The best business advice I could tell anybody is culture over anything.", "Michael, on opening a gym", 359)}

    <section class="half flip t-blue latest talk" id="first-take" aria-labelledby="h-ft">
      <div>
        <h2 id="h-ft">The first take missed half of him.</h2>
        <p>The camera was mostly pointing at me, so we did it all again. But he’d already said two things I wasn’t going to throw away.</p>
        <p>One is about crossing the street here. Anyone who has tried it will understand.</p>
        <div class="meta"><span>22 sec</span></div>
        <div class="btns"><button class="btn primary" type="button" data-plays="street">Play it</button></div>
      </div>
      {box("street", STREET, "(max-width: 800px) 100vw, 53vw", "Play: Michael Hillebrand on crossing the street in Saigon")}
    </section>

    <section class="half t-mist latest talk" id="bigger-pizza" aria-labelledby="h-pz">
      {box("pizza", PIZZA, "(max-width: 800px) 100vw, 53vw", "Play: Michael Hillebrand on making the pizza bigger")}
      <div>
        <h2 id="h-pz">Make the pizza bigger.</h2>
        <p>The other is why gyms should train together. Saigon’s small gyms already do. That’s what makes the place special.</p>
        <div class="meta"><span>24 sec</span></div>
        <div class="btns"><button class="btn primary" type="button" data-plays="pizza">Play it</button></div>
      </div>
    </section>

{about("Who he is", ["Michael Hillebrand founded 10th Planet Oakland and leads the 10th Planet Savages team. It’s no-gi jiu-jitsu, in the system Eddie Bravo started.",
  "He got his black belt from Denny Prokopos, the first person Bravo ever gave one to. His gym says he has produced world champions at every belt level and coached at the Craig Jones Invitational.",
  "He taught in Saigon with his student Damon Nguyen. The city got its own 10th Planet gym after that. If you want the long version, he’s also on <a href=\"/vietnam-grappling-podcast/?ep=52\">episode 52 of my podcast</a>, for 80 minutes. More from the mat: <a href=\"/techniques/#seminars\">whole seminars you can watch here</a>."],
  [("Gym", "10th Planet Oakland, California"), ("Rank", "Third-degree black belt"), ("Black belt from", "Denny Prokopos"), ("Team", "10th Planet Savages"), ("Before that", "Fire academy")])}

{answers(QA)}

{others("michael-hillebrand")}

{sources([("Michael Hillebrand’s seminar in Vietnam (10th Planet Oakland)", "https://www.10thplanetoakland.com/michael-hillebrand-vietnam-seminar-10th-planet-saigon/"),
  ("His rank and record as a coach (10th Planet Oakland)", "https://www.10thplanetoakland.com/faqs/"), ("10th Planet Oakland (10th Planet Jiu Jitsu)", "https://www.10thplanetjj.com/locations/oakland/"), ("10th Planet Saigon", "https://10thplanetsaigon.com/en")])}

{CTA}'''
guest = {"@type": "Person", **G, "name": "Michael Hillebrand", "jobTitle": "Founder and head coach, 10th Planet Oakland", "description": "Third-degree jiu-jitsu black belt, founder and head coach of 10th Planet Oakland.",
         "worksFor": {"@type": "SportsActivityLocation", "name": "10th Planet Oakland", "url": "https://www.10thplanetoakland.com/"}, "sameAs": ["https://www.youtube.com/@HillebrandJiuJitsu"]}
render("interviews/michael-hillebrand/index.html", U, TITLE, DESC, "article", f"{SITE}/assets/og/michael-hillebrand.jpg", "Zac Crush holding the microphone for Michael Hillebrand in Saigon",
       nodes(U, TITLE, DESC, "Michael Hillebrand", guest, QA, [video(U, "interview", MAIN, G, MOMENTS), video(U, "street", STREET, G), video(U, "pizza", PIZZA, G)], "2026-12-23"), main, own_script("interview"), "a-blue")

# ---------- Mirko Horn: Christmas Day 2026 at Ocean Club ----------
U = HUB + "mirko-horn/"; G = {"@id": U + "#mirko-horn"}
TALK = dict(src="/assets/video/mirko-horn.mp4", captions="/assets/video/mirko-horn.vtt", thumb="/assets/video/mirko-horn.jpg", secs=170, pic="iv-mirko", title="Mirko Horn at Ocean Club on Christmas Day, with Zac Crush",
            desc="After a day of wrestling at Jiu-Jitsu Ocean Club in Lâm Đồng, Mirko Horn tells Zac Crush what he saw in the kids there, and what comes next for pool jitsu.", date="2026-12-25", up="2026-12-26")
MOMENTS = [(0, "A gym in the mountains, called Ocean Club"), (24, "“Raw potential”"), (42, "Why this is the place to be"), (62, "What he saw in the takedown games"), (96, "The tough match at the end"), (120, "The future of pool jitsu")]
QA = [("Who is Mirko Horn?", "A German grappler and MMA fighter, and my best friend. He started MMA at 34, and he was the guest on episode 7 of the Vietnam Grappling Podcast.", None),
      ("What did he think of Ocean Club?", "That everybody there is highly motivated, with raw potential. If you live west of Đà Lạt and don’t want to drive an hour and a half to train, he says, this is the place to be.", 24),
      ("What did he see in the kids?", "About 90 percent play and 10 percent discipline, with a bit more discipline in the older ones. They had fun, and they were laughing.", 74),
      ("What is pool jitsu?", "Jiu-jitsu in a swimming pool. Mirko invented it. Asked about its future, he said the possibilities are infinite, and that he’s lost in the sauce.", 125),
      ("When was this filmed?", "On Christmas Day, December 25, 2026, at Jiu-Jitsu Ocean Club in Tân Hà, Lâm Đồng, right after the wrestling games.", None)]
TITLE = "Mirko Horn Interview, Christmas 2026 | Zac Crush"
DESC = "Mirko Horn sits down with Zac Crush on Christmas Day at Jiu-Jitsu Ocean Club in Lâm Đồng, Vietnam: the kids, the takedown games and the future of pool jitsu."
main = f'''    <section class="half t-deep latest talk" aria-labelledby="h-iv">
      {box("interview", TALK, "(max-width: 800px) 100vw, 53vw", "Play the interview with Mirko Horn", "eager")}
      <div>
        {nav("Mirko Horn")}
        <h1 id="h-iv">Mirko Horn is lost in the sauce.</h1>
        <p class="lede">It was Christmas Day at Ocean Club. We’d just finished wrestling with the whole class. I got my best friend into a folding chair and asked him what he saw, and then the question everybody keeps asking: what is the future of pool jitsu?</p>
        <div class="meta"><span>Tân Hà, Lâm Đồng</span><time datetime="2026-12-25">{day("2026-12-25", True)}</time><span>3 min</span></div>
        <div class="btns"><button class="btn primary" type="button" data-plays="interview">Play the interview</button><a class="btn" href="/gyms/vietnam/ocean-club/#buoi-tap">See that day’s practice</a></div>
      </div>
    </section>

{chapters(MOMENTS, "It’s just play. They had fun. They were laughing.", "Mirko, on the kids at Ocean Club", 87)}

{about("Who he is", ["Mirko is a German grappler who started MMA at 34. He was one of the first guests on my podcast, back when it was called The Saigon Saga. <a href=\"/vietnam-grappling-podcast/?ep=7\">Episode 7</a> is where pool jitsu gets explained.",
  "On August 10, 2024, he fought at LION Championship 16 and lost to Nguyễn Vũ Phương Hoài. Six weeks later he went to Hoài’s gym to train with him. <a href=\"/gyms/vietnam/lien-phong/\">That’s on the Liên Phong page</a>.",
  "We’ve wrestled <a href=\"/malaysia/#matches\">in a shopping mall in Kuala Lumpur</a>, he sat in my corner <a href=\"/thailand/\">in Phuket</a>, and he fought twice in one day at <a href=\"/saigon-superfights/iii/\">Saigon Superfights III</a>."],
  [("From", "Germany"), ("Started MMA", "At 34"), ("Invented", "Pool jitsu"), ("On my podcast", "Episodes 7 and 10")])}

{answers(QA)}

{others("mirko-horn")}

{sources([("Hoài beats Mirko Horn at LION Championship 16 (Lao Động)", "https://news.laodong.vn/photo/hang-loat-don-siet-co-tai-mma-lion-championship-16-1378914.ldo"), ("Mirko on the Vietnam Grappling Podcast, episode 7 (YouTube)", "https://www.youtube.com/watch?v=QlCRkFi7GWc")])}

{CTA}'''
guest = {"@type": "Person", **G, "name": "Mirko Horn", "jobTitle": "Grappler and MMA fighter", "description": "German grappler and MMA fighter, and the inventor of pool jitsu.", "nationality": {"@type": "Country", "name": "Germany"}}
render("interviews/mirko-horn/index.html", U, TITLE, DESC, "article", f"{SITE}/assets/og/mirko-horn.jpg", "Zac Crush and Mirko Horn laughing in folding chairs at Jiu-Jitsu Ocean Club",
       nodes(U, TITLE, DESC, "Mirko Horn", guest, QA, [video(U, "interview", TALK, G, MOMENTS)], "2026-12-26"), main, own_script("interview"), "a-blue")

# ---------- Chris Kennedy ----------
U = HUB + "chris-kennedy/"; G = {"@id": U + "#chris-kennedy"}
MOMENTS = [(0, "Bringing the jungle team to his class"), (51, "Why he keeps it super simple"), (140, "Where most of his jiu-jitsu really came from"), (231, "Wrestling in New Jersey, then Utah"), (339, "What grappling in Cambodia needs"), (467, "My plan for the jungle team"), (541, "Why we need more tournaments")]
QA = [("Who is Chris Kennedy?", "A grappling and wrestling coach in Phnom Penh, Cambodia. He has been grappling for 25 years and coaching for about 15.", 51),
      ("How does he teach beginners?", "He shows a basic technique and lets people go. New students drill it until they have it. Everyone else adds their own flavor.", 95),
      ("Where did he learn most of his game?", "From experimenting. He puts 20 to 30 percent of it down to coaches and the rest to trying things on different partners.", 159),
      ("Where did he wrestle?", "In New Jersey, then in Utah, where he made it to the state tournament twice. At 18 he found a judo and jiu-jitsu school.", 231),
      ("What does Cambodian grappling need?", "More gyms and more teachers. His own had been open four weeks when we talked, and nine complete beginners had signed up.", 376),
      ("When was this filmed?", "November 14, 2026, on the mat in Phnom Penh, after the jungle team trained with him.", None)]
TITLE = "Chris Kennedy Interview, Phnom Penh | Zac Crush"
DESC = "Grappling and wrestling coach Chris Kennedy talks to Zac Crush in Phnom Penh: how he teaches beginners, why experimenting works and what Cambodia needs next."
main = f'''    <section class="half t-deep latest talk" aria-labelledby="h-iv">
      {box("interview", LATEST, "(max-width: 800px) 100vw, 53vw", "Play the interview with Chris Kennedy", "eager")}
      <div>
        {nav("Chris Kennedy")}
        <h1 id="h-iv">Chris Kennedy wants you to mess with it.</h1>
        <p class="lede">He shows you a move, then tells you to go and play with it. I brought my team down from Ratanakiri to train with him at The Kick Center in Phnom Penh. Afterwards we sat against the wall and I asked him why it works.</p>
        <div class="meta"><span>Phnom Penh</span><time datetime="{LATEST['date']}">{day(LATEST['date'], True)}</time><span>10 min</span></div>
        <div class="btns"><button class="btn primary" type="button" data-plays="interview">Play the interview</button><a class="btn" href="#the-lesson">The lesson</a></div>
      </div>
    </section>

{chapters(MOMENTS, LATEST["quote"], "Chris, on why more gyms will work", 406)}

    <section class="half flip t-blue latest talk" id="the-lesson" aria-labelledby="h-ls">
      <div>
        <h2 id="h-ls">First, he coached me.</h2>
        <p>Before the interview we rolled, and he kept stopping to make me better. How to turn my wrestling into submissions. Why I should have two moves ready for every position.</p>
        <p>The first one almost never works, he says. That’s what the second one is for.</p>
        <div class="meta"><span>6 min</span></div>
        <div class="btns"><button class="btn primary" type="button" data-plays="lesson">Play the lesson</button></div>
      </div>
      {box("lesson", LESSON, "(max-width: 800px) 100vw, 53vw", "Play the lesson with Chris Kennedy")}
    </section>

{about("Who he is", ["Chris was born in California and learned to wrestle in New Jersey, which he calls tough. He finished high school in Utah, made it to state twice, and found jiu-jitsu when he was 18.",
  "Now he teaches in Phnom Penh. Every class has somebody brand new in it, so he keeps the technique simple and gives everyone else room to experiment.",
  "And he’s selfless about it. He’ll stop a round to coach whoever is in front of him. That day it was me."],
  [("Teaches at", "The Kick Center, Sorya Center Point, Phnom Penh"), ("On the mat", "25 years"), ("Coaching", "About 15 years"), ("Wrestled in", "New Jersey and Utah")])}

{answers(QA)}

{others("chris-kennedy")}

{CTA}'''
guest = {"@type": "Person", **G, "name": "Chris Kennedy", "jobTitle": "Grappling and wrestling coach", "description": "Grappling and wrestling coach in Phnom Penh, Cambodia.", "workLocation": {"@type": "City", "name": "Phnom Penh"}}
render("interviews/chris-kennedy/index.html", U, TITLE, DESC, "article", f"{SITE}/assets/og/chris-kennedy.jpg", "Zac Crush and Chris Kennedy laughing on the mat in Phnom Penh",
       nodes(U, TITLE, DESC, "Chris Kennedy", guest, QA, [video(U, "interview", LATEST, G, MOMENTS), video(U, "lesson", LESSON, G)], "2026-12-23"), main, own_script("interview"), "a-blue")

# ---------- Jasper Paas ----------
U = HUB + "jasper-paas/"; G = {"@id": U + "#jasper-paas"}; YT = "XkybGAmyO38"
NAME = "Jasper Paas and Kiri’s rooftop jiu-jitsu gym, with Zac Crush"
VDESC = "Zac Crush visits Kiri Jiu Jitsu, a rooftop gym in Phnom Penh, Cambodia, and talks with its founder, Jasper Paas."
QA = [("Who is Jasper Paas?", "The founder and head coach of Kiri Jiu Jitsu in Phnom Penh, and vice-president of the Ju-Jitsu Federation of Cambodia.", None),
      ("What is Kiri Jiu Jitsu?", "A jiu-jitsu gym in Phnom Penh that Jasper opened in September 2020. It’s on a rooftop, with a huge Khmer face painted on the wall.", None),
      ("How did he get into jiu-jitsu?", "By watching Bas Rutten’s old fights too many times. He started in 2015, and his kickboxing classes soon lost him.", None),
      ("Does he coach Cambodia’s national team?", "Yes. In 2025 his team took 18 athletes to the Southeast Asian regional championship in Manila and came home with 29 medals.", None),
      ("How big are the nationals?", "The fourth edition, on March 7 and 8, 2026, drew a record 230 entries, up from 160 the year before.", None),
      ("Where can I meet him?", "At Cambodia’s jiu-jitsu nationals in early February 2027, and at Street Jiu Jitsu in Saigon on February 27, 2027. Zac will be at both.", None)]
TITLE = "Jasper Paas Interview, Kiri Jiu Jitsu | Zac Crush"
DESC = "Zac Crush meets Jasper Paas, founder of Kiri Jiu Jitsu, at his rooftop gym in Phnom Penh. He also helps run Cambodia’s jiu-jitsu federation and national championships."
main = f'''    <section class="page-hero ep-hero t-blue" aria-labelledby="h-iv">
      <div class="wrap">
        <div>
          {nav("Jasper Paas")}
          <h1 id="h-iv">Jasper Paas put a jiu-jitsu gym on a roof.</h1>
          <p class="lede">Kiri is on a rooftop in Phnom Penh, with a giant Khmer face painted on the wall. I called it the dopest rooftop gym in Asia, and I stand by it. This is the man who built it.</p>
          <div class="meta"><span>Phnom Penh</span><span>On YouTube since <time datetime="2026-03-06">{day("2026-03-06", True)}</time></span></div>
          <div class="btns"><a class="btn" href="https://www.youtube.com/watch?v={YT}" target="_blank" rel="noopener">Watch on YouTube</a></div>
        </div>
        <div class="screen" id="player" data-id="{YT}" data-start="0" data-title="{e_(NAME)}">
          <button class="facade" type="button" aria-label="Play: {e_(NAME)}">
            {pic("sch-jasper", "(max-width: 960px) 100vw, 52vw", "", "eager")}
            {PLAY}
          </button>
        </div>
      </div>
    </section>

{about("Who he is", ["Jasper blames Bas Rutten. He watched the man’s old fights so many times that in 2015 he tried a jiu-jitsu class himself. He was supposed to be doing kickboxing.",
  "Five years later he opened Kiri Jiu Jitsu in Phnom Penh. He also coaches Cambodia’s national team, and he’s vice-president of the federation that runs the sport.",
  "The video went up on March 6, 2026. The national championships started the next day, with a record 230 entries."],
  [("Gym", "Kiri Jiu Jitsu, Phnom Penh"), ("Opened", "September 2020"), ("Federation", "Vice-president, Ju-Jitsu Federation of Cambodia"), ("National team", "29 medals in Manila, 2025"), ("Training since", "2015")])}

    <section class="half t-deep" id="meet-him" aria-labelledby="h-meet">
      <div class="pic">{pic("medal", "(max-width: 800px) 100vw, 47vw")}</div>
      <div>
        <h2 id="h-meet">Come and meet him.</h2>
        <p class="lede">He’s running the nationals in Cambodia in early February. On February 27 he’s bringing Kiri to Street Jiu Jitsu in Saigon. I’ll be at both.</p>
        <div class="btns"><a class="btn primary" href="/schedule/">See the dates</a><a class="btn" href="/cambodia/">Zac Crush in Cambodia</a></div>
      </div>
    </section>

{answers(QA)}

{others("jasper-paas")}

{sources([("Meet the instructors (Kiri Jiu Jitsu)", "https://www.kiri-jiujitsu.com/instructors"), ("Record entries for the fourth national championship (Khmer Times)", "https://www.khmertimeskh.com/501855205/record-entries-give-a-fillip-to-upcoming-ju-jitsu-championship/"),
  ("The championship’s dates (Cambodianess)", "https://cambodianess.com/article/ju-jitsu-federation-to-host-4th-national-championship-in-march"), ("29 medals in Manila (Cambodianess)", "https://cambodianess.com/article/ju-jitsu-glory-cambodia-scores-29-medals-in-manila")])}

{CTA}'''
guest = {"@type": "Person", **G, "name": "Jasper Paas", "alternateName": "Jasper Martijn Paas", "jobTitle": ["Founder and head coach, Kiri Jiu Jitsu", "Vice-president, Ju-Jitsu Federation of Cambodia"], "description": "Founder of Kiri Jiu Jitsu in Phnom Penh and vice-president of the Ju-Jitsu Federation of Cambodia.",
         "worksFor": {"@type": "SportsActivityLocation", "name": "Kiri Jiu Jitsu", "url": "https://www.kiri-jiujitsu.com/"}}
vid = {"@type": "VideoObject", "@id": U + "#video", "name": NAME, "description": VDESC, "thumbnailUrl": f"https://i.ytimg.com/vi/{YT}/maxresdefault.jpg", "embedUrl": f"https://www.youtube.com/embed/{YT}", "url": f"https://www.youtube.com/watch?v={YT}",
       "uploadDate": "2026-03-06T00:00:00+07:00", "inLanguage": "en", "actor": [Z, G], "about": G, "author": Z}
render("interviews/jasper-paas/index.html", U, TITLE, DESC, "article", f"{SITE}/assets/og/jasper-paas.jpg", "Zac Crush and Jasper Paas on the rooftop mats at Kiri Jiu Jitsu",
       nodes(U, TITLE, DESC, "Jasper Paas", guest, QA, [vid], "2026-12-23"), main, YT_SCRIPT, "a-blue")

# ---------- Pato ----------
U = HUB + "pato/"; G = {"@id": U + "#pato"}; YT = "groo2eGH24I"
NAME = "Pato of Arkain Grappling at Gisdio’s Summer Gathering, with Zac Crush"
QA = [("Who is Pato?", "Patricio Reyes Vergara, a jiu-jitsu black belt from Chile. He’s head coach of Arkain Grappling in Ho Chi Minh City, which he started with wrestling coach Hiep Nguyen.", None),
      ("Where was this filmed?", "At Gisdio, a jiu-jitsu gym in Saigon, during its Summer Gathering for kids in 2024.", None),
      ("What do they talk about?", "The kids’ gathering, and how Saigon’s jiu-jitsu gyms work together.", None),
      ("Where can I train with him?", "At Arkain Grappling in District 7, Ho Chi Minh City. They teach jiu-jitsu in the gi, no-gi and wrestling.", None),
      ("Has Pato fought at Saigon Superfights?", "Yes. He was in the main event of Saigon Superfights IV on June 15, 2025. He could only win by omoplata, and Trần Triệu Vĩ held him off for eight minutes.", None),
      ("How did he get into jiu-jitsu?", "In Chile, where he was a bouncer at a heavy metal bar. He started with Japanese ju-jitsu and lived in Hong Kong before Vietnam.", None)]
TITLE = "Pato Interview, Arkain Grappling Saigon | Zac Crush"
DESC = "Zac Crush talks to Pato, head coach of Arkain Grappling, at Gisdio’s Summer Gathering in Saigon: kids’ jiu-jitsu and a city where the gyms work together."
main = f'''    <section class="page-hero ep-hero t-blue" aria-labelledby="h-iv">
      <div class="wrap">
        <div>
          {nav("Pato")}
          <h1 id="h-iv">Pato will take your leg home.</h1>
          <p class="lede">He’s head coach of Arkain Grappling, and people in Saigon are careful with their feet around him. I caught him at Gisdio’s Summer Gathering, surrounded by kids in gis.</p>
          <div class="meta"><span>Gisdio, Saigon</span><span>2024</span></div>
          <div class="btns"><a class="btn" href="https://www.youtube.com/watch?v={YT}" target="_blank" rel="noopener">Watch on YouTube</a></div>
        </div>
        <div class="screen" id="player" data-id="{YT}" data-start="0" data-title="{e_(NAME)}">
          <button class="facade" type="button" aria-label="Play: {e_(NAME)}">
            {pic("iv-pato", "(max-width: 960px) 100vw, 52vw", "", "eager")}
            {PLAY}
          </button>
        </div>
      </div>
    </section>

{about("Who he is", ["Patricio Reyes Vergara, but nobody calls him that. He’s from Chile, where he worked the door at a heavy metal bar and fell for jiu-jitsu. He came to Vietnam by way of Hong Kong.",
  "He started Arkain Grappling in District 7 with Hiep Nguyen, who teaches the wrestling. Pato teaches the part where you tap. You can watch <a href=\"/techniques/leg-locks/\">his whole leg lock seminar</a> here.",
  "He helped me get the first Saigon Superfights off the ground in 2024. Hiep has been on the show too: it’s <a href=\"/vietnam-grappling-podcast/?ep=9\">episode 9 of my podcast</a>."],
  [("Gym", "Arkain Grappling, District 7, Saigon"), ("Role", "Head coach and co-founder"), ("Rank", "Jiu-jitsu black belt"), ("From", "Chile"), ("Watch out for", "Leg locks")])}

    <section class="half t-deep" id="omoplata" aria-labelledby="h-om">
      <div class="pic">{pic("iv-pato-kids", "(max-width: 800px) 100vw, 47vw")}</div>
      <div>
        <h2 id="h-om">A year later, I made his life difficult.</h2>
        <p class="lede">June 15, 2025, the main event of Saigon Superfights IV. A black belt against a blue belt, eight minutes, and Pato could only win by omoplata. He said yes anyway.</p>
        <div class="btns"><a class="btn primary" href="/saigon-superfights/iv/">See what happened</a><a class="btn" href="/gyms/vietnam/">Where to train in Vietnam</a></div>
      </div>
    </section>

{answers(QA)}

{others("pato")}

{sources([("Patricio Reyes Vergara on the Grapple Asia Podcast, Ep. 35", "https://creators.spotify.com/pod/profile/bjjasia/"), ("Arkain Grappling Academy (Smoothcomp)", "https://smoothcomp.com/en/club/56314"), ("Arkain Grappling (Facebook)", "https://www.facebook.com/arkaingrappling/")])}

{CTA}'''
guest = {"@type": "Person", **G, "name": "Patricio Reyes Vergara", "alternateName": "Pato", "jobTitle": "Head coach and co-founder, Arkain Grappling", "description": "Jiu-jitsu black belt from Chile, head coach of Arkain Grappling in Ho Chi Minh City.",
         "worksFor": {"@type": "SportsActivityLocation", "name": "Arkain Grappling", "url": "https://www.facebook.com/arkaingrappling/"}}
render("interviews/pato/index.html", U, TITLE, DESC, "article", f"{SITE}/assets/og/pato.jpg", "Zac Crush holding the microphone for Pato at Gisdio in Saigon",
       nodes(U, TITLE, DESC, "Pato", guest, QA, [], "2026-12-23"), main, YT_SCRIPT, "a-blue")

# ---------- the hub ----------
def when(d):
    """2025-02-20 -> February 20, 2025. 2024-12 -> December 2024."""
    return "" if not d else f'<time datetime="{d}">{day(d, True) if len(d) == 10 else day(d + "-01").replace(" 1,", "")}</time>'
for g in GROUPS:
    g["talks"] = [t for t in g["talks"] if (ROOT / f"assets/video/talk-{t['key']}.mp4").exists()]   # a talk shows up once its video is there
    for t in g["talks"]:
        t["file"] = "talk-" + t["key"]; t["group"] = g["id"]; t.setdefault("place", g.get("place"))
        for ext in ("jpg",) + (("vtt",) if t.get("cc") else ()):
            if not (ROOT / f"assets/video/{t['file']}.{ext}").exists(): sys.exit(f"interviews: assets/video/{t['file']}.{ext} is missing")
GROUPS = [g for g in GROUPS if g["talks"]]
TALKS = [t for g in GROUPS for t in g["talks"]]
SIZES = {"three": "(max-width: 680px) 78vw, 33vw", "four": "(max-width: 680px) 78vw, (max-width: 1100px) 33vw, 25vw", "five": "(max-width: 680px) 78vw, (max-width: 1100px) 30vw, 20vw"}
def said(t, cols):
    cc = f' data-captions-src="/assets/video/{t["file"]}.vtt"' + (' data-cc-label="English (automatic)"' if t["cc"] == "auto" else " data-cc") if t.get("cc") else ""
    where = " in " + t["place"] if t["place"] else ""
    facts = "".join(f"<span>{x}</span>" if not x.startswith("<") else x for x in [when(t["date"]), t["place"] if cols == "mixed" or t["group"] == "on-the-road" else "", tc(t["secs"])] if x)
    return f'''        <li id="{t['key']}"><button type="button" data-src="/assets/video/{t['file']}.mp4"{cc} data-{"tall" if t.get("tall") else "wide"} data-title="{e_(t['name'])} and Zac Crush{where}"><span class="pic">{pic(t["file"], SIZES[cols], alt="")}{PLAY}</span><b{" lang=vi" if t.get("vi") else ""}>{e_(t['name'])}</b><span class="belt">{e_(t['role'])}</span><span class="line">{e_(t['line'])}</span><span class="when">{facts}</span></button></li>'''
def group(k, g): return f'''    <section class="fresh{" t-mist" if k % 2 else ""}" id="{g['id']}" aria-labelledby="h-{g['id']}">
      <div class="wrap">
        <div class="head-row">
          <h2 id="h-{g['id']}">{g['h']}</h2>
          <p>{g['p']}</p>
        </div>
      </div>
      <ul class="reels {g['cols']} sq" tabindex="0" aria-label="Interviews: {e_(g['h'])}">
{nl.join(said(t, g["cols"]) for t in g["talks"])}
      </ul>
    </section>'''
LIEN = f'''    <section class="half t-deep" id="lien-phong" aria-labelledby="h-lien">
      <div class="pic">{pic("lp-hero", "(max-width: 800px) 100vw, 47vw")}</div>
      <div>
        <h2 id="h-lien">Twelve in one night</h2>
        <p class="lede">September 27, 2024, the last Friday of my month at Liên Phong in Saigon. I talked to everybody I could catch. Three of them were champions by Christmas.</p>
        <div class="btns"><a class="btn primary" href="/gyms/vietnam/lien-phong/">Watch the Liên Phong interviews</a></div>
      </div>
    </section>'''
WORDS = {5: "Five", 6: "Six", 7: "Seven", 8: "Eight", 9: "Nine", 10: "Ten"}
TITLE = "Face to Face | Interviews by Zac Crush"
DESC = f"{len(PEOPLE) + len(TALKS)} interviews by Zac Crush: fighters, coaches, promoters and first-timers in Vietnam, Cambodia, Malaysia and Thailand. Every one plays here, with who, where and when."
order = [group(k, g) for k, g in enumerate(GROUPS)]
order.insert(next((k for k, g in enumerate(GROUPS) if g["id"] == "womens-open-mat"), len(order)), LIEN)
main = f'''    <section class="page-hero hero-pic t-blue" aria-labelledby="h-ff">
      <div class="wrap">
        <div>
          <h1 id="h-ff">Face to Face</h1>
          <p class="lede">No studio. Just me, a mic and somebody worth listening to. Ringside, on a rooftop, or up against a gym wall while we’re both still sweating.</p>
          <div class="btns"><a class="btn primary" href="#people">Meet them</a><a class="btn" href="#on-the-road">The quick ones</a></div>
        </div>
        {pic("iv-street", "(max-width: 960px) 100vw, 50vw", "", "eager")}
      </div>
    </section>

    <section class="more-people" id="people" aria-labelledby="h-people">
      <div class="wrap head-row"><h2 id="h-people">The long hellos</h2><p>{WORDS[len(PEOPLE)]} people with a page of their own. Tap a face.</p></div>
      <ul class="wall three">
{nl.join(tile(p) for p in PEOPLE)}
        <li><a class="who you" href="/book/"><span class="pic"><b>You?</b></span><h3 class="nametape">Your name here</h3><p>Got something to say? I’ll bring the mic.</p></a></li>
      </ul>
    </section>

{(nl + nl).join(order)}

    <section class="half flip t-blue" id="bloopers" aria-labelledby="h-oops">
      <div>
        <h2 id="h-oops">And then there are these.</h2>
        <p class="lede">Forgotten words, free drinks, a gym dog and a pair of flip-flops that didn’t make it.</p>
        <div class="btns"><a class="btn primary" href="/bloopers/">Watch the bloopers</a></div>
      </div>
      <div class="pic">{pic("bl-hero", "(max-width: 800px) 100vw, 47vw")}</div>
    </section>

    <section class="half t-deep" id="longer" aria-labelledby="h-long">
      <div class="pic wide">{pic("host", "(max-width: 800px) 100vw, 47vw")}</div>
      <div>
        <h2 id="h-long">Got an hour?</h2>
        <p class="lede">These are the short ones. The long conversations are on my two shows: 13 episodes of GMA Beyond The Fight and 54 of the Vietnam Grappling Podcast.</p>
        <div class="btns"><a class="btn" href="/beyond-the-fight/">GMA Beyond The Fight</a><a class="btn" href="/vietnam-grappling-podcast/">Vietnam Grappling Podcast</a></div>
      </div>
    </section>

    <section aria-label="Sponsor the interviews">
      <div class="wrap"><div class="site-cta top"><p>Want your business on these interviews, or on a fight night?</p><div class="btns"><a class="btn primary" href="/sponsor/">Sponsor me</a></div></div></div>
    </section>

{CTA}
{BOX}'''
UP = "2026-12-24"
def talk_video(t):
    n = {"@type": "VideoObject", "@id": f"{HUB}#{t['key']}-video", "name": f"{t['name']}, interviewed by Zac Crush" + (f" in {t['place']}" if t["place"] else ""), "description": t["desc"], "thumbnailUrl": f"{SITE}/assets/video/{t['file']}.jpg", "contentUrl": f"{SITE}/assets/video/{t['file']}.mp4",
         "url": f"{HUB}#{t['key']}", "uploadDate": UP + "T00:00:00+07:00", "duration": iso(t["secs"]), "author": Z, "actor": [Z, {"@type": "Person", "name": t["name"]}] if t["key"] not in ("first-timer", "anna-and-sam") else Z}
    if t["date"]: n["dateCreated"] = t["date"]
    if t["place"]: n["contentLocation"] = {"@type": "Place", "name": t["place"]}
    return n
vids = [talk_video(t) for t in TALKS]
page = {"@type": "CollectionPage", "@id": HUB + "#page", "url": HUB, "name": TITLE, "description": DESC, "inLanguage": "en", "isPartOf": {"@id": website["@id"]}, "author": Z, "about": Z, "breadcrumb": {"@id": HUB + "#breadcrumb"}, "datePublished": "2026-12-23", "dateModified": UP, "mainEntity": {"@id": HUB + "#list"}, "video": [{"@id": v["@id"]} for v in vids]}
rows = [(p["name"], SITE + p["url"]) for p in PEOPLE] + [(t["name"], f"{HUB}#{t['key']}") for t in TALKS]
lst = {"@type": "ItemList", "@id": HUB + "#list", "name": "Face to Face, interviews by Zac Crush", "numberOfItems": len(rows), "itemListElement": [{"@type": "ListItem", "position": k, "name": n, "url": u} for k, (n, u) in enumerate(rows, 1)]}
render("interviews/index.html", HUB, TITLE, DESC, "website", f"{SITE}/assets/og/face-to-face.jpg", "Zac Crush and Johnny Tri Nguyen laughing under blue stage lights", [person, website, page, lst, *vids, *press, crumbs([("Zac Crush", SITE + "/"), ("Interviews", HUB)])], main, REELS, "a-blue")
print("built Face to Face:", len(PEOPLE), "people with a page,", len(TALKS), "short talks")
