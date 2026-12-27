#!/usr/bin/env python3
"""Opens every page in Chrome at three sizes and presses the players. Optional, needs Playwright and Chrome:  python3 _build/test_browser.py  (add the start of a page's path to test only those)"""
import asyncio, functools, http.server, sys, threading
sys.dont_write_bytecode = True
from playwright.async_api import async_playwright
from nav import ROOT, site_pages

class Quiet(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a): pass
class Server(http.server.ThreadingHTTPServer):
    def handle_error(self, *a): pass          # the browser drops downloads when it leaves a page
srv = Server(("127.0.0.1", 0), functools.partial(Quiet, directory=str(ROOT)))
threading.Thread(target=srv.serve_forever, daemon=True).start()
HOST = f"http://127.0.0.1:{srv.server_port}/"
SIZES = ((1440, 900), (820, 1100), (390, 844))

async def tap(pg, loc):
    await loc.scroll_into_view_if_needed(); await pg.wait_for_timeout(150); await loc.click(); await pg.wait_for_timeout(350)
async def on_screen(pg, sel):
    return await pg.evaluate("s=>{const r=document.querySelector(s).getBoundingClientRect();return r.bottom>0&&r.top<innerHeight}", sel)

async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(channel="chrome", args=["--no-sandbox"]); plays = 0
        for w, h in SIZES:
            pg = await b.new_page(viewport={"width": w, "height": h}, reduced_motion="reduce"); errs = []
            pg.on("pageerror", lambda e: errs.append(str(e)))
            await pg.route("**/*youtube*/**", lambda r: r.fulfill(status=200, content_type="text/html", body="ok"))
            await pg.route("**/i.ytimg.com/**", lambda r: r.abort())
            for rel in [r for r in site_pages() if not sys.argv[1:] or any(r.startswith(x) for x in sys.argv[1:])]:
                path = rel.replace("index.html", ""); await pg.goto(HOST + path, wait_until="load")
                assert not await pg.evaluate("document.documentElement.scrollWidth>innerWidth"), (w, path, "page is wider than the screen")
                if path == "fight-poster-maker/":          # the poster is there at once, follows the boxes and changes shape
                    await pg.wait_for_timeout(600); first = await pg.evaluate("document.getElementById('pm-canvas').toDataURL().length")
                    await pg.fill("#pm-a", "Test name"); await pg.check("input[name=shape][value=post]", force=True); await pg.wait_for_timeout(450)
                    got = await pg.evaluate("(()=>{const c=document.getElementById('pm-canvas');return [c.width,c.height,c.getAttribute('aria-label').includes('TEST NAME'),c.toDataURL().length]})()")
                    assert got[:3] == [1080, 1350, True] and got[3] != first and first > 20000, (w, path, got, first)
                if path == "website-cost-calculator/":     # the sums follow the taps: five years, 40 hours at $25
                    for name, value in (("years", 5), ("rate", 25), ("hours", 40)): await pg.check(f"input[name={name}][value='{value}']", force=True)
                    await pg.wait_for_timeout(200); got = await pg.evaluate("[...document.querySelectorAll('#cc-rows [data-total]')].map(b=>b.textContent)")
                    assert got[2] == "$2,020" and got[-1] == "$2,230" and "wa.me" in await pg.get_attribute("#cc-send", "href"), (w, path, got)
                if await pg.locator("#player .facade").count() and await pg.get_attribute("#player", "data-id"):
                    vid = await pg.get_attribute("#player", "data-id"); await tap(pg, pg.locator("#player .facade"))
                    assert vid in await pg.get_attribute("#player iframe", "src"), (w, path, "main player"); plays += 1
                if path == "johnny-tri-nguyen/":           # plays our own files, not YouTube
                    await tap(pg, pg.locator(".chapters a").first); await tap(pg, pg.locator("#finals .facade")); await pg.wait_for_timeout(800)
                    got = await pg.evaluate("[...document.querySelectorAll('.talk video')].map(v=>[v.id||v.parentNode.id,v.src.endsWith('.mp4'),!v.error,v.paused])")
                    assert got == [["gma-02", True, True, True], ["finals", True, True, False]], (w, path, got); plays += 2; continue
                if path in ("interviews/mirko-horn/", "interviews/michael-hillebrand/", "interviews/chris-kennedy/"):
                    want = await pg.locator(".talk .facade").count(); await tap(pg, pg.locator(".chapters a").nth(2))
                    for key in await pg.evaluate("[...document.querySelectorAll('[data-plays]')].slice(1).map(b=>b.dataset.plays)"): await tap(pg, pg.locator(f'[data-plays="{key}"]')); await pg.wait_for_timeout(500)
                    got = await pg.evaluate("[...document.querySelectorAll('.talk video')].map(v=>!v.error)")
                    assert got == [True] * want, (w, path, got); plays += want; continue
                if path == "fights-by-request/":           # our own video, a YouTube one, and the form
                    for i in (0, 1): await tap(pg, pg.locator("[data-plays]").nth(i)); await pg.wait_for_timeout(500)
                    got = await pg.evaluate("[!document.querySelector('.asked video').error, document.querySelector('.asked video').paused, !!document.querySelector('#island iframe')]")
                    assert got == [True, True, True], (w, path, got); plays += 2
                    await tap(pg, pg.locator("#rounds [data-t]").nth(3)); assert await pg.evaluate("!document.querySelector('.asked video').paused"), (w, path, "rounds")
                    await pg.fill("#rq-name", "Test"); assert "Name: Test" in await pg.input_value(".req [name=text]"), (w, path, "form"); continue
                if path == "websites/":                    # say who it's for, and the page and the form fit; nothing is sent
                    for k in await pg.evaluate("[...document.querySelectorAll('#who [data-kind]')].map(b=>b.dataset.kind)"):
                        await tap(pg, pg.locator(f'#who [data-kind="{k}"]'))
                        got = await pg.evaluate("k=>[[...document.querySelectorAll('.ws-for')].filter(x=>!x.hidden).map(x=>x.dataset.for).join(), [...document.querySelectorAll('.story-form [data-only]')].filter(x=>!x.hidden&&!x.disabled&&x.dataset.only===k).length, document.querySelector('.story-form [name=kind]:checked').value, document.documentElement.scrollWidth<=innerWidth]", k)
                        assert got == [k, 2, k, True], (w, path, k, got)
                    await tap(pg, pg.locator('#rescue [data-pick="rescue"]')); await tap(pg, pg.locator('.story-form label:visible', has_text="My domain")); await tap(pg, pg.locator('.story-form label:visible', has_text="Put me first"))
                    got = await pg.evaluate("[document.querySelector('.story-form .sum').textContent, document.getElementById('ws-tier').hidden]")
                    assert got[0].startswith("$2,250. ") and got[1], (w, path, "rescue", got)
                    continue
                if path in ("sponsor/", "sponsor/vi/"):       # a package's button ticks it on the form, and the business name lands in the form; nothing is sent
                    await pg.fill("#you", "Pure Bowls"); await pg.locator("#you").blur(); await tap(pg, pg.locator('#presenting [data-pick]'))
                    got = await pg.evaluate("[[...document.querySelectorAll('.sp-form [name=want]:checked')].map(x=>x.value).join(), document.getElementById('sp-biz').value, document.querySelector('[data-get=match]').textContent.includes('Pure Bowls')]")
                    assert got == ["presenting", "Pure Bowls", True], (w, path, got); continue
                if path == "highlights/":                  # our own film in two cuts (a phone held upright gets the tall one), and the tape of whole matches
                    await tap(pg, pg.locator("#reel .facade")); await pg.wait_for_timeout(900)
                    got = await pg.evaluate("(()=>{const v=document.querySelector('#reel video');return [v.src.includes('-tall.mp4'), !v.error, v.textTracks[0].mode]})()")
                    assert got == [w < 700, True, "disabled"], (w, path, got); plays += 1
                    a = pg.locator(".tape-item").nth(2); await tap(pg, a)
                    assert await a.get_attribute("data-play") in await pg.get_attribute("#tape-screen iframe", "src"), (w, path, "tape"); plays += 1; continue
                if path == "high-school/":                 # the film in two cuts, then one player for the family's tapes: the poster, a tape from the list, then "Watch" in the results
                    await tap(pg, pg.locator("#film .facade")); await pg.wait_for_function("(()=>{const v=document.querySelector('#film video');return v&&v.readyState>0&&!v.error})()", timeout=20000)
                    got = await pg.evaluate("(()=>{const v=document.querySelector('#film video');return [v.src.includes('senior-year-tall.mp4'), v.src.includes('senior-year'), v.textTracks[0].mode]})()")
                    assert got == [w < 700, True, "disabled"], (w, path, got); plays += 1
                    await tap(pg, pg.locator("#tape-screen .facade")); await pg.wait_for_function("(()=>{const v=document.querySelector('#tape-screen video');return v&&v.readyState>0&&!v.error})()", timeout=20000)
                    assert "hs-salem-2003.mp4" in await pg.evaluate("document.querySelector('#tape-screen video').src"), (w, path, "first tape"); plays += 1
                    a = pg.locator(".tape-item").nth(2); await tap(pg, a); await pg.wait_for_function("(()=>{const v=document.querySelector('#tape-screen video');return v.readyState>0&&!v.error})()", timeout=20000)
                    got = await pg.evaluate("(()=>{const v=document.querySelector('#tape-screen video');return [v.dataset.key, document.getElementById('tape-won').textContent]})()")
                    assert got == [await a.get_attribute("data-tape"), await a.get_attribute("data-won")] and await a.get_attribute("aria-current") == "true", (w, path, got); plays += 1
                    btn = pg.locator("[data-watch]").first; await btn.scroll_into_view_if_needed(); await btn.click(); await pg.wait_for_timeout(600)
                    assert await pg.evaluate("document.querySelector('#tape-screen video').dataset.key") == await btn.get_attribute("data-watch") and await on_screen(pg, "#tape-screen"), (w, path, "watch")
                    assert await pg.evaluate("document.querySelector('#film video').paused"), (w, path, "the film should stop when a tape plays"); plays += 1; continue
                if path in ("interviews/", "gyms/vietnam/lien-phong/", "bloopers/", "where-is-zac/"):          # every card opens the pop-up player with a video that works
                    for a in (await pg.locator(".reels button").all() if w == SIZES[0][0] else (await pg.locator(".reels button").all())[:2]):
                        await a.scroll_into_view_if_needed(); await a.click()
                        try: await pg.wait_for_function("(()=>{const v=document.querySelector('.cinema video');return v&&v.readyState>0&&!v.error})()", timeout=20000)
                        except Exception: raise AssertionError((w, path, await a.get_attribute("data-src")))
                        want, got = await a.get_attribute("data-captions-src"), await pg.evaluate("(()=>{const t=document.querySelector('.cinema track');return t&&t.getAttribute('src')})()")
                        assert want == got, (w, path, want, got); await pg.locator(".cinema form button").click(); plays += 1
                    continue
                if path == "gyms/vietnam/ocean-club/":     # every card opens the two-language player; the arrows move on; Close goes back to the card
                    for a in (await pg.locator("[data-set]").all() if w == SIZES[0][0] else (await pg.locator("[data-set]").all())[:3]):
                        await a.scroll_into_view_if_needed(); await a.click(); src = await pg.get_attribute(".oc-box video", "src"); assert src == await a.get_attribute("href") or await a.get_attribute("data-auto") is not None, (w, path, src)
                        try: await pg.wait_for_function("(()=>{const v=document.querySelector('.oc-box video');return v.readyState>0&&!v.error})()", timeout=20000)
                        except Exception: raise AssertionError((w, path, src))
                        await pg.locator("[data-step='1']").click(); assert await pg.get_attribute(".oc-box video", "src") != src, (w, path, "next"); await pg.locator(".oc-close").click(); plays += 1
                    continue
                n = await pg.locator(".chapters a").count()
                if n:
                    a = pg.locator(".chapters a").nth(min(3, n - 1)); await tap(pg, a)
                    assert "start=" + await a.get_attribute("data-t") in await pg.get_attribute("#player iframe", "src"), (w, path, "chapters")
                if path.startswith(("saigon-superfights/", "vietnam-grappling-invitational/")):
                    for a in await pg.locator("[data-play]").all():
                        await tap(pg, a); src = await pg.get_attribute("#player iframe", "src")
                        assert await a.get_attribute("data-play") in src and await on_screen(pg, "#player"), (w, path, src); plays += 1
                        assert await pg.inner_text("#showing") == await a.get_attribute("data-title"), (w, path, "caption")
                assert len(pg.context.pages) == 1, (w, path, "opened a new tab")
            await pg.goto(HOST + "vietnam-grappling-podcast/?ep=15"); assert await pg.get_attribute("#deck", "data-id") == "1EvRyxYTqNY"
            await pg.goto(HOST + "beyond-the-fight/khun-sa/?t=2113"); assert "start=2113" in await pg.get_attribute("#player iframe", "src")
            assert not errs, (w, errs[:3]); print(w, "ok"); await pg.close()
        await b.close(); print("browser test passed:", len(site_pages()), "pages,", plays, "videos started")
asyncio.run(main())
