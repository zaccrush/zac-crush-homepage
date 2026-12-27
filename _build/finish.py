"""Last step of the build: honest 'last updated' dates and sitemap.xml.

A page's date only moves when its own content (everything inside <main>) changes, so a footer edit doesn't mark the whole site as new.
Fingerprints live in data/dates.json.
"""
import datetime, hashlib, html, json, re
from nav import site_pages
from shell import DATA, ROOT, SITE
from youtube import strip

FIRST = ["index.html", "work/index.html", "travels/index.html", "where-is-zac/index.html", "about/index.html", "the-jungle-grind/index.html", "the-jungle-grind/bam/index.html", "fightbook-mma/index.html", "combat-matrix/index.html", "jason-cavness/index.html", "story/index.html", "cambodia/index.html", "vietnam/index.html", "thailand/index.html", "malaysia/index.html", "indonesia/index.html", "myanmar/index.html", "gyms/index.html", "gyms/vietnam/index.html", "gyms/vietnam/lien-phong/index.html", "gyms/vietnam/ocean-club/index.html", "gyms/cambodia/index.html", "gyms/malaysia/index.html", "gyms/indonesia/index.html", "faq/index.html", "book/index.html", "sponsor/index.html", "sponsor/investors/index.html", "crush-combat/index.html",
         "interviews/index.html", "films/index.html", "techniques/index.html", "techniques/front-headlock-seminar/index.html", "techniques/leg-locks/index.html", "bloopers/index.html", "interviews/mirko-horn/index.html", "interviews/michael-hillebrand/index.html", "interviews/jasper-paas/index.html", "interviews/chris-kennedy/index.html", "interviews/pato/index.html", "johnny-tri-nguyen/index.html", "saigon-superfights/index.html", "vietnam-grappling-invitational/index.html", "vietnam-grappling-podcast/index.html", "beyond-the-fight/index.html"]
VIDEO_LAST = {"work/index.html", "cambodia/index.html", "saigon-superfights/index.html"}   # overview pages only list videos that have no page of their own

def order():
    rest = [p for p in site_pages() if p not in FIRST]
    return FIRST + rest
def graph(s):
    out = []
    for x in re.findall(r'<script type="application/ld\+json">(.*?)</script>', s, re.S):
        d = json.loads(x); out += d.get("@graph", [d])
    return out

store = DATA / "dates.json"
dates = json.loads(store.read_text()) if store.exists() else {}
today = datetime.date.today().isoformat()
def card(m):
    """A share card's address changes with the picture, so Facebook, WhatsApp and Cloudflare never show an old one."""
    f = ROOT / m[2]; return m[1] + m[2] + (f"?v={hashlib.sha1(f.read_bytes()).hexdigest()[:8]}" if f.exists() else "")
for rel in site_pages():
    p = ROOT / rel; s = p.read_text()
    main = strip(re.search(r"<main.*?</main>", s, re.S).group(0))   # the YouTube wall is the same everywhere, so it doesn't count as new
    h = hashlib.sha1(main.encode()).hexdigest()[:12]
    if dates.get(rel, {}).get("content") != h:
        dates[rel] = {"content": h, "updated": today if rel in dates else dates.get(rel, {}).get("updated", today)}
    new = re.sub(r'("dateModified": ")\d{4}-\d\d-\d\d(")', rf"\g<1>{dates[rel]['updated']}\2", s)
    new = re.sub(r'(https://zaccrush\.com/)(assets/og/[\w.-]+\.jpg)(?:\?v=\w+)?', card, new)
    if new != s: p.write_text(new)
dates = {k: dates[k] for k in sorted(dates) if (ROOT / k).exists()}
store.write_text(json.dumps(dates, indent=1) + "\n")

# ---------- sitemap ----------
def x(s): return html.escape(html.unescape(s), quote=False)
def first(v): return v[0] if isinstance(v, list) else v
def secs(d):
    m = re.fullmatch(r"PT(?:(\d+)H)?(?:(\d+)M)?(?:(\d+)S)?", d); h, mi, se = (int(i or 0) for i in m.groups()); return h * 3600 + mi * 60 + se
def video(n):
    embed = f"<video:content_loc>{x(n['contentUrl'])}</video:content_loc>" if n.get("contentUrl") else f"<video:player_loc>{x(n['embedUrl'])}</video:player_loc>"
    out = ["    <video:video>", f"      <video:thumbnail_loc>{x(first(n['thumbnailUrl']))}</video:thumbnail_loc>", f"      <video:title>{x(n['name'])[:100]}</video:title>",
           f"      <video:description>{x(n['description'])}</video:description>", "      " + embed]
    if n.get("duration"): out.append(f"      <video:duration>{secs(n['duration'])}</video:duration>")
    if n.get("uploadDate"): out.append(f"      <video:publication_date>{n['uploadDate']}</video:publication_date>")
    return "\n".join(out + ["    </video:video>"])

claimed, vids = set(), {}
for rel in sorted(order(), key=lambda r: r in VIDEO_LAST):
    vids[rel] = []
    for n in graph((ROOT / rel).read_text()):
        if n.get("@type") != "VideoObject" or not n.get("thumbnailUrl") or not (n.get("embedUrl") or n.get("contentUrl")): continue
        key = n.get("embedUrl") or n["contentUrl"]
        if key in claimed: continue
        claimed.add(key); vids[rel].append(n)
out = ['<?xml version="1.0" encoding="UTF-8"?>',
       '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:image="http://www.google.com/schemas/sitemap-image/1.1" xmlns:video="http://www.google.com/schemas/sitemap-video/1.1">']
for rel in order():
    s = (ROOT / rel).read_text()
    loc = re.search(r'<link rel="canonical" href="([^"]+)"', s)[1]; og = re.search(r'<meta property="og:image" content="([^"]+)"', s)
    out += ["  <url>", f"    <loc>{loc}</loc>", f"    <lastmod>{dates[rel]['updated']}</lastmod>"]
    if og: out.append(f"    <image:image><image:loc>{og[1]}</image:loc></image:image>")
    out += [video(n) for n in vids[rel]] + ["  </url>"]
(ROOT / "sitemap.xml").write_text("\n".join(out + ["</urlset>"]) + "\n")
print("sitemap:", len(order()), "pages,", sum(map(len, vids.values())), "videos")
