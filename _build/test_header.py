#!/usr/bin/env python3
"""Measures the page header at every window width from a small phone to a wide screen, in Chrome's engine and Safari's. Optional, needs Playwright:  python3 _build/test_header.py
It stops if the signature runs into a tab, two parts lie over each other, anything leaves the screen or the tabs break onto a second line.
Zac's own browser showed the signature over the word Work at 1003 px (Dec 28, 2026). The three sizes in test_browser.py could not catch that, so run this after any change to the header, its tabs or its marks."""
import functools, http.server, sys, threading
sys.dont_write_bytecode = True
from playwright.sync_api import sync_playwright
from nav import ROOT

class Quiet(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a): pass
class Server(http.server.ThreadingHTTPServer):
    def handle_error(self, *a): pass          # the browser drops downloads when it leaves a page
srv = Server(("127.0.0.1", 0), functools.partial(Quiet, directory=str(ROOT)))
threading.Thread(target=srv.serve_forever, daemon=True).start()
PAGES = ("", "about/", "road-to-vortex/", "da-lat-superfights/vi/")          # the homepage has one part more (FightBook), Vortex its own colours
WIDTHS = sorted({*range(320, 1541, 20), 375, 390, 393, 412, 414, 430, 440, 768, 810, 834, 979, 980, 1003, 1024, 1112, 1140, 1141, 1194, 1280, 1339, 1340, 1366})
LOOK = """() => { const head = document.querySelector('.site-header'), box = e => e.getBoundingClientRect();
  const parts = [...head.querySelectorAll('.brand img, .tabs a, .fbk, .li-mark img, .yt-mark img, .book')].filter(e => box(e).width > 1).map(e => { const b = box(e); return { name: (e.closest('.li-mark') ? 'LinkedIn' : e.closest('.yt-mark') ? 'YouTube' : e.classList.contains('hm') ? 'helmet' : e.classList.contains('sig') ? 'signature' : e.textContent.trim()), l: b.left, r: b.right, t: b.top, b: b.bottom }; });
  const over = []; for (let i = 0; i < parts.length; i++) for (let j = i + 1; j < parts.length; j++) { const a = parts[i], c = parts[j]; if (Math.min(a.r, c.r) - Math.max(a.l, c.l) > 1 && Math.min(a.b, c.b) - Math.max(a.t, c.t) > 1) over.push(a.name + ' over ' + c.name); }
  const tabs = parts.filter(p => head.querySelector('.tabs') && [...head.querySelectorAll('.tabs a')].some(a => a.textContent.trim() === p.name));
  return { over, out: parts.filter(p => p.r > innerWidth + 1 || p.l < -1).map(p => p.name + ' leaves the screen'), split: new Set(tabs.map(p => Math.round(p.t))).size > 1 ? ['the tabs are on two lines'] : [], wide: document.documentElement.scrollWidth > innerWidth + 1 ? ['the page scrolls sideways'] : [] }; }"""
bad = []
with sync_playwright() as p:
    for engine in ("chromium", "webkit"):
        b = getattr(p, engine).launch()
        for rel in PAGES:
            pg = b.new_page(viewport={"width": 1200, "height": 500}, reduced_motion="reduce"); pg.goto(f"http://127.0.0.1:{srv.server_port}/{rel}", wait_until="load")
            for w in WIDTHS:
                pg.set_viewport_size({"width": w, "height": 500}); pg.wait_for_timeout(30); v = pg.evaluate(LOOK)
                bad += [f"{engine} /{rel} at {w} px: {m}" for k in ("over", "out", "split", "wide") for m in v[k]]
            pg.close()
        b.close()
if bad: sys.exit("HEADER BROKEN\n" + "\n".join(" - " + x for x in bad[:60]) + (f"\n ... and {len(bad) - 60} more" if len(bad) > 60 else ""))
print(f"header holds: {len(PAGES)} pages, {len(WIDTHS)} widths, 2 engines")
