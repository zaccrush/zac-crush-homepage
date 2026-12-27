"""Builds SBG Borneo's page (/gyms/malaysia/sbg-borneo/) and the pages for two people there: Doreen Wong and Swee, both in Face to Face (/interviews/doreen-wong/, /interviews/swee/).

Zac, December 27, 2026: an SBG Borneo team page, "use the podcasts and interviews", "Make Swee page first, he has a lot of funny content", and for Doreen "her own page. like a coaches page but also an events organizer and key figure in Kuching".
- Who is on it: coaches the gym presents on its own site, and adults who sat down with Zac on camera. No list of students, no children's names, nobody's surname, job or private life beyond what they chose to say on the show.
  Anyone else over 18 who wants to be on it can write to Zac (the block at the end), and then gets a page the same way.
- The two talks were filmed at Aeon Mall, Kuching, on December 1, 2024. Swee's film leaves out the first minute (it's about somebody else) and silences one swear word. Captions come from speech recognition, corrected by hand where it matters.
- 2024's list is from the gym's own "SBG Borneo 2024 In Review" (YouTube GyCYMKgEHIE). It isn't embedded, because it names teenagers. The 2026 events are from the Sarawak Tribune and the What About Kuching programme (which prints a phone number: leave it out).
- Accounts: the gym's own, from its website and its YouTube channel, and the Hornbill club's Instagram, which is a co-author of Zac's own podcast post (instagram.com/p/DDtRN6IvnqA). Doreen's personal ones go in when Zac sends them and she's fine with it.
"""
from urllib.parse import quote_plus
from cinema import BOX, JS as REELS
from interviews import HUB, about, answers, box, chapters, nav, nodes, others, sources, tile, ts, video
from johnny_player import own_script
from malaysia import TANK
from people import PEOPLE
from shell import CTA, PLAY, SITE, Z, crumbs, day, e_, faq, person, pic, press, render, tc, website
nl = "\n"; UP = "2026-12-27"; DAY = "2024-12-01"; GYM_URL = f"{SITE}/gyms/malaysia/sbg-borneo/"; POD = "/vietnam-grappling-podcast/borneo/"
film = lambda f, secs, p, title, desc: dict(src=f"/assets/video/{f}.mp4", captions=f"/assets/video/{f}.vtt", thumb=f"/assets/video/{f}.jpg", secs=secs, pic=p, title=title, desc=desc, date=DAY, up=UP)
REVIEW = ("SBG Borneo 2024 In Review (YouTube)", "https://www.youtube.com/watch?v=GyCYMKgEHIE")
STORY = ("SBG Borneo’s coaches (sbgborneo.com)", "https://sbgborneo.com/our-story/")
RENTAP = ("Submission Grappling 2.0 at Rentap Fighting Championship 7 (Sarawak Tribune)", "https://www.sarawaktribune.com/submission-grappling-2-0-returns-at-rentap-fighting-championship-7/")
RENTAP_MY = ("The teams at Rentap Fighting Championship 7 (Utusan Borneo, in Malay)", "https://www.utusanborneo.com.my/2026/01/22/submission-grappling-dipertanding-buat-kali-kedua-pada-rentap-fighting-championship")
WAK = ("What About Kuching 2026 programme (PDF)", "https://wakfestival.com/wp-content/uploads/2026/08/WAK2026-Calendar-Programme-190826.pdf")
EP47 = ("Vietnam Grappling Podcast, episode 47 (YouTube)", "https://www.youtube.com/watch?v=n6JFvvz1-ZY")
FOLLOW = [("Instagram", "@sbgborneo", "https://www.instagram.com/sbgborneo"), ("Instagram", "@hornbillgrapplingbjj", "https://www.instagram.com/hornbillgrapplingbjj/"), ("Facebook", "SBG Borneo", "https://www.facebook.com/sbgborneo/"), ("YouTube", "@sbg-borneo", "https://www.youtube.com/@sbg-borneo"), ("Website", "sbgborneo.com", "https://sbgborneo.com/")]
def follow(h, p): return f'''    <section class="kh-follow vg-follow t-deep" id="follow" aria-labelledby="h-follow">
      <div class="wrap">
        <h2 id="h-follow">{e_(h)}</h2>
        <p>{e_(p)}</p>
        <ul class="by-five">
{nl.join(f'          <li><a href="{u}" target="_blank" rel="noopener"><span class="net">{n}</span><b>{e_(w)}</b></a></li>' for n, w, u in FOLLOW)}
        </ul>
      </div>
    </section>'''
def years(rows): return '        <ol class="yearlist">\n' + nl.join(f'          <li><time datetime="{d}">{e_(w)}</time><div><h3>{e_(h)}</h3><p>{p}</p></div></li>' for d, w, h, p in rows) + "\n        </ol>"

# ---------- Swee ----------
U = HUB + "swee/"; G = {"@id": U + "#swee"}
TALK = film("swee", 798, "iv-swee", "Swee of SBG Borneo, Face to Face with Zac Crush", "In a shopping mall in Kuching, Swee tells Zac Crush how a fishmonger who only did squats found jiu-jitsu, lost his first tournament by having too much fun, and started thinking about superfights.")
ROUND = dict(src="/assets/video/swee-vs-zac.mp4", captions="", thumb="/assets/video/swee-vs-zac.jpg", secs=50, pic="sw-round", title="Swee against Zac Crush in the shark tank at SBG Borneo", desc="Swee snaps Zac Crush down into a front headlock and finishes him, with live commentary by the gym. SBG Borneo, Kuching, November 30, 2024.", date="2024-11-30", up=UP)
MOMENTS = [(0, "He just wanted to hang out"), (18, "“I look Southeast Asian, right?”"), (51, "The first ten minutes: you’re strong"), (91, "No friends, and then all of them"), (151, "When it stopped being about him"), (255, "Kids do it. You could be 60"), (356, "His first tournament"), (488, "Superfights in the mall"), (586, "He doesn’t like being on camera"), (681, "His old takedown defense"), (717, "“Should I be on camera more often?”"), (769, "The fish shop and the car")]
FUNNY = [("Everybody told him he was strong.", "He thought about it, and it made sense. He went to the gym all the time, and all he did was squats.", 56),
         ("He passed the same guard about 20 times.", "Three months in, first tournament. He’d open the guard, pass it, enjoy it, and go back so he could do it again. He never stopped to score. His coach asked what he was doing. Swee didn’t know either. He lost in extra time and had a great day.", 374),
         ("He had a plan for takedowns.", "If the other guy shoots, jump out of the way. That was the whole plan. Then he came to my seminar.", 684),
         ("He sold fish.", "He also had a really nice Toyota 86. It smelled of salmon.", 772),
         ("He doesn’t like being on camera.", "He told me that on camera, about ten minutes in. Then he asked if he should do it more often. Yes, Swee.", 592),
         ("He had no friends, and then he had a lot.", "He went to work and he went home. Then he tried jiu-jitsu, and people started inviting him to things.", 91)]
QA = [("Who is Swee?", "A grappler at SBG Borneo in Kuching, Malaysia. He started jiu-jitsu in Melbourne, moved back home, and has done Level 1 of SBG’s coach training. He was also a guest on episode 47 of my podcast.", None),
      ("How did he start jiu-jitsu?", "Somebody asked him along because she thought he already did Muay Thai. He didn’t. He went anyway, because what could go wrong?", 18),
      ("How did his first competition go?", "He was a white belt with three months of training. He passed the guard about 20 times, kept giving it back because it was fun, and lost in extra time.", 356),
      ("What did he want for Kuching?", "Matches at home. In 2024 there were none in the state, he said, so somebody had to go first. In January 2026 the Hornbill Grappling club put on 14 of them in a shopping mall.", 488),
      ("Did he really beat Zac?", "Yes. It’s on this page, with commentary.", None),
      ("When was this filmed?", "On December 1, 2024, at Aeon Mall in Kuching, the day after my wrestling seminar at SBG Borneo.", None)]
TITLE = "Swee of SBG Borneo: The Funny Interview | Zac Crush"
DESC = "Swee sold fish, did a lot of squats and lost his first jiu-jitsu tournament by having too much fun. Zac Crush talks to him at a mall in Kuching, Borneo. Watch it here."
main = f'''    <section class="half t-deep latest talk" aria-labelledby="h-iv">
      {box("interview", TALK, "(max-width: 800px) 100vw, 53vw", "Play the interview with Swee", "eager")}
      <div>
        {nav("Swee")}
        <h1 id="h-iv">Swee will overshare another day.</h1>
        <p class="lede">He told me he doesn’t like being on camera. Then he talked for 13 minutes in a shopping mall in Borneo, and I didn’t want him to stop.</p>
        <div class="meta"><span>Kuching</span><time datetime="{DAY}">{day(DAY, True)}</time><span>13 min</span></div>
        <div class="btns"><button class="btn primary" type="button" data-plays="interview">Play the interview</button><a class="btn" href="#his-round">Watch him beat me</a></div>
      </div>
    </section>

{chapters(MOMENTS, "My car stinks of fish.", "Swee, on life before jiu-jitsu", 777)}

    <section class="t-mist" id="true-stories" aria-labelledby="h-true">
      <div class="wrap">
        <div class="head-row"><h2 id="h-true">Six true things about Swee</h2><p>I didn’t make any of this up. He told me. Tap a time and he’ll tell you too.</p></div>
        <div class="answers">
{nl.join(f'          <div><h3>{e_(h)}</h3><p>{e_(p)} {ts(t)}</p></div>' for h, p, t in FUNNY)}
        </div>
      </div>
    </section>

    <section class="half flip t-red latest talk pair" id="his-round" aria-labelledby="h-rd">
      <div>
        <h2 id="h-rd">Then there’s this.</h2>
        <p>I’d just finished teaching everyone the front headlock. So Swee put me in it.</p>
        <p>The gym did live commentary. He’d just come back from Spain, so they introduced him as “our Spanish-Chinese guy”.</p>
        <div class="meta"><span>SBG Borneo</span><time datetime="2024-11-30">{day("2024-11-30", True)}</time><span>50 sec</span></div>
        <div class="btns"><button class="btn primary" type="button" data-plays="round">Play it with sound</button><a class="btn" href="/malaysia/#commentary">All seven rounds</a></div>
      </div>
      {box("round", ROUND, "(max-width: 800px) 100vw, 58vw", "Play: Swee against Zac Crush")}
    </section>

{about("What he wants to build", ["He talks about the wrong turns, and he’s glad he made them, because they brought him to that mat. Now he wants other people to find it.",
  "At SBG Borneo that’s everybody. Muslims, Christians, Buddhists, several languages, one mat. He knows how rare that is.",
  "We stood in that mall and planned superfights: one mat, ten matches, an hour. In January 2026 the Hornbill Grappling club ran 14 submission grappling matches at another mall, and SBG Borneo was one of the teams. <a href=\"/interviews/doreen-wong/#events\">See what they’ve put on</a>."],
  [("Trains at", "SBG Borneo, Kuching"), ("Started in", "Melbourne"), ("Before that", "Squats, and a fish shop"), ("First tournament", "Three months in"), ("Also", "Took the photos on my Malaysia page")])}

{answers(QA)}

{others("swee", ("doreen-wong",))}

{sources([EP47, STORY, RENTAP, RENTAP_MY])}

{CTA}'''
guest = {"@type": "Person", **G, "name": "Swee", "description": "Grappler at SBG Borneo in Kuching, Malaysia, and a guest on the Vietnam Grappling Podcast.", "affiliation": {"@id": GYM_URL + "#gym"}}
render("interviews/swee/index.html", U, TITLE, DESC, "article", f"{SITE}/assets/og/swee.jpg", "Swee and Zac Crush shaking hands on the mats at Aeon Mall in Kuching",
       nodes(U, TITLE, DESC, "Swee", guest, QA, [video(U, "interview", TALK, G, MOMENTS), video(U, "his-round", ROUND, G)], UP), main, own_script("interview"), "a-red")

# ---------- Doreen Wong ----------
U = HUB + "doreen-wong/"; G = {"@id": U + "#doreen-wong"}
TALK = film("doreen-wong", 608, "iv-doreen", "Doreen Wong of SBG Borneo, Face to Face with Zac Crush", "Coach and organizer Doreen Wong tells Zac Crush why she made him wrestle ten people in a row at a mall in Kuching, how she found him, and what it takes to bring jiu-jitsu to Sarawak.")
MOMENTS = [(0, "What she made me do"), (38, "Why: money for the club"), (116, "How she found me"), (175, "Superfights instead of open mats"), (230, "Why a club beats a good idea"), (271, "The mission, in one sentence"), (356, "What the seminar gave them"), (442, "Everybody has to show me"), (470, "You can feel faster than you can see"), (539, "Never tried it? Listen to this")]
EVENTS = [("2024-05", "May 2024", "On television", "TV Sarawak came to the gym for a story on jiu-jitsu as a sport for women."),
          ("2024-06", "June 2024", "A team on the plane", "SBG Borneo flew to Kuala Lumpur to compete, with the Sarawak flag. That’s where Doreen saw me."),
          ("2024-07-28", "July 2024", "A tournament at home", "An in-house tournament with the Hornbill Grappling club."),
          ("2024-08", "August 2024", "Jiu-jitsu goes to university", "A demonstration at i-CATS University, and a first class for a local company’s staff."),
          ("2024-10", "October 2024", "What About Kuching", "A free introduction to jiu-jitsu at The Marian for the city’s arts festival, and a kids’ demonstration at Aeon Mall."),
          ("2024-11-30", "November 2024", "Me", 'My wrestling seminar at SBG Borneo. <a href="/malaysia/">The whole weekend is here</a>.'),
          ("2024-12-01", "December 2024", "Ten rounds at the mall", 'An open mat at Aeon Mall, to raise money. <a href="/malaysia/#aeon-mall">Watch all ten</a>.'),
          ("2026-01-18", "January 2026", "Fourteen matches at Rentap", "The club ran the submission grappling at Rentap Fighting Championship 7, at Summer Mall in Samarahan: 27 athletes, seven of them women."),
          ("2026-10", "October 2026", "For women, by women", "Two free self-defense workshops at SBG Borneo for What About Kuching. Doreen is the name on the programme.")]
QA = [("Who is Doreen Wong?", "A coach at SBG Borneo in Kuching, Malaysia, and one of the people who put on jiu-jitsu events there. She has a black belt in Kyokushin karate and more than 25 years in martial arts.", None),
      ("Where did she learn?", "First from her dad, at home in Kuching. Then in San Francisco, where she trained boxing, Muay Thai and jiu-jitsu.", None),
      ("What is Hornbill Grappling?", "A club that brings jiu-jitsu and grappling to Sarawak. Anybody can join, whichever gym they come from, and a lot of what it does is free.", 271),
      ("Why did she bring Zac Crush to Borneo?", "She was in Kuala Lumpur in June 2024, saw me compete at ADCC Malaysia, looked up the podcast and decided we wanted the same thing.", 116),
      ("What does she tell beginners?", "Step out of your comfort zone and try it once. You might like it, you might not.", 539),
      ("Where can I train with her?", "At SBG Borneo, in The Laksamana Commercial Suites in Kuching. There are classes for kids, women and adults, and the first one is free.", None)]
TITLE = "Doreen Wong: SBG Borneo Coach & Organizer, Kuching | Zac Crush"
DESC = "Doreen Wong coaches at SBG Borneo and puts jiu-jitsu on the map in Kuching: seminars, tournaments, women’s self-defense. Zac Crush interviews the boss, ten rounds later."
main = f'''    <section class="half t-red latest talk boss" aria-labelledby="h-iv">
      {box("interview", TALK, "(max-width: 800px) 100vw, 53vw", "Play the interview with Doreen Wong", "eager")}
      <div>
        {nav("Doreen Wong")}
        <h1 id="h-iv">Doreen Wong is the boss.</h1>
        <p class="lede">She coaches. She organizes. She decided I should come to Borneo, so I came to Borneo. Then she sold tickets to wrestle me.</p>
        <div class="meta"><span>Kuching</span><time datetime="{DAY}">{day(DAY, True)}</time><span>10 min</span></div>
        <div class="btns"><button class="btn primary" type="button" data-plays="interview">Play the interview</button><a class="btn" href="#events">What she’s put on</a></div>
      </div>
    </section>

{chapters(MOMENTS, "You might like it, you might not like it, but try.", "Doreen, to anyone who has never trained", 566)}

    <section class="flush" id="the-round" aria-labelledby="h-laugh" style="padding-bottom:0">
      <div class="wrap head-row">
        <h2 id="h-laugh">This is her job, and she loves it.</h2>
        <p>That’s me somewhere under there. She got me the second time, and the whole gym shouted her name. It’s how my film <a class="lnk" href="/films/#the-coach">The Coach</a> ends.</p>
      </div>
      <div class="air">
        <figure class="lead">{pic("dw-laugh", "100vw")}<figcaption>Coach Doreen, at work</figcaption></figure>
      </div>
    </section>

    <section class="half t-deep" id="ten-in-a-row" aria-labelledby="h-ten">
      <div class="pic">{pic("my-mall", "(max-width: 800px) 100vw, 47vw")}</div>
      <div>
        <h2 id="h-ten">Ten in a row. Her idea.</h2>
        <p class="lede">Two dollars bought anyone a try at taking me down. The prizes were earphones and things worth a few hundred.</p>
        <p>Ten people lined up. The clever ones waited until the end, when I was dying. It was all to raise money for the Hornbill Grappling club, and by her count nobody got me.</p>
        <div class="btns"><a class="btn primary" href="/malaysia/#aeon-mall">Watch all ten rounds</a><button class="btn" type="button" data-t="0">Hear her explain herself</button></div>
      </div>
    </section>

    <section id="events" aria-labelledby="h-ev">
      <div class="wrap">
        <div class="head-row"><h2 id="h-ev">What a small city can do</h2><p>Some of it with SBG Borneo, some with the Hornbill Grappling club she raises money for. This is what Kuching gets when Doreen is around.</p></div>
{years(EVENTS)}
      </div>
    </section>

    <section class="half flip t-red" id="after" aria-labelledby="h-af">
      <div>
        <h2 id="h-af">And then she high-fives you.</h2>
        <p class="lede">It was my first time in Borneo. By Sunday it felt like my home in Malaysia. That’s Doreen and Coach Eric. That’s what they do.</p>
        <div class="btns"><a class="btn primary" href="/gyms/malaysia/sbg-borneo/">Meet the gym</a><a class="btn" href="/malaysia/">Three days in Kuching</a></div>
      </div>
      <div class="pic">{pic("dw-clap", "(max-width: 800px) 100vw, 47vw")}</div>
    </section>

{about("Who she is", ["Doreen grew up in Kuching when there was hardly anywhere to learn a martial art, so her dad taught her. In her twenties she moved to San Francisco and tried everything: boxing, Muay Thai, jiu-jitsu.",
  "Now she’s back home, coaching at the kind of place she never had. SBG Borneo has classes for kids, for women and for everyone else. Women’s self-defense is the part closest to her heart.",
  "Her motto is on the gym’s site: “We are stronger together when we learn from each other.”"],
  [("Coaches at", "SBG Borneo, Kuching"), ("Black belt", "Kyokushin karate"), ("In martial arts", "More than 25 years"), ("Also trained", "Boxing, Muay Thai and jiu-jitsu"), ("Certified", "SBG Coach Training Level 1, first aid and CPR"), ("Cares most about", "Women’s self-defense")])}

{follow("Follow what she’s building", "The gym and the Hornbill Grappling club. That’s where the next event shows up first.")}

{answers(QA)}

{others("doreen-wong", ("swee",))}

{sources([STORY, REVIEW, RENTAP, WAK])}

{CTA}'''
guest = {"@type": "Person", **G, "name": "Doreen Wong", "jobTitle": "Coach, SBG Borneo", "description": "Jiu-jitsu and self-defense coach at SBG Borneo in Kuching, Malaysia, Kyokushin karate black belt and event organizer.", "worksFor": {"@id": GYM_URL + "#gym"}, "workLocation": {"@type": "City", "name": "Kuching"}, "knowsAbout": ["Brazilian jiu-jitsu", "Women's self-defense", "Kyokushin karate", "Event organizing"]}
render("interviews/doreen-wong/index.html", U, TITLE, DESC, "article", f"{SITE}/assets/og/doreen-wong.jpg", "Doreen Wong, hand on her hip, with Zac Crush at Aeon Mall in Kuching",
       nodes(U, TITLE, DESC, "Doreen Wong", guest, QA, [video(U, "interview", TALK, G, MOMENTS)], UP), main, own_script("interview"), "a-red")

# ---------- SBG Borneo ----------
U = GYM_URL; MAP = "https://www.google.com/maps/search/?api=1&query=" + quote_plus("SBG Borneo Kuching, Sarawak")
TITLE = "SBG Borneo, Kuching: The Coaches & the Team | Zac Crush"
DESC = "Meet SBG Borneo, the jiu-jitsu gym in Kuching, Malaysia: coaches Doreen Wong and Eric, Swee, the podcast interviews, and seven rounds against Zac Crush. First class free."
by = {p["key"]: p for p in PEOPLE}
ROUNDS = [(0, "Hao"), (38, "Emma"), (59, "Coach Ken"), (106, "Coach Eric"), (151, "Aaron"), (210, "Swee"), (261, "Coach Doreen")]
VOICES = [("bo-lorna", 1259, "Lorna", "Ten years of jiu-jitsu, on and off. Then she found some structure here, and it all sped up."), ("bo-fatima", 1453, "Fatima Zira", "A friend sent her videos until she gave in. Soon it was six days a week."), ("bo-ken", 1871, "Ken", "President of the Hornbill Grappling club. He tells people to compete for the fun of it.")]
voice = lambda v: f'''        <li><button type="button" data-id="n6JFvvz1-ZY" data-start="{v[1]}" data-wide data-title="{v[2]} on the Vietnam Grappling Podcast, episode 47"><span class="pic">{pic(v[0], "(max-width: 680px) 58vw, 33vw", alt="")}{PLAY}</span><b>{e_(v[2])}</b><span class="line">{e_(v[3])}</span><span class="when">From {tc(v[1])}</span></button></li>'''
eric = dict(name="Coach Eric", url="#shark-tank", pic="bo-eric", line="Head coach. Black belt. Going at 1% against me, according to the commentary.")
QA = [("What is SBG Borneo?", "Straight Blast Gym Borneo, a Brazilian jiu-jitsu gym in Kuching, Sarawak. It’s part of SBG International, which Matt Thornton started in Portland, Oregon."),
      ("Who are the coaches at SBG Borneo?", "Eric, a jiu-jitsu black belt, is the head coach. Doreen Wong coaches too, with a black belt in Kyokushin karate and more than 25 years in martial arts."),
      ("Where is SBG Borneo?", "On the third floor of The Laksamana Commercial Suites, Block A, on Jalan Laksamana Cheng Ho in Kuching. The gym says to take the lift to the 4th floor."),
      ("Is the first class free?", "Yes. The gym’s website says your first class is free, with no contract."),
      ("Do they have classes for kids and women?", "Yes. There are classes for kids and teenagers, a women-only class, and adult classes in the gi and no-gi."),
      ("Has Zac Crush taught at SBG Borneo?", "Yes, a wrestling seminar on November 30, 2024. Part of it is on the Malaysia page, and the lessons are on the Techniques page.")]
main = f'''    <section class="page-hero hero-pic t-deep" aria-labelledby="h-gym">
      <div class="wrap">
        <div>
          <nav class="crumbs" aria-label="Breadcrumb"><a href="/gyms/">Where to train</a><span aria-hidden="true">/</span><a href="/gyms/malaysia/">Malaysia</a><span aria-hidden="true">/</span><span aria-current="page">SBG Borneo</span></nav>
          <h1 id="h-gym">SBG Borneo</h1>
          <p class="lede">There’s an orangutan on the wall, another one on the mat, and a room full of people who’ll choke you on Saturday and take you to play pickleball on Friday. This is my second home in Malaysia.</p>
          <div class="btns"><a class="btn primary" href="#people">Meet them</a><a class="btn" href="#where">Go and train</a></div>
        </div>
        {pic("bo-group", "(max-width: 960px) 100vw, 50vw", "", "eager")}
      </div>
    </section>

    <section class="more-people" id="people" aria-labelledby="h-pp">
      <div class="wrap head-row"><h2 id="h-pp">Start with these three</h2><p>Doreen makes it happen. Eric makes it look easy. Swee makes everybody laugh.</p></div>
      <ul class="wall three">
{tile(by["doreen-wong"])}
{tile(eric)}
{tile(by["swee"])}
      </ul>
    </section>

    <section class="fresh t-red" id="voices" aria-labelledby="h-vo">
      <div class="wrap">
        <div class="head-row"><h2 id="h-vo">They told me themselves</h2><p>After the seminar I put a microphone in front of anyone who’d stand still. Tap one and the podcast starts there. <a class="lnk" href="{POD}">The whole episode</a></p></div>
      </div>
      <ul class="reels four three" tabindex="0" aria-label="Interviews from SBG Borneo">
{nl.join(voice(v) for v in VOICES)}
      </ul>
    </section>

    <section class="half t-mist latest talk" id="shark-tank" aria-labelledby="h-st">
      {box("tank-film", TANK, "(max-width: 800px) 100vw, 53vw", "Play: the shark tank, with the gym’s own commentary")}
      <div>
        <h2 id="h-st">Seven of them. One of me.</h2>
        <p>Everybody at my seminar had to take me down and finish me before they could go home. The gym did the commentary, and it was not on my side.</p>
        <p id="pick">Pick who you want to see beat me:</p>
        <ul class="rounds names" aria-labelledby="pick">
{nl.join(f'          <li><button type="button" data-t="{t}">{e_(n)}</button></li>' for t, n in ROUNDS)}
        </ul>
        <div class="meta"><time datetime="2024-11-30">{day("2024-11-30", True)}</time><span>6 min</span></div>
      </div>
    </section>

    <section id="the-year" aria-labelledby="h-yr">
      <div class="wrap">
        <div class="head-row"><h2 id="h-yr">What they got done in a year</h2><p>2024, from the gym’s own <a class="lnk" href="{REVIEW[1]}" target="_blank" rel="noopener">year in review</a>. They were turning two.</p></div>
        <div class="answers">
          <div><h3>They went on TV.</h3><p>TV Sarawak filmed a story on jiu-jitsu as a sport for women.</p></div>
          <div><h3>They took the flag to Kuala Lumpur.</h3><p>A team in matching shirts, the Sarawak flag, and a lot of podiums at the ASJJF Malaysia International Open.</p></div>
          <div><h3>They made the shirt I never take off.</h3><p>The red and white one, drawn by young local tattoo artists. It shipped to South Korea, Canada and the USA, and it sold out within a month.</p></div>
          <div><h3>The world came to visit.</h3><p>Singapore, Vietnam, Thailand, New Zealand, China, the UK and the USA. One of those was me.</p></div>
          <div><h3>They taught anyone who asked.</h3><p>Students from two universities, the staff of a local company, and shoppers at Aeon Mall.</p></div>
          <div><h3>They kept going.</h3><p>In January 2026 SBG Borneo was one of the teams at Rentap Fighting Championship 7. <a class="lnk" href="/interviews/doreen-wong/#events">Everything Doreen and the club have put on</a></p></div>
        </div>
      </div>
    </section>

    <section class="half flip t-deep" id="your-page" aria-labelledby="h-yp">
      <div>
        <h2 id="h-yp">Train here? Tell me your story.</h2>
        <p class="lede">If you’re over 18 and you’re on this team, you can have a page like Swee’s. You pick the photo. You say what goes on it.</p>
        <p>Send me your name the way you want it, how you started, and the funniest thing that ever happened to you on that mat.</p>
        <div class="btns"><a class="btn primary" href="/book/">Send me yours</a><a class="btn" href="/interviews/swee/">See Swee’s</a></div>
      </div>
      <div class="pic">{pic("my-qa", "(max-width: 800px) 100vw, 47vw")}</div>
    </section>

{follow("Follow them", "The gym’s own pages, and the Hornbill Grappling club’s. One tap and you’re there.")}

    <section class="t-mist" id="where" aria-labelledby="h-where">
      <div class="wrap camp">
        <div class="map"><iframe title="Map to SBG Borneo in Kuching" src="https://maps.google.com/maps?q={quote_plus('SBG Borneo Kuching, Sarawak')}&amp;z=15&amp;hl=en&amp;output=embed" loading="lazy" referrerpolicy="no-referrer-when-downgrade" allowfullscreen></iframe></div>
        <div>
          <h2 id="h-where">Go and train</h2>
          <dl class="facts"><div><dt>Where</dt><dd>The Laksamana Commercial Suites, Block A, Jalan Laksamana Cheng Ho, Kuching, Sarawak</dd></div><div><dt>Which floor</dt><dd>Take the lift to the 4th</dd></div><div><dt>Classes</dt><dd>Jiu-jitsu for kids, teenagers, women and adults, in the gi and no-gi</dd></div><div><dt>First class</dt><dd>Free</dd></div></dl>
          <div class="btns"><a class="btn primary" href="https://sbgborneo.com/free-trial/" target="_blank" rel="noopener">Book a free class</a><a class="btn" href="{e_(MAP)}" target="_blank" rel="noopener">Get directions</a></div>
        </div>
      </div>
    </section>

{answers([(q, a, None) for q, a in QA])}

{sources([REVIEW, STORY, ("SBG Borneo’s address and classes (sbgborneo.com)", "https://sbgborneo.com/"), RENTAP_MY, EP47])}

{CTA}
{BOX}'''
GYM = {"@type": ["SportsActivityLocation", "ExerciseGym"], "@id": U + "#gym", "name": "SBG Borneo", "alternateName": "Straight Blast Gym Borneo", "url": U, "description": "Brazilian jiu-jitsu gym in Kuching, Sarawak, Malaysia, part of SBG International.", "image": f"{SITE}/assets/img/z/bo-group-1800.webp", "hasMap": MAP, "sameAs": [u for _, _, u in FOLLOW if "hornbill" not in u],
       "address": {"@type": "PostalAddress", "streetAddress": "The Laksamana Commercial Suites, Block A, Jalan Laksamana Cheng Ho", "postalCode": "93350", "addressLocality": "Kuching", "addressRegion": "Sarawak", "addressCountry": "MY"},
       "employee": [{"@type": "Person", "@id": HUB + "doreen-wong/#doreen-wong", "name": "Doreen Wong", "jobTitle": "Coach"}, {"@type": "Person", "name": "Eric", "jobTitle": "Head coach"}]}
page = {"@type": "WebPage", "@id": U + "#page", "url": U, "name": TITLE, "headline": "SBG Borneo", "description": DESC, "inLanguage": "en", "isPartOf": {"@id": website["@id"]}, "about": [{"@id": GYM["@id"]}, Z], "mainEntity": {"@id": GYM["@id"]}, "author": Z, "breadcrumb": {"@id": U + "#breadcrumb"},
        "datePublished": UP, "dateModified": UP, "hasPart": {"@id": U + "#answers"}, "primaryImageOfPage": f"{SITE}/assets/og/sbg-borneo.jpg"}
render("gyms/malaysia/sbg-borneo/index.html", U, TITLE, DESC, "article", f"{SITE}/assets/og/sbg-borneo.jpg", "The team at SBG Borneo in Kuching with Zac Crush, under the gym’s orangutan",
       [person, website, page, GYM, faq(U, QA), *press, crumbs([("Zac Crush", SITE + "/"), ("Where to train", SITE + "/gyms/"), ("Malaysia", SITE + "/gyms/malaysia/"), ("SBG Borneo", U)])], main, REELS + "\n" + own_script("tank-film"), "a-red")
print("built SBG Borneo, Doreen Wong and Swee")
