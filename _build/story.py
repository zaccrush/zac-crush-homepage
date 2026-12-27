"""Builds /story/ from data/story_data.py and templates/story.html."""
import html, json, re, sys
from nav import css_tag, footer_html, header_html
from shell import DATA, HERE, ROOT, expand, pic
sys.path.insert(0, str(DATA))
from story_data import CHAPTERS
U = "https://zaccrush.com/story/"; Z = {"@id": "https://zaccrush.com/#zac"}; TODAY = "2026-12-22"
about = (ROOT / "about/index.html").read_text()
g = json.loads(re.search(r'<script type="application/ld\+json">\s*(\{.*?\})\s*</script>', about, re.S).group(1))["@graph"]
person = next(n for n in g if n.get("@type") == "Person"); website = next(n for n in g if n.get("@type") == "WebSite")
press = [n for n in g if str(n.get("@id","")).startswith("https://zaccrush.com/work/#press")]
LINKS = {"the-mat": [("https://www.fightbookmma.com/zac-crush-saigon-superfights-vietnam/", "My first 50 matches, on FightBook")], "the-jungle-grind": [("/the-jungle-grind/", "Watch The Jungle Grind"), ("https://www.fightbookmma.com/jungle-grind-free-mma-training-cambodia/", "Read about the gym on FightBook")],
         "the-podcast": [("/vietnam-grappling-podcast/", "All 54 episodes of the podcast"), ("/saigon-superfights/", "Every Saigon Superfights event")],
         "gods-of-martial-arts": [("/beyond-the-fight/", "All 13 episodes of Beyond The Fight"), ("/johnny-tri-nguyen/", "My interviews with Johnny")], "the-episode": [("/beyond-the-fight/sov-men/", "Watch the episode with Sov Men")]}
# a photo and a colour for each chapter
LOOK = {"the-mat": ("beach", "t-mist"), "service": (None, "t-deep"), "southeast-asia": ("helmet", "t-blue"), "the-podcast": ("ringside", "t-vn"), "gods-of-martial-arts": ("host", "t-blue"),
        "the-episode": ("on-set", "t-mist"), "kf-arena": ("kf-amanda", "t-deep"), "the-jungle-grind": ("jg-team", "t-red"), "now": ("float", "t-mist")}
EXT = ' target="_blank" rel="noopener"'
toc, chs = [], []
for i, (slug, title, when, paras) in enumerate(CHAPTERS, 1):
    toc.append(f'        <li><a href="#{slug}">{html.escape(title)}</a></li>')
    body = "\n".join(f"        <p>{html.escape(p)}</p>" for p in paras)
    lk = '\n        <div class="btns">' + "".join(f'<a class="btn" href="{u}"{EXT if u.startswith("http") else ""}>{t}</a>' for u, t in LINKS[slug]) + "</div>" if slug in LINKS else ""
    photo, theme = LOOK.get(slug, (None, "t-deep"))
    img = "\n      " + pic(photo, "(max-width: 800px) 100vw, 50vw") if photo else ""
    chs.append(f'''    <article class="chapter {theme}{"" if photo else " solo"}" id="{slug}" aria-labelledby="h-{slug}">{img}
      <div>
        <p class="ch-when">{html.escape(when)}</p>
        <h2 id="h-{slug}">{html.escape(title)}</h2>
        <div class="listen" data-src="/assets/audio/story-{i:02d}-{slug}.mp3" hidden></div>
{body}{lk}
      </div>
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
    "image": "https://zaccrush.com/assets/og/zac-crush-story.jpg", "mainEntityOfPage": {"@id": U + "#page"},
    "articleSection": [c[1] for c in CHAPTERS], "wordCount": len(full.split()),
    "description": "Zac Crush tells his own story in nine short chapters."}
if audio: article["audio"] = audio
graph = [
 {"@type": "WebPage", "@id": U + "#page", "url": U, "name": "My Story | Zac Crush", "isPartOf": {"@id": "https://zaccrush.com/#website"},
  "about": Z, "mainEntity": {"@id": U + "#story"}, "breadcrumb": {"@id": U + "#breadcrumb"}, "inLanguage": "en",
  "speakable": {"@type": "SpeakableSpecification", "cssSelector": ["#h-story", ".page-hero .lede"]}},
 {"@type": "BreadcrumbList", "@id": U + "#breadcrumb", "itemListElement": [
   {"@type": "ListItem", "position": 1, "name": "Zac Crush", "item": "https://zaccrush.com/"},
   {"@type": "ListItem", "position": 2, "name": "My Story", "item": U}]},
 article, person, website, *press]
ld = json.dumps({"@context": "https://schema.org", "@graph": graph}, indent=2, ensure_ascii=False)
t = (HERE / "templates/story.html").read_text()
t = (expand(t).replace("__CSS__", css_tag()).replace("__JSONLD__", ld).replace("__HEADER__", header_html("/story/")).replace("__FOOTER__", footer_html("/story/"))
      .replace("__TOC__", "\n".join(toc)).replace("__CHAPTERS__", "\n".join(chs)).replace("__N__", str(len(CHAPTERS))))
(ROOT / "story").mkdir(exist_ok=True); (ROOT / "story/index.html").write_text(t)
print("story built", len(full.split()), "words; audio:", len(audio))
