"""Builds the inside of the homepage (<main>) from templates/home.html. The head and structured data in index.html are edited by hand."""
import hashlib, json, re, sys
from shell import DATA, HERE, PLAY, ROOT, day, e_, expand, iso, pic
sys.path.insert(0, str(DATA))
from latest import LATEST as N
from news import NEWS as STORY
from schedule import HIDE, stops
import voices

from offers import NEWS, NEWS_JS, PAID, evolve

def at(html, pos): return re.sub(r' style="object-position:[^"]*"', "", html).replace("<img ", f'<img style="object-position:{pos}" ', 1) if pos else html   # where the faces are, for the wide crop
def player(v, sizes, label):
    own = f'data-src="{v["src"]}"' + (f' data-captions-src="{v["captions"]}"' if v.get("captions") else "") if v.get("src") else f'data-id="{v["id"]}"'
    return f'''<button class="facade" type="button" {own} data-title="{e_(v['title'])}" aria-label="{e_(label)}">{at(pic(v['pic'], sizes), v.get("pos"))}{PLAY}</button>'''
length = lambda v: f"{round(v['secs'] / 60)} min"
watch = f'''<a class="btn primary" href="https://www.youtube.com/watch?v={N['id']}" target="_blank" rel="noopener">Watch on YouTube</a>''' if N.get("id") else '''<button class="btn primary" type="button" data-plays="latest">Play the interview</button>'''
latest = f'''    <section class="latest t-mist torn" id="latest" aria-labelledby="h-latest" data-pop>
      <div class="wrap"><div class="spread">
        <div class="pic">{player(N, "(max-width: 800px) 100vw, 62vw", "Play the interview with " + N["guest"])}</div>
        <div class="leaf-r t-deep">
          <h2 id="h-latest">Latest interview</h2>
          <h3 class="nametape">{e_(N['guest'])}</h3>
          <p>{e_(N['line'])}</p>
          <div class="meta"><span>{e_(N['place'])}</span><time datetime="{N['date']}">{day(N['date'], True)}</time><span>{length(N)}</span></div>
          <div class="btns">{watch}<a class="btn" href="/interviews/">More interviews</a></div>
        </div>
      </div></div>
    </section>'''
# Crush News Now: the story is in _build/data/news.py
def crush_news(n):
    if not n: return ""
    facts = "".join(f"<div><dt>{e_(a)}</dt><dd>{e_(b)}</dd></div>" for a, b in n.get("facts", []))
    links = "".join(f'<a class="btn{"" if i else " primary"}" href="{u}">{e_(t)}</a>' for i, (u, t) in enumerate(n["links"]))
    return f'''    <section class="cnn torn" id="news" aria-labelledby="h-news">
      <div class="wrap">
        <div class="cnn-bar"><h2 id="h-news">Crush News Now</h2><p>{e_(n["tag"])} <time datetime="{n["date"]}">{day(n["date"], True)}</time></p></div>
        <article class="cnn-in">
          <a class="cnn-pic" href="{n["links"][0][0]}" tabindex="-1" aria-hidden="true">{at(pic(n["pic"], "(max-width: 900px) 100vw, 40vw"), n.get("pos"))}</a>
          <div>
            <h3>{e_(n["head"])}</h3>
            {f"<dl>{facts}</dl>" if facts else ""}
            <p>{e_(n["text"])}</p>
            <div class="btns">{links}</div>
          </div>
        </article>
      </div>
    </section>'''
# The paper. The pictures are drawn once by _build/paper/make.py; the look is assets/css/paper.css, which only this page loads.
stamp = lambda *fs: hashlib.sha1(b"".join(f.read_bytes() for f in fs)).hexdigest()[:8]
PP, PV = "/assets/img/paper/", "?v=" + stamp(*sorted((ROOT / "assets/img/paper").iterdir()))
def hill(n, h): return f'<picture class="{n}"><source type="image/avif" srcset="{PP}{n}-1200.avif{PV} 1200w, {PP}{n}-2400.avif{PV} 2400w" sizes="max(100vw, 1180px)"><img decoding="async" fetchpriority="low" src="{PP}{n}-1200.webp{PV}" srcset="{PP}{n}-1200.webp{PV} 1200w, {PP}{n}-2400.webp{PV} 2400w" sizes="max(100vw, 1180px)" alt="" width="2400" height="{h}"></picture>'
RIDER = (HERE / "paper/rider.svg").read_text().strip()
# One stamp for the opening film and its stills: it changes with the files, so nobody keeps an old cut from a cache.
FILM = hashlib.sha1(b"".join(f.read_bytes() for f in sorted((ROOT / "assets/video").glob("film-*")))).hexdigest()[:8]
main = expand((HERE / "templates/home.html").read_text()).replace("{{play}}", PLAY).replace("__FAR__", hill("far", 820)).replace("__MID__", hill("mid", 560)).replace("__FRONT__", hill("front", 300)).replace("__RIDER__", RIDER).replace("__P__", PP).replace("__V__", PV).replace("__CRUSHNEWS__", crush_news(STORY)).replace("__LATEST__", latest).replace("__STOPS__", stops().replace('class="t-deep"', 'class="t-deep torn stubs" data-pop', 1).replace("Full schedule</a>", 'Full schedule</a> <a class="lnk" href="/where-is-zac/">Where is Zac today?</a>')).replace("__NEWS__", NEWS.replace('class="t-blue"', 'class="t-blue torn post"', 1).replace("asking calm", "letter").replace("</form>", '</form>\n        <div class="pocket" aria-hidden="true"><span class="stamp st-saigon"></span></div>')).replace("__EVOLVE__", evolve("home")).replace("__PAID__", PAID).replace("__FILM__", FILM).rstrip()
SCRIPT = '''  <script>
    document.getElementById('yr').textContent = new Date().getFullYear();
    // The opening film: a still first, then the loop starts by itself, for everyone (Zac's call; the pause button stays on screen).
    // Only data saver waits for a tap. If a browser blocks the start, the first touch, scroll or key starts it.
    (function () {
      var film = document.getElementById('film'), hold = film.querySelector('.hold'), v = document.createElement('video'), held = false, seen = true;
      var base = '/assets/video/film-' + (matchMedia('(max-width: 800px), (max-aspect-ratio: 1/1)').matches ? 'tall' : 'wide');
      v.muted = v.defaultMuted = v.loop = v.autoplay = v.playsInline = true; ['muted', 'autoplay', 'loop', 'playsinline'].forEach(function (a) { v.setAttribute(a, ''); });
      v.preload = 'auto'; v.tabIndex = -1; v.setAttribute('aria-hidden', 'true'); v.disableRemotePlayback = true;
      function load() {
        if (v.parentNode) return;
        // 1440p in AV1, or HEVC for Apple devices without it; H.264 for the rest. A slow connection gets the light one.
        var c = navigator.connection || {}, slow = /^(slow-2g|2g|3g)$/.test(c.effectiveType);   // not c.downlink: Chrome guesses it low on a first visit
        (slow ? [['-lite.webm', 'video/webm; codecs="av01.0.08M.08"'], ['.mp4', 'video/mp4']]
              : [['.webm', 'video/webm; codecs="av01.0.12M.08"'], ['-hevc.mp4', 'video/mp4; codecs="hvc1.1.6.L150.B0"'], ['.mp4', 'video/mp4']]).forEach(function (t) { var s = document.createElement('source'); s.src = base + t[0] + '?v=__FILM__'; s.type = t[1]; v.appendChild(s); });
        film.querySelector('.reel').appendChild(v);
        if (!slow) keepUp();
      }
      // The film runs at 60 frames a second. A machine that keeps dropping them gets the light one, from the same moment.
      function keepUp() {
        var last = null, bad = 0, id = setInterval(function () {
          var q = v.getVideoPlaybackQuality && v.getVideoPlaybackQuality(); if (!q || v.paused || document.hidden) { last = null; return; }
          var n = last ? q.totalVideoFrames - last[0] : 0, d = last ? q.droppedVideoFrames - last[1] : 0; last = [q.totalVideoFrames, q.droppedVideoFrames];
          if (n < 30) return; bad = d / n > .2 ? bad + 1 : 0; if (bad < 2) return;
          clearInterval(id); var t = v.currentTime; v.classList.remove('in'); while (v.firstChild) v.removeChild(v.firstChild);
          v.addEventListener('loadedmetadata', function () { v.currentTime = t; play(); }, { once: true });
          v.src = base + (v.canPlayType('video/webm; codecs="av01.0.08M.08"') ? '-lite.webm' : '.mp4') + '?v=__FILM__'; v.load();
        }, 2000);
      }
      function show(on) { film.classList.toggle('on', on); hold.setAttribute('aria-label', on ? 'Pause the video' : 'Play the video'); }
      function play() { load(); var p = v.play(); if (p) p.catch(function () { show(!v.paused); }); }
      function nudge() { if (!held && seen && v.paused && !document.hidden) play(); }
      v.addEventListener('playing', function () { v.classList.add('in'); show(true); }); v.addEventListener('pause', function () { show(false); }); v.addEventListener('canplay', nudge);
      hold.hidden = false; show(false);
      hold.addEventListener('click', function (e) { e.stopPropagation(); held = !v.paused; if (held) v.pause(); else play(); });
      if (navigator.connection && navigator.connection.saveData) { held = true; return; }
      // The still is painted before the film is fetched, so a slow phone has a picture at once.
      var still = film.querySelector('.reel img'), begin = function () { requestAnimationFrame(function () { setTimeout(function () { if (!held) play(); }, 60); }); };
      if (still.decode) still.decode().then(begin, begin); else begin();
      document.addEventListener('visibilitychange', nudge); window.addEventListener('pageshow', nudge);
      ['pointerdown', 'touchstart', 'keydown', 'scroll'].forEach(function (t) { window.addEventListener(t, function (e) { if (!e.target.closest || !e.target.closest('.hold')) nudge(); }, { passive: true }); });
      if (window.IntersectionObserver) new IntersectionObserver(function (e) { seen = e[0].isIntersecting; if (seen) nudge(); else if (v.parentNode) v.pause(); }).observe(film);
    })();
__HIDE__
    // Paper: a block stands up once, the first time it comes on screen. Without this script, or with Reduce Motion, it is already standing.
    (function () {
      if (!window.IntersectionObserver || matchMedia('(prefers-reduced-motion: reduce)').matches) return;
      document.documentElement.classList.add('pop');
      var io = new IntersectionObserver(function (es) { es.forEach(function (e) { if (e.isIntersecting) { e.target.classList.add('up'); io.unobserve(e.target); } }); }, { rootMargin: '0px 0px -22% 0px' });
      document.querySelectorAll('[data-pop]').forEach(function (n) { io.observe(n); });
    })();
__NEWS_JS__
    // Blocks that moved off the homepage on Dec 28, 2026: old links still land on them.
    (function () { var to = { voices: '/about/#voices', reach: '/work/', press: '/work/#press', work: '/work/', watch: '/highlights/', places: '/travels/', johnny: '/johnny-tri-nguyen/', showcase: '/beyond-the-fight/liam-resnekov/', 'your-story': '/the-jungle-grind/#your-story', 'bam-corner': '/road-to-vortex/#bam-corner' }[location.hash.slice(1)]; if (to) location.replace(to); })();
    // A video loads only when someone presses play: from YouTube, or one of our own files.
    document.querySelectorAll('.facade').forEach(function (b) {
      b.addEventListener('click', function () {
        var d = b.dataset, f = document.createElement(d.src ? 'video' : 'iframe');
        if (d.src) {
          f.controls = f.playsInline = true; f.setAttribute('playsinline', ''); f.setAttribute('aria-label', d.title); f.preload = 'auto';
          if (d.captionsSrc) { var t = document.createElement('track'); t.kind = 'captions'; t.srclang = 'en'; t.label = 'English'; t.src = d.captionsSrc; f.appendChild(t); }
          f.src = d.src; f.addEventListener('play', function () { document.querySelectorAll('.latest video, .today video').forEach(function (o) { if (o !== f) o.pause(); }); });
          b.replaceWith(f); f.focus(); var p = f.play(); if (p) p.catch(function () {}); return;
        }
        f.src = 'https://www.youtube-nocookie.com/embed/' + (d.list ? 'videoseries?list=' + d.list + '&' : d.id + '?') + (d.start ? 'start=' + d.start + '&' : '') + 'autoplay=1&playsinline=1&rel=0&enablejsapi=1';
        f.title = d.title; f.allow = 'autoplay; encrypted-media; picture-in-picture; web-share; fullscreen'; f.allowFullscreen = true; f.referrerPolicy = 'strict-origin-when-cross-origin';
        b.replaceWith(f); f.focus();
      });
    });
    document.querySelectorAll('[data-plays]').forEach(function (b) {
      b.addEventListener('click', function () {
        var pic = document.getElementById(b.dataset.plays).querySelector('.pic'), go = pic.querySelector('.facade'), v = pic.querySelector('video'), r = pic.getBoundingClientRect();
        if (r.top < 0 || r.bottom > innerHeight) pic.scrollIntoView({ block: 'center' });
        if (go) go.click(); else if (v) v.play();
      });
    });
  </script>'''
p = ROOT / "index.html"; s = p.read_text()
s = re.sub(r"<main>.*?</main>", lambda m: "<main>\n" + main + "\n  </main>", s, count=1, flags=re.S)
s = re.sub(r"(</footer>\s*)<script>.*?</script>", lambda m: m[1].rstrip() + "\n\n" + SCRIPT.replace("__FILM__", FILM).replace("__HIDE__", HIDE).replace("__NEWS_JS__", NEWS_JS), s, count=1, flags=re.S)
s = re.sub(r'(\s*<link rel="stylesheet" href="/assets/css/paper\.css[^>]*>)?\s*</head>', f'\n  <link rel="stylesheet" href="/assets/css/paper.css?v={stamp(ROOT / "assets/css/paper.css")}">\n</head>', s, count=1)
# the latest interview and the lesson, for search engines
SITE = "https://zaccrush.com"
def node(v, me):
    at = {"thumbnailUrl": SITE + v["thumb"], "contentUrl": SITE + v["src"], "url": SITE + "/#latest"} if v.get("src") else {"thumbnailUrl": f"https://i.ytimg.com/vi/{v['id']}/maxresdefault.jpg", "embedUrl": f"https://www.youtube.com/embed/{v['id']}", "url": f"https://www.youtube.com/watch?v={v['id']}"}
    return {"@type": "VideoObject", "@id": me, "name": v["title"], "description": v["desc"], **at, "uploadDate": v.get("up", v["date"]) + "T00:00:00+07:00", "duration": iso(v["secs"]), "inLanguage": "en",
            "actor": [{"@id": SITE + "/#zac"}, {"@type": "Person", "name": v["guest"]}]}
def ld(m):
    d = json.loads(m[2]); ids = [SITE + "/#latest-interview", SITE + "/#latest-lesson"]; vs = [node(v, i) for v, i in zip((N,), ids)]
    g = [n for n in d["@graph"] if n.get("@id") not in ids]; k = next(i for i, n in enumerate(g) if n.get("@type") == "WebPage")
    g[k]["video"] = [{"@id": v["@id"]} for v in vs]; g[k + 1:k + 1] = vs; d["@graph"] = g
    return m[1] + "\n" + json.dumps(d, indent=2, ensure_ascii=False) + "\n  " + m[3]
s = re.sub(r'(<script type="application/ld\+json">)\s*(.*?)\s*(</script>)', ld, s, count=1, flags=re.S)
p.write_text(s)
# In their words moved to About on Dec 28, 2026
a = ROOT / "about/index.html"; t = a.read_text()
t, n = re.subn(r"[ \t]*<!--voices-->.*?<!--/voices-->", lambda m: "    <!--voices-->\n" + voices.voices() + "\n    <script>\n" + voices.JS + "\n    </script>\n    <!--/voices-->", t, count=1, flags=re.S); assert n == 1
a.write_text(t)
print("home built")
