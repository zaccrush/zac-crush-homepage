"""Builds the inside of the homepage (<main>) from templates/home.html. The head and structured data in index.html are edited by hand."""
import re
from shell import HERE, PLAY, ROOT, e_, expand

MATCHES = [("LUoRhPot8Fc", "Zac Crush vs Larry Marsella", "UFC Fight Pass"),
           ("x8qRViODQzk", "Zac Crush vs Leonardo Souza", "ADCC Thailand"),
           ("MOakDTVDxVM", "Zac Crush beats Vietnam’s champion", "No-gi, absolute division")]
def match(i, t, sub):
    return f'''          <figure>
            <div class="screen"><button class="facade" type="button" data-id="{i}" data-title="{e_(t)}" aria-label="Play: {e_(t)}"><img src="https://i.ytimg.com/vi/{i}/maxresdefault.jpg" alt="" width="1280" height="720" loading="lazy">{PLAY}</button></div>
            <figcaption><h3>{e_(t)}</h3><p>{e_(sub)}</p></figcaption>
          </figure>'''
main = expand((HERE / "templates/home.html").read_text()).replace("{{play}}", PLAY).replace("__MATCHES__", "\n".join(match(*m) for m in MATCHES)).rstrip()
SCRIPT = '''  <script>
    document.getElementById('yr').textContent = new Date().getFullYear();
    // The opening film: a still first, then the loop, unless the visitor asked for less motion or less data.
    (function () {
      var film = document.getElementById('film'), hold = film.querySelector('.hold'), still = matchMedia('(prefers-reduced-motion: reduce)').matches, net = navigator.connection || {};
      var v = document.createElement('video'), base = '/assets/video/film-' + (matchMedia('(max-width: 800px), (max-aspect-ratio: 1/1)').matches ? 'tall' : 'wide');
      v.muted = v.loop = v.playsInline = true; v.setAttribute('muted', ''); v.setAttribute('playsinline', ''); v.preload = 'auto'; v.tabIndex = -1; v.setAttribute('aria-hidden', 'true');
      function load() {
        if (v.parentNode) return;
        [['.webm', 'video/webm; codecs="av01.0.08M.08"'], ['.mp4', 'video/mp4']].forEach(function (t) { var s = document.createElement('source'); s.src = base + t[0]; s.type = t[1]; v.appendChild(s); });
        film.querySelector('.reel').appendChild(v);
      }
      function show(on) { film.classList.toggle('on', on); hold.setAttribute('aria-label', on ? 'Pause the video' : 'Play the video'); }
      var held = false;
      function play() { load(); var p = v.play(); if (p) p.catch(function () { show(false); }); }
      v.addEventListener('playing', function () { v.classList.add('in'); show(true); }); v.addEventListener('pause', function () { show(false); });
      hold.hidden = false; show(false);
      hold.addEventListener('click', function () { held = !v.paused; if (held) v.pause(); else play(); });
      if (still || net.saveData || /2g/.test(net.effectiveType || '')) { held = true; return; }
      new IntersectionObserver(function (e) { if (e[0].isIntersecting) { if (!held) play(); } else if (v.parentNode) v.pause(); }).observe(film);
    })();
    // The passport stamps land one after another the first time the road comes into view.
    (function () {
      var r = document.querySelector('.places'); if (!r || !window.IntersectionObserver || matchMedia('(prefers-reduced-motion: reduce)').matches) return;
      r.classList.add('wait');
      new IntersectionObserver(function (e, o) { if (e[0].isIntersecting) { o.disconnect(); r.classList.add('go'); requestAnimationFrame(function () { r.classList.remove('wait'); }); } }, { threshold: .55 }).observe(r);
    })();
    // A YouTube video loads only when someone presses play.
    document.querySelectorAll('.facade').forEach(function (b) {
      b.addEventListener('click', function () {
        var d = b.dataset, f = document.createElement('iframe');
        f.src = 'https://www.youtube-nocookie.com/embed/' + (d.list ? 'videoseries?list=' + d.list + '&' : d.id + '?') + (d.start ? 'start=' + d.start + '&' : '') + 'autoplay=1&playsinline=1&rel=0';
        f.title = d.title; f.allow = 'autoplay; encrypted-media; picture-in-picture; web-share; fullscreen'; f.allowFullscreen = true; f.referrerPolicy = 'strict-origin-when-cross-origin';
        b.replaceWith(f); f.focus();
      });
    });
  </script>'''
p = ROOT / "index.html"; s = p.read_text()
s = re.sub(r"<main>.*?</main>", lambda m: "<main>\n" + main + "\n  </main>", s, count=1, flags=re.S)
s = re.sub(r"(</footer>\s*)<script>.*?</script>", lambda m: m[1].rstrip() + "\n\n" + SCRIPT, s, count=1, flags=re.S)
p.write_text(s)
print("home built")
