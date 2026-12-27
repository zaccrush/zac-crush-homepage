#!/usr/bin/env python3
"""Draws the pictures of the free tools that /tools/ and /fight-poster-maker/ show: three example posters and the calculator's list. Run by hand, after a build:
    python3 _build/toolpics.py        # needs Playwright, Chrome and Pillow

Draw them again when a look of the poster or a price in the calculator changes, then build once more so the pages pick them up.
They are taken from the real pages as a visitor first sees them, so they can't show anything the tools don't do: the posters carry the example words, never a fight that isn't happening.
A changed picture keeps its name: tools.py stamps each address with ?v=. Their sizes go in data/tool_pics.json.
"""
import base64, io, json, mimetypes, pathlib
from PIL import Image
from playwright.sync_api import sync_playwright

ROOT = pathlib.Path(__file__).resolve().parents[1]; OUT = ROOT / "assets/img/tools"; OUT.mkdir(parents=True, exist_ok=True)
LOOKS = ["corners", "night", "paper"]
def serve(route):
    path = route.request.url.split("tools.test", 1)[1].split("?")[0]
    f = ROOT / path.lstrip("/"); f = f / "index.html" if f.is_dir() else f
    if path.startswith("/api/") or not f.exists(): return route.fulfill(status=404, body="")
    route.fulfill(body=f.read_bytes(), content_type=mimetypes.guess_type(f.name)[0] or "application/octet-stream")
sizes = {}
def keep(name, im):
    im.save(OUT / f"{name}.webp", quality=84, method=6); sizes[name] = list(im.size); print(name, im.size, f"{(OUT / f'{name}.webp').stat().st_size // 1024} KB")
with sync_playwright() as p:
    b = p.chromium.launch(channel="chrome", args=["--no-sandbox"])
    pg = b.new_page(viewport={"width": 1300, "height": 900}); pg.route("http://tools.test/**", serve)
    pg.goto("http://tools.test/fight-poster-maker/", wait_until="networkidle"); pg.evaluate("localStorage.clear()"); pg.reload(wait_until="networkidle"); pg.evaluate("document.fonts.ready"); pg.wait_for_timeout(700)
    for look in LOOKS:
        pg.check(f"input[name=look][value={look}]", force=True); pg.wait_for_timeout(400)
        png = base64.b64decode(pg.evaluate("document.getElementById('pm-canvas').toDataURL('image/png')").split(",")[1])
        keep(f"poster-{look}", Image.open(io.BytesIO(png)).convert("RGB").resize((540, 960), Image.LANCZOS))
    pg.close()
    pg = b.new_page(viewport={"width": 1200, "height": 1400}, device_scale_factor=2); pg.route("http://tools.test/**", serve)
    pg.goto("http://tools.test/website-cost-calculator/", wait_until="networkidle"); pg.evaluate("document.fonts.ready")
    pg.add_style_tag(content=".cc-grid{display:block!important}.cc-grid>div:first-child{display:none}.cc-out{width:620px;padding:22px 30px 30px;background:#0a1f3a}.cc-out .btns,.cc-out .note,.cc-rows span{display:none}.cc-rows li{align-items:center}.cc-bar{transition:none!important}")
    pg.wait_for_timeout(300)
    keep("cost", Image.open(io.BytesIO(pg.locator(".cc-out").screenshot(type="png"))).convert("RGB"))
    b.close()
(ROOT / "_build/data/tool_pics.json").write_text(json.dumps(sizes, indent=1) + "\n")
