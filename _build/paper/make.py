#!/usr/bin/env python3
"""Draws the paper on the homepage: python3 _build/paper/make.py   (run by hand; needs numpy, Pillow, Node and Playwright)

Everything is drawn once, here, so the page only loads pictures: no 3D library and nothing for a phone to work out.
Writes assets/img/paper/: far, mid and front (three torn hills, folded along their creases), name and name-tall
(ZAC CRUSH cut from paper), grain (a tile laid over flat paper) and tear (a torn edge, used as a mask in any colour).
"""
import pathlib, subprocess, sys, tempfile
import numpy as np
from PIL import Image, ImageDraw, ImageFilter

ROOT = pathlib.Path(__file__).resolve().parents[2]; OUT = ROOT / "assets/img/paper"
rng = np.random.default_rng(28)
INK, BLUE, PALE, WHITE = (10, 31, 58), (18, 73, 198), (150, 178, 226), (250, 251, 253)

def soft(a, r):
    lo, hi = float(a.min()), float(a.max()); im = Image.fromarray(np.uint8((a - lo) / max(hi - lo, 1e-6) * 255)).filter(ImageFilter.GaussianBlur(r))
    return np.asarray(im, np.float32) / 255 * (hi - lo) + lo
def cloud(w, h, cell):
    s = rng.random((h // cell + 3, w // cell + 3)).astype(np.float32)
    return np.asarray(Image.fromarray(s).resize((w, h), Image.BICUBIC)) - .5
def paper(w, h):
    """The surface: pulp clouds, tooth and a few long fibres, lit from the top left. About -1 to 1."""
    f = Image.new("L", (w, h), 128); d = ImageDraw.Draw(f)
    for _ in range(w * h // 5200):
        x, y, a, n = rng.random() * w, rng.random() * h, rng.random() * 6.3, 14 + rng.random() * 34
        b = a + rng.normal(0, .5); pts = [(x, y), (x + np.cos(a) * n, y + np.sin(a) * n), (x + np.cos(a) * n + np.cos(b) * n, y + np.sin(a) * n + np.sin(b) * n)]
        d.line(pts, fill=int(128 + rng.normal(0, 46)), width=1)
    z = (np.asarray(f.filter(ImageFilter.GaussianBlur(.8)), np.float32) - 128) / 40 + cloud(w, h, 5) * .9 + cloud(w, h, 14) * .8
    lit = np.zeros_like(z); lit[1:, 1:] = z[1:, 1:] - z[:-1, :-1]
    return lit * .8 + cloud(w, h, 90) * .55
def rough(w, amp):
    x = np.zeros(w, np.float32)
    for cell, a in ((160, 1), (46, .6), (15, .42), (5, .3), (2, .16)): x += cloud(w, 1, cell)[0] * a
    return x * amp

def hill(name, w, h, peaks, base, colour, lip, fade=False, smooth=None):
    """peaks: (x, height, left width, right width). The tallest tent wins, and every side of a tent is one fold."""
    X = np.arange(w, dtype=np.float32); Y = np.arange(h, dtype=np.float32)[:, None]
    if smooth is None:
        t = np.stack([p[1] * np.clip(1 - np.where(X < p[0], (p[0] - X) / p[2], (X - p[0]) / p[3]), 0, 1) ** .94 for p in peaks] + [np.full(w, base, np.float32)])
        top = h - t.max(0); who = t.argmax(0)
    else: top, who = smooth(X), np.zeros(w, int)
    edge = top + rough(w, 20) + 12; lipw = np.clip(lip * (1 + rough(w, 2.2)), 2, None)
    # each fold runs down from its peak at a slant, so the sheet looks creased and not striped
    shade = np.zeros((h, w), np.float32)
    if smooth is None:
        for i, p in enumerate(peaks):
            slant = p[0] + (Y - (h - p[1])) * (.20 if i % 2 else -.17) + rough(h, 7)[:, None]
            shade += np.where(who[None] == i, np.where(X[None] < slant, .13, -.15) - np.clip(1 - np.abs(X[None] - slant) / 3, 0, 1) * .10, 0)
            # a second, softer fold on the far side
            s2 = p[0] + (Y - (h - p[1])) * (.85 if i % 2 else .72)
            shade += np.where((who[None] == i) & (X[None] > s2), .10, 0)
    d = Y - edge[None]; shade *= 1 - .75 * np.clip(d / (h * .62), 0, 1); a = np.clip(d + .5, 0, 1); core = np.clip((d - lipw[None]) / 1.5, 0, 1)
    g = paper(w, h); c = np.array(colour, np.float32)
    body = c * (1 + shade + g * .11)[..., None] + (g * 5)[..., None]
    torn = np.array(WHITE, np.float32) * (1 - .05 * np.clip(d / 12, 0, 1) + g * .05)[..., None]
    rgb = torn * (1 - core[..., None]) + body * core[..., None]
    if fade: k = np.clip((Y - h * .62) / (h * .36), 0, 1)[..., None]; rgb = rgb * (1 - k) + c * k
    # the shadow it throws on whatever stands behind it
    sh = soft(np.clip(d + 6, 0, 1).astype(np.float32), 15) * .5
    alpha = a + sh * (1 - a); rgb = rgb * (a / np.maximum(alpha, 1e-4))[..., None] + np.array((4, 14, 34)) * (1 - a / np.maximum(alpha, 1e-4))[..., None]
    save(name, np.dstack([rgb, alpha * 255]))

def save(name, arr, sizes=(2400, 1200), q=62):
    im = Image.fromarray(np.uint8(np.clip(arr, 0, 255)))
    for s in sizes:
        k = im if s >= im.width else im.resize((s, round(im.height * s / im.width)), Image.LANCZOS)
        k.save(OUT / f"{name}-{s}.avif", quality=q - 12, speed=4); k.save(OUT / f"{name}-{s}.webp", quality=q, alpha_quality=95, method=6)

def letters(name, lines, size, w, h):
    """White paper letters: a fold down each one, an edge you can see the thickness of, and a shadow behind."""
    html = f'''<style>@font-face{{font-family:A;src:url("file://{ROOT}/assets/fonts/archivo.woff2");font-weight:100 900;font-stretch:62% 125%}}
    body{{margin:0;background:#000;width:{w}px;height:{h}px;overflow:hidden}}div{{font:900 {size}px/.86 A;font-stretch:118%;color:#fff;letter-spacing:-.012em;text-align:left;padding:{size*.06}px 40px;white-space:nowrap}}</style><div>{"<br>".join(lines)}</div>'''
    t = pathlib.Path(tempfile.mkdtemp()); (t / "a.html").write_text(html)
    (t / "a.js").write_text(f'''const {{chromium}}=require("playwright");(async()=>{{const b=await chromium.launch(),p=await b.newPage({{viewport:{{width:{w},height:{h}}}}});await p.goto("file://{t}/a.html");await p.evaluate(()=>document.fonts.ready);
    const r=await p.evaluate(()=>{{const o=[],d=document.querySelector("div");d.childNodes.forEach(n=>{{if(n.nodeType==3)for(let i=0;i<n.length;i++){{const g=document.createRange();g.setStart(n,i);g.setEnd(n,i+1);const q=g.getBoundingClientRect();if(n.data[i].trim())o.push([q.left,q.right,q.top,q.bottom])}}}});return o}});
    await p.screenshot({{path:"{t}/a.png"}});console.log(JSON.stringify(r));await b.close()}})()''')
    import json; boxes = json.loads(subprocess.run(["node", str(t / "a.js")], check=True, capture_output=True, text=True).stdout)
    m = np.asarray(Image.open(t / "a.png").convert("L"), np.float32) / 255
    X, Y = np.arange(w, dtype=np.float32)[None], np.arange(h, dtype=np.float32)[:, None]; shade = np.zeros((h, w), np.float32)
    for i, (l, r, tp, bt) in enumerate(boxes):
        inside = (X >= l) & (X < r) & (Y >= tp) & (Y < bt); u, v = (X - l) / (r - l), (Y - tp) / (bt - tp)
        line = (u - .5) + (v - .5) * (.62 if i % 2 else -.55) + (.06 if i % 3 else -.08)      # the crease
        f = np.where(line < 0, .01, -.085 - .05 * v) - np.clip(1 - np.abs(line) * (r - l) / 3.5, 0, 1) * .08
        l2 = v - (.72 if i % 2 else .3) - (u - .5) * .3; f = f + np.where(l2 > 0, -.035, 0)
        shade = np.where(inside, f, shade)
    g = paper(w, h); face = np.array(WHITE, np.float32) * (1 + shade + g * .035)[..., None]
    depth = max(6, size // 26); side = np.zeros_like(m); col = np.zeros((h, w, 3), np.float32)
    for k in range(depth, 0, -1):      # its thickness, down and to the right
        s = np.zeros_like(m); s[k:, k // 2:] = m[:-k, :w - k // 2]; tone = np.array((126, 146, 182) if k > depth - 2 else (176, 192, 220), np.float32)
        col = col * (1 - s[..., None]) + tone * s[..., None]; side = np.maximum(side, s)
    a = np.maximum(m, side); rgb = col * (1 - m[..., None]) + face * m[..., None]
    drop = np.zeros_like(a); o = depth * 2; drop[o:, o:] = a[:-o, :-o]; sh = soft(drop, depth * 1.1) * .55
    al = a + sh * (1 - a); k = (a / np.maximum(al, 1e-4))[..., None]
    save(name, np.dstack([rgb * k + np.array((3, 12, 34)) * (1 - k), al * 255]), sizes=(w, w // 2), q=70)

if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True); only = sys.argv[1:]
    want = lambda n: not only or n in only
    if want("far"): hill("far", 2400, 820, [(110, 780, 520, 470), (560, 500, 400, 420), (930, 300, 330, 330), (1330, 270, 360, 360), (1700, 420, 400, 380), (2220, 800, 560, 560)], 150, PALE, 8)
    if want("mid"): hill("mid", 2400, 560, [(-40, 400, 500, 420), (420, 500, 520, 520), (900, 360, 480, 460), (1360, 400, 520, 520), (1960, 540, 560, 520), (2400, 420, 420, 300)], 200, BLUE, 9)
    if want("front"): hill("front", 2400, 300, [], 0, INK, 10, fade=True, smooth=lambda x: 96 - 46 * np.sin(x / 2400 * 2 * np.pi * 1.5 + .4))
    if want("name"): letters("name", ["ZAC CRUSH"], 300, 2360, 330)
    if want("name-tall"): letters("name-tall", ["ZAC", "CRUSH"], 260, 1260, 510)
    if want("grain"):
        n = 220; z = cloud(n * 2, n * 2, 3) * .7 + cloud(n * 2, n * 2, 7) * .8; g = np.zeros_like(z); g[1:, 1:] = z[1:, 1:] - z[:-1, :-1]; k = np.clip(np.minimum(np.arange(n), 40) / 40, 0, 1)      # cross-faded at the borders, so the tile has no seam
        t = g[:n, :n] * k[None] + g[:n, n:] * (1 - k[None]); t2 = g[n:, :n] * k[None] + g[n:, n:] * (1 - k[None]); t = t * k[:, None] + t2 * (1 - k[:, None])
        v = np.clip(t * .14, -.07, .07); Image.fromarray(np.uint8(np.dstack([np.where(v > 0, 255, 0)] * 3 + [np.abs(v) * 255]))).save(OUT / "grain.webp", quality=40, alpha_quality=40, method=6)
    if want("tear"):
        w, h = 1800, 44; e = rough(w, 13); r = np.arange(w) / w; e = e * (1 - np.clip((r - .93) / .07, 0, 1)) + e[0] * np.clip((r - .93) / .07, 0, 1)
        d = np.arange(h)[:, None] - (h / 2 + e)[None]; Image.fromarray(np.uint8(np.dstack([np.zeros((h, w, 3)), np.clip(d + .5, 0, 1) * 255]))).save(OUT / "tear.webp", lossless=True)
