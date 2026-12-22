"""What every generated page shares: paths, header, footer, CSS, structured data and small helpers.

The shared shell (header, CSS, Zac's Person node) is read from /about/index.html, so edit it there. The footer comes from templates/footer.html and footer.css.
"""
import datetime, html, json, pathlib, re

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parent
DATA = HERE / "data"
SITE = "https://zaccrush.com"
W = SITE + "/work/"
Z = {"@id": SITE + "/#zac"}
TPL = (HERE / "templates/page.html").read_text()
e_ = html.escape

def tc(s): h, r = divmod(s, 3600); m, x = divmod(r, 60); return f"{h}:{m:02d}:{x:02d}" if h else f"{m}:{x:02d}"
def iso(s): h, r = divmod(s, 3600); m, x = divmod(r, 60); return "PT" + (f"{h}H" if h else "") + (f"{m}M" if m else "") + (f"{x}S" if x else "")
def day(d, short=False):
    x = datetime.date.fromisoformat(d); return f"{x:%b} {x.day}, {x.year}" if short else f"{x:%B} {x.day}, {x.year}"
def mins(s): return round(s / 60)
def plain(h): return re.sub(r"<[^>]+>", "", h)

about = (ROOT / "about/index.html").read_text()
css = re.search(r"<style>\n(.*?)\n  </style>", about, re.S).group(1).split("    .about-hero .wrap")[0].rstrip()
header = re.search(r"(  <header class=\"site-header\">.*?</header>)", about, re.S).group(1).replace(' aria-current="page"', '')
footer = re.search(r"(  <footer class=\"site-footer.*?</footer>)", about, re.S).group(1)
g = json.loads(re.search(r'<script type="application/ld\+json">\s*(\{.*?\})\s*</script>', about, re.S).group(1))["@graph"]
person = next(n for n in g if n.get("@type") == "Person" and "name" in n and n.get("@id") == Z["@id"])
website = next(n for n in g if n.get("@type") == "WebSite")
press = [n for n in g if str(n.get("@id", "")).startswith("https://zaccrush.com/work/#press")]

def crumbs(items):
    return {"@type": "BreadcrumbList", "@id": items[-1][1] + "#breadcrumb", "itemListElement":
            [{"@type": "ListItem", "position": i, "name": n, "item": u} for i, (n, u) in enumerate(items, 1)]}
def faq(u, qa): return {"@type": "FAQPage", "@id": u + "#answers", "isPartOf": {"@id": u + "#page"}, "inLanguage": "en", "mainEntity":
            [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a, *_ in qa]}

CTA = '''    <section aria-labelledby="h-cta" style="border-bottom:0">
      <div class="wrap">
        <div class="kicker mono"><span class="gold">Book Zac</span><span><span class="dot pulse"></span>&nbsp; Taking dates</span></div>
        <h2 id="h-cta">Need a host <em>for your show?</em></h2>
        <p class="lede">Zac hosts interviews, podcasts and live events, and calls fights in English, anywhere in Southeast Asia.</p>
        <div class="btns mono">
          <a class="btn primary" href="/book/">Book Zac</a>
          <a class="btn" href="/work/">See the work</a>
        </div>
      </div>
    </section>'''
PLAY = '<span class="play" aria-hidden="true"><svg viewBox="0 0 12 14"><path d="M0 0L12 7L0 14Z" fill="currentColor"/></svg></span>'
SCRIPT = '''    (function () {
      var screen = document.getElementById('player'); if (!screen || !screen.dataset.id) return;
      function play(t, scroll) {
        var f = document.createElement('iframe');
        f.src = 'https://www.youtube-nocookie.com/embed/' + screen.dataset.id + '?autoplay=1&playsinline=1&rel=0&start=' + t;
        f.title = screen.dataset.title;
        f.allow = 'accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share; fullscreen';
        f.allowFullscreen = true;
        f.referrerPolicy = 'strict-origin-when-cross-origin';
        var old = screen.querySelector('iframe, .facade'); old.replaceWith(f);
        document.querySelectorAll('.chapters a').forEach(function (a) { a.setAttribute('aria-current', a.dataset.t === String(t) ? 'true' : 'false'); });
        if (scroll) screen.scrollIntoView({ behavior: matchMedia('(prefers-reduced-motion: reduce)').matches ? 'auto' : 'smooth', block: 'center' });
      }
      screen.querySelector('.facade').addEventListener('click', function () { play(+screen.dataset.start, false); });
      document.querySelectorAll('[data-t]').forEach(function (a) {
        a.addEventListener('click', function (e) {
          if (e.metaKey || e.ctrlKey || e.shiftKey) return;
          e.preventDefault(); play(+a.dataset.t, true);
        });
      });
      var t = parseInt(new URLSearchParams(location.search).get('t'), 10);   // shared links: ?t=762
      if (t >= 0) play(t, false);
    })();'''

def render(out, u, title, desc, ogtype, og, ogalt, graph, main, script="", extra_css=""):
    ld = json.dumps({"@context": "https://schema.org", "@graph": graph}, indent=2, ensure_ascii=False)
    h = TPL.replace("\n  </style>", extra_css + "  </style>", 1) if extra_css else TPL
    for k, v in {"__TITLE__": e_(title), "__DESC__": e_(desc), "__URL__": u, "__OGTYPE__": ogtype, "__OG__": og, "__OGALT__": e_(ogalt)}.items(): h = h.replace(k, v)
    h = h.replace("__SHARED_CSS__", css).replace("__JSONLD__", ld).replace("__HEADER__", header).replace("__FOOTER__", footer).replace("__MAIN__", main).replace("__SCRIPT__", script)
    p = ROOT / out; p.parent.mkdir(parents=True, exist_ok=True); p.write_text(h)
