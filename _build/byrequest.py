"""Builds /fights-by-request/: fights Zac sets up because someone asked for one.

First on the page: Johnathan Lytle vs Dirkie, MMA at RAM Muay Thai in Saigon, April 16, 2025. The video is our own file (assets/video/johnathan-vs-dirkie-full.mp4, 10:36): the whole fight, from Zac's introduction to the hug at the end, because Zac wants all of it up (Dec 23, 2026). The picture is uncut; two remarks at ringside are silenced.
 Johnathan is the big man in black, Dirkie the lean one without a shirt. Facts come from Zac (weights, experience), that recording and GMA Beyond The Fight Ep. 4. The video shows the long talk about whether the last kick was low; the text only says who won.
To add a fight: put its story here, its file in assets/video/, and a SportsEvent node below. Only fights Zac has confirmed.
The form writes a WhatsApp message. Nothing is stored or sent anywhere else.
"""
from urllib.parse import quote
from shell import CTA, PLAY, SITE, W, Z, crumbs, day, e_, faq, iso, person, pic, press, render, tc, website

U = f"{SITE}/fights-by-request/"
TITLE = "Fights by Request | Zac Crush Finds You an Opponent"
DESC = "Tell Zac Crush you want a fight and he finds the opponent, the ring and the referee. Watch one he set up in Saigon, 115 kg against 69 kg, then ask for yours."
UP = "2026-12-23"; DATE = "2025-04-16"; OG = f"{SITE}/assets/og/fights-by-request.jpg"
FILE = "johnathan-vs-dirkie-full"; SECS = 636
EP = "/beyond-the-fight/johnathan-lytle/"
NAME = "Johnathan Lytle vs Dirkie, MMA at RAM Muay Thai in Saigon"
VDESC = "The whole fight. Zac Crush introduces, then calls, an MMA fight at RAM Muay Thai in Saigon on April 16, 2025: Johnathan Lytle, around 115 kg, against Dirkie, a 69 kg rugby player with almost no fighting experience. Zac set it up after Johnathan messaged him asking for one."
ISLAND = "BRkm3U8KRhk"
WA = "https://wa.me/15406180904"; FIRST = "Hi Zac, I’d like you to set up a fight for me."
MOMENTS = [(3059, "How the fight got made"), (3282, "Seeing double, one eye closed"), (3572, "Becoming friends with the man he fought")]
ROUNDS = [(0, "I introduce the fight"), (92, "Round one"), (275, "The break"), (342, "Round two"), (453, "The kick that ended it"), (622, "The referee raises Johnathan’s arm")]
FACTS = [("Johnathan Lytle", "From the United States. 42 years old, around 115 kg."), ("Dirkie", "From South Africa. 27 years old, 69 kg."), ("When", day(DATE)), ("Where", "RAM Muay Thai, Saigon"),
         ("The rules", "MMA. Three rounds of three minutes, shin pads on, no elbows."), ("The result", "Johnathan won in round two. Dirkie made it tough.")]
RULES = ["MMA", "Grappling", "Kickboxing or Muay Thai", "I’m not sure yet"]
QA = [("What is a fight by request?", "You tell Zac Crush you want to fight. He looks for the opponent, the place and the referee, and he films it.", ""),
      ("Do I need experience?", "No, but be honest about it, so Zac can look for the right opponent. Johnathan Lytle was making his MMA debut at 42. Dirkie had played rugby and had almost no fighting experience.", ""),
      ("Do we have to weigh the same?", "Johnathan and Dirkie didn’t. One was around 115 kg, the other 69 kg. A fight like that only happens when both people want it.", ""),
      ("Which rules can I fight under?", "You and your opponent agree on them first. Johnathan and Dirkie fought MMA: three rounds of three minutes, shin pads on, no elbows.", ""),
      ("Where do these fights happen?", "In Vietnam and Cambodia. One was in a Saigon gym, one was on an island in the Sesan River.", 'If you’re in Cambodia and want a place on a real card, FightBook explains <a class="lnk" href="https://www.fightbookmma.com/how-to-fight-cambodia-road-to-vortex/" target="_blank" rel="noopener">how Road to Vortex works</a>.'),
      ("What does it cost?", "It depends on the fight, so ask. If you also want to train at The Jungle Grind and have it filmed, the Document Your Journey package is $1,000, by application, and includes an island fight and/or a bout on a promotion.",
       '<a class="lnk" href="https://thejunglegrind.com/mma#prices" target="_blank" rel="noopener">See the package</a>'),
      ("How old do I have to be?", "18 or older.", ""),
      ("Will there always be an opponent?", "No. If Zac can’t find the right one, he’ll tell you.", "")]
nl = "\n"
main = f'''    <section class="half t-blue latest asked" aria-labelledby="h-rq">
      <div class="pic" id="johnathan-vs-dirkie"><button class="facade" type="button" data-src="/assets/video/{FILE}.mp4" data-captions-src="/assets/video/{FILE}.vtt" data-title="{e_(NAME)}" aria-label="Play {e_(NAME)}">{pic("rq-hero", "(max-width: 800px) 100vw, 62vw", "", "eager")}{PLAY}</button></div>
      <div>
        <nav class="crumbs" aria-label="Breadcrumb"><a href="/work/">Work</a><span aria-hidden="true">/</span><span aria-current="page">Fights by Request</span></nav>
        <h1 id="h-rq">Fights by Request</h1>
        <p class="lede">You ask. I find the opponent, the ring and the referee.</p>
        <div class="btns"><a class="btn primary" href="#ask">Ask for a fight</a><button class="btn" type="button" data-plays>Watch the whole fight</button></div>
        <div class="meta"><span>Johnathan Lytle vs Dirkie</span><span>10 and a half minutes, start to finish</span></div>
      </div>
    </section>

    <section aria-labelledby="h-story">
      <div class="wrap two">
        <div class="prose">
          <h2 id="h-story">115 kg against 69 kg.</h2>
          <p>It started with a message. Johnathan Lytle grapples in Las Vegas. We met on the mats in Medellín, Colombia, when we were both blue belts. One day he messaged me: could I find him an MMA fight?</p>
          <p>Johnathan weighs around 115 kg. The man I found for him weighs 69. Dirkie is a rugby player from South Africa with almost no fighting experience, and he’s tough. That’s what made it interesting.</p>
          <p>I found a ring at RAM Muay Thai and a referee. We didn’t announce it. About twenty people turned up anyway.</p>
          <p>Johnathan landed in Vietnam for the first time in his life. Four days later I was standing between the two of them. Johnathan won, and Dirkie gave him a tough fight. They’re friends now.</p>
        </div>
        <dl class="facts">
{nl.join(f"          <div><dt>{e_(a)}</dt><dd>{e_(b)}</dd></div>" for a, b in FACTS)}
        </dl>
      </div>
    </section>

    <section id="rounds" aria-labelledby="h-rounds">
      <div class="wrap">
        <h2 id="h-rounds">Go straight to a round</h2>
        <ol class="chapters">
{nl.join(f'          <li><a href="?t={s}" data-t="{s}"><span class="ts">{tc(s)}</span><span>{e_(t)}</span></a></li>' for s, t in ROUNDS)}
        </ol>
      </div>
    </section>

    <section class="air" aria-label="The fight">
      <figure class="team whole">{pic("rq-wall", "100vw")}<figcaption>Johnathan, around 115 kg. Dirkie, 69 kg.</figcaption></figure>
      <div class="duo">
        <figure>{pic("rq-raise", "(max-width: 800px) 100vw, 50vw")}<figcaption>Johnathan wins</figcaption></figure>
        <figure>{pic("rq-hug", "(max-width: 800px) 100vw, 50vw")}<figcaption>Four seconds later</figcaption></figure>
      </div>
    </section>

    <section aria-labelledby="h-hear">
      <div class="wrap two">
        <div class="prose">
          <h2 id="h-hear">Then he sat down and told me everything.</h2>
          <p>Days after the fight, Johnathan was my guest on GMA Beyond The Fight. Pick a moment.</p>
        </div>
        <ol class="chapters one">
{nl.join(f'          <li><a href="{EP}?t={s}"><span class="ts">{tc(s)}</span><span>{e_(t)}</span></a></li>' for s, t in MOMENTS)}
        </ol>
      </div>
    </section>

    <section class="half flip t-mist latest asked" id="island" aria-labelledby="h-isl">
      <div>
        <h2 id="h-isl">Some fights need a kayak.</h2>
        <p>Bam Bam’s opponent was Bong Ah Run, a combat veteran with a black belt in Krav Maga. We paddled 10 km down the Sesan River to an island, and they fought on the sand with a drone overhead.</p>
        <p>Bam Bam won by submission.</p>
        <div class="btns"><button class="btn primary" type="button" data-plays>Watch the island fight</button><a class="btn" href="/the-jungle-grind/">Meet The Jungle Grind</a></div>
      </div>
      <div class="pic up"><button class="facade" type="button" data-id="{ISLAND}" data-title="Kayaking to a remote island to fight a Krav Maga black belt" aria-label="Play: Kayaking to a remote island to fight a Krav Maga black belt">{pic("kayak", "(max-width: 800px) 100vw, 40vw", "")}{PLAY}</button></div>
    </section>

    <section class="t-red" id="ask" aria-labelledby="h-ask">
      <div class="wrap split asking">
        <div>
          <h2 id="h-ask">Your turn.</h2>
          <p class="lede">Tell me about yourself and I’ll start looking. This writes the message for you. You send it from your own WhatsApp.</p>
          <p class="bubble" aria-hidden="true">{e_(FIRST)}</p>
        </div>
        <form class="req" action="{WA}" method="get" target="_blank" rel="noopener" aria-labelledby="h-ask" autocomplete="on">
          <input type="hidden" name="text" value="{e_(FIRST)}">
          <div><label for="rq-name">Your name</label><input id="rq-name" name="name" type="text" autocomplete="name" maxlength="80" enterkeyhint="next" required></div>
          <div><label for="rq-from">Where you’re from</label><input id="rq-from" name="from" type="text" maxlength="80" enterkeyhint="next"></div>
          <div><label for="rq-weight">Your weight</label><input id="rq-weight" name="weight" type="text" maxlength="30" enterkeyhint="next" aria-describedby="rq-weight-h" required><small id="rq-weight-h">In kilos or pounds, whichever you use</small></div>
          <div><label for="rq-when">When you could fight</label><input id="rq-when" name="when" type="text" maxlength="80" enterkeyhint="next"></div>
          <div class="wide"><label for="rq-done">What you’ve done so far</label><textarea id="rq-done" name="done" rows="3" maxlength="600" aria-describedby="rq-done-h" required></textarea><small id="rq-done-h">Your sports, how long, and any fights. None is a fine answer.</small></div>
          <fieldset class="wide"><legend>The rules you want</legend>
{nl.join(f'            <label><input type="radio" name="rules" value="{e_(r)}"><span>{e_(r)}</span></label>' for r in RULES)}
          </fieldset>
          <div class="wide over"><label><input type="checkbox" name="adult" value="yes" required><span>I’m 18 or older</span></label></div>
          <div class="wide"><button class="btn primary" type="submit">Write my WhatsApp message</button><small>Nothing you type is saved on this site.</small></div>
        </form>
      </div>
    </section>

    <section id="answers" aria-labelledby="h-qa">
      <div class="wrap">
        <h2 id="h-qa">Quick answers</h2>
        <div class="answers">
{nl.join(f'          <div><h3>{e_(q)}</h3><p>{e_(a)}{" " + more if more else ""}</p></div>' for q, a, more in QA)}
        </div>
      </div>
    </section>

{CTA}'''

J = {"@id": SITE + EP + "#guest"}
johnathan = {"@type": "Person", **J, "name": "Johnathan Lytle", "url": SITE + EP}
event = {"@type": "SportsEvent", "@id": U + "#johnathan-lytle-vs-dirkie", "name": "Johnathan Lytle vs Dirkie", "url": U, "sport": "Mixed martial arts", "startDate": DATE, "endDate": DATE, "organizer": Z, "competitor": [J, {"@type": "Person", "name": "Dirkie"}],
         "eventStatus": "https://schema.org/EventScheduled", "eventAttendanceMode": "https://schema.org/OfflineEventAttendanceMode", "image": [OG, f"{SITE}/assets/img/z/rq-hero-1920.webp"],
         "location": {"@type": "SportsActivityLocation", "name": "RAM Muay Thai", "address": {"@type": "PostalAddress", "addressLocality": "Ho Chi Minh City", "addressCountry": "VN"}},
         "description": "An MMA fight Zac Crush set up at RAM Muay Thai in Saigon after Johnathan Lytle asked him for one. Johnathan, around 115 kg, won his debut against Dirkie, a 69 kg rugby player from South Africa.", "recordedIn": {"@id": U + "#video"}}
video = {"@type": "VideoObject", "@id": U + "#video", "name": NAME, "description": VDESC, "thumbnailUrl": f"{SITE}/assets/video/{FILE}.jpg", "contentUrl": f"{SITE}/assets/video/{FILE}.mp4", "url": U, "uploadDate": UP + "T00:00:00+07:00", "dateCreated": DATE,
         "duration": iso(SECS), "inLanguage": "en", "actor": [Z, J], "author": Z, "recordedAt": {"@id": event["@id"]},
         "hasPart": [{"@type": "Clip", "name": t, "startOffset": s, "endOffset": ROUNDS[k + 1][0] if k + 1 < len(ROUNDS) else SECS, "url": f"{U}?t={s}"} for k, (s, t) in enumerate(ROUNDS)]}
island = {"@type": "VideoObject", "@id": U + "#island-video", "name": "Kayaking to a Remote Island to Fight a Krav Maga Black Belt! (Filmed by Drone!)", "description": "Zac Crush takes Bam Bam 10 km down the Sesan River in Ratanakiri, Cambodia, to fight Bong Ah Run on an island.",
          "thumbnailUrl": f"https://i.ytimg.com/vi/{ISLAND}/oar2.jpg", "embedUrl": f"https://www.youtube.com/embed/{ISLAND}", "url": U + "#island", "uploadDate": "2026-12-16T00:00:00+07:00", "duration": iso(49), "actor": Z, "inLanguage": "en"}
service = {"@type": "Service", "@id": U + "#service", "name": "Fights by Request", "serviceType": "Fight matchmaking", "provider": Z, "url": U, "areaServed": [{"@type": "Country", "name": "Vietnam"}, {"@type": "Country", "name": "Cambodia"}],
           "description": "Zac Crush sets up a fight for someone who asks: he finds the opponent, the ring and the referee, and films it."}
page = {"@type": "WebPage", "@id": U + "#page", "url": U, "name": TITLE, "headline": "Fights by Request", "description": DESC, "inLanguage": "en", "isPartOf": {"@id": website["@id"]}, "about": {"@id": service["@id"]}, "mainEntity": {"@id": service["@id"]}, "author": Z,
        "breadcrumb": {"@id": U + "#breadcrumb"}, "datePublished": UP, "dateModified": UP, "video": [{"@id": video["@id"]}, {"@id": island["@id"]}], "hasPart": {"@id": U + "#answers"}, "primaryImageOfPage": OG}
nodes = [person, website, page, service, event, johnathan, video, island, faq(U, QA), *press, crumbs([("Zac Crush", SITE + "/"), ("Work", W), ("Fights by Request", U)])]
SCRIPT = '''    // The videos load only when someone presses play.
    (function () {
      function open(box, t) {
        var b = box.querySelector('.facade'), d = b && b.dataset, v = box.querySelector('video'), f;
        if (d && d.id) {
          f = document.createElement('iframe'); f.src = 'https://www.youtube-nocookie.com/embed/' + d.id + '?autoplay=1&playsinline=1&rel=0'; f.title = d.title; f.allowFullscreen = true; f.referrerPolicy = 'strict-origin-when-cross-origin';
          f.allow = 'accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share; fullscreen'; b.replaceWith(f); f.focus();
          document.querySelectorAll('.asked video').forEach(function (o) { o.pause(); });
        } else if (d) {
          v = document.createElement('video'); v.controls = v.playsInline = true; v.setAttribute('playsinline', ''); v.setAttribute('aria-label', d.title); v.src = d.src;
          var k = document.createElement('track'); k.kind = 'captions'; k.srclang = 'en'; k.label = 'English'; k.src = d.captionsSrc; v.appendChild(k); b.replaceWith(v);
        }
        if (v && t !== undefined) { if (v.readyState) v.currentTime = t; else v.addEventListener('loadedmetadata', function () { v.currentTime = t; }, { once: true }); }
        var r = box.getBoundingClientRect(); if (r.top < 0 || r.bottom > innerHeight + 40) box.scrollIntoView({ block: 'center', behavior: matchMedia('(prefers-reduced-motion: reduce)').matches ? 'auto' : 'smooth' });
        if (v) { v.focus({ preventScroll: true }); var p = v.play(); if (p) p.catch(function () {}); }
      }
      document.querySelectorAll('.asked').forEach(function (s) {
        var box = s.querySelector('.pic');
        s.querySelector('.facade').addEventListener('click', function () { open(box); });
        s.querySelector('[data-plays]').addEventListener('click', function () { open(box); });
      });
      var fight = document.getElementById('johnathan-vs-dirkie');
      document.querySelectorAll('[data-t]').forEach(function (a) {
        a.addEventListener('click', function (e) {
          if (e.metaKey || e.ctrlKey || e.shiftKey) return;
          e.preventDefault(); open(fight, +a.dataset.t);
          document.querySelectorAll('[data-t]').forEach(function (c) { c.setAttribute('aria-current', c === a ? 'true' : 'false'); });
        });
      });
      var t = parseInt(new URLSearchParams(location.search).get('t'), 10);   // shared links: ?t=342
      if (t >= 0) open(fight, t);
    })();
    // The form writes one WhatsApp message. Only that message goes in the link.
    (function () {
      var f = document.querySelector('.req'), bubble = document.querySelector('.bubble'), start = f.elements.text.value;
      function write() {
        var e = f.elements, on = function (n) { return e[n].value.trim(); }, out = [start];
        [['Name', on('name')], ['From', on('from')], ['Weight', on('weight')], ['What I’ve done', on('done')], ['Rules', on('rules')], ['When', on('when')]].forEach(function (x) { if (x[1]) out.push(x[0] + ': ' + x[1]); });
        if (e.adult.checked) out.push('I’m 18 or older.');
        e.text.value = bubble.textContent = out.join('\\n');
      }
      f.addEventListener('input', write); f.addEventListener('submit', write);
      f.addEventListener('formdata', function (e) { Array.from(e.formData.keys()).forEach(function (k) { if (k !== 'text') e.formData.delete(k); }); });
      write();
    })();'''
render("fights-by-request/index.html", U, TITLE, DESC, "website", OG, "Fights by Request: Zac Crush in the ring between two fighters", nodes, main, SCRIPT, "a-blue")
print("built the Fights by Request page")
