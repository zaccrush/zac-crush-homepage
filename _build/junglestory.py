"""Builds /the-jungle-grind/story/, The Jungle Grind from the start until now. Every word and video: data/jungle_story.py."""
import datetime, re, sys
from shell import CTA, DATA, IMAGES, PLAY, SITE, Z, crumbs, day, e_, iso, person, pic, press, render, website
sys.path.insert(0, str(DATA))
from articles import block
from jungle_story import CHAPTERS, UP, VIDEOS
nl = "\n"; HUB = SITE + "/the-jungle-grind/"; U = HUB + "story/"; HERO = "jg-team"
TITLE = "The Jungle Grind Story: A Free MMA Gym in Ratanakiri, Cambodia"
DESC = "How Zac Crush left the city for Banlung, met a coconut farmer named Bam Bam and opened a free MMA gym in Ratanakiri. The whole story so far, with the videos."
LEDE = "I left a city of 16 million people for a small town in the northeast of Cambodia. Two months later there’s a free gym, a fight team and a coconut farmer who has gone three rounds as a pro. This is how it happened, with the videos from each day."
at = lambda t: datetime.datetime.fromisoformat(t.replace("Z", "+00:00")).astimezone(datetime.timezone(datetime.timedelta(hours=7))).date()
wide = lambda v: len(v) > 5
thumb = lambda v: f"https://i.ytimg.com/vi/{v[0]}/{'maxresdefault' if wide(v) else 'oar2'}.jpg"
def card(k):
    v = VIDEOS[k]; d = at(v[1])
    img = pic(v[4], "(max-width: 680px) 58vw, 250px", alt="") if v[4] else f'<img src="{thumb(v)}" alt="" width="{1280 if wide(v) else 1080}" height="{720 if wide(v) else 1920}" loading="lazy" decoding="async">'
    return f'''              <li><button type="button" data-id="{v[0]}" {'data-wide' if wide(v) else 'data-tall'}><span class="pic">{img}{PLAY}</span><b>{e_(v[3])}</b><time datetime="{d}">{d:%B} {d.day}</time></button></li>'''
def vids(keys):
    one = " tjg-one" if len(keys) == 1 and wide(VIDEOS[keys[0]]) else " tjg-four" if len(keys) == 4 else ""
    return f'            <ul class="reels tjg-reels{one}">\n' + nl.join(card(k) for k in keys) + "\n            </ul>"
def part(b): return vids(b[1]) if b[0] == "vids" and not isinstance(b, str) else block(b)
used = [k for _, _, body in CHAPTERS for b in body if not isinstance(b, str) and b[0] == "vids" for k in b[1]]
if sorted(used) != sorted(set(used)): raise SystemExit("junglestory.py: a video is in two places")
toc = nl.join(f'            <li><a href="#{i}">{e_(h)}</a></li>' for i, h, _ in CHAPTERS)
text = " ".join(x for _, _, body in CHAPTERS for b in body for x in ([b] if isinstance(b, str) else [b[1]] if b[0] == "quote" else b[1] if b[0] == "ul" else []))
n = len(re.sub(r"\]\([^)]+\)", "", text).split())
chapters = nl.join(f'          <h2 id="{i}">{e_(h)}</h2>\n' + nl.join(part(b) for b in body) for i, h, body in CHAPTERS)
main = f'''    <article>
    <section class="page-hero hero-pic t-deep" aria-labelledby="h-tjg-story">
      <div class="wrap">
        <div>
          <nav class="crumbs" aria-label="Breadcrumb"><a href="/the-jungle-grind/">The Jungle Grind</a></nav>
          <h1 id="h-tjg-story" class="ask">The Jungle Grind: the story so far</h1>
          <p class="lede">{e_(LEDE)}</p>
          <p class="byline"><a href="/about/" rel="author">By Zac Crush</a><time datetime="{UP}">{day(UP)}</time><span>{max(2, round(n / 220))} min read</span></p>
        </div>
        <figure>{pic(HERO, "(max-width: 960px) 100vw, 50vw", "", "eager")}<figcaption>The team in Banlung</figcaption></figure>
      </div>
    </section>

    <section class="essay" id="chapters" aria-label="The story">
      <div class="wrap">
        <nav class="here" aria-label="Chapters">
          <p>Chapters</p>
          <ol>
{toc}
          </ol>
        </nav>
        <div class="col tjg-col">
{vids(["month"])}
{chapters}
          <p class="btns"><a class="btn primary" href="https://www.youtube.com/@TheJungleGrindWithZac?sub_confirmation=1" target="_blank" rel="noopener">Subscribe on YouTube</a><a class="btn" href="/the-jungle-grind/">Every video</a></p>
        </div>
      </div>
    </section>
    </article>

{CTA}'''
og = SITE + "/assets/og/the-jungle-grind-story.jpg"
where = {k: i for i, _, body in CHAPTERS for b in body if not isinstance(b, str) and b[0] == "vids" for k in b[1]}
def node(k):
    v = VIDEOS[k]
    return {"@type": "VideoObject", "@id": f"{U}#video-{k}", "name": v[3], "description": f"{v[3]}. From The Jungle Grind With Zac, filmed in Cambodia and Vietnam.", "thumbnailUrl": thumb(v), "embedUrl": f"https://www.youtube.com/embed/{v[0]}", "url": f"{U}#{where.get(k, 'chapters')}", "uploadDate": v[1], "duration": iso(v[2]), "inLanguage": "en", "author": Z}
keys = ["month"] + used
art = {"@type": "Article", "@id": U + "#article", "url": U, "mainEntityOfPage": U, "headline": "The Jungle Grind: the story so far", "description": DESC, "datePublished": "2026-12-30T00:00:00+07:00", "dateModified": UP + "T00:00:00+07:00", "inLanguage": "en", "wordCount": n,
       "image": [og, f"{SITE}/assets/img/z/{HERO}-{max(IMAGES[HERO]['widths'])}.webp"], "author": Z, "publisher": Z, "about": {"@type": "Thing", "name": "The Jungle Grind", "url": HUB}, "articleSection": [h for _, h, _ in CHAPTERS], "video": [{"@id": f"{U}#video-{k}"} for k in keys], "breadcrumb": {"@id": U + "#breadcrumb"}}
render("the-jungle-grind/story/index.html", U, TITLE, DESC, "article", og, "The Jungle Grind: the story so far", [person, website, art, *map(node, keys), *press, crumbs([("Zac Crush", SITE + "/"), ("The Jungle Grind", HUB), ("The story so far", U)])], main, "", "a-red")
print(f"built the jungle grind story: {len(CHAPTERS)} chapters, {len(keys)} videos, {n} words")
