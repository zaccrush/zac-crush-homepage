"""Builds /bam-bam/: everything about Bam Bam on one page, fights first (Zac, Jan 1, 2027: "everything about Bam Bam... make this look awesome").

Rules for this page:
- The full fight is the first thing on the page (Zac, Jan 1, 2027: "Put the full fight at the top of that page, any credits you need"). The reel comes right after it, and real fights come before talking. The reel (assets/video/bam-bam-fight-reel.mp4, 72 s) is cut only from our own recordings and holds no broadcaster's picture.
- The full fight is the official livestream in YouTube's own player. Vortex said yes to us using all their footage (Zac, the same day), so keep the credit to Vortex and Bayon TV under the player.
- The official result first, and it stays a loss: 0-1 as a pro. The island fight is always called not sanctioned, and BAM Media set it up.
- His record has to match thejunglegrind.com/bam-bam. He is 30.
- The new venue: say only what Zac has confirmed (VENUE below). Never guess its name, place, size or date.
- No sponsorship ask and no pleading. Say what exists.
"""
import hashlib, sys
from shell import CTA, DATA, ROOT, SITE, Z, PLAY, crumbs, day, e_, iso, person, pic, press, render, website
sys.path.insert(0, str(DATA))
from films_list import FILMS
from superfights import thumb
U = f"{SITE}/bam-bam/"; V = "/assets/video/"; nl = "\n"
TITLE = "Bam Bam, MMA Fighter from Ratanakiri: Full Fight and Fight Reel"
DESC = "Bam Bam farmed coconuts on a river in Cambodia. Two months after his first lesson he fought three rounds as a pro. Watch the full fight, the fight reel and the film."
REEL = "bam-bam-fight-reel"; SECS = 72; UP = "2027-01-01T12:00:00+07:00"
LIVE = "xRyDJPANL5w"; WALK = 5285
MOVIE = next(f for f in FILMS if f["key"] == "coconut-farmer-to-fighter")
WA = "https://wa.me/15406180904?text=Hi%20Zac%2C%20I%20watched%20the%20Bam%20Bam%20page."
def ver(n): return f"{V}{n}?v={hashlib.sha1((ROOT / 'assets/video' / n).read_bytes()).hexdigest()[:8]}"
def own(f, name, photo, sizes, small=True, vtt=True, eager=False, ident="", loop=""):
    s = f' data-small="{ver(f + "-small.mp4")}"' if small else ""; c = f' data-vtt="{ver(f + ".vtt")}"' if vtt else ""
    return f'<div class="bbs-screen"{ident}><button class="facade" type="button" data-bbs="{ver(f + ".mp4")}"{s}{c} data-title="{e_(name)}" aria-label="Play {e_(name)}">{pic(photo, sizes, "", "eager" if eager else "")}{PLAY}</button>{loop}</div>'

CHAP = [(5285, "He walks out"), (5694, "Round one"), (5810, "Lift and takedown"), (6129, "Round two"), (6559, "Round three"), (6576, "The right hand lands"), (7045, "The decision")]
FIGHTS = [      # (date, who and where, result, what happened, (label, seconds in the reel or None))
    ("2026-12-28", "Varantak Chanreach, Road to Vortex", "Loss, decision", "His first professional MMA fight, 53 kg, at MPL Arena in Phnom Penh. He went all three rounds, put his opponent down with an overhand right in the third and won Takedown of the Night.", None),
    ("2026-12-18", "Bong Ah Run, the island fight", "Win, submission", "On Koh Horai, an island in the Sesan River, against a combat veteran with a black belt in Krav Maga. BAM Media set it up and it wasn’t a sanctioned fight.", 55),
    ("2026-12-11", "Meng, Kiri Super Fights 6", "Loss, armbar", "No-gi grappling in Phnom Penh, against Mekong Grappling Club.", 49),
    ("2026-11-14", "Two grappling matches, Phnom Penh", "Two losses", "Seven days after his first lesson, against more experienced men. He lifted one of them off the mat.", 42),
]
EVENTS = [      # (YouTube id, name, when and where, photo, page)
    ("uKvlMoGJFkY", "Saigon Superfights I", "2024-05-04", "Saigon", "bbs-ssf1", "/saigon-superfights/i/"),
    ("O1mOScdFwQE", "Saigon Superfights II", "2024-09-21", "Saigon", "cc-takedown", "/saigon-superfights/ii/"),
    ("YI0Xs8Zj_e0", "Saigon Superfights III", "2025-03-16", "Saigon", "vpw-armbar", "/saigon-superfights/iii/"),
    ("vrNz-ul0RQ8", "Saigon Superfights IV", "2025-06-15", "Saigon", "vpw-iv", "/saigon-superfights/iv/"),
    ("0YW7pBj_JG4", "Vietnam Grappling Invitational", "2025-06-22", "Hội An", "hoian", "/vietnam-grappling-invitational/"),
    ("U9AjTGtJJS8", "Saigon Superfights V", "2025-11-09", "Saigon", None, "/saigon-superfights/v/"),
]
NEXT = [("January 29", "Vortex Pro MMA League", "Cambodia", "/vortex-pro/"), ("February 13 and 14", "Cambodia Jiu-Jitsu National Championships", "Cambodia", "/schedule/"),
        ("February 20", "Da Lat Superfights, my own event", "Lâm Đồng, Vietnam", "/da-lat-superfights/"), ("February 27", "Street Jiu Jitsu Saigon", "Saigon, Vietnam", "/grappling-events/street-jiu-jitsu/")]

def fight(d, who, res, what, at):
    b = f'<button class="btn" type="button" data-reel="{at}">Watch it in the reel</button>' if at is not None else '<a class="btn primary" href="#full-fight">Watch the full fight</a>'
    return f'          <li><div><time datetime="{d}">{day(d)}</time><h3>{e_(who)}</h3></div><p class="bbs-res">{e_(res)}</p><p>{e_(what)}</p>{b}</li>'
def event(i, name, d, where, photo, u):
    still = pic(photo, "(max-width: 680px) 100vw, 31vw") if photo else f'<img src="{thumb(i)}" alt="{e_(name)}" width="1280" height="720" loading="lazy">'      # the event's own video cover
    return f'          <li><div class="bbs-screen"><button class="facade" type="button" data-bbs-id="{i}" data-title="{e_(name)}, the full event" aria-label="Play {e_(name)}, the full event">{still}{PLAY}</button></div><h3><a class="lnk" href="{u}">{e_(name)}</a></h3><p>{where}, {day(d)}</p></li>'

main = f'''    <section class="bbs-top t-deep" id="full-fight" aria-labelledby="h-bbs">
      <div class="wrap">
        <div class="bbs-say">
          <h1 id="h-bbs">Bam Bam</h1>
          <p class="lede">Until November 2026 he farmed coconuts on a river in the Cambodian jungle and had never played a sport. On December 28 he fought three rounds as a professional. This is the full fight.</p>
          <div class="btns"><button class="btn primary" type="button" data-live-at="{WALK}">Watch the full fight</button><button class="btn" type="button" data-reel="0">72-second reel</button></div>
        </div>
        <div class="bbs-hero"><div class="bbs-screen" id="live"><button class="facade" type="button" data-bbs-id="{LIVE}" data-t="{WALK}" data-title="Bam Bam against Varantak Chanreach, the full fight" aria-label="Play Bam Bam’s full fight">{pic("vx-faceoff", "(max-width: 900px) 100vw, 62vw", "", "eager")}{PLAY}</button></div>
        <ul class="bbs-chap" aria-label="Go to a moment in the fight">{"".join(f'<li><button type="button" data-live-at="{t}">{e_(n)}</button></li>' for t, n in CHAP)}</ul>
        <p class="bbs-cap">Bam Bam against Varantak Chanreach, Road to Vortex, MPL Arena, Phnom Penh. Varantak won the decision and Bam Bam won Takedown of the Night. Footage: Vortex, used with permission. Broadcast: <a href="https://www.youtube.com/watch?v={LIVE}&amp;t={WALK}s" target="_blank" rel="noopener">Bayon TV on YouTube</a>.</p></div>
      </div>
    </section>

    <section id="fight-reel" aria-labelledby="h-reel">
      <div class="wrap">
        <div class="head-row"><h2 id="h-reel">The fight reel</h2><p>72 seconds: Johnathan Lytle against Dirkie in MMA, grappling from my events, and Bam Bam’s own matches.</p></div>
        {own(REEL, "the fight reel, 72 seconds", "bbs-reel", "(max-width: 1240px) 100vw, 1160px", vtt=False, ident=' id="reel"', loop=f'<video class="bbs-loop" muted loop playsinline preload="none" aria-hidden="true" tabindex="-1" data-src="{ver("bam-bam-fight-loop.mp4")}"></video>')}
        <p class="bbs-cap">Music: “Juggernaut” by <a href="https://www.scottbuckley.com.au" target="_blank" rel="noopener">Scott Buckley</a>, <a href="https://creativecommons.org/licenses/by/4.0/" target="_blank" rel="noopener">CC BY 4.0</a>.</p>
      </div>
    </section>

    <section class="t-mist" id="fights" aria-labelledby="h-fights">
      <div class="wrap">
        <div class="head-row"><h2 id="h-fights">Every fight so far</h2><p>Five in just over six weeks. 0-1 as a professional.</p></div>
        <ol class="bbs-log">
{nl.join(fight(*f) for f in FIGHTS)}
        </ol>
        <blockquote class="bbs-q"><p>“Technically no experience, and then he took on almost an elite striker. So he did good.”</p><footer>Hun ChanReach, who runs Vortex, on the December 28 fight</footer></blockquote>
      </div>
    </section>

    <section id="more-fights" aria-labelledby="h-more">
      <div class="wrap">
        <div class="head-row"><h2 id="h-more">Fights I put on</h2><p>I’ve been making fights in Vietnam and Cambodia since 2024. These are my own events, filmed from start to finish.</p></div>
        {own("johnathan-vs-dirkie-full", "Johnathan Lytle against Dirkie, the whole MMA fight", "rq-hero", "(max-width: 1240px) 100vw, 1160px", small=False)}
        <h3 class="bbs-h3">Johnathan Lytle against Dirkie, MMA</h3>
        <p class="bbs-p">Saigon, April 16, 2025. About 115 kg against 69. The whole fight, 10 minutes and 36 seconds. Johnathan won in round two.</p>
        <ul class="bbs-events">
{nl.join(event(*x) for x in EVENTS)}
        </ul>
        <p class="bbs-p">I also ran the first Phnom Penh Superfights, in August 2026. It’s in the reel.</p>
      </div>
    </section>

    <section class="bbs-venue t-blue" id="ratanakiri" aria-labelledby="h-venue">
      <div class="bbs-half">
        <div class="pic">{pic("bbs-river", "(max-width: 900px) 100vw, 55vw")}</div>
        <div>
          <h2 id="h-venue">A new venue in Ratanakiri</h2>
          <p class="lede">It’s confirmed. We’re opening a venue in Bam Bam’s home province.</p>
          <p>Ratanakiri is in the far northeast of Cambodia, on the borders of Laos and Vietnam. The nearest airport is eight hours away. There was no martial arts gym in the province until we opened one in Banlung, where local people train for free.</p>
        </div>
      </div>
    </section>

    <section id="partners" aria-labelledby="h-partners">
      <div class="wrap">
        <div class="head-row"><h2 id="h-partners">Who we fight with</h2><p>Where the next fights come from.</p></div>
        <ul class="bbs-who">
          <li><div class="pic">{pic("talk-hun-chanreach", "(max-width: 680px) 100vw, 46vw")}</div><h3>Vortex</h3><p>Hun ChanReach runs Vortex and is one of my good friends. He’ll put our fighters on every event. Bam Bam was on Road to Vortex, and the Vortex Pro MMA League is next, on January 29.</p><p><a class="lnk" href="/vortex-pro/">Vortex Pro MMA League</a></p></li>
          <li><div class="pic">{pic("gma-stage", "(max-width: 680px) 100vw, 46vw")}</div><h3>Gods of Martial Arts</h3><p>I was the first English podcaster and commentator for GMA in Vietnam, hosted all 13 episodes of GMA Beyond The Fight, and was head of foreign relations and a matchmaker for its international series.</p><p><a class="lnk" href="/beyond-the-fight/">GMA Beyond The Fight</a></p></li>
          <li><h3>Vietnam</h3><p>I work with most of the big promotions there, and connect fighters to cards such as GMA, Angels Fighting Championship and LION Championship.</p><p><a class="lnk" href="/vietnam/">My work in Vietnam</a></p></li>
          <li><h3>Cambodia</h3><p>I co-founded KF Arena, a Kun Khmer promotion in Phnom Penh, and run The Jungle Grind in Ratanakiri, the gym and channel Bam Bam fights out of.</p><p><a class="lnk" href="/the-jungle-grind/">The Jungle Grind</a></p></li>
        </ul>
        <h3 class="bbs-h3" id="next">On the calendar, 2027</h3>
        <ul class="bbs-next">{"".join(f'<li><b>{d}</b><a class="lnk" href="{u}">{e_(n)}</a><span>{e_(w)}</span></li>' for d, n, w, u in NEXT)}</ul>
      </div>
    </section>

    <section class="t-deep" id="story" aria-labelledby="h-story">
      <div class="wrap">
        <div class="head-row"><h2 id="h-story">His story</h2><p>Bam Bam is 30 and Tampuon, one of the Indigenous peoples of Ratanakiri. I offered him a deal: swim to an island in the river with me and wrestle, and if he had what it takes, he could become a fighter. He could hardly swim. He said “Deal”, and we jumped in.</p></div>
        {own(MOVIE["file"], MOVIE["name"] + ", 5 minutes", MOVIE["pic"], "(max-width: 1240px) 100vw, 1160px")}
        <h3 class="bbs-h3">From Coconut Farmer to Fighter</h3>
        <p class="bbs-p">A five-minute film. {MOVIE["music"] if MOVIE["music"].startswith("Music") else "Music: " + MOVIE["music"]}.</p>
        <ul class="bbs-pics">
          <li>{pic("bam-river", "(max-width: 680px) 50vw, 24vw")}<p>The first lesson, on a sandbank in the Sesan River, early November.</p></li>
          <li>{pic("cc-bam", "(max-width: 680px) 50vw, 24vw")}<p>Seven weeks later he swam 800 meters across Yeak Laom lake, and 800 back.</p></li>
          <li>{pic("cc-island", "(max-width: 680px) 50vw, 24vw")}<p>December 18. His first win, on an island.</p></li>
          <li>{pic("vx-portrait", "(max-width: 680px) 50vw, 24vw")}<p>December 27. At the Road to Vortex weigh-in.</p></li>
        </ul>
      </div>
    </section>

    <section id="reach" aria-labelledby="h-reach">
      <div class="wrap">
        <div class="head-row"><h2 id="h-reach">Two months of numbers</h2><p>November and December 2026.</p></div>
        <dl class="bbs-num">
          <div><dt>1 million+</dt><dd>views across The Jungle Grind’s channels and BAM Media’s videos</dd></div>
          <div><dt>529,700</dt><dd>of them on BAM Media’s first video about us, on TikTok</dd></div>
          <div><dt>100+</dt><dd>videos on The Jungle Grind’s YouTube channel</dd></div>
          <div><dt>1 of 5</dt><dd>fighter places BAM Media pays for, for a year. Bam Bam has the first</dd></div>
        </dl>
        <blockquote class="bbs-q"><p>“Bam Bam has all the ingredients of someone we wanted, he looks great, has an incredible story, and now, everyone is talking about him, we are glad we sponsored him early, and have received millions of exposures for our brand because of him.”</p><footer>Brett Goulding, CEO of BAM Media, his sponsor, and a director of The Jungle Grind</footer></blockquote>
        <p class="bbs-p">In the press: <a class="lnk" href="https://www.fightbookmma.com/bam-bam-takedown-of-the-night-road-to-vortex/" target="_blank" rel="noopener">FightBook MMA on Takedown of the Night</a>. His <a class="lnk" href="https://thejunglegrind.com/bam-bam" target="_blank" rel="noopener">fighter profile</a> has every video.</p>
        <div class="btns"><a class="btn primary" href="{WA}" target="_blank" rel="noopener">WhatsApp Zac</a><a class="btn" href="/book/">Other ways to reach me</a></div>
      </div>
    </section>

{CTA}'''

# Videos play where they are. play.js stops a YouTube player when another video starts, and the other way round.
SCRIPT = r'''    (function () {
      var small = matchMedia('(max-width: 800px), (max-height: 500px)'), box = function (b) { return b.closest('.bbs-screen'); };
      function own(b, at) {
        var s = box(b), d = b.dataset, v = document.createElement('video'); v.controls = v.playsInline = true; v.setAttribute('playsinline', ''); v.setAttribute('aria-label', d.title); v.src = small.matches && d.small || d.bbs;
        if (d.vtt) { var t = document.createElement('track'); t.kind = 'captions'; t.srclang = 'en'; t.label = 'English'; t.src = d.vtt; v.append(t); }
        if (at) v.addEventListener('loadedmetadata', function () { v.currentTime = at; }, { once: true });
        v.addEventListener('play', function () { document.querySelectorAll('.bbs-screen video').forEach(function (o) { if (o !== v) o.pause(); }); });
        var l = s.querySelector('.bbs-loop'); if (l) l.remove(); b.hidden = true; s.append(v); v.play().catch(function () {}); v.focus({ preventScroll: true });
      }
      function tube(b, at) {
        var s = box(b), f = s.querySelector('iframe'), d = b.dataset; if (f) f.remove();
        document.querySelectorAll('.bbs-screen video').forEach(function (o) { o.pause(); });
        f = document.createElement('iframe'); f.title = d.title; f.allow = 'accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share; fullscreen'; f.allowFullscreen = true; f.referrerPolicy = 'strict-origin-when-cross-origin';
        f.src = 'https://www.youtube-nocookie.com/embed/' + d.bbsId + '?autoplay=1&playsinline=1&rel=0&enablejsapi=1' + (at ? '&start=' + at : ''); b.hidden = true; s.append(f);
      }
      function show(s) { s.scrollIntoView({ block: 'center', behavior: matchMedia('(prefers-reduced-motion: reduce)').matches ? 'auto' : 'smooth' }); }
      document.querySelectorAll('[data-bbs]').forEach(function (b) { b.addEventListener('click', function () { own(b); }); });
      document.querySelectorAll('[data-bbs-id]').forEach(function (b) { b.addEventListener('click', function () { tube(b, b.dataset.t); }); });
      var reel = document.getElementById('reel'), loop = reel.querySelector('.bbs-loop'), net = navigator.connection || {}, live = document.getElementById('live');
      if (!net.saveData && !matchMedia('(prefers-reduced-motion: reduce)').matches) addEventListener('load', function () {      // eight silent seconds of fighting behind the play button
        if (!loop.isConnected) return; loop.muted = true; loop.src = loop.dataset.src; loop.addEventListener('playing', function () { loop.classList.add('on'); });
        new IntersectionObserver(function (e) { if (!loop.isConnected) return; if (e[e.length - 1].isIntersecting) loop.play().catch(function () {}); else loop.pause(); }).observe(reel);
      });
      document.querySelectorAll('[data-reel]').forEach(function (b) { b.addEventListener('click', function () {
        var v = reel.querySelector('video:not(.bbs-loop)'), at = +b.dataset.reel; show(reel);
        if (v) { v.currentTime = at; v.play(); } else own(reel.querySelector('button'), at);
      }); });
      document.querySelectorAll('[data-live-at]').forEach(function (b) { b.addEventListener('click', function () { show(live); tube(live.querySelector('button'), b.dataset.liveAt); }); });
    })();'''
def video(key, f, name, desc, up, secs, poster, **more):
    return {"@type": "VideoObject", "@id": U + "#" + key, "name": name, "description": desc, "thumbnailUrl": f"{SITE}{V}{poster}.jpg", "contentUrl": f"{SITE}{V}{f}.mp4", "url": U, "uploadDate": up, "duration": iso(secs), "inLanguage": "en", "author": Z, **more}
bam = {"@type": "Person", "@id": U + "#bam-bam", "name": "Bam Bam", "url": U, "jobTitle": "MMA fighter", "description": "Tampuon fighter from Banlung, Ratanakiri, Cambodia. 0-1 in professional MMA after Road to Vortex, December 28, 2026.", "image": f"{SITE}/assets/img/z/cc-bam-1080.webp",
       "homeLocation": {"@type": "Place", "name": "Banlung, Ratanakiri, Cambodia"}, "affiliation": {"@type": "SportsOrganization", "name": "The Jungle Grind", "url": "https://thejunglegrind.com/"}, "sameAs": ["https://thejunglegrind.com/bam-bam"]}
page = {"@type": "ProfilePage", "@id": U + "#page", "url": U, "name": TITLE, "description": DESC, "inLanguage": "en", "isPartOf": {"@id": SITE + "/#website"}, "mainEntity": {"@id": bam["@id"]}, "author": Z, "breadcrumb": {"@id": U + "#breadcrumb"}, "video": {"@id": U + "#reel-video"}}
reel = video("reel-video", REEL, "Bam Bam: the fight reel", "Real fights from Cambodia and Vietnam in 72 seconds: MMA in Saigon, Phnom Penh Superfights, Saigon Superfights, and Bam Bam’s own matches.", UP, SECS, REEL)
render("bam-bam/index.html", U, TITLE, DESC, "profile", f"{SITE}/assets/og/bam-bam.jpg", "Bam Bam in red gloves with both hands raised on a river island", [person, website, page, bam, reel, *press, crumbs([("Zac Crush", SITE + "/"), ("Bam Bam", U)])], main, SCRIPT, "a-blue")
print("built /bam-bam/")
