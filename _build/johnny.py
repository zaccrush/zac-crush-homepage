"""Builds /johnny-tri-nguyen/: Zac's two interviews with Johnny Tri Nguyen, the founder of Gods of Martial Arts, and who he is.

Both videos are our own files in assets/video/ (they aren't on YouTube). If they go up there later, add the YouTube id to the VideoObject.
Dates: GMA 02, the semifinals, was October 26, 2024 at GMA Arena; the finals were December 7, 2024 at The Grand Ho Tram (Znews, linked below).
Captions for the first are johnny-tri-nguyen-gma-02.vtt; the second has them in the picture. Two gym names in the first are too unclear to caption.
"""
from shell import CTA, PLAY, SITE, Z, crumbs, day, e_, faq, iso, person, pic, press, render, tc, website
import json, re
from shell import ROOT

U = f"{SITE}/johnny-tri-nguyen/"
TITLE = "Johnny Tri Nguyen Interviews with Zac Crush | Gods of Martial Arts"
DESC = "Zac Crush interviews Johnny Tri Nguyen, star of The Rebel, Liên Phong master and founder of Gods of Martial Arts (GMA), at the 2024 semifinals and finals in Vietnam."
V1 = dict(key="gma-02", file="johnny-tri-nguyen-gma-02", secs=189, date="2024-10-26", up="2026-12-22", pic="jtn", name="Johnny Tri Nguyen on Gods of Martial Arts, with Zac Crush (GMA 02)",
          desc="Before the first bell at GMA 02 in Ho Chi Minh City, Johnny Tri Nguyen tells Zac Crush what to look for in his Liên Phong fighters, how many gyms are on the card and what he wants Gods of Martial Arts to be.")
V2 = dict(key="finals", file="johnny-tri-nguyen-finals", secs=30, date="2024-12-07", up="2026-12-22", pic="jtn-final", name="Johnny Tri Nguyen on GMA in 2025, with Zac Crush (GMA finals)",
          desc="At the first Gods of Martial Arts finals, Johnny Tri Nguyen tells Zac Crush his plan for 2025: international fighters, tougher tests for the champions, and champions who can challenge each other directly.")
MOMENTS = [(0, "My first night at Gods of Martial Arts"), (42, "What to look for in the Liên Phong fighters"), (92, "How many gyms are in the building"), (150, "What Johnny wants GMA to be")]

def player(v, sizes, label, eager=""):
    vtt = f' data-captions-src="/assets/video/{v["file"]}.vtt"' if (ROOT / f'assets/video/{v["file"]}.vtt').exists() else ""
    return f'''<div class="pic" id="{v['key']}"><button class="facade" type="button" data-src="/assets/video/{v['file']}.mp4"{vtt} data-title="{e_(v['name'])}" aria-label="{e_(label)}">{pic(v['pic'], sizes, "", eager)}{PLAY}</button></div>'''
def ts(s): return f'<a class="ts" href="?t={s}" data-t="{s}" aria-label="Play from {tc(s)}">{tc(s)}</a>'

QA = [("Who is Johnny Tri Nguyen?", "A Vietnamese-American actor, stuntman and martial artist, born in Vietnam. He starred in The Rebel (2007), leads the Liên Phong MMA gym in Ho Chi Minh City and created Gods of Martial Arts.", None),
      ("What is Gods of Martial Arts?", "A professional MMA promotion in Vietnam, started by Johnny Tri Nguyen in 2024. Its Vietnamese name is Thần Võ Việt Nam. People call it GMA.", None),
      ("What does Johnny want GMA to be?", "A place that treats competitors and gyms well and gives the audience a spectacular night. He told Zac that fighters should feel comfortable and ready, because that makes a better show.", 150),
      ("What does Liên Phong mean?", "“Connecting winds.” It’s the martial arts style Johnny’s grandfather created, and the name of Johnny’s gym in District 7.", None),
      ("How does Zac Crush know Johnny?", "The Vietnam Grappling Podcast got Zac noticed by Johnny, who brought him into GMA. Zac became its first English commentator and hosted all 13 episodes of GMA Beyond The Fight.", None),
      ("When were these interviews filmed?", f"The first at GMA 02 in Ho Chi Minh City on {day(V1['date'])}, before the fights. The second at the finals at The Grand Hồ Tràm on {day(V2['date'])}.", None)]
SOURCES = [("The GMA semifinals, October 26, 2024 (Znews, in Vietnamese)", "https://znews.vn/dem-ban-ket-ruc-lua-tai-giai-mma-cua-johnny-tri-nguyen-post1506994.html"),
           ("Five champions at the first finals (Znews, in Vietnamese)", "https://znews.vn/giai-mma-cua-johnny-tri-nguyen-tim-ra-5-nha-vo-dich-moi-post1516622.html"),
           ("Three of the five belts for Liên Phong (Người Lao Động, in Vietnamese)", "https://tuoitre.vn/nld/than-vo-viet-nam-tim-ra-cac-nha-vo-dich-vo-duong-johnny-tri-nguyen-ap-dao-196241208112627457.htm"),
           ("Rebel with a Cause, a profile of Johnny (Oi Vietnam, 2013)", "https://oivietnam.com/2013/11/rebel-with-a-cause"),
           ("Johnny Trí Nguyễn (Wikipedia)", "https://en.wikipedia.org/wiki/Johnny_Tr%C3%AD_Nguy%E1%BB%85n")]
nl = "\n"
main = f'''    <section class="half t-deep latest talk" aria-labelledby="h-jtn">
      {player(V1, "(max-width: 800px) 100vw, 53vw", "Play the interview with Johnny Tri Nguyen at GMA 02", "eager")}
      <div>
        <nav class="crumbs" aria-label="Breadcrumb"><a href="/work/">Work</a><span aria-hidden="true">/</span><span aria-current="page">Johnny Tri Nguyen</span></nav>
        <h1 id="h-jtn">Johnny Tri Nguyen gave me the mic.</h1>
        <p class="lede">You may know him from The Rebel. I know him as the man behind Gods of Martial Arts. This was my first night at his show. Not long after, I was working there.</p>
        <div class="meta"><span>Ho Chi Minh City</span><time datetime="{V1['date']}">{day(V1['date'], True)}</time><span>3 min</span></div>
        <div class="btns"><button class="btn primary" type="button" data-plays="gma-02">Play the interview</button><a class="btn" href="#the-finals">Then the finals</a></div>
      </div>
    </section>

    <section aria-labelledby="h-ch">
      <div class="wrap">
        <h2 id="h-ch">Jump to a moment</h2>
        <ol class="chapters">
{nl.join(f'          <li><a href="?t={s}" data-t="{s}"><span class="ts">{tc(s)}</span><span>{e_(t)}</span></a></li>' for s, t in MOMENTS)}
        </ol>
        <figure class="pull"><blockquote>“Friendly for competitors, friendly for gyms, and spectacular for audience.”</blockquote><figcaption>Johnny, on what he wants GMA to be {ts(150)}</figcaption></figure>
      </div>
    </section>

    <section class="half flip t-blue latest talk pair" id="the-finals" aria-labelledby="h-fin">
      <div>
        <h2 id="h-fin">Six weeks later, confetti.</h2>
        <p>I caught him again at the finals at The Grand Hồ Tràm, with confetti all over the floor. Five champions got their belts that night. Johnny was already planning the next year.</p>
        <p>Bring in international fighters. Test the champions against them. Then let champions call each other out.</p>
        <div class="meta"><span>Hồ Tràm</span><time datetime="{V2['date']}">{day(V2['date'], True)}</time><span>30 sec</span></div>
        <div class="btns"><button class="btn primary" type="button" data-plays="finals">Play it</button></div>
      </div>
      {player(V2, "(max-width: 800px) 100vw, 58vw", "Play the interview with Johnny Tri Nguyen at the GMA finals")}
    </section>

    <section id="who" aria-labelledby="h-who">
      <div class="wrap two">
        <div class="prose">
          <h2 id="h-who">Who he is</h2>
          <p>Johnny Trí Nguyễn was born in Vietnam, left when he was nine and grew up in the United States. He did stunts on Spider-Man and Jarhead and fought Jet Li on screen in Cradle 2 the Grave.</p>
          <p>Then he went back to Vietnam and starred in The Rebel, with his brother Charlie Nguyễn directing.</p>
          <p>His grandfather created a martial arts style called Liên Phong, “connecting winds.” Johnny’s MMA gym in Saigon carries the name. In August 2024 he put on the first Gods of Martial Arts. When the first five belts were handed out that December, Liên Phong took three.</p>
        </div>
        <dl class="facts">
          <div><dt>On screen</dt><dd>The Rebel (2007), Clash (2009), Da 5 Bloods (2020)</dd></div>
          <div><dt>Stunts</dt><dd>Spider-Man, Jarhead</dd></div>
          <div><dt>Gym</dt><dd>Liên Phong, District 7, Ho Chi Minh City</dd></div>
          <div><dt>His show</dt><dd>Gods of Martial Arts, or Thần Võ Việt Nam, since 2024</dd></div>
        </dl>
      </div>
    </section>

    <section class="half t-deep" id="after" aria-labelledby="h-after">
      <div class="pic">{pic("gma-stage", "(max-width: 800px) 100vw, 47vw")}</div>
      <div>
        <h2 id="h-after">So I kept talking.</h2>
        <p class="lede">I became GMA’s first English commentator, then its Head of International Relations and matchmaker. I hosted 13 episodes of its podcast. And I got to stand in the ring and ask a fighter how it feels, minutes after he won. This is Rin Saroth of Cambodian Top Team, at GMA 09.</p>
        <div class="btns"><a class="btn primary" href="/beyond-the-fight/">GMA Beyond The Fight</a><a class="btn" href="/work/#gods-of-martial-arts">My work at GMA</a></div>
      </div>
    </section>

    <section id="answers" aria-labelledby="h-qa">
      <div class="wrap">
        <h2 id="h-qa">Quick answers</h2>
        <div class="answers">
{nl.join(f'          <div><h3>{e_(q)}</h3><p>{e_(a)}{(" " + ts(s)) if s is not None else ""}</p></div>' for q, a, s in QA)}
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

{CTA}'''
J = {"@id": U + "#johnny"}
johnny = {"@type": "Person", **J, "name": "Johnny Tri Nguyen", "alternateName": ["Johnny Trí Nguyễn", "Nguyễn Chánh Minh Trí"], "description": "Vietnamese-American actor, stuntman and martial artist; founder of Gods of Martial Arts (GMA) and head of Liên Phong MMA in Ho Chi Minh City.",
          "jobTitle": ["Actor", "Martial artist", "Founder of Gods of Martial Arts"], "sameAs": ["https://en.wikipedia.org/wiki/Johnny_Tr%C3%AD_Nguy%E1%BB%85n", "https://www.imdb.com/name/nm1248798/", "https://www.youtube.com/@JohnnyTriNguyenOfficial", "https://www.tiktok.com/@johnnytringuyen333"]}
workg = json.loads(re.search(r'<script type="application/ld\+json">\s*(\{.*?\})\s*</script>', (ROOT / "work/index.html").read_text(), re.S).group(1))["@graph"]
gma = {**next(n for n in workg if n.get("@id") == SITE + "/work/#gma"), "founder": J}
def video(v, clips=None):
    n = {"@type": "VideoObject", "@id": U + "#" + v["key"] + "-video", "name": v["name"], "description": v["desc"], "thumbnailUrl": f"{SITE}/assets/video/{v['file']}.jpg", "contentUrl": f"{SITE}/assets/video/{v['file']}.mp4",
         "url": U + ("" if clips else "#the-finals"), "uploadDate": v["up"] + "T00:00:00+07:00", "dateCreated": v["date"], "duration": iso(v["secs"]), "inLanguage": "en", "actor": [Z, J], "about": [J, {"@id": SITE + "/work/#gma"}], "author": Z}
    if clips: n["hasPart"] = [{"@type": "Clip", "name": t, "startOffset": s, "endOffset": clips[k + 1][0] if k + 1 < len(clips) else v["secs"], "url": f"{U}?t={s}"} for k, (s, t) in enumerate(clips)]
    return n
page = {"@type": "WebPage", "@id": U + "#page", "url": U, "name": TITLE, "description": DESC, "inLanguage": "en", "isPartOf": {"@id": website["@id"]}, "about": J, "author": Z, "breadcrumb": {"@id": U + "#breadcrumb"},
        "datePublished": "2026-12-22", "dateModified": "2026-12-22", "mainEntity": J, "video": [{"@id": U + "#gma-02-video"}, {"@id": U + "#finals-video"}], "hasPart": {"@id": U + "#answers"},
        "speakable": {"@type": "SpeakableSpecification", "cssSelector": ["#h-jtn", ".talk .lede"]}}
nodes = [person, website, page, johnny, video(V1, MOMENTS), video(V2), faq(U, QA), gma, *press, crumbs([("Zac Crush", SITE + "/"), ("Work", SITE + "/work/"), ("Johnny Tri Nguyen", U)])]
SCRIPT = '''    // Our own videos: each loads only when someone presses play, or picks a moment.
    (function () {
      function open(box, t) {
        var v = box.querySelector('video'), b = box.querySelector('.facade');
        if (!v) {
          v = document.createElement('video'); v.controls = v.playsInline = true; v.setAttribute('playsinline', ''); v.preload = 'auto'; v.setAttribute('aria-label', b.dataset.title);
          if (b.dataset.captionsSrc) { var k = document.createElement('track'); k.kind = 'captions'; k.srclang = 'en'; k.label = 'English'; k.src = b.dataset.captionsSrc; k.default = true; v.appendChild(k); }
          v.addEventListener('play', function () { document.querySelectorAll('.talk video').forEach(function (o) { if (o !== v) o.pause(); }); });
          v.src = b.dataset.src; b.replaceWith(v);
        }
        if (t !== undefined) { if (v.readyState) v.currentTime = t; else v.addEventListener('loadedmetadata', function () { v.currentTime = t; }, { once: true }); }
        var r = box.getBoundingClientRect(); if (r.top < 0 || r.bottom > innerHeight + 40) box.scrollIntoView({ block: 'center', behavior: matchMedia('(prefers-reduced-motion: reduce)').matches ? 'auto' : 'smooth' });
        v.focus({ preventScroll: true }); var p = v.play(); if (p) p.catch(function () {});
      }
      var first = document.getElementById('gma-02');
      document.querySelectorAll('.talk .facade').forEach(function (b) { b.addEventListener('click', function () { open(b.parentNode); }); });
      document.querySelectorAll('[data-plays]').forEach(function (b) { b.addEventListener('click', function () { open(document.getElementById(b.dataset.plays)); }); });
      document.querySelectorAll('[data-t]').forEach(function (a) {
        a.addEventListener('click', function (e) {
          if (e.metaKey || e.ctrlKey || e.shiftKey) return;
          e.preventDefault(); open(first, +a.dataset.t);
          document.querySelectorAll('.chapters a').forEach(function (c) { c.setAttribute('aria-current', c.dataset.t === a.dataset.t ? 'true' : 'false'); });
        });
      });
      var t = parseInt(new URLSearchParams(location.search).get('t'), 10);   // shared links: ?t=150
      if (t >= 0) open(first, t);
    })();'''
render("johnny-tri-nguyen/index.html", U, TITLE, DESC, "article", f"{SITE}/assets/og/johnny-tri-nguyen.jpg", "Zac Crush interviewing Johnny Tri Nguyen beside the GMA ring", nodes, main, SCRIPT, "a-blue")
print("built the Johnny Tri Nguyen page")
