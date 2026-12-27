"""Builds /vietnam-pro-wrestling/: Vietnam Pro Wrestling (VPW), a partner of Zac's, and Carey Wass, who called Saigon Superfights III and IV.
Zac asked on Dec 27, 2026: Carey, his LinkedIn, his YouTube, every VPW channel, and videos of him commentating at Saigon Superfights.

CALLS are moments in the event livestreams on the Vietnam Grappling Podcast channel, found in YouTube's own transcripts: (video, start, end). They play in place.
Names: only people Carey or Zac name on the microphone who are adults for certain. His partner at the desk and several grapplers were very young that day, so they aren't named.
TALKS are his own backstage interviews from VPW’s Halloween show, October 26, 2024, our own files (he said yes on Dec 28, 2026). No results there: the sources disagree. The words were typed from the recording, and a few of VTX’s are left out because nobody could make them out.
Accounts: only the ones on VPW's own Linktree and website, read on CHECKED. LinkedIn is Carey's own profile. We found no YouTube channel of his own: VPW's is where he is.
Facts about VPW come from its own site, its film's release news and Beyond The Fight Ep. 12. Founder: Rocky Huynh, with friends.
"""
from shell import CTA, PLAY, SITE, W, Z, crumbs, day, e_, faq, iso, person, press, render, website
from photos import pic

U = f"{SITE}/vietnam-pro-wrestling/"
CHECKED = "2026-12-27"
HOME = "https://www.vietnamprowrestling.com/"; LI = "https://www.linkedin.com/in/carey-wass/"; YT = "https://www.youtube.com/@VietnamProWrestling4Life"; TREE = "https://linktr.ee/vietnamprowrestling"
FILM = "https://www.vietslam.com/"
TITLE = "Vietnam Pro Wrestling (VPW) and Carey Wass x Zac Crush"
DESC = "Vietnam Pro Wrestling is a partner of Zac Crush. Watch VPW’s Carey Wass, the X-Pat, call Saigon Superfights, and find every VPW channel and his LinkedIn."
HERO = ("vrNz-ul0RQ8", 3089, 3132, "Zac Crush introduces Carey Wass at Saigon Superfights IV")
III, IV = "Saigon Superfights III", "Saigon Superfights IV"
CALLS = [("vpw-one-name", "vrNz-ul0RQ8", 1322, 1446, IV, "Madonna. Eminem. Dirkie.", "He gives a South African rugby player the biggest introduction of his life. The match ends the other way."),
         ("vpw-camera", "YI0Xs8Zj_e0", 3338, 3462, III, "A tribute to the cameraman", "An armbar, a tap, then the man filming it all: “wetter than the Niagara Falls during a thunderstorm.”"),
         ("vpw-choke", "YI0Xs8Zj_e0", 2984, 3064, III, "Submission of the day", "There was no such award. He gave it out anyway."),
         ("vpw-armbar", "YI0Xs8Zj_e0", 2862, 2962, III, "The armbar", "The second women’s match we ever put on, and he finds room for Ronda Rousey and a pair of sunglasses."),
         ("vpw-open", "ECje4ouAGU8", 783, 920, III, "Bygones", "First match of the day. Dirkie once stormed the VPW ring, and Carey has decided to forgive him on air."),
         ("vpw-iv", "vrNz-ul0RQ8", 490, 640, IV, "Opening bell", "The X-Pat says hello, and eleven matches begin.")]
TALKS = [("vpw-rocky", 62, "Rocky Huynh", "The founder and champion, with the belt on his shoulder. He never had a Halloween party until he threw one himself. This was the third."),
         ("vpw-ares", 42, "Ares", "The man Rocky has to beat in the main event. One chance to take his title back."),
         ("vpw-sid", 56, "Sid Nguyen", "Who is he fighting tonight? He won’t tell me. Then he tells me to keep my eyes on everybody."),
         ("vpw-vtx", 67, "VTX, the Vung Tau Experience", "A trick or treat street fight with The Classic Night first. Then a challenge to every tag team in the world.")]
RING = ("tHj2v3tgonA", 0, 0, "Zac Crush announces Saigon Superfights II at a Vietnam Pro Wrestling show")
RUMBLE = ("KhltwA9NjYY", 0, 0, "The Rumble 2026, Vietnam Pro Wrestling, with English commentary by Walker Stewart and the X-Pat")
FOLLOW = [("LinkedIn", "Carey Wass", LI), ("YouTube", "Vietnam Pro Wrestling", YT), ("Instagram", "@vietnam_prowrestling", "https://www.instagram.com/vietnam_prowrestling/"),
          ("Facebook", "Vietnam Pro Wrestling", "https://www.facebook.com/VietnamProWrestling"), ("TikTok", "@vietnamprowrestling", "https://www.tiktok.com/@vietnamprowrestling"), ("X", "@VietnamProWres", "https://x.com/VietnamProWres"),
          ("Website", "vietnamprowrestling.com", HOME), ("Tickets and links", "VPW’s Linktree", TREE), ("Learn to wrestle", "VPW Academy", "https://www.facebook.com/profile.php?id=61567891390392"),
          ("Shirts", "Pro Wrestling Tees", "https://www.prowrestlingtees.com/vietnamprowrestling"), ("More merch", "VPW Shop", "https://www.facebook.com/profile.php?id=61594722731300"), ("The film", "VietSlam", FILM)]
READ = [("VietSlam: Squashing the Cultural Gap", "The film", "The documentary about how VPW was built, produced by Chris Jericho. Out since July 14, 2026.", FILM),
        ("Rumble in the Jungle: the story of Vietnam Pro Wrestling", "Talk Is Jericho", "Rocky Huynh and the X-Pat tell it to Chris Jericho himself.", "https://www.webisjericho.com/talk-is-jericho-rumble-in-the-jungle-the-story-of-vietnam-pro-wrestling/"),
        ("Pro Wrestling & The World As Theatre", "District 0", "A long read on Carey, by another partner of mine.", "https://www.district0.me/posts/carey")]
QA = [("What is Vietnam Pro Wrestling?", "The first professional wrestling promotion in Vietnam, known as VPW and based in Ho Chi Minh City. It began in 2015 with a few fans training in gyms and dance studios, and now sells out its shows. In Vietnamese, pro wrestling is đấu vật biểu diễn."),
      ("Did Carey Wass commentate at Saigon Superfights?", "Yes, twice. He called Saigon Superfights III on March 16, 2025 and Saigon Superfights IV on June 15, 2025, both at RAM Muay Thai. Six of his calls play on this page."),
      ("How is Zac Crush connected to Vietnam Pro Wrestling?", "VPW is one of his partners. On August 17, 2024 it gave him its ring at a sold-out show to announce Saigon Superfights II. Carey Wass then called two of the Superfights, and was his guest on GMA Beyond The Fight."),
      ("Where can I watch Vietnam Pro Wrestling?", "Full matches are on VPW’s YouTube channel, some with English commentary. Live shows are in Ho Chi Minh City, and the next date and tickets are on VPW’s Linktree."),
      ("What is VietSlam about?", "How a small group of fans built professional wrestling in Vietnam. Its full name is VietSlam: Squashing the Cultural Gap, Chris Jericho produced it, and it came out on July 14, 2026."),
      ("How do I contact Carey Wass?", "On LinkedIn, where his profile says he is president of Vietnam Pro Wrestling. The link is on this page.")]
nl = "\n"
def box(v, picture, cls="", more=""):
    """One player. The photo is the button; the film takes its place, right there."""
    i, a, b, t = v
    return f'<div class="vpw-box{" " + cls if cls else ""}"{more}><button class="facade" type="button" data-id="{i}" data-a="{a}" data-b="{b}" data-title="{e_(t)}" aria-label="Play: {e_(t)}">{picture}{PLAY}</button></div>'
def talk(k, secs, h, line):
    return f'''          <li><div class="vpw-box"><button class="facade" type="button" data-src="/assets/video/{k}.mp4" data-cc="/assets/video/{k}.vtt" data-title="{e_(h)}, backstage with Zac Crush" aria-label="Play: {e_(h)}, backstage with Zac Crush">{pic(k, "(max-width: 700px) 100vw, 46vw", alt="")}{PLAY}</button></div>
            <h3>{e_(h)}</h3><p>{e_(line)}</p></li>'''
def call(p, i, a, b, ev, h, line):
    n = "iii" if ev == III else "iv"
    return f'''          <li>{box((i, a, b, f"{h}, Carey Wass at {ev}"), pic(p, "(max-width: 700px) 100vw, (max-width: 1100px) 50vw, 33vw", alt=""))}
            <h3>{e_(h)}</h3><p>{e_(line)}</p><a class="lnk" href="/saigon-superfights/{n}/">{ev}</a></li>'''
main = f'''    <section class="half t-deep latest asked vpw-hero" aria-labelledby="h-vpw">
      <div class="pic">{box(HERO, pic("vpw-desk", "(max-width: 800px) 100vw, 62vw", "", "eager"), "fill", ' id="player"')}</div>
      <div>
        <nav class="crumbs" aria-label="Breadcrumb"><a href="/work/">Work</a><span aria-hidden="true">/</span><span aria-current="page">Vietnam Pro Wrestling</span></nav>
        <h1 id="h-vpw" style="font-size:clamp(40px,4.2vw,72px)">Vietnam Pro Wrestling lent us its voice.</h1>
        <p class="lede">That voice is Carey Wass. In a wrestling ring he’s the X-Pat. At Saigon Superfights he sat down behind our microphone and made grappling sound like the biggest night of the year. VPW has been a really good partner.</p>
        <div class="btns"><button class="btn primary" type="button" data-plays>Meet Carey</button><a class="btn" href="{LI}" target="_blank" rel="noopener">His LinkedIn</a><a class="btn" href="{YT}" target="_blank" rel="noopener">VPW on YouTube</a></div>
      </div>
    </section>

    <section id="calls" aria-labelledby="h-calls">
      <div class="wrap">
        <h2 id="h-calls">Carey on the call.</h2>
        <p class="lede">Six moments from Saigon Superfights III and IV. Press one and it starts right where he does.</p>
        <ul class="vpw-calls">
{nl.join(call(*c) for c in CALLS)}
        </ul>
        <p class="note">From the event livestreams, March 16 and June 15, 2025, at RAM Muay Thai in Saigon.</p>
      </div>
    </section>

    <section class="t-mist" id="ring" aria-labelledby="h-ring">
      <div class="wrap two vpw-two">
        {box(RING, pic("vpw-ring", "(max-width: 960px) 100vw, 46vw"), "square")}
        <div class="prose">
          <h2 id="h-ring">First, they gave me their ring.</h2>
          <p>August 17, 2024. A sold-out VPW show in District 7. In the middle of it they handed me the microphone, with Carey standing there in the blue suit and Chelsey Cashwell holding her belt.</p>
          <p>I told their crowd about Saigon Superfights II, five weeks before it happened. They shared their stage and their fans with us.</p>
          <p>Carey’s advice shaped what came next: shorter shows, music, commentary, good photos and prize money, so grappling is fun even if you’ve never trained.</p>
          <div class="btns"><a class="btn primary" href="/beyond-the-fight/carey-wass/">Watch our long talk</a><a class="btn" href="/saigon-superfights/ii/">Saigon Superfights II</a></div>
        </div>
      </div>
    </section>

    <section id="backstage" aria-labelledby="h-back">
      <div class="wrap">
        <h2 id="h-back">Then I took the mic backstage.</h2>
        <p class="lede">October 26, 2024. Brawl Hallows’ Eve, VPW’s Halloween show in Saigon. I caught four of the acts before the bell.</p>
        <ul class="vpw-calls pair">
{nl.join(talk(*t) for t in TALKS)}
        </ul>
      </div>
    </section>

    <section class="t-mist" id="carey" aria-labelledby="h-carey">
      <div class="wrap two vpw-two flip">
        <div class="prose">
          <h2 id="h-carey">Who is the X-Pat?</h2>
          <p>Carey Wass is Canadian. He studied drama, moved to Saigon, went looking for people who loved wrestling as much as he did, and found a few of them practicing on a judo mat. Today he’s president of Vietnam Pro Wrestling, and its ring announcer.</p>
          <p>Rocky Huynh and a few friends started it. Carey is clear about who built it: the wrestlers did.</p>
          <div class="btns"><a class="btn primary" href="{LI}" target="_blank" rel="noopener">Connect with Carey on LinkedIn</a></div>
        </div>
        <figure class="vpw-man">{pic("g-wass", "(max-width: 960px) 80vw, 34vw")}<figcaption class="nametape">Carey Wass</figcaption></figure>
      </div>
    </section>

    <section class="kh-follow vg-follow t-deep" id="follow" aria-labelledby="h-follow">
      <div class="wrap">
        <h2 id="h-follow">Follow VPW.</h2>
        <p class="duo-p">Every channel they have, and Carey’s own page first.</p>
        <ul>
{nl.join(f'          <li><a href="{e_(u)}" target="_blank" rel="noopener"><span class="net">{e_(n)}</span><b>{e_(h)}</b></a></li>' for n, h, u in FOLLOW)}
        </ul>
      </div>
    </section>

    <section id="watch" aria-labelledby="h-watch">
      <div class="wrap">
        <h2 id="h-watch">Now hear him at home.</h2>
        <p class="lede">The Rumble 2026, on VPW’s own channel. Carey explains the rules, then joins Walker Stewart on English commentary. At one point he climbs in himself.</p>
        <div style="margin-top:clamp(24px,3vw,44px)">{box(RUMBLE, f'<img src="https://i.ytimg.com/vi/{RUMBLE[0]}/maxresdefault.jpg" alt="Vietnam Pro Wrestling, The Rumble 2026" width="1280" height="720" loading="lazy" decoding="async">')}</div>
        <div class="press" style="margin-top:clamp(36px,4vw,64px)">
{nl.join(f'          <a href="{e_(u)}" target="_blank" rel="noopener"><span class="src">{e_(s)}</span><span class="hl">{e_(t)}</span><span class="why">{e_(w)}</span></a>' for t, s, w, u in READ)}
        </div>
      </div>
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
vpw = {"@type": "SportsOrganization", "@id": U + "#vpw", "name": "Vietnam Pro Wrestling", "alternateName": ["VPW", "Đấu Vật Biểu Diễn"], "sport": "Professional wrestling", "url": HOME, "foundingDate": "2015",
       "location": {"@type": "City", "name": "Ho Chi Minh City", "containedInPlace": {"@type": "Country", "name": "Vietnam"}}, "founder": {"@type": "Person", "name": "Rocky Huynh"},
       "sameAs": [u for n, _, u in FOLLOW if n in ("YouTube", "Instagram", "Facebook", "TikTok", "X")] + [TREE]}
carey = {"@type": "Person", "@id": SITE + "/beyond-the-fight/carey-wass/#guest", "name": "Carey Wass", "alternateName": ["Xavier Patrick", "The X-Pat"], "jobTitle": "President and ring announcer, Vietnam Pro Wrestling", "worksFor": {"@id": vpw["@id"]}, "sameAs": [LI]}
PUB = {"@type": "Organization", "name": "Vietnam Grappling Podcast", "url": "https://www.youtube.com/@VietnamGrapplingPodcast"}
def vid(i, name, desc, up, secs, clips):
    return {"@type": "VideoObject", "@id": f"{U}#video-{i}", "name": name, "description": desc, "thumbnailUrl": f"https://i.ytimg.com/vi/{i}/hqdefault.jpg", "uploadDate": up, "duration": iso(secs), "inLanguage": "en",
            "embedUrl": "https://www.youtube.com/embed/" + i, "url": "https://www.youtube.com/watch?v=" + i, "about": [{"@id": carey["@id"]}, Z],
            "hasPart": [{"@type": "Clip", "name": h, "startOffset": a, "endOffset": b, "url": f"https://www.youtube.com/watch?v={i}&t={a}s"} for h, a, b in sorted(clips, key=lambda c: c[1])]}
of = lambda i: [(c[5], c[2], c[3]) for c in CALLS if c[1] == i]
videos = [vid("vrNz-ul0RQ8", "Carey Wass calls Saigon Superfights IV", "The livestream of Saigon Superfights IV at RAM Muay Thai, June 15, 2025, with Carey Wass of Vietnam Pro Wrestling on commentary.", "2025-06-15T14:03:14-07:00", 3132, of("vrNz-ul0RQ8") + [("Zac Crush introduces Carey Wass", HERO[1], HERO[2])]),
          vid("YI0Xs8Zj_e0", "Carey Wass calls Saigon Superfights III", "Part two of the Saigon Superfights III livestream at RAM Muay Thai, March 16, 2025, with Carey Wass of Vietnam Pro Wrestling on commentary.", "2025-03-16T03:02:56-07:00", 9714, of("YI0Xs8Zj_e0"))]
videos += [{"@type": "VideoObject", "@id": f"{U}#{k}", "name": f"{h}, backstage with Zac Crush at VPW Brawl Hallows’ Eve", "description": line, "thumbnailUrl": f"{SITE}/assets/video/{k}.jpg", "contentUrl": f"{SITE}/assets/video/{k}.mp4", "url": U + "#backstage",
            "uploadDate": "2026-12-28T01:30:00+07:00", "dateCreated": "2024-10-26", "duration": iso(secs), "inLanguage": "en", "author": Z, "about": {"@id": vpw["@id"]}} for k, secs, h, line in TALKS]
page = {"@type": "WebPage", "@id": U + "#page", "url": U, "name": TITLE, "headline": "Vietnam Pro Wrestling lent us its voice.", "description": DESC, "inLanguage": "en", "isPartOf": {"@id": website["@id"]},
        "about": [{"@id": vpw["@id"]}, {"@id": carey["@id"]}, Z], "mainEntity": {"@id": vpw["@id"]}, "author": Z, "breadcrumb": {"@id": U + "#breadcrumb"}, "datePublished": CHECKED, "dateModified": "2026-12-28", "hasPart": [{"@id": U + "#answers"}] + [{"@id": v["@id"]} for v in videos]}
nodes = [person, website, page, vpw, carey, *videos, faq(U, QA), *press, crumbs([("Zac Crush", SITE + "/"), ("Work", W), ("Vietnam Pro Wrestling", U)])]
SCRIPT = '''    // Each photo turns into its film right where it is. Only one plays at a time.
    (function () {
      var on = null;
      function stop() { if (on) { on.frame.replaceWith(on.btn); on = null; } }
      function open(b) {
        stop();
        var d = b.dataset, f = document.createElement(d.src ? 'video' : 'iframe'); f.title = d.title;
        if (d.src) {                                                  // our own file
          f.controls = f.playsInline = true; f.src = d.src; var t = document.createElement('track'); t.kind = 'captions'; t.srclang = 'en'; t.label = 'English'; t.src = d.cc; f.append(t);
          b.replaceWith(f); on = { btn: b, frame: f }; f.addEventListener('ended', function () { if (on && on.frame === f) stop(); }); var p = f.play(); if (p) p.catch(function () {}); f.focus({ preventScroll: true }); return;
        } f.allowFullscreen = true; f.referrerPolicy = 'strict-origin-when-cross-origin';
        f.allow = 'accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share; fullscreen';
        f.src = 'https://www.youtube-nocookie.com/embed/' + d.id + '?autoplay=1&playsinline=1&rel=0&enablejsapi=1' + (+d.a ? '&start=' + d.a : '') + (+d.b ? '&end=' + d.b : '');
        b.replaceWith(f); on = { btn: b, frame: f }; f.focus({ preventScroll: true });
      }
      document.querySelectorAll('.vpw-box .facade').forEach(function (b) { b.addEventListener('click', function () { open(b); }); });
      var box = document.getElementById('player');
      document.querySelectorAll('[data-plays]').forEach(function (x) { x.addEventListener('click', function () {
        var b = box.querySelector('.facade'); if (b) open(b);
        var r = box.getBoundingClientRect(); if (r.top < 0 || r.bottom > innerHeight + 40) box.scrollIntoView({ block: 'center', behavior: matchMedia('(prefers-reduced-motion: reduce)').matches ? 'auto' : 'smooth' });
      }); });
    })();'''
render("vietnam-pro-wrestling/index.html", U, TITLE, DESC, "website", f"{SITE}/assets/og/vietnam-pro-wrestling.jpg", "Vietnam Pro Wrestling x Zac Crush: Carey Wass at the commentary desk", nodes, main, SCRIPT, "a-blue")
print("built the Vietnam Pro Wrestling page")
