"""Menu, footer links and shared structured data. sync() writes them into a finished page.

To add a page to the footer or a tab to the header, edit TABS or SITE_PAGES here and run the build.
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

SITE_PAGES = '''<nav aria-label="Site pages">
      <ul>
        <li><a href="/work/">Work</a></li>
        <li><a href="/beyond-the-fight/">Beyond The Fight</a></li>
        <li><a href="/vietnam-grappling-podcast/">Vietnam Grappling Podcast</a></li>
        <li><a href="/saigon-superfights/">Saigon Superfights</a></li>
        <li><a href="/story/">My story</a></li>
        <li><a href="/cambodia/">Zac Crush in Cambodia</a></li>
        <li><a href="/about/">About</a></li>
        <li><a href="/about/#media-kit">Media kit</a></li>
        <li><a href="/faq/">FAQ</a></li>
        <li><a href="/book/">Book Zac</a></li>
        <li><a class="ext" href="https://thejunglegrind.com/" target="_blank" rel="noopener">The Jungle Grind ↗</a></li>
        <li><a class="ext" href="https://kf-arena.com/" target="_blank" rel="noopener">KF Arena ↗</a></li>
      </ul>
    </nav>'''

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

def renav(html, current):
    html = re.sub(r'<nav class="tabs mono" aria-label="Site">.*?</nav>', tabs_html(current), html, count=1, flags=re.S)
    html = re.sub(r'<nav aria-label="Site pages">.*?</nav>', SITE_PAGES, html, count=1, flags=re.S)
    return html

CURRENT_TAB = {"index.html": "/", "work/index.html": "/work/", "the-jungle-grind/index.html": "/the-jungle-grind/", "about/index.html": "/about/", "faq/index.html": "/faq/"}

def site_pages():
    """Every page of the site, relative to the repo root."""
    return sorted(p.relative_to(ROOT).as_posix() for p in ROOT.glob("**/index.html") if "_build" not in p.parts)

def sync(rel):
    p = ROOT / rel; old = p.read_text()
    new = fix_jsonld(renav(old, CURRENT_TAB.get(rel)))
    if new != old: p.write_text(new)
