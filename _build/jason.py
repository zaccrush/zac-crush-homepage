"""Builds /jason-cavness/: Jason Cavness, host of The Jason Cavness Experience and a partner of Zac's (he asked for this page on Dec 27, 2026:
"put all socials and youtube channel and podcast and key articles he wrote, he has a lot of followers on linkedin").

Facts and numbers about Jason come from his own site, thejasoncavnessexperience.com, read on CHECKED: recheck them all together and move the date.
Zac was his guest (published Feb 16, 2025); the topics are from that episode's own show notes. We have no transcript, so don't say more about what was said.
Accounts: only the ones his own site or his own show notes list. His Linktree didn't open (Zac, same day), so it isn't linked.
Articles: his own, on LinkedIn; the choice of four is ours until Jason or Zac names others. No photo of Jason until he sends one: the picture is the episode's own YouTube still.
"""
from shell import CTA, PLAY, SITE, W, Z, crumbs, day, e_, faq, person, press, render, website

U = f"{SITE}/jason-cavness/"
CHECKED = "2026-12-27"
HOME = "https://www.thejasoncavnessexperience.com/"; LI = "https://www.linkedin.com/in/jasoncavness/"; YT = "https://www.youtube.com/@thejasoncavnessexperience"
NEWS = "https://www.linkedin.com/newsletters/the-jason-cavness-experience-6808498570468192257/"
APPLE = "https://podcasts.apple.com/us/podcast/the-jason-cavness-experience/id1289104534"; SPOT = "https://open.spotify.com/show/24fX4B5pRAOEPQFQpswhtW"
VID = "epK3SxyaIfI"; NOTES = "https://cavnesshr.silvrback.com/zac-crush-wrestling-coach-events-organizer-community-builder-empowering-martial-arts-in-vietnam-sea-open-to-cross-industry-collaborations"
TITLE = "Jason Cavness x Zac Crush | The Jason Cavness Experience"
DESC = "Jason Cavness hosts The Jason Cavness Experience, more than 500 conversations with founders. Zac Crush was his guest: the episode, his podcast, YouTube, LinkedIn and articles."
KPIS = [("500+", "episodes of The Jason Cavness Experience"), ("5.8M+", "views and listens"), ("23K", "followers on LinkedIn, out of 50K+ across his accounts"), ("10K+", "newsletter subscribers")]
TOPICS = ["Why pickleball took off in Vietnam", "Travelling in Vietnam and living inside the culture", "Grappling and martial arts in Vietnam", "Starting grappling at any age", "Gods of Martial Arts and finding fighters abroad"]
FOLLOW = [("LinkedIn", "Jason Cavness", LI), ("LinkedIn newsletter", "The Jason Cavness Experience", NEWS), ("YouTube", "@thejasoncavnessexperience", YT),
          ("Apple Podcasts", "The Jason Cavness Experience", APPLE), ("Spotify", "The Jason Cavness Experience", SPOT), ("TikTok", "@jasoncavness", "https://www.tiktok.com/@jasoncavness"),
          ("Instagram", "@thejasoncavnessexperience", "https://www.instagram.com/thejasoncavnessexperience/"), ("Facebook", "The Jason Cavness Experience", "https://www.facebook.com/thejasoncavnessexperience/"),
          ("His show’s website", "thejasoncavnessexperience.com", HOME)]
READ = [("My HR Philosophy", "January 5, 2016", "The rules he works by, written while he was still an HR officer.", "https://www.linkedin.com/pulse/my-hr-philosophy-jason-cavness"),
        ("Some Things not so Positive in HR", "January 29, 2016", "Why he thinks HR should stop asking for a seat at the table.", "https://www.linkedin.com/pulse/some-things-so-positive-hr-jason-cavness"),
        ("Eliminate Hassle for Your Customers", "April 14, 2016", "Count the steps you make people take, then remove them.", "https://www.linkedin.com/pulse/eliminate-hassle-your-customers-jason-cavness"),
        ("CavnessHR Update for December 2023", "December 20, 2023", "A founder’s report on his own company, losses included.", "https://www.linkedin.com/pulse/cavnesshr-update-december-2023-jason-cavness-5lnqf")]
QA = [("Who is Jason Cavness?", "The host of The Jason Cavness Experience, a podcast of conversations with founders and other interesting people. He served 25 years in the U.S. Army and retired as an officer, comes from Texas, lives in Seattle, and is the founder and CEO of Cavness."),
      ("What is The Jason Cavness Experience?", f"A podcast with more than 500 episodes. His site says it has had over 5.8 million views and listens, and that every episode since March 2023 was recorded in person (read {day(CHECKED)})."),
      ("Was Zac Crush on The Jason Cavness Experience?", "Yes. The episode came out on February 16, 2025. They talked about grappling and martial arts in Vietnam, starting at any age, travel, and Gods of Martial Arts."),
      ("Where can I listen to The Jason Cavness Experience?", "On YouTube, Apple Podcasts and Spotify, and on most other podcast apps. Every link is on this page."),
      ("How many followers does Jason Cavness have on LinkedIn?", f"About 23,000, out of more than 50,000 across his accounts, by his own site’s count on {day(CHECKED)}. He also writes a LinkedIn newsletter under the show’s name."),
      ("How is Zac Crush connected to Jason Cavness?", "Jason is one of his partners. Zac was a guest on his show in 2025, and they have stayed in touch since.")]
nl = "\n"
main = f'''    <section class="half t-deep latest asked" aria-labelledby="h-jc">
      <div class="pic" id="player" data-id="{VID}"><button class="facade" type="button" data-id="{VID}" data-title="Zac Crush on The Jason Cavness Experience" aria-label="Play: Zac Crush on The Jason Cavness Experience"><img src="https://i.ytimg.com/vi/{VID}/maxresdefault.jpg" alt="Zac Crush as a guest on The Jason Cavness Experience" width="1280" height="720" style="object-fit:contain;background:#0a1f3a" fetchpriority="high">{PLAY}</button></div>
      <div>
        <nav class="crumbs" aria-label="Breadcrumb"><a href="/work/">Work</a><span aria-hidden="true">/</span><span aria-current="page">Jason Cavness</span></nav>
        <h1 id="h-jc" style="font-size:clamp(40px,4.4vw,74px)">500 conversations. One was with me.</h1>
        <p class="lede">Jason Cavness spent 25 years in the U.S. Army, then started asking founders how they did it. He hosts The Jason Cavness Experience from Seattle, and he’s my partner.</p>
        <div class="btns"><a class="btn primary" href="{LI}" target="_blank" rel="noopener">Follow Jason on LinkedIn</a><button class="btn" type="button" data-plays>Watch our episode</button></div>
      </div>
    </section>

    <section id="reach" aria-labelledby="h-reach">
      <div class="wrap">
        <h2 id="h-reach">People listen to him.</h2>
        <ul class="sp-kpis" style="margin-top:clamp(28px,3vw,48px)">
{nl.join(f"          <li><b>{e_(a)}</b><span>{e_(b)}</span></li>" for a, b in KPIS)}
        </ul>
        <p class="note">His own numbers, from <a class="lnk" href="{HOME}" target="_blank" rel="noopener">thejasoncavnessexperience.com</a>, read {day(CHECKED)}.</p>
      </div>
    </section>

    <section class="t-mist" id="episode" aria-labelledby="h-ep">
      <div class="wrap two">
        <div class="prose">
          <h2 id="h-ep">The day he interviewed me.</h2>
          <p>I’m usually the one asking. In February 2025 Jason turned it around and I got to answer for a change.</p>
          <p>He wanted to know how an American wrestler ended up running grappling events in Saigon, and what it’s like to start a combat sport as an adult. He lets a guest finish a thought, which is rarer than it sounds.</p>
          <div class="btns"><button class="btn primary" type="button" data-plays>Watch it here</button><a class="btn" href="{NOTES}" target="_blank" rel="noopener">His show notes</a></div>
        </div>
        <div>
          <h3>What we talked about</h3>
          <ul style="list-style:none;margin:18px 0 0;padding:0">
{nl.join(f'            <li style="padding:14px 0;border-top:2px solid #0a1f3a;font-weight:700;font-size:20px;line-height:1.3">{e_(t)}</li>' for t in TOPICS)}
          </ul>
        </div>
      </div>
    </section>

    <section class="kh-follow vg-follow t-deep" id="follow" aria-labelledby="h-follow">
      <div class="wrap">
        <h2 id="h-follow">Find Jason.</h2>
        <p class="duo-p">His own accounts and his show. One tap and you’re there.</p>
        <ul>
{nl.join(f'          <li><a href="{e_(u)}" target="_blank" rel="noopener"><span class="net">{e_(n)}</span><b>{e_(h)}</b></a></li>' for n, h, u in FOLLOW)}
        </ul>
      </div>
    </section>

    <section id="read" aria-labelledby="h-read">
      <div class="wrap">
        <h2 id="h-read">Things he wrote.</h2>
        <p class="lede">Jason has been writing on LinkedIn since 2016. Four to start with, then his newsletter.</p>
        <div class="press" style="margin-top:clamp(24px,3vw,44px)">
{nl.join(f'          <a href="{e_(u)}" target="_blank" rel="noopener"><span class="src">LinkedIn, {e_(d)}</span><span class="hl">{e_(t)}</span><span class="why">{e_(w)}</span></a>' for t, d, w, u in READ)}
        </div>
        <div class="btns"><a class="btn primary" href="{NEWS}" target="_blank" rel="noopener">Read his LinkedIn newsletter</a><a class="btn" href="{HOME}#newsletter" target="_blank" rel="noopener">His free collections</a></div>
      </div>
    </section>

    <section class="t-mist" id="answers" aria-labelledby="h-qa">
      <div class="wrap">
        <h2 id="h-qa">Quick answers</h2>
        <div class="answers">
{nl.join(f"          <div><h3>{e_(q)}</h3><p>{e_(a)}</p></div>" for q, a in QA)}
        </div>
      </div>
    </section>

{CTA}'''
jason = {"@type": "Person", "@id": U + "#jason", "name": "Jason Cavness", "jobTitle": "Host of The Jason Cavness Experience", "url": HOME, "homeLocation": {"@type": "City", "name": "Seattle"},
         "sameAs": [u for _, _, u in FOLLOW if u != NEWS and u != HOME]}
show = {"@type": "PodcastSeries", "@id": U + "#show", "name": "The Jason Cavness Experience", "url": HOME, "author": {"@id": jason["@id"]}, "sameAs": [APPLE, SPOT, YT]}
page = {"@type": "ProfilePage", "@id": U + "#page", "url": U, "name": TITLE, "headline": "500 conversations. One was with me.", "description": DESC, "inLanguage": "en", "isPartOf": {"@id": website["@id"]},
        "about": [{"@id": jason["@id"]}, Z], "mainEntity": {"@id": jason["@id"]}, "author": Z, "breadcrumb": {"@id": U + "#breadcrumb"}, "datePublished": CHECKED, "dateModified": CHECKED, "hasPart": {"@id": U + "#answers"}}
nodes = [person, website, page, jason, show, faq(U, QA), *press, crumbs([("Zac Crush", SITE + "/"), ("Work", W), ("Jason Cavness", U)])]
SCRIPT = '''    // The video loads only when someone presses play.
    (function () {
      var box = document.getElementById('player'), frame;
      function open() {
        var b = box.querySelector('.facade');
        if (b) { frame = document.createElement('iframe'); frame.title = b.dataset.title; frame.allowFullscreen = true; frame.referrerPolicy = 'strict-origin-when-cross-origin';
          frame.allow = 'accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share; fullscreen';
          frame.src = 'https://www.youtube-nocookie.com/embed/' + b.dataset.id + '?autoplay=1&playsinline=1&rel=0&enablejsapi=1'; b.replaceWith(frame); }
        frame.focus({ preventScroll: true });
        var r = box.getBoundingClientRect(); if (r.top < 0 || r.bottom > innerHeight + 40) box.scrollIntoView({ block: 'center', behavior: matchMedia('(prefers-reduced-motion: reduce)').matches ? 'auto' : 'smooth' });
      }
      box.querySelector('.facade').addEventListener('click', open);
      document.querySelectorAll('[data-plays]').forEach(function (b) { b.addEventListener('click', open); });
    })();'''
render("jason-cavness/index.html", U, TITLE, DESC, "profile", f"{SITE}/assets/og/jason-cavness.jpg", "Jason Cavness x Zac Crush: The Jason Cavness Experience", nodes, main, SCRIPT, "a-blue")
print("built the Jason Cavness page")
