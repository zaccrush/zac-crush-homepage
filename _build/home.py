"""Builds the inside of the homepage (<main>) from templates/home.html. The head and structured data in index.html are edited by hand."""
import hashlib, json, re, sys
from shell import DATA, HERE, PLAY, ROOT, day, e_, expand, iso, pic
sys.path.insert(0, str(DATA))
from latest import LATEST as N, LESSON as L
from schedule import HIDE, stops
import say
from today import AGO, band
import fightweek, voices

FIGHT_WEEK = True      # Road to Vortex sits where Where is Zac today was (Zac, Dec 27, 2026). False puts it back.
TOP = fightweek.window() + "\n\n" + fightweek.corner() if FIGHT_WEEK else band()
from offers import NEWS, NEWS_JS, PAID, evolve, journey

MATCHES = [("LUoRhPot8Fc", "Zac Crush vs Larry Marsella", "UFC Fight Pass"),
           ("x8qRViODQzk", "Zac Crush vs Leonardo Souza", "ADCC Thailand"),
           ("MOakDTVDxVM", "Zac Crush beats Vietnam’s champion", "No-gi, absolute division")]
def match(i, t, sub):
    return f'''          <figure>
            <div class="screen"><button class="facade" type="button" data-id="{i}" data-title="{e_(t)}" aria-label="Play: {e_(t)}"><img src="https://i.ytimg.com/vi/{i}/maxresdefault.jpg" alt="" width="1280" height="720" loading="lazy">{PLAY}</button></div>
            <figcaption><h3>{e_(t)}</h3><p>{e_(sub)}</p></figcaption>
          </figure>'''
def player(v, sizes, label):
    own = f'data-src="{v["src"]}"' + (f' data-captions-src="{v["captions"]}"' if v.get("captions") else "") if v.get("src") else f'data-id="{v["id"]}"'
    return f'''<button class="facade" type="button" {own} data-title="{e_(v['title'])}" aria-label="{e_(label)}">{pic(v['pic'], sizes)}{PLAY}</button>'''
def paras(v, pad): return "\n".join(f"{pad}<p>{e_(w)}</p>" for w in v["words"])
length = lambda v: f"{round(v['secs'] / 60)} min"
lesson = f'''
      <div class="lesson t-mist">
        <div class="pic">{player(L, "(max-width: 800px) 100vw, (max-width: 1100px) 50vw, 31vw", "Play the lesson with " + L["guest"])}</div>
        <div>
          <h3>{e_(L['head'])}</h3>
{paras(L, "          ")}
          <div class="meta"><span>The lesson</span><span>{length(L)}</span></div>
        </div>
      </div>''' if L else ""
watch = f'''<a class="btn primary" href="https://www.youtube.com/watch?v={N['id']}" target="_blank" rel="noopener">Watch on YouTube</a>''' if N.get("id") else '''<button class="btn primary" type="button" data-plays="latest">Play the interview</button>'''
latest = f'''    <section class="half t-deep latest{' duo' if L else ''}" id="latest" aria-labelledby="h-latest">
      <div class="pic">{player(N, "(max-width: 800px) 100vw, 50vw", "Play the interview with " + N["guest"])}</div>
      <div>
        <h2 id="h-latest">Latest interview</h2>
        <h3 class="nametape">{e_(N['guest'])}</h3>
        <p class="said">“{e_(N['quote'])}”</p>
{paras(N, "        ")}
        <div class="meta"><span>{e_(N['place'])}</span><time datetime="{N['date']}">{day(N['date'], True)}</time><span>{length(N)}</span></div>
        <div class="btns">{watch}<a class="btn" href="/interviews/">More interviews</a></div>
      </div>{lesson}
    </section>'''
# One stamp for the opening film and its stills: it changes with the files, so nobody keeps an old cut from a cache.
FILM = hashlib.sha1(b"".join(f.read_bytes() for f in sorted((ROOT / "assets/video").glob("film-*")))).hexdigest()[:8]
main = expand((HERE / "templates/home.html").read_text()).replace("{{play}}", PLAY).replace("__TODAY__", TOP).replace("__REACH__", voices.reach()).replace("__VOICES__", voices.voices()).replace("__LATEST__", latest).replace("__STOPS__", stops()).replace("__JOURNEY__", journey(home=True)).replace("__NEWS__", NEWS).replace("__EVOLVE__", evolve("home")).replace("__PAID__", PAID).replace("__FILM__", FILM).replace("__MATCHES__", "\n".join(match(*m) for m in MATCHES)).rstrip()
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
      play();
      document.addEventListener('visibilitychange', nudge); window.addEventListener('pageshow', nudge);
      ['pointerdown', 'touchstart', 'keydown', 'scroll'].forEach(function (t) { window.addEventListener(t, function (e) { if (!e.target.closest || !e.target.closest('.hold')) nudge(); }, { passive: true }); });
      if (window.IntersectionObserver) new IntersectionObserver(function (e) { seen = e[0].isIntersecting; if (seen) nudge(); else if (v.parentNode) v.pause(); }).observe(film);
    })();
__HIDE__
__AGO__
__SAY__
__NEWS_JS__
    // The passport stamps land one after another as the road comes into view. On phones the panels unfold with the scroll (site.css) and each stamp lands on its own.
    (function () {
      var r = document.querySelector('.places'); if (!r || !window.IntersectionObserver || matchMedia('(prefers-reduced-motion: reduce)').matches) return;
      var tall = matchMedia('(max-width: 800px)').matches;
      r.classList.add('wait');
      var o = new IntersectionObserver(function (es) {
        es.filter(function (e) { return e.isIntersecting; }).forEach(function (e, k) {
          var p = e.target.closest('.place'); o.unobserve(e.target); p.style.setProperty('--d', k * .16 + 's'); p.classList.add('in');
        });
      }, tall ? { threshold: .6, rootMargin: '0px 0px -14% 0px' } : { threshold: .35 });
      r.querySelectorAll(tall ? '.place' : '.place h3').forEach(function (x) { o.observe(x); });
    })();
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
s = re.sub(r"(</footer>\s*)<script>.*?</script>", lambda m: m[1].rstrip() + "\n\n" + SCRIPT.replace("__FILM__", FILM).replace("__HIDE__", HIDE).replace("__AGO__", fightweek.WINDOW_JS if FIGHT_WEEK else AGO).replace("__SAY__", fightweek.GAME_JS if FIGHT_WEEK else say.JS).replace("__NEWS_JS__", NEWS_JS + "\n" + voices.JS), s, count=1, flags=re.S)
# the latest interview and the lesson, for search engines
SITE = "https://zaccrush.com"
def node(v, me):
    at = {"thumbnailUrl": SITE + v["thumb"], "contentUrl": SITE + v["src"], "url": SITE + "/#latest"} if v.get("src") else {"thumbnailUrl": f"https://i.ytimg.com/vi/{v['id']}/maxresdefault.jpg", "embedUrl": f"https://www.youtube.com/embed/{v['id']}", "url": f"https://www.youtube.com/watch?v={v['id']}"}
    return {"@type": "VideoObject", "@id": me, "name": v["title"], "description": v["desc"], **at, "uploadDate": v.get("up", v["date"]) + "T00:00:00+07:00", "duration": iso(v["secs"]), "inLanguage": "en",
            "actor": [{"@id": SITE + "/#zac"}, {"@type": "Person", "name": v["guest"]}]}
def ld(m):
    d = json.loads(m[2]); ids = [SITE + "/#latest-interview", SITE + "/#latest-lesson"]; vs = [node(v, i) for v, i in zip((N, L), ids) if v]
    g = [n for n in d["@graph"] if n.get("@id") not in ids]; k = next(i for i, n in enumerate(g) if n.get("@type") == "WebPage")
    g[k]["video"] = [{"@id": v["@id"]} for v in vs]; g[k + 1:k + 1] = vs; d["@graph"] = g
    return m[1] + "\n" + json.dumps(d, indent=2, ensure_ascii=False) + "\n  " + m[3]
s = re.sub(r'(<script type="application/ld\+json">)\s*(.*?)\s*(</script>)', ld, s, count=1, flags=re.S)
p.write_text(s)
print("home built")
