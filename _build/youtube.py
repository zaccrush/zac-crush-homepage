"""Zac's YouTube channel, everywhere it belongs (he asked on Dec 27, 2026: "put a little YouTube logo… throughout the site… make it look really cool").

1. The logo in the header of every page (templates/header.html, `.yt-mark`) and beside the word in the footer.
2. The logo in the pop-up player (BOX in cinema.py, `.yt-more`).
3. The wall: a band of his own video covers sliding past, before the booking band on the pages in WALL. nav.py puts it in, so no template mentions it.
The logo keeps its own red and shape (assets/brand/youtube.svg): never recolour or redraw it. The covers are assets/img/yt/wall-1..4, 400 px wide; no children in them.
Pages about somebody else's channel (Vietnam Grappling Podcast, Beyond The Fight, The Jungle Grind) and the money pages don't get the wall.
"""
import re
URL = "https://www.youtube.com/@zac_crush"
LOGO = '<img src="/assets/brand/youtube.svg" alt="" width="40" height="28">'
WALL = {"/", "/work/", "/films/", "/highlights/", "/bloopers/", "/techniques/", "/techniques/front-headlock-seminar/", "/techniques/leg-locks/", "/interviews/", "/interviews/mirko-horn/", "/interviews/swee/", "/interviews/doreen-wong/", "/interviews/michael-hillebrand/",
        "/interviews/chris-kennedy/", "/interviews/jasper-paas/", "/interviews/pato/", "/johnny-tri-nguyen/", "/high-school/", "/fights-by-request/", "/where-is-zac/", "/travels/", "/story/", "/about/", "/faq/", "/vietnam/", "/cambodia/", "/thailand/",
        "/malaysia/", "/indonesia/", "/myanmar/", "/gyms/vietnam/lien-phong/"}
SIZE = {1: 2895, 2: 3207, 3: 2976, 4: 3166}
def col(n):
    p = f'<picture><source type="image/avif" srcset="/assets/img/yt/wall-{n}.avif"><img src="/assets/img/yt/wall-{n}.webp" alt="" width="400" height="{SIZE[n]}" loading="lazy" decoding="async"></picture>'
    return f"<div>{p}{p}</div>"
BAND = f'''    <!--yt-->
    <section class="yt-wall" aria-labelledby="h-yt">
      <a class="reel" href="{URL}" target="_blank" rel="noopener" tabindex="-1" aria-hidden="true"><span class="cols">{"".join(col(n) for n in SIZE)}</span></a>
      <div class="say">
        <a class="big" href="{URL}" target="_blank" rel="noopener" aria-label="Zac Crush on YouTube"><img src="/assets/brand/youtube.svg" alt="" width="200" height="140" loading="lazy"></a>
        <h2 id="h-yt">More than a hundred videos. Some of them on purpose.</h2>
        <p>Matches, seminars, fight stories, and everything that went wrong while I was filming them.</p>
        <div class="btns"><a class="btn primary" href="{URL}?sub_confirmation=1" target="_blank" rel="noopener">Subscribe on YouTube</a></div>
      </div>
      <script>(function (w) {{ if (!('IntersectionObserver' in window)) return; new IntersectionObserver(function (e) {{ w.classList.toggle('on', e[0].isIntersecting); }}, {{ rootMargin: '80px' }}).observe(w); }})(document.currentScript.parentNode);</script>
    </section>
    <!--/yt-->
'''
def strip(html): return re.sub(r"[ \t]*<!--yt-->.*?<!--/yt-->\n", "", html, flags=re.S)
def put(html, path):
    html = strip(html)
    if path not in WALL: return html
    new, n = re.subn(r'(?m)^[ \t]*(?:<!--cta-->\n[ \t]*)?<section class="cta"', lambda m: BAND + m[0], html, count=1)
    if not n: new, n = re.subn(r"(?m)^[ \t]*</main>", lambda m: BAND + m[0], html, count=1)   # Travels ends without a booking band
    assert n == 1, ("nowhere to put the YouTube wall", path)
    return new
