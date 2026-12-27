#!/usr/bin/env python3
"""Takes the pictures for /play/ out of the game itself. Run by hand after a scene changes, then build:  python3 _build/play/pics.py [name]
The game plays itself on its own clock, so the same second gives the same picture. Needs Playwright, Chrome and Pillow with AVIF."""
import asyncio, base64, functools, http.server, io, json, pathlib, sys, threading
from PIL import Image
from playwright.async_api import async_playwright
ROOT = pathlib.Path(__file__).resolve().parents[2]; OUT = ROOT / "assets/img/z"; LIST = ROOT / "_build/data/images.json"
T, P = (1200, 900), (1200, 1500)
SHOTS = [("play-bam", "bam-bam", 7, 19.5, P, "Bam Bam as a 3D figure on the scale, in a red headband and white beads, with a crossbow over his shoulder", [-.5, 1.55, -5.1, -.06, 1.2, -7.6]), ("play-zac", "zac-crush", 2, 52.6, P, "Zac Crush as a 3D figure on a red motorbike in a blue helmet, waving in the mountains", "bike"),
         ("play-b1", "bam-bam", 0, 24.4, T, "Bam Bam with a coconut in his teeth, flexing beside Zac Crush under a palm"), ("play-b2", "bam-bam", 1, 18, T, "Two swimmers crossing a green river between floating logs"), ("play-b3", "bam-bam", 2, 4.4, T, "Bam Bam and Zac Crush face each other in a wrestling stance on a river island"), ("play-b4", "bam-bam", 3, 4, T, "Bam Bam and an opponent on blue mats in front of a crowd"),
         ("play-b5", "bam-bam", 4, 10.5, T, "Bam Bam asleep in the lit window of a night bus"), ("play-b6", "bam-bam", 5, 27.5, T, "Bam Bam with both red gloves in the air on a sandy island"), ("play-b7", "bam-bam", 6, 4, T, "Bam Bam on a wooden dock at daybreak, looking across the lake"), ("play-b8", "bam-bam", 7, 31, T, "Bam Bam from behind, standing at the steps of a lit cage"),
         ("play-z1", "zac-crush", 0, 3.4, T, "Zac Crush in red wrestles an opponent in blue in a school gym"), ("play-z2", "zac-crush", 1, 5, T, "Zac Crush marching in a row of soldiers"), ("play-z3", "zac-crush", 2, 33, T, "Zac Crush riding up a coast road past palms and a fruit cart"), ("play-z4", "zac-crush", 3, 11.6, T, "Zac Crush in a black suit with a microphone between two fighters in a ring"), ("play-z5", "zac-crush", 4, 9.6, T, "Zac Crush riding a red dirt road between rubber trees")]
PAGE = '<!doctype html><meta charset=utf-8><style>*{margin:0}dialog{border:0;padding:0;width:100vw;height:100vh;max-width:none;max-height:none}canvas{width:100%;height:100%;display:block}dialog>:not(canvas){display:none}</style><dialog><canvas tabindex=0></canvas><p class=pg-ch></p><div class=pg-dots></div><p class=pg-count></p><p class=pg-say></p><div class=pg-ctl></div><section class=pg-card hidden></section><div class=pg-film hidden></div></dialog>'
class Quiet(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a): pass
srv = http.server.ThreadingHTTPServer(("127.0.0.1", 0), functools.partial(Quiet, directory=str(ROOT))); threading.Thread(target=srv.serve_forever, daemon=True).start()
async def main():
    d = json.loads(LIST.read_text())
    async with async_playwright() as p:
        b = await p.chromium.launch(channel="chrome", args=["--no-sandbox", "--use-angle=swiftshader", "--enable-unsafe-swiftshader", "--ignore-gpu-blocklist"])
        for name, story, ch, at, (w, h), alt, *cam in SHOTS:
            if sys.argv[1:] and name not in sys.argv[1:]: continue
            pg = await b.new_page(viewport={"width": w // 2, "height": h // 2}); pg.on("pageerror", lambda e: print("ERR", e)); await pg.goto(f"http://127.0.0.1:{srv.server_port}/robots.txt"); await pg.set_content(PAGE)
            url = await pg.evaluate('''async ([s, c, at, cam]) => { const m = await import('/assets/play/story.js'), d = document.querySelector('dialog'); d.showModal(); const g = m.open(d, s, c, { still: 1, bot: 1 }), G = g.G; G.ratio = 4; G.sun.shadow.mapSize.set(4096, 4096); G.size();
              for (let i = 0; i < at * 30; i++) { G.step(1 / 30); for (let k = 0; k < 4; k++) await 0; if (i % 60 == 0) await new Promise(r => setTimeout(r, 0)); } if (cam === 'bike') { const S = G.set; G.shot(() => [S.x() - 2.5, 1.62, S.z() - 2.0, S.x(), 1.08, S.z() - .1]); G.cut(); } else if (cam) { G.shot(() => cam); G.cut(); } G.step(1e-4); G.paint(); G.step(1e-4); G.paint(); return document.querySelector('canvas').toDataURL('image/png'); }''', [story, ch, at, cam[0] if cam else None])
            im = Image.open(io.BytesIO(base64.b64decode(url.split(",")[1]))).convert("RGB").resize((w, h), Image.LANCZOS); ws = [480, 800, 1200]
            for x in ws:
                t = im if x == w else im.resize((x, round(x * h / w)), Image.LANCZOS); t.save(OUT / f"{name}-{x}.webp", quality=84, method=6); t.save(OUT / f"{name}-{x}.avif", quality=62, speed=5)
            d[name] = {"w": w, "h": h, "widths": ws, "alt": alt}; print(name, "done"); await pg.close()
        await b.close()
    LIST.write_text(json.dumps(d, indent=1, ensure_ascii=False) + "\n")
asyncio.run(main())
