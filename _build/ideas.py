#!/usr/bin/env python3
"""Draws the free guide people get with the weekly email: assets/pdf/zac-crush-33-ideas.pdf (Zac asked for it on Dec 27, 2026, after seeing Jason Cavness's free collections).

    python3 _build/ideas.py        # run by hand; needs Playwright and Chrome

Every line is the "Big ideas" row of a GMA Beyond The Fight episode page (data/beyond/epNN.py), our own summary of what the guest said, so change it there and draw this again.
Ep. 1 has no such row, and the Sov Men episode isn't promoted outside its own pages (Zac's call), so both are left out. The count in the title is worked out, never typed.
"""
import glob, importlib.util, pathlib, sys
sys.dont_write_bytecode = True
from playwright.sync_api import sync_playwright
from shell import HERE, ROOT, e_

EPS = []
for f in sorted(glob.glob(str(HERE / "data/beyond/ep*.py"))):
    s = importlib.util.spec_from_file_location("m", f); m = importlib.util.module_from_spec(s); s.loader.exec_module(m); E = m.EP
    big = next((b for a, b in E["facts"] if a == "Big ideas"), None)
    if big and E["slug"] != "sov-men": EPS.append((E["n"], E["slug"], E["guests"][0]["name"], E["guests"][0]["job"], [x.strip().rstrip(".") + "." for x in big.split(". ") if x.strip()]))
N = sum(len(e[4]) for e in EPS); OUT = ROOT / "assets/pdf/zac-crush-33-ideas.pdf"
assert N == 33 and len(EPS) == 11, (N, len(EPS))          # the file name and the homepage say 33 and 11: change both if this moves
CSS = """@page{size:A4;margin:0}@font-face{font-family:A;src:url(FONTS/archivo.woff2);font-weight:100 900;font-stretch:62% 125%}
*{box-sizing:border-box;margin:0;padding:0}html{-webkit-print-color-adjust:exact;print-color-adjust:exact}body{font:400 11pt/1.4 A,sans-serif;color:#0a1f3a}
.p{width:210mm;height:297mm;padding:18mm 18mm 14mm;display:flex;flex-direction:column;page-break-after:always;position:relative}
.c{background:#1249c6;color:#fff;justify-content:space-between}.c img{width:30mm}.c h1{font-weight:900;font-stretch:88%;font-size:64pt;line-height:.92;letter-spacing:-.035em}.c p{font-size:15pt;line-height:1.35;max-width:130mm;margin-top:8mm}.c small{font-size:10.5pt}
h2{font-weight:900;font-stretch:90%;font-size:21pt;line-height:1;letter-spacing:-.025em}.j{color:#4d5d73;font-size:10pt;margin-top:1.2mm}
.e{padding:6.5mm 0;border-top:1.6pt solid #0a1f3a;display:grid;grid-template-columns:16mm 1fr;gap:0 4mm}.e:last-of-type{border-bottom:1.6pt solid #0a1f3a}.n{font-weight:900;font-size:21pt;line-height:1;color:#d2142c;letter-spacing:-.03em}
ol{list-style:none;margin-top:3mm}li{font-weight:700;font-size:12.5pt;line-height:1.3;padding:1.1mm 0}.w{margin-top:2.4mm;font-size:9.5pt;color:#1249c6}
.f{margin-top:auto;padding-top:5mm;display:flex;justify-content:space-between;font-size:9pt;color:#4d5d73}
.l{background:#0a1f3a;color:#fff;justify-content:center}.l h2{font-size:40pt;line-height:.95}.l p{font-size:14pt;margin-top:7mm;max-width:140mm;line-height:1.4}.l b{color:#fff}"""
def entry(e):
    n, slug, name, job, ideas = e
    return f'<div class="e"><div class="n">{n}</div><div><h2>{e_(name)}</h2><p class="j">{e_(job)}</p><ol>{"".join(f"<li>{e_(i)}</li>" for i in ideas)}</ol><p class="w">Hear it: zaccrush.com/beyond-the-fight/{slug}/</p></div></div>'
def sheet(k, es): return f'<div class="p">{"".join(map(entry, es))}<div class="f"><span>{N} ideas from {len(EPS)} conversations</span><span>zaccrush.com</span><span>{k}</span></div></div>'
html = f'''<!doctype html><meta charset="utf-8"><title>{N} ideas from {len(EPS)} conversations, by Zac Crush</title><style>{CSS.replace("FONTS", (ROOT / "assets/fonts").as_uri())}</style>
<div class="p c"><img src="{(ROOT / "assets/brand/helmet-raised.svg").as_uri()}" alt=""><div><h1>{N} ideas from {len(EPS)} conversations.</h1><p>Fighters, coaches and promoters sat down with me on GMA Beyond The Fight. These are the three things I took from each of them.</p></div><small>Zac Crush, zaccrush.com. The words are my summary of what each guest said; the full episodes are on the site.</small></div>
{sheet(2, EPS[:4])}{sheet(3, EPS[4:8])}{sheet(4, EPS[8:])}
<div class="p l"><h2>Want your story told like this?</h2><p>I host, commentate and interview across Southeast Asia. Every episode is at <b>zaccrush.com/beyond-the-fight</b>, and you can book me at <b>zaccrush.com/book</b>.</p></div>'''
with sync_playwright() as p:
    b = p.chromium.launch(channel="chrome"); g = b.new_page(); f = pathlib.Path("/tmp/ideas.html"); f.write_text(html); g.goto(f.as_uri()); g.evaluate("document.fonts.ready")
    over = g.evaluate("[...document.querySelectorAll('.p')].map(p => p.scrollHeight - p.clientHeight)"); assert max(over) <= 1, over
    g.pdf(path=str(OUT), format="A4", print_background=True); b.close()
print("drew", OUT.name, OUT.stat().st_size // 1024, "KB,", N, "ideas")
