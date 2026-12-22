"""Menu, footer and shared structured data. sync() writes them into a finished page.

Header tabs: edit TABS here. Footer: edit templates/footer.html and footer.css. Then run the build.
"""
import json, pathlib, re

ROOT = pathlib.Path(__file__).resolve().parents[1]
TABS = [("/", "Home"), ("/work/", "Work"), ("/the-jungle-grind/", "The Jungle Grind"), ("/about/", "About"), ("/faq/", "FAQ")]

def tabs_html(current):
    out = ['<nav class="tabs mono" aria-label="Site">']
    for i, (href, label) in enumerate(TABS, 1):
        cur = ' aria-current="page"' if href == current else ''
        out.append(f'      <a href="{href}"{cur}><span class="ch">{i:02d}</span>{label}</a>')
    out.append('    </nav>')
    return "\n".join(out)

TPL = ROOT / "_build/templates"
FOOTER = (TPL / "footer.html").read_text().rstrip()
FOOTER_CSS = (TPL / "footer.css").read_text()

PRESS = [
    {"@type": "PodcastEpisode", "@id": "https://zaccrush.com/work/#press-cavness",
     "name": "Zac Crush: Wrestling Coach, Events Organizer, Community Builder",
     "url": "https://cavnesshr.silvrback.com/zac-crush-wrestling-coach-events-organizer-community-builder-empowering-martial-arts-in-vietnam-sea-open-to-cross-industry-collaborations",
     "partOfSeries": {"@type": "PodcastSeries", "name": "The Jason Cavness Experience"}},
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
    node["subjectOf"] = [{"@id": PRESS[0]["@id"]}]
    node["mainEntityOfPage"] = "https://zaccrush.com/about/"
    node["homeLocation"]["sameAs"] = "https://en.wikipedia.org/wiki/Banlung"
    for w in node.get("workLocation", []):
        if w.get("name") == "Cambodia": w["sameAs"] = "https://en.wikipedia.org/wiki/Cambodia"
        if w.get("name") == "Vietnam": w["sameAs"] = "https://en.wikipedia.org/wiki/Vietnam"
    node["subjectOf"] = [{"@id": PRESS[0]["@id"]}, {"@id": "https://zaccrush.com/cambodia/#page"}]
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

def renav(html, current, path=""):
    html = re.sub(r'<nav class="tabs mono" aria-label="Site">.*?</nav>', lambda m: tabs_html(current), html, count=1, flags=re.S)
    html = re.sub(r'<footer class="site-footer.*?</footer>', lambda m: footer_html(path), html, count=1, flags=re.S)
    html = re.sub(r" *\/\* footer: from .*?/\* end footer \*/\n", "", html, flags=re.S)
    return html.replace("  </style>", FOOTER_CSS + "  </style>", 1)

CURRENT_TAB = {"index.html": "/", "work/index.html": "/work/", "the-jungle-grind/index.html": "/the-jungle-grind/", "about/index.html": "/about/", "faq/index.html": "/faq/"}

def site_pages():
    """Every page of the site, relative to the repo root."""
    return sorted(p.relative_to(ROOT).as_posix() for p in ROOT.glob("**/index.html") if "_build" not in p.parts)

def sync(rel):
    p = ROOT / rel; old = p.read_text()
    new = fix_jsonld(renav(old, CURRENT_TAB.get(rel), "/" + rel.replace("index.html", "")))
    if new != old: p.write_text(new)
