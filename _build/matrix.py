"""Builds /combat-matrix/: Combat Matrix, Tommy Hayden's platform for fighters, and a partner of Zac's (he asked for this page on Dec 23, 2026).

His brief: it puts money in fighters' pockets, it gives them a channel to make their social media work for them, and social media is part of a fight career.
What fighters can sell, who owns the work and the adult-content ban come from combatmatrix.com/terms (last updated Oct 28, 2026), read on CHECKED.
What Tommy says comes from GMA Beyond The Fight Ep. 10. They publish no rates, so the page says to ask. Recheck the terms before changing any of it.
No logo: their terms ask for written permission. Leave out the old info site's talk of shares and rewards.
"""
from shell import CTA, PLAY, SITE, W, Z, crumbs, day, e_, faq, person, pic, press, render, tc, website

U = f"{SITE}/combat-matrix/"
CM = "https://combatmatrix.com/"; JOIN = CM + "signup"; TERMS = CM + "terms"
CHECKED = "2026-12-23"
EP = "/beyond-the-fight/tommy-hayden/"; VID = "SLMkuglan28"; FROM = 1026
TITLE = "Combat Matrix x Zac Crush | How Fighters Get Paid Online"
DESC = "Combat Matrix gives fighters a channel of their own and a way to earn from it. How it works, why social media is part of a fight career, and Tommy Hayden in his own words."
MOMENTS = [(1026, "What Combat Matrix does"), (1110, "What promoters look for in a fighter"), (1188, "The mistake he made as a young fighter"), (1269, "How a following helps the matchmaker")]
WAYS = [("Subscriptions", "Fans pay to follow you, and get what everyone else doesn’t."), ("Lessons", "Film your best technique once. Sell it for as long as people want to learn it."),
        ("Locked posts", "Photos and videos that open when a fan pays."), ("Paid messages", "Your inbox can earn too.")]
STEPS = [("Make an account", f'Go to <a class="lnk" href="{JOIN}" target="_blank" rel="noopener">combatmatrix.com</a>, sign up, choose Train and fill in your profile.'),
         ("Ask about selling", "Selling is for creators and gyms that sign on with Combat Matrix. Ask what you keep before you agree to anything."),
         ("Post your week", "The drills, the weight cut, the ride home, the bad day. People follow a person before they pay a fighter.")]
QA = [("What is Combat Matrix?", "An online platform made only for combat sports, for fighters, coaches, gyms and fans. Fighters post there like on any social network, and can sell subscriptions, lessons, locked posts and paid messages. It started in 2021."),
      ("How do fighters make money on Combat Matrix?", "Fans pay for a subscription, an instructional video, a locked photo or video, or a paid message. Selling is open to creators and gyms that sign on with Combat Matrix."),
      ("How much does a fighter keep?", "Combat Matrix doesn’t publish its rates. The terms say they can be set in a separate agreement with each creator or gym, so ask before you start."),
      ("Do fighters need social media?", "Yes, says Tommy Hayden, who fought in the UFC. Promoters look at how many people will watch because of you, and a following helps you get picked."),
      ("Who owns what I post?", "You do. The Combat Matrix terms say you keep ownership of the work you upload."),
      ("Is there adult content?", "No. Combat Matrix bans it everywhere on the site, private messages included."),
      ("Who runs Combat Matrix?", "Tommy “Wild Card” Hayden, its founder and CEO. He’s from Cincinnati, Ohio, fought twice in the UFC in 2012 and lives in Bangkok."),
      ("How is Zac Crush connected?", "Combat Matrix is one of his partners. Tommy was his guest on GMA Beyond The Fight in July 2025, and they still work together.")]
nl = "\n"
main = f'''    <section class="half t-deep latest asked" aria-labelledby="h-cm">
      <div class="pic" id="player" data-id="{VID}"><button class="facade" type="button" data-id="{VID}" data-title="Tommy Hayden on Combat Matrix, GMA Beyond The Fight Ep. 10" aria-label="Play: Tommy Hayden explains Combat Matrix to Zac Crush">{pic("e-10", "(max-width: 800px) 100vw, 62vw", "", "eager")}{PLAY}</button></div>
      <div>
        <nav class="crumbs" aria-label="Breadcrumb"><a href="/work/">Work</a><span aria-hidden="true">/</span><span aria-current="page">Combat Matrix</span></nav>
        <h1 id="h-cm">Money in fighters’ pockets.</h1>
        <p class="lede">Combat Matrix gives fighters a channel of their own, so the following they build can pay them. It’s our partner, and a UFC veteran runs it.</p>
        <div class="btns"><a class="btn primary" href="{JOIN}" target="_blank" rel="noopener">Join Combat Matrix</a><button class="btn" type="button" data-plays>Hear Tommy explain it</button></div>
      </div>
    </section>

    <section id="social" aria-labelledby="h-soc">
      <div class="wrap two">
        <div class="prose">
          <h2 id="h-soc">Your phone is part of your fight career.</h2>
          <p>You can train twice a day for ten years and still not get the call. Before a promoter flies you in, they ask how many people will watch because you’re on the card. Sponsors ask the same thing.</p>
          <p>Tommy Hayden learned that the hard way. When he was coming up, he thought good fights would speak for him, so he skipped social media. He told me that was a mistake.</p>
          <p>I believe him. Almost every sponsor and media deal I’ve had came to me because of something I posted.</p>
        </div>
        <div>
          <h3 class="find">Hear it from Tommy</h3>
          <ol class="chapters one">
{nl.join(f'            <li><a href="{EP}?t={s}" data-t="{s}"><span class="ts">{tc(s)}</span><span>{e_(t)}</span></a></li>' for s, t in MOMENTS)}
          </ol>
        </div>
      </div>
    </section>

    <section class="t-blue" id="earn" aria-labelledby="h-earn">
      <div class="wrap">
        <h2 id="h-earn">A purse pays you once. <br>A channel pays you between fights.</h2>
        <ul class="ways">
{nl.join(f"          <li><h3>{e_(a)}</h3><p>{e_(b)}</p></li>" for a, b in WAYS)}
        </ul>
        <p class="note">You keep ownership of what you upload, and adult content is banned. From the <a class="lnk" href="{TERMS}" target="_blank" rel="noopener">Combat Matrix terms</a>, read {day(CHECKED)}.</p>
      </div>
    </section>

    <section class="half flip t-mist" id="start" aria-labelledby="h-start">
      <div>
        <h2 id="h-start">Start before your next fight.</h2>
        <ol class="howto">
{nl.join(f"          <li><b>{e_(a)}</b><span>{b}</span></li>" for a, b in STEPS)}
        </ol>
        <div class="btns"><a class="btn primary" href="{JOIN}" target="_blank" rel="noopener">Join Combat Matrix</a><a class="btn" href="/fights-by-request/">Need a fight to post about?</a></div>
      </div>
      <div class="pic up">{pic("hammock", "(max-width: 800px) 100vw, 50vw")}</div>
    </section>

    <section id="answers" aria-labelledby="h-qa">
      <div class="wrap">
        <h2 id="h-qa">Quick answers</h2>
        <div class="answers">
{nl.join(f"          <div><h3>{e_(q)}</h3><p>{e_(a)}</p></div>" for q, a in QA)}
        </div>
      </div>
    </section>

{CTA}'''
tommy = {"@id": SITE + EP + "#guest"}
org = {"@type": "Organization", "@id": U + "#combat-matrix", "name": "Combat Matrix", "legalName": "Combat Matrix Inc.", "url": CM, "foundingDate": "2021", "founder": tommy, "sameAs": ["https://www.facebook.com/CombatMatrix"],
       "description": "Social platform for combat sports where fighters, coaches and gyms can sell subscriptions, instructional videos, locked media and paid messages. A partner of Zac Crush."}
page = {"@type": "WebPage", "@id": U + "#page", "url": U, "name": TITLE, "headline": "Money in fighters’ pockets", "description": DESC, "inLanguage": "en", "isPartOf": {"@id": website["@id"]}, "about": [{"@id": org["@id"]}, Z], "mainEntity": {"@id": org["@id"]},
        "author": Z, "breadcrumb": {"@id": U + "#breadcrumb"}, "datePublished": CHECKED, "dateModified": CHECKED, "hasPart": {"@id": U + "#answers"}}
nodes = [person, website, page, org, {"@type": "Person", **tommy, "name": "Tommy Hayden", "jobTitle": "Founder and CEO", "worksFor": {"@id": org["@id"]}, "url": SITE + EP}, faq(U, QA), *press, crumbs([("Zac Crush", SITE + "/"), ("Work", W), ("Combat Matrix", U)])]
SCRIPT = '''    // The video loads only when someone presses play.
    (function () {
      var box = document.getElementById('player'), frame;
      function open(t) {
        var b = box.querySelector('.facade');
        if (b) { frame = document.createElement('iframe'); frame.title = b.dataset.title; frame.allowFullscreen = true; frame.referrerPolicy = 'strict-origin-when-cross-origin';
          frame.allow = 'accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share; fullscreen'; frame.dataset.v = b.dataset.id; b.replaceWith(frame); }
        frame.src = 'https://www.youtube-nocookie.com/embed/' + frame.dataset.v + '?autoplay=1&playsinline=1&rel=0&start=' + t; frame.focus({ preventScroll: true });
        var r = box.getBoundingClientRect(); if (r.top < 0 || r.bottom > innerHeight + 40) box.scrollIntoView({ block: 'center', behavior: matchMedia('(prefers-reduced-motion: reduce)').matches ? 'auto' : 'smooth' });
      }
      box.querySelector('.facade').addEventListener('click', function () { open(%d); });
      document.querySelector('[data-plays]').addEventListener('click', function () { open(%d); });
      document.querySelectorAll('[data-t]').forEach(function (a) {
        a.addEventListener('click', function (e) {
          if (e.metaKey || e.ctrlKey || e.shiftKey) return;
          e.preventDefault(); open(+a.dataset.t);
          document.querySelectorAll('[data-t]').forEach(function (c) { c.setAttribute('aria-current', c === a ? 'true' : 'false'); });
        });
      });
    })();''' % (FROM, FROM)
render("combat-matrix/index.html", U, TITLE, DESC, "website", f"{SITE}/assets/og/combat-matrix.jpg", "Tommy Hayden, founder of Combat Matrix, talking to Zac Crush", nodes, main, SCRIPT, "a-blue")
print("built the Combat Matrix page")
