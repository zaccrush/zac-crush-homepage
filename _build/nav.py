"""Menu, footer and shared structured data. sync() writes them into a finished page.

Header tabs: edit TABS here. Header: templates/header.html. Footer: templates/footer.html.
All styling is in /assets/css/site.css. Then run the build.
"""
import hashlib, json, pathlib, re, sys
from photos import refresh
from youtube import put as youtube_wall

ROOT = pathlib.Path(__file__).resolve().parents[1]
TABS = [("/interviews/", "Interviews"), ("/schedule/", "Schedule"), ("/the-jungle-grind/", '<span class="the">The&nbsp;</span>Jungle Grind'), ("/about/", "About")]      # four since Dec 29, 2026 (Zac said yes to the short menu everywhere); Work and Travels are in the footer
# pages that light up a tab they sit under
UNDER = {"/bam-bam/": "/the-jungle-grind/", "/vietnam-pro-wrestling/": "/work/", "/play/": "/work/", "/tools/": "/work/", "/fight-poster-maker/": "/work/", "/website-cost-calculator/": "/work/", "/grappling-events/": "/schedule/", "/grappling-events/street-jiu-jitsu/": "/schedule/", "/grappling-events/vietnam/": "/schedule/", "/jason-cavness/": "/work/", "/the-jungle-grind/bam/": "/the-jungle-grind/", "/the-jungle-grind/story/": "/the-jungle-grind/", "/cambodia/": "/travels/", "/malaysia/": "/travels/", "/vietnam/": "/travels/", "/thailand/": "/travels/", "/myanmar/": "/travels/", "/indonesia/": "/travels/", "/da-lat-superfights/": "/schedule/", "/road-to-vortex/": "/schedule/", "/vortex-pro/": "/schedule/", "/afc-ho-tram/": "/travels/", "/da-lat-superfights/vi/": "/schedule/", "/fights-by-request/": "/work/", "/fightbook-mma/": "/work/", "/sponsor/": "/work/", "/crush-combat/": "/work/", "/sponsor/vi/": "/work/", "/websites/": "/work/", "/pay/": "/book/", "/combat-matrix/": "/work/", "/films/": "/work/", "/highlights/": "/work/", "/techniques/": "/work/", "/techniques/front-headlock-seminar/": "/work/", "/techniques/leg-locks/": "/work/", "/high-school/": "/work/", "/interviews/mirko-horn/": "/interviews/", "/interviews/michael-hillebrand/": "/interviews/", "/interviews/jasper-paas/": "/interviews/", "/interviews/chris-kennedy/": "/interviews/", "/interviews/pato/": "/interviews/", "/gyms/": "/travels/", "/gyms/vietnam/": "/travels/", "/gyms/vietnam/lien-phong/": "/travels/", "/gyms/vietnam/ocean-club/": "/travels/", "/gyms/vietnam/arkain-grappling/": "/travels/", "/gyms/vietnam/team-shark-saigon/": "/travels/", "/gyms/vietnam/ram-muay-thai/": "/travels/", "/gyms/vietnam/gisdio/": "/travels/", "/gyms/vietnam/dragon-mma/": "/travels/", "/gyms/vietnam/soi-jiu-jitsu/": "/travels/", "/gyms/vietnam/thao-dien-jiu-jitsu/": "/travels/", "/gyms/vietnam/10th-planet-saigon/": "/travels/", "/gyms/vietnam/bjj-hoi-an/": "/travels/", "/gyms/vietnam/renzo-gracie-da-nang/": "/travels/", "/gyms/vietnam/ronin-bjj/": "/travels/", "/gyms/vietnam/vietnam-top-team/": "/travels/", "/gyms/vietnam/jiboia-martial-arts/": "/travels/", "/gyms/vietnam/saigon-sports-club/": "/travels/", "/gyms/cambodia/kick-center/": "/travels/", "/gyms/cambodia/cambodian-top-team/": "/travels/", "/gyms/cambodia/kiri-jiu-jitsu/": "/travels/", "/gyms/cambodia/mekong-grappling-club/": "/travels/", "/gyms/cambodia/coach-jackson/": "/travels/", "/gyms/cambodia/kong-mma/": "/travels/", "/gyms/cambodia/kingdom-fight-gym/": "/travels/", "/gyms/cambodia/kun-khmer-club/": "/travels/", "/gyms/cambodia/": "/travels/", "/gyms/malaysia/": "/travels/", "/gyms/indonesia/": "/travels/", "/johnny-tri-nguyen/": "/interviews/", "/story/": "/about/", "/faq/": "/about/"}

# BAM Media, The Jungle Grind's media partner: used on /the-jungle-grind/bam/
BAM_LINKS = [("BAM on TikTok", "https://www.tiktok.com/@bamkhmer01"), ("BAM on Facebook", "https://www.facebook.com/profile.php?id=61575654457813"),
             ("BAM Originals on Facebook", "https://www.facebook.com/profile.php?id=61591349822205"), ("bamcambodia.com", "https://www.bamcambodia.com/")]
# FightBook MMA, the US media partner: used on /fightbook-mma/
FIGHTBOOK_LINKS = [("fightbookmma.com", "https://www.fightbookmma.com/"), ("FightBook on Facebook", "https://www.facebook.com/FightBookMMA"),
                   ("FightBook on X", "https://x.com/FightBookMMA"), ("FightBook on LinkedIn", "https://www.linkedin.com/in/fightbookmma")]

TPL = ROOT / "_build/templates"
HEADER = (TPL / "header.html").read_text().rstrip()
FOOTER = (TPL / "footer.html").read_text().rstrip()
sys.path.insert(0, str(ROOT / "_build/data"))

NEWS_V = hashlib.sha1((ROOT / "assets/brand/crush-news-now.svg").read_bytes()).hexdigest()[:8]
def header_html(path):
    def tab(href, label):
        cur = ' aria-current="page"' if href == path else ' aria-current="true"' if (UNDER.get(path) or ("/about/" if path.startswith("/articles/") else "")) == href else ""
        return f'      <a href="{href}"{cur}>{label}</a>'
    mark = f'<img src="/assets/img/paper/news-initials-234.webp" alt="Crush News Now" width="234" height="111">' if path == "/" else f'<img src="/assets/brand/crush-news-now.svg?v={NEWS_V}" alt="Crush News Now" width="1000" height="560">'      # the front page has the letters C, N, N (Zac, Dec 30, 2026)
    news = f'      <a class="cnw-mark" href="/news/"{' aria-current="page"' if path == "/news/" else ""}>{mark}</a>'      # Zac, Dec 29, 2026: "put it up in the header"
    return HEADER.replace("__TABS__", "\n".join([news, *(tab(*t) for t in TABS)]))

def css_tag():
    """The stylesheet link. The hash changes with the file, so browsers never show an old one."""
    v = hashlib.sha1((ROOT / "assets/css/site.css").read_bytes()).hexdigest()[:8]
    w = hashlib.sha1((ROOT / "assets/js/play.js").read_bytes()).hexdigest()[:8]      # the player every video uses
    return f'<link rel="preload" href="/assets/fonts/archivo.woff2" as="font" type="font/woff2" crossorigin>\n  <link rel="stylesheet" href="/assets/css/site.css?v={v}">\n  <script defer src="/assets/js/play.js?v={w}"></script>'

# The icon links. Google wants an address that never changes, so these file names stay as they are and carry no ?v=.
# If the drawing ever changes, give the files a new name here and in logo.py: Cloudflare and Google both hold on to old ones.
ICONS = '''  <link rel="icon" href="/zac-crush-raised-192.png" type="image/png" sizes="192x192">
  <link rel="icon" href="/zac-crush-raised.svg" type="image/svg+xml" sizes="any">
  <link rel="apple-touch-icon" href="/zac-crush-raised-180.png">
  <link rel="manifest" href="/zac-crush.webmanifest">'''

PRESS = [
    {"@type": "PodcastEpisode", "@id": "https://zaccrush.com/work/#press-cavness",
     "name": "Zac Crush: Wrestling Coach, Events Organizer, Community Builder",
     "url": "https://cavnesshr.silvrback.com/zac-crush-wrestling-coach-events-organizer-community-builder-empowering-martial-arts-in-vietnam-sea-open-to-cross-industry-collaborations",
     "partOfSeries": {"@type": "PodcastSeries", "name": "The Jason Cavness Experience"}},
    {"@type": "Article", "@id": "https://zaccrush.com/work/#press-district0",
     "headline": "Zac Crush: Wrestling Your Fears & Conquering Life", "url": "https://www.district0.me/posts/zac-crush", "datePublished": "2025-10-27",
     "author": {"@type": "Person", "name": "Liam Langan"}, "publisher": {"@type": "Organization", "name": "District 0", "url": "https://www.district0.me/"}},
    {"@type": "NewsArticle", "@id": "https://zaccrush.com/work/#press-fightbook",
     "headline": "He Lost Nearly All of His First 50 Matches. Then He Built a Stage for Everyone Else.",
     "url": "https://www.fightbookmma.com/zac-crush-saigon-superfights-vietnam/", "datePublished": "2026-12-23",
     "author": {"@type": "Person", "name": "Roberto Villa"}, "publisher": {"@type": "Organization", "name": "FightBook MMA", "url": "https://www.fightbookmma.com/"}},
]
KF_PRESS = [
    {"@type": "NewsArticle", "@id": "https://zaccrush.com/work/#press-cambodgemag",
     "headline": "Sports & Kun Khmer: KF Arena Raises the Curtain, Sov Men's Ambitions Become Reality",
     "url": "https://www.cambodgemag.com/en/post/sports-kun-khmer-kf-arena-raises-the-curtain-sov-men-s-ambitions-become-reality",
     "publisher": {"@type": "Organization", "name": "Cambodge Mag"}},
    {"@type": "NewsArticle", "@id": "https://zaccrush.com/work/#press-cir",
     "headline": "BAM Media Expands into Live Sports with Exclusive Local Broadcasting Partnership for KF Arena's Kun Khmer Debut",
     "url": "https://cambodiainvestmentreview.com/2026/06/10/bam-media-expands-into-live-sports-with-exclusive-local-broadcasting-partnership-for-kf-arenas-kun-khmer-debut-on-june-24/",
     "publisher": {"@type": "Organization", "name": "Cambodia Investment Review"}},
]

def update_person(node):
    node["subjectOf"] = [{"@id": p["@id"]} for p in PRESS]
    node["mainEntityOfPage"] = "https://zaccrush.com/about/"
    node["homeLocation"] = {"@type": "Place", "name": "Southeast Asia", "sameAs": "https://en.wikipedia.org/wiki/Southeast_Asia"}  # Zac, Dec 26, 2026: "Make it SE Asia not Cambodia"
    for w in node.get("workLocation", []):
        if w.get("name") == "Cambodia": w["sameAs"] = "https://en.wikipedia.org/wiki/Cambodia"
        if w.get("name") == "Vietnam": w["sameAs"] = "https://en.wikipedia.org/wiki/Vietnam"
    node["subjectOf"] = [*({"@id": p["@id"]} for p in PRESS), {"@id": "https://zaccrush.com/cambodia/#page"}]
    return node

def fix_jsonld(html, extra_nodes_by_page=None):
    def repl(m):
        data = json.loads(m.group(1))
        graph = data.get("@graph", [])
        ids = {n.get("@id") for n in graph}
        person_full = False
        for n in graph:
            if n.get("@type") == "Person" and n.get("@id") == "https://zaccrush.com/#zac" and "name" in n:
                update_person(n); person_full = True
            if n.get("@id") == "https://kf-arena.com/#org":
                n["subjectOf"] = [{"@id": p["@id"]} for p in KF_PRESS]
        has_kf = any(n.get("@id") == "https://kf-arena.com/#org" for n in graph)
        for p in (PRESS if person_full else []) + (KF_PRESS if has_kf else []):
            if p["@id"] not in ids:
                graph.append(p)
        return '<script type="application/ld+json">\n' + json.dumps(data, indent=2, ensure_ascii=False) + '\n  </script>'
    return re.sub(r'<script type="application/ld\+json">\s*(\{.*?\})\s*</script>', repl, html, flags=re.S)

def footer_html(path):
    """The footer, with the link to the page you're on marked as current."""
    return FOOTER.replace(f'<li><a href="{path}">', f'<li><a href="{path}" aria-current="page">') if path != "/" else FOOTER

def renav(html, path):
    html = youtube_wall(refresh(html), path)
    html = re.sub(r' *<header class="site-header">.*?</header>', lambda m: header_html(path), html, count=1, flags=re.S)
    html = re.sub(r' *<footer class="site-footer.*?</footer>', lambda m: footer_html(path), html, count=1, flags=re.S)
    html = re.sub(r'(?: *<link rel="(?:icon|apple-touch-icon|manifest)"[^>]*>\n)+', lambda m: ICONS + "\n", html, count=1)
    return re.sub(r'(<link rel="preload" href="/assets/fonts/archivo[^>]*>\s*)?<link rel="stylesheet" href="/assets/css/site\.css[^>]*>(\s*<script defer src="/assets/js/play\.js[^>]*></script>)?', lambda m: css_tag(), html, count=1)

def typeset(html):
    """Straight apostrophes in the page's visible text become curly ones. Code, links and structured data stay as they are."""
    def text(m):
        parts = re.split(r"(<script.*?</script>|<!--.*?-->|<[^>]+>)", m[0], flags=re.S)
        return "".join(x if x.startswith("<") else re.sub(r"(?<=[^\W_])(?:'|&#x27;|&#39;)(?=\w)|(?<=s)(?:'|&#x27;|&#39;)(?=\s)", "’", x) for x in parts)
    return re.sub(r"<main.*?</main>", text, html, count=1, flags=re.S)

UNLISTED = {"small-plans/index.html"}      # up, but only for people with the link: no sitemap, no menu, noindex (Zac is watching these films first, Dec 31, 2026)
def site_pages():
    """Every page of the site, relative to the repo root. UNLISTED pages are left out."""
    return sorted(r for r in (p.relative_to(ROOT).as_posix() for p in ROOT.glob("**/index.html") if "_build" not in p.parts) if r not in UNLISTED)

VER = {}
def film_v(name):   # the first 256 KB and the size are enough: the index of the whole file sits at the front
    if name not in VER:
        f = ROOT / "assets/video" / name
        with f.open("rb") as o: VER[name] = hashlib.sha1(o.read(262144) + str(f.stat().st_size).encode()).hexdigest()[:8]
    return VER[name]
def stamp(html):
    """A new cut, or new sound, gets a new address, so nobody plays yesterday's copy (files under /assets/ are kept for a day). Addresses that already carry a ?v= are left alone unless this wrote them (?f=)."""
    def one(m): return m[0] if not (ROOT / "assets/video" / m[2]).exists() else f"{m[1]}/assets/video/{m[2]}?f={film_v(m[2])}{m[3]}"
    return re.sub(r'(["\'])/assets/video/([\w-]+\.mp4)(?:\?f=\w+)?((?:#[^"\']*)?["\'])', one, html)
def sync(rel):
    p = ROOT / rel; old = p.read_text()
    new = stamp(typeset(fix_jsonld(renav(old, "/" + rel.replace("index.html", "")))))
    if new != old: p.write_text(new)
