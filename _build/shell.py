"""What every generated page shares: paths, header, footer, CSS, structured data and small helpers.

Zac's Person node is read from /about/index.html, so edit it there. Header and footer come from templates/header.html and footer.html (nav.py). Styles: /assets/css/site.css.
Photos: write {{pic NAME|SIZES|CLASS|eager}} in a template. See photos.py.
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
from nav import css_tag, footer_html, header_html
from photos import CTA, IMAGES, expand, pic
g = json.loads(re.search(r'<script type="application/ld\+json">\s*(\{.*?\})\s*</script>', about, re.S).group(1))["@graph"]
person = next(n for n in g if n.get("@type") == "Person" and "name" in n and n.get("@id") == Z["@id"])
website = next(n for n in g if n.get("@type") == "WebSite")
press = [n for n in g if str(n.get("@id", "")).startswith("https://zaccrush.com/work/#press")]

def crumbs(items):
    return {"@type": "BreadcrumbList", "@id": items[-1][1] + "#breadcrumb", "itemListElement":
            [{"@type": "ListItem", "position": i, "name": n, "item": u} for i, (n, u) in enumerate(items, 1)]}
def faq(u, qa): return {"@type": "FAQPage", "@id": u + "#answers", "isPartOf": {"@id": u + "#page"}, "inLanguage": "en", "mainEntity":
            [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a, *_ in qa]}

PLAY = '<span class="play" aria-hidden="true"><svg viewBox="0 0 12 14"><path d="M0 0L12 7L0 14Z" fill="currentColor"/></svg></span>'
SCRIPT = '''    (function () {
      var screen = document.getElementById('player'); if (!screen || !screen.dataset.id) return;
      function play(t, scroll) {
        var f = document.createElement('iframe');
        f.src = 'https://www.youtube-nocookie.com/embed/' + screen.dataset.id + '?autoplay=1&playsinline=1&rel=0&enablejsapi=1&start=' + t;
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

def render(out, u, title, desc, ogtype, og, ogalt, graph, main, script="", body=""):
    ld = json.dumps({"@context": "https://schema.org", "@graph": graph}, indent=2, ensure_ascii=False)
    path = "/" + out.replace("index.html", ""); h = TPL
    for k, v in {"__TITLE__": e_(title), "__DESC__": e_(desc), "__URL__": u, "__OGTYPE__": ogtype, "__OG__": og, "__OGALT__": e_(ogalt)}.items(): h = h.replace(k, v)
    h = h.replace("__CSS__", css_tag()).replace("__JSONLD__", ld).replace("__HEADER__", header_html(path)).replace("__FOOTER__", footer_html(path)).replace("<body>", f'<body class="{body}">' if body else "<body>").replace("__MAIN__", expand(main)).replace("__SCRIPT__", script)
    p = ROOT / out; p.parent.mkdir(parents=True, exist_ok=True); p.write_text(h)
