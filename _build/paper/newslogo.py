#!/usr/bin/env python3
"""Draws the Crush News Now logo: python3 _build/paper/newslogo.py   (run by hand; needs fonttools, brotli, numpy, Pillow, Node and Playwright)

The idea: a red slab that says CRUSH comes down on a strip that says NEWS NOW and flattens it. The line between them slopes, so CRUSH grows from left to right
and NEWS NOW gets squashed under it. Our own drawing, in the site's typeface: no joined letters and no line through them, which belong to CNN.
Writes assets/brand/crush-news-now.svg (flat: header, cards, structured data) and, in assets/img/paper/, news-slab and news-strip (the same two pieces torn out of paper, which the page drops on each other).
"""
import pathlib, subprocess, tempfile
import numpy as np
from PIL import Image, ImageFilter
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont
from fontTools.pens.recordingPen import DecomposingRecordingPen
from fontTools.pens.basePen import decomposeQuadraticSegment
import make
from make import ROOT, INK, RED, WHITE, cloud, paper, soft, save

W, H, L, R = 1000, 560, 330, 420          # the slope between the two pieces runs from L (left edge) to R (right edge)
line = lambda x: L + (R - L) * x / W
def outline(text, wdth, track=0):
    f = instantiateVariableFont(TTFont(ROOT / "assets/fonts/archivo.woff2"), {"wght": 900, "wdth": wdth}); gs, cmap = f.getGlyphSet(), f.getBestCmap(); x, out = 0, []
    for c in text:
        p = DecomposingRecordingPen(gs); gs[cmap[ord(c)]].draw(p); pts, cur = [], None
        for op, a in p.value:
            if op == "moveTo": pts = [a[0]]; cur = a[0]
            elif op == "lineTo": n = 2; pts += [(cur[0] + (a[0][0] - cur[0]) * k / n, cur[1] + (a[0][1] - cur[1]) * k / n) for k in range(1, n + 1)]; cur = a[0]
            elif op == "qCurveTo":
                for c1, e in decomposeQuadraticSegment(a): pts += [tuple((1 - t) ** 2 * cur[i] + 2 * t * (1 - t) * c1[i] + t * t * e[i] for i in (0, 1)) for t in (.25, .5, .75, 1)]; cur = e
            elif op == "curveTo": pts += [tuple((1 - t) ** 3 * cur[i] + 3 * t * (1 - t) ** 2 * a[0][i] + 3 * t * t * (1 - t) * a[1][i] + t ** 3 * a[2][i] for i in (0, 1)) for t in (.2, .4, .6, .8, 1)]; cur = a[2]
            elif op in ("closePath", "endPath"): out.append([(px + x, py) for px, py in pts])
        x += gs[cmap[ord(c)]].width + track
    cap = f["OS/2"].sCapHeight; xs = [p[0] for c in out for p in c]; lo, hi = min(xs), max(xs)
    return [[((px - lo) / (hi - lo), 1 - py / cap) for px, py in c] for c in out]
def lay(cs, x0, x1, top, bot): return "".join("M" + "L".join(f"{x:.0f} {top(x) + v * (bot(x) - top(x)):.0f}" for x, v in ((x0 + u * (x1 - x0), v) for u, v in c)) + "Z" for c in cs)
CRUSH = lay(outline("CRUSH", 88, -8), 42, W - 42, lambda x: 46, lambda x: line(x) - 40)
NEWS = lay(outline("NEWS NOW", 112, 14), 42, W - 42, lambda x: line(x) + 34, lambda x: H - 36)
SLAB, STRIP = f"M0 0H{W}V{R}L0 {L}Z", f"M0 {L}L{W} {R}V{H}H0Z"

def flat():
    (ROOT / "assets/brand/crush-news-now.svg").write_text(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}"><title>Crush News Now</title><path fill="#d2142c" d="{SLAB}"/><path fill="#0a1f3a" d="{STRIP}"/><path fill="#fff" d="{CRUSH}{NEWS}"/></svg>\n')

def mask(d, S, M):      # white shape on black, with a margin of M around the drawing
    t = pathlib.Path(tempfile.mkdtemp()); w, h = int(W * S) + 2 * M, int(H * S) + 2 * M
    (t / "a.html").write_text(f'<body style="margin:0;background:#000"><svg width="{w}" height="{h}" viewBox="{-M / S} {-M / S} {w / S} {h / S}"><path fill="#fff" d="{d}"/></svg>')
    (t / "a.js").write_text(f'const {{chromium}}=require("playwright");(async()=>{{const b=await chromium.launch(),p=await b.newPage({{viewport:{{width:{w},height:{h}}}}});await p.goto("file://{t}/a.html");await p.screenshot({{path:"{t}/o.png"}});await b.close()}})()')
    subprocess.run(["node", str(t / "a.js")], check=True); return Image.open(t / "o.png").convert("L")

def torn_piece(name, shape, words, colour, folds, S=1.4, M=60):
    im, tx = mask(shape, S, M), mask(words, S, M); w, h = im.size; Y, X = np.mgrid[0:h, 0:w]
    def tear(img, amp):
        dx, dy = (sum(cloud(w, h, c) * k for c, k in ((120, 1.2), (34, .8), (11, .45), (4, .25))) * amp for _ in "xy"); m = np.asarray(img, np.float32) / 255
        return m[np.clip(Y + dy, 0, h - 1).astype(int), np.clip(X + dx, 0, w - 1).astype(int)]
    fat = im.filter(ImageFilter.GaussianBlur(9)).point(lambda q: 255 if q > 34 else 0).filter(ImageFilter.GaussianBlur(1.2))
    out, body, ink = tear(fat, 13), tear(im.filter(ImageFilter.GaussianBlur(1)), 8), tear(tx.filter(ImageFilter.GaussianBlur(.7)), 5)
    shade = np.zeros((h, w), np.float32)
    for x0, slant, k in folds:      # creases: one side catches the light, the other loses it
        d = X - (x0 * w + (Y - h / 2) * slant); shade += np.where(d < 0, k, -k) * np.exp(-np.abs(d) / (w * .16)) - np.clip(1 - np.abs(d) / 3, 0, 1) * .13
    g = paper(w, h); g2 = paper(w, h); face = np.array(colour, np.float32) * (1 + shade + g * .12)[..., None] + (g * 6)[..., None]; white = np.array(WHITE, np.float32) * (1 + shade * .32 + g2 * .05)[..., None]
    # the letters are holes in the coloured sheet with white paper under them, so the sheet throws a little shadow into them
    hole = np.zeros_like(ink); hole[7:, 4:] = (1 - ink)[:-7, :-4]; white = white * (1 - .42 * soft(hole, 5) * ink)[..., None]
    c = white * (1 - body[..., None]) + (face * (1 - ink[..., None]) + white * ink[..., None]) * body[..., None]
    a = np.maximum(out, body); drop = np.zeros_like(a); drop[16:, 7:] = a[:-16, :-7]; sh = np.maximum(soft(drop, 16) * .5, soft(drop, 4) * .3); al = a + sh * (1 - a)
    rgb = (c * a[..., None] + np.array((3, 12, 34), np.float32) * (sh * (1 - a))[..., None]) / np.maximum(al, 1e-4)[..., None]
    save(name, np.dstack([rgb, al * 255]), sizes=(w, w // 2), q=70); print(name, w, h)

if __name__ == "__main__":
    flat()
    torn_piece("news-slab", SLAB, CRUSH, RED, [(.23, .35, .13), (.52, -.28, .10), (.80, .22, .14)])
    torn_piece("news-strip", STRIP, NEWS, INK, [(.36, .5, .30), (.63, -.6, .34), (.88, .4, .42)])
