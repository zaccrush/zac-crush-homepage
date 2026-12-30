"""Builds the news stories that have a page of their own, /news/KEY/. The words: data/news_stories.py. The headline, date and photo: data/news.py."""
import sys
from shell import CTA, DATA, IMAGES, SITE, Z, crumbs, day, e_, iso, person, pic, press, render, website
sys.path.insert(0, str(DATA))
from news import NEWS
from news_stories import STORIES
from articles import block
from films_list import FILMS
from crushnews import FILM_JS, HIDE, PAPER_CSS, U as HUB, film, org
from shell import ROOT
nl = "\n"
for s in STORIES:
    n = next(n for n in NEWS if n["key"] == s["key"]); vid = next((f for f in FILMS if f["key"] == s.get("film")), None); U = f"{HUB}{s['key']}/"; og = f"{SITE}/assets/og/news-{s['key']}.jpg"
    main = f'''    <article>
    <section class="page-hero hero-pic t-deep" aria-labelledby="h-story">
      <div class="wrap">
        <div>
          <nav class="crumbs" aria-label="Breadcrumb"><a href="/news/">Crush News Now</a></nav>
          <h1 id="h-story" class="ask">{e_(n["head"])}</h1>
          <p class="lede">{e_(s["short"])}</p>
          <p class="byline"><a href="/about/" rel="author">By Zac Crush</a><time datetime="{n["date"]}">{day(n["date"])}</time></p>
        </div>
        <figure>{pic(n["pic"], "(max-width: 960px) 100vw, 50vw", "", "eager")}<figcaption>{e_(s["cap"])}</figcaption></figure>
      </div>
    </section>

    <section class="essay cnw-story" id="story" aria-label="The story">
      <div class="wrap">
        <div class="col">
{film(s, False).replace("cnw-film", "cnw-film cnw-wide") + f'<p class="cnw-credit">Music: {vid["music"]}</p>' if vid else ""}
{nl.join(block(b) for b in s["body"])}
          <p class="btns">{"".join(f'<a class="btn" href="{u}">{e_(t)}</a>' for t, u in s["src"])}</p>
        </div>
      </div>
    </section>
    </article>

{CTA}'''
    node = {"@type": "NewsArticle", "@id": U + "#story", "url": U, "mainEntityOfPage": U, "headline": n["head"], "description": s["desc"], "datePublished": n["date"] + "T00:00:00+07:00", "dateModified": n["date"] + "T00:00:00+07:00", "inLanguage": "en",
            "image": [og, f"{SITE}/assets/img/z/{n['pic']}-{max(IMAGES[n['pic']]['widths'])}.webp"], "author": Z, "publisher": {"@id": org["@id"]}, "isPartOf": {"@id": HUB + "#page"}, "breadcrumb": {"@id": U + "#breadcrumb"}}
    vids = []
    if vid:
        v = f"{SITE}/assets/video/{vid['key']}"; vids = [{"@type": "VideoObject", "@id": U + "#video", "name": vid["name"], "description": vid["desc"], "thumbnailUrl": v + ".jpg", "contentUrl": v + ".mp4", "url": U, "uploadDate": vid["date"] + "T08:00:00+07:00", "duration": iso(vid["secs"]), "inLanguage": "en", "author": Z, "isFamilyFriendly": True}]
        node["video"] = {"@id": U + "#video"}
    render(f"news/{s['key']}/index.html", U, s["title"], s["desc"], "article", og, n["head"], [person, website, org, node, *vids, *press, crumbs([("Zac Crush", SITE + "/"), ("Crush News Now", HUB), (n["head"], U)])], main, FILM_JS, "a-red")
    p = ROOT / f"news/{s['key']}/index.html"; p.write_text(p.read_text().replace("</head>", f"  {PAPER_CSS}\n</head>", 1))
print("built news stories:", len(STORIES))
