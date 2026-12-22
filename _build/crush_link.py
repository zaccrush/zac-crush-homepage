"""Point every Crush Combat link at one address. usage: python3 _build/crush_link.py URL"""
import sys, pathlib, re
url = sys.argv[1]; roots = [pathlib.Path(__file__).resolve().parents[1]]
assert re.fullmatch(r"https://(www\.)?linkedin\.com/company/[\w%-]+/?|https://crushcombat\.com/", url), url
OLD = re.compile(r'(href="|"url": ")(https://crushcombat\.com/|https://(?:www\.)?linkedin\.com/company/[\w%-]+/?)(?="[^\n]*(?:Crush Combat|crushcombat\.com|Đà Nẵng)|",\s*\n\s*"location")')
label_new = "crushcombat.com ↗" if "crushcombat.com" in url else "Crush Combat on LinkedIn ↗"
n = 0
for r in roots:
    for f in sorted([*r.rglob("*.html"), *r.glob("_build/work.py")]):
        s = f.read_text(encoding="utf8")
        t, k = OLD.subn(lambda m: m[1] + url, s)
        t = re.sub(r'(rel="noopener">)(?:crushcombat\.com ↗|Crush Combat on LinkedIn ↗)', lambda m: m[1] + label_new, t)
        if t != s: f.write_text(t, encoding="utf8")
        n += k
print("links pointed:", n)
