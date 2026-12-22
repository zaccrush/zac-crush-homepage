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
    // A video loads only when someone presses play.
    document.querySelectorAll('.facade').forEach(function (b) {
      b.addEventListener('click', function () {
        var d = b.dataset, f;
        if (d.src) { f = document.createElement('video'); f.src = d.src; f.controls = f.autoplay = f.playsInline = true; f.style.cssText = 'width:100%;height:100%'; f.setAttribute('aria-label', d.title); }
        else {
          f = document.createElement('iframe');
          f.src = 'https://www.youtube-nocookie.com/embed/' + (d.list ? 'videoseries?list=' + d.list + '&' : d.id + '?') + 'autoplay=1&playsinline=1&rel=0';
          f.title = d.title; f.allow = 'autoplay; encrypted-media; picture-in-picture; web-share; fullscreen'; f.allowFullscreen = true; f.referrerPolicy = 'strict-origin-when-cross-origin';
        }
        b.replaceWith(f); f.focus();
      });
    });
  </script>'''
p = ROOT / "index.html"; s = p.read_text()
s = re.sub(r"<main>.*?</main>", lambda m: "<main>\n" + main + "\n  </main>", s, count=1, flags=re.S)
s = re.sub(r"(</footer>\s*)<script>.*?</script>", lambda m: m[1].rstrip() + "\n\n" + SCRIPT, s, count=1, flags=re.S)
p.write_text(s)
print("home built")
