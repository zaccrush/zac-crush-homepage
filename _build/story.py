"""Builds /story/ from data/story_data.py and templates/story.html."""
import html, json, re, sys
from shell import DATA, HERE, ROOT
sys.path.insert(0, str(DATA))
from story_data import CHAPTERS
U = "https://zaccrush.com/story/"; Z = {"@id": "https://zaccrush.com/#zac"}; TODAY = "2026-12-22"
about = (ROOT / "about/index.html").read_text()
css = re.search(r"<style>\n(.*?)\n  </style>", about, re.S).group(1).split("    .about-hero .wrap")[0].rstrip()
header = re.search(r"(  <header class=\"site-header\">.*?</header>)", about, re.S).group(1).replace(' aria-current="page"', '')
footer = re.search(r"(  <footer class=\"site-footer.*?</footer>)", about, re.S).group(1)
g = json.loads(re.search(r'<script type="application/ld\+json">\s*(\{.*?\})\s*</script>', about, re.S).group(1))["@graph"]
person = next(n for n in g if n.get("@type") == "Person"); website = next(n for n in g if n.get("@type") == "WebSite")
press = [n for n in g if str(n.get("@id","")).startswith("https://zaccrush.com/work/#press")]
LINKS = {"the-podcast": [("/vietnam-grappling-podcast/", "All 54 episodes of the podcast"), ("/saigon-superfights/", "Every Saigon Superfights event")],
         "gods-of-martial-arts": [("/beyond-the-fight/", "All 13 episodes of Beyond The Fight")], "the-episode": [("/beyond-the-fight/sov-men/", "Watch the episode with Sov Men")]}
toc, chs = [], []
for i, (slug, title, when, paras) in enumerate(CHAPTERS, 1):
    toc.append(f'            <li><a href="#{slug}"><span class="n">{i:02d}</span><span class="t">{html.escape(title)}</span></a></li>')
    body = "\n".join(f"            <p>{html.escape(p)}</p>" for p in paras)
    nxt = CHAPTERS[i][0] if i < len(CHAPTERS) else None
    nxt_html = f'\n            <a class="next-ch mono" href="#{nxt}">Next: {html.escape(CHAPTERS[i][1])} ↓</a>' if nxt else ""
    lk = '\n            <div class="btns mono" style="margin:6px 0 22px">' + "".join(f'<a class="btn" href="{u}">{t}</a>' for u, t in LINKS[slug]) + "</div>" if slug in LINKS else ""
    chs.append(f'''          <article class="chapter" id="{slug}" aria-labelledby="h-{slug}">
            <div class="ch-head"><span class="ch-n" aria-hidden="true">{i:02d}</span><span class="ch-when mono">{html.escape(when)}</span></div>
            <h2 id="h-{slug}">{html.escape(title)}</h2>
            <div class="listen mono" data-src="/assets/audio/story-{i:02d}-{slug}.mp3"><span class="dot" aria-hidden="true"></span>&nbsp; Narration recording soon · read below</div>
{body}{lk}{nxt_html}
          </article>''')
full = " ".join(" ".join(p) for *_, p in CHAPTERS)
audio = []
for i, (slug, title, when, paras) in enumerate(CHAPTERS, 1):
    f = ROOT / f"assets/audio/story-{i:02d}-{slug}.mp3"
    if f.exists():
        audio.append({"@type": "AudioObject", "name": f"My story, chapter {i}: {title}", "contentUrl": f"https://zaccrush.com/assets/audio/story-{i:02d}-{slug}.mp3",
                      "encodingFormat": "audio/mpeg", "transcript": " ".join(paras), "author": Z, "inLanguage": "en"})
article = {"@type": "Article", "@id": U + "#story", "headline": "My Story: From the Mat to the Mic", "url": U,
    "author": Z, "publisher": Z, "about": Z, "inLanguage": "en", "datePublished": TODAY, "dateModified": TODAY,
    "image": "https://zaccrush.com/assets/og/zac-crush-story-og.png", "mainEntityOfPage": {"@id": U + "#page"},
    "articleSection": [c[1] for c in CHAPTERS], "wordCount": len(full.split()),
    "description": "Zac Crush tells his own story in nine short chapters."}
if audio: article["audio"] = audio
graph = [
 {"@type": "WebPage", "@id": U + "#page", "url": U, "name": "My Story | Zac Crush", "isPartOf": {"@id": "https://zaccrush.com/#website"},
  "about": Z, "mainEntity": {"@id": U + "#story"}, "breadcrumb": {"@id": U + "#breadcrumb"}, "inLanguage": "en",
  "speakable": {"@type": "SpeakableSpecification", "cssSelector": ["#h-story", ".story-hero .prose p:first-child"]}},
 {"@type": "BreadcrumbList", "@id": U + "#breadcrumb", "itemListElement": [
   {"@type": "ListItem", "position": 1, "name": "Zac Crush", "item": "https://zaccrush.com/"},
   {"@type": "ListItem", "position": 2, "name": "My Story", "item": U}]},
 article, person, website, *press]
ld = json.dumps({"@context": "https://schema.org", "@graph": graph}, indent=2, ensure_ascii=False)
t = (HERE / "templates/story.html").read_text()
t = (t.replace("__SHARED_CSS__", css).replace("__JSONLD__", ld).replace("__HEADER__", header).replace("__FOOTER__", footer)
      .replace("__TOC__", "\n".join(toc)).replace("__CHAPTERS__", "\n".join(chs)).replace("__N__", str(len(CHAPTERS))))
(ROOT / "story").mkdir(exist_ok=True); (ROOT / "story/index.html").write_text(t)
print("story built", len(full.split()), "words; audio:", len(audio))
