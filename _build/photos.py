"""Photos and the shared booking band.

In a template: {{pic NAME|SIZES|CLASS|eager}} and {{cta}}. In a page edited by hand: <!--pic NAME|SIZES|CLASS|eager--><!--/pic--> and <!--cta--><!--/cta-->; the build fills in what's between.
Names, sizes and alt text live in data/images.json. Files: /assets/img/z/.
"""
import html, json, pathlib, re

IMAGES = json.loads((pathlib.Path(__file__).resolve().parent / "data/images.json").read_text())

def pic(name, sizes="100vw", cls="", eager="", alt=None):
    """A photo in every size: AVIF first, WebP as the fallback."""
    m = IMAGES[name]; base = "/assets/img/z/" + name; ws = m["widths"]
    src = lambda ext: ", ".join(f"{base}-{w}.{ext} {w}w" for w in ws)
    mid = next((w for w in ws if w >= 700), ws[-1])
    load = 'fetchpriority="high"' if eager else 'loading="lazy" decoding="async"'
    pos = f' style="object-position:{m["pos"]}"' if m.get("pos") else ""      # where the face is, for tight crops
    return (f'<picture{f" class={chr(34)}{cls}{chr(34)}" if cls else ""}><source type="image/avif" srcset="{src("avif")}" sizes="{sizes}">'
            f'<img src="{base}-{mid}.webp" srcset="{src("webp")}" sizes="{sizes}" alt="{html.escape(m["alt"] if alt is None else alt)}" width="{m["w"]}" height="{m["h"]}" {load}{pos}></picture>')
def _pic(spec): return pic(*[x.strip() for x in spec.split("|")])

CTA = '''    <section class="photo cta" aria-labelledby="h-cta">
      {{pic turbines|100vw}}
      <div class="in">
        <h2 id="h-cta">So, what’s <br>your story?</h2>
        <p>Interviews, commentary, fight nights. I’ll bring the mic.</p>
        <div class="btns"><a class="btn primary" href="/book/">Book Zac</a></div>
      </div>
    </section>'''

def expand(t):
    """Fills in {{pic ...}} and {{cta}} in a template."""
    return re.sub(r"\{\{pic ([^}]+)\}\}", lambda m: _pic(m[1]), t.replace("{{cta}}", CTA))
def refresh(t):
    """The same for pages edited by hand, where the markers stay in the page."""
    t = re.sub(r"<!--pic ([^>]+?)-->.*?<!--/pic-->", lambda m: f"<!--pic {m[1]}-->{_pic(m[1])}<!--/pic-->", t, flags=re.S)
    return re.sub(r"[ \t]*<!--cta-->.*?<!--/cta-->", lambda m: "    <!--cta-->\n" + expand(CTA) + "\n    <!--/cta-->", t, flags=re.S)
