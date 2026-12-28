"""The outside judge: Google's Lighthouse on a phone (slow 4G, a processor four times slower), on the live site or on a test copy.

The session that built a page is a poor judge of it (Zac, Dec 28, 2026, from Felix Rieseberg's interview). Our own checks called the site
fine while, in this test, the painted headline on /websites/ blocked the page for nine seconds. So anything with a new script, effect,
typeface or big picture is judged here before it goes live, and the numbers are what gets reported.

    python3 _build/judge.py /websites/ /sponsor/                                    # some pages, on the live site
    python3 _build/judge.py --base https://deploy-preview-19--zaccrush.netlify.app /websites/
    python3 _build/judge.py --all                                                   # every page in the sitemap, about 13 seconds each

Needs Node, Lighthouse (`npm i lighthouse` in any folder, then LIGHTHOUSE=/that/folder/node_modules/.bin/lighthouse if it isn't on the
path) and Chrome (CHROME_PATH if Lighthouse can't find it). It installs nothing. It ends with an error when a page breaks a limit below.
Scores move a few points from run to run: judge by the limits, and run a page again before believing a small change.
"""
import json, os, re, shutil, subprocess, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
LIMITS = {"speed": 80, "blocked": 300, "picture": 4000, "shift": 0.05, "reach": 100}   # score, ms, ms, layout shift, accessibility score
# Not ours to fix: Cloudflare adds a line to robots.txt and a bot-check script to every page. They are Zac's settings in Cloudflare.
KNOWN = {"robots-txt": "Cloudflare's Content-Signal line in robots.txt", "deprecations": "Cloudflare's bot-check script"}

def run(url):
    tool = os.environ.get("LIGHTHOUSE") or shutil.which("lighthouse")
    if not tool: sys.exit("Lighthouse isn't installed: npm i lighthouse, then set LIGHTHOUSE to its path. Nothing was judged.")
    flags = "--headless=new --no-sandbox --disable-dev-shm-usage"
    proxy = os.environ.get("HTTPS_PROXY") or os.environ.get("https_proxy")
    if proxy: flags += f" --proxy-server={proxy}"
    out = subprocess.run([tool, url, "--quiet", "--output=json", "--output-path=stdout", "--only-categories=performance,accessibility,best-practices,seo", f"--chrome-flags={flags}"], capture_output=True, text=True, timeout=300)
    if out.returncode or not out.stdout.strip().startswith("{"): return None, (out.stderr or out.stdout)[-300:]
    return json.loads(out.stdout), ""

def judge(d):
    c, a = d["categories"], d["audits"]
    n = lambda k: a[k].get("numericValue") or 0
    got = dict(speed=round((c["performance"]["score"] or 0) * 100), reach=round(c["accessibility"]["score"] * 100), blocked=round(n("total-blocking-time")),
               picture=round(n("largest-contentful-paint")), shift=round(n("cumulative-layout-shift"), 3), weight=round(n("total-byte-weight") / 1024))
    broke = [f"{k} {got[k]} (limit {v})" for k, v in LIMITS.items() if (got[k] < v if k in ("speed", "reach") else got[k] > v)]
    other = []
    for cat in ("accessibility", "best-practices", "seo"):
        for ref in c[cat]["auditRefs"]:
            au = a[ref["id"]]
            if ref.get("weight") and au.get("score") is not None and au["score"] < 1 and ref["id"] not in KNOWN: other.append(f"{ref['id']}: {au['title']}")
    return got, broke, other

if __name__ == "__main__":
    args = sys.argv[1:]; base = "https://zaccrush.com"
    if "--base" in args: i = args.index("--base"); base = args[i + 1].rstrip("/"); del args[i:i + 2]
    pages = re.findall(r"<loc>https://zaccrush\.com(/[^<]*)</loc>", (ROOT / "sitemap.xml").read_text(encoding="utf-8")) if "--all" in args else [p for p in args if p.startswith("/")]
    if not pages: sys.exit(__doc__)
    print(f"{'page':44} speed reach blocked picture shift  weight")
    bad = 0
    for p in pages:
        d, why = run(base + p)
        if not d: print(f"{p:44} could not be judged: {why.strip()[-120:]}"); bad += 1; continue
        got, broke, other = judge(d)
        print(f"{p:44} {got['speed']:>5} {got['reach']:>5} {got['blocked']:>5}ms {got['picture'] / 1000:>5.1f}s {got['shift']:>5} {got['weight']:>6}KB" + ("   BROKE: " + "; ".join(broke) if broke else ""))
        for o in other: print(f"{'':44} also: {o}")
        bad += bool(broke)
    print("\nNot counted, because they are Cloudflare's: " + "; ".join(KNOWN.values()) + ".")
    if bad: sys.exit(f"{bad} of {len(pages)} pages broke a limit ({', '.join(f'{k} {v}' for k, v in LIMITS.items())}).")
    print(f"the judge passed {len(pages)} pages")
