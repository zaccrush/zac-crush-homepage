"""Checks the built site. Any problem stops the build with a list of what to fix."""
import collections, html, json, re, sys
from pathlib import Path
import xml.etree.ElementTree as ET
from nav import ROOT, site_pages

bad = []
def flag(page, msg): bad.append(f"{page}: {msg}")
pages = site_pages(); src = {p: (ROOT / p).read_text() for p in pages}; ids = {}
for p, s in src.items():
    body = re.sub(r"<script.*?</script>|<style.*?</style>", "", s, flags=re.S)
    found = re.findall(r'\sid="([^"]+)"', body); ids[p] = set(found)
    for k, n in collections.Counter(found).items():
        if n > 1: flag(p, f"id “{k}” used {n} times")
    if len(re.findall(r"<h1[ >]", body)) != 1: flag(p, "needs exactly one H1")
    if re.search(r"__[A-Z][A-Z_]+__", s): flag(p, "template marker left in the page")
    for tag in ("main", "header", "footer", "section", "nav", "ol", "ul", "dl", "figure"):
        if len(re.findall(rf"<{tag}[ >]", body)) != body.count(f"</{tag}>"): flag(p, f"unbalanced <{tag}>")
    for x in re.findall(r'<script type="application/ld\+json">(.*?)</script>', s, re.S):
        try: d = json.loads(x)
        except ValueError as e: flag(p, f"broken structured data: {e}"); continue
        for k, n in collections.Counter(n.get("@id") for n in d.get("@graph", [d]) if n.get("@id")).items():
            if n > 1: flag(p, f"structured data has {k} {n} times")
    for img in re.findall(r"<img [^>]+>", body):
        if "alt=" not in img: flag(p, "image without alt text")
    canon = re.search(r'<link rel="canonical" href="([^"]+)"', s); want = "https://zaccrush.com/" + p.replace("index.html", "")
    if not canon or canon[1] != want: flag(p, "canonical address is wrong or missing")
    og = re.search(r'<meta property="og:image" content="https://zaccrush.com/([^"]+)"', s)
    if not og or not (ROOT / og[1].split("?")[0]).exists(): flag(p, "share image is missing")
redirects = {l.split()[0] for l in (ROOT / "_redirects").read_text().splitlines() if l.strip() and not l.startswith("#")}
for p, s in src.items():
    for h in set(re.findall(r'(?:href|src)="(/[^"]*)"', s)):
        path, _, frag = html.unescape(h).partition("#"); path = path.split("?")[0]
        if path.startswith("//") or path in redirects: continue
        f = path.strip("/"); f = (f + "/index.html" if f else "index.html") if path.endswith("/") else f
        if not (ROOT / f).exists():
            if "/assets/audio/" not in path: flag(p, f"dead link {h}")
        elif frag and f in ids and frag not in ids[f]: flag(p, f"link to a missing section {h}")
for name, pat in (("title", r"<title>(.*?)</title>"), ("description", r'<meta name="description" content="(.*?)">')):
    seen = {}
    for p, s in src.items():
        m = re.search(pat, s)
        if not m: flag(p, f"no {name}"); continue
        if m[1] in seen: flag(p, f"same {name} as {seen[m[1]]}")
        seen[m[1]] = p
        if len(html.unescape(m[1])) > {"title": 75, "description": 200}[name]: flag(p, f"{name} is too long")
locs = {e.text for e in ET.parse(ROOT / "sitemap.xml").iter("{http://www.sitemaps.org/schemas/sitemap/0.9}loc")}
if len(locs) != len(pages): flag("sitemap.xml", f"lists {len(locs)} of {len(pages)} pages")
for f in ("llms.txt", "llms-full.txt"):
    for u in set(re.findall(r"https://zaccrush\.com(/[\w/-]*)", (ROOT / f).read_text())):
        t = u.strip("/"); t = t + "/index.html" if t else "index.html"
        if u.endswith("/") and not (ROOT / t).exists(): flag(f, f"dead link {u}")
# Zac's rule: he comes before Sov Men wherever the co-founders are named.
for p, s in [*src.items(), *((f, (ROOT / f).read_text()) for f in ("llms.txt", "llms-full.txt"))]:
    t = html.unescape(re.sub(r"<(?!/?(?:p|li|h\d|div|dd|dt)\b)[^>]+>", "", s))
    if re.search(r"\bSov(?: Men)?\s*(?:and|&|,|\+)\s*(?:Zac|I|me)\b|co-?found\w*[^.\n]*\bSov\b[^.\n]*\bwith Zac", t): flag(p, "names Sov Men before Zac Crush")
    if re.search(r'"founder":\s*\[\s*\{[^}]*"Sov Men"', s): flag(p, "structured data lists Sov Men before Zac Crush")
if bad: sys.exit("BUILD STOPPED\n" + "\n".join(" - " + b for b in bad))
print("checks passed:", len(pages), "pages")
