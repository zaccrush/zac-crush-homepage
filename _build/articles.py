"""Articles: one page for each question people type into Google, and the hub at /articles/ (Zac, December 25, 2026).

The words are in data/articles/: arts.py, mat.py, biz.py, trips.py, web.py and alts.py (the “what can you use instead of …” lists). To add one, copy an entry and build.
  slug, g (group), q (the question, which is the page's H1), title (for Google, under 60 characters), desc (under 160 or so), short (the answer in 40 to 60 words, shown first), pic and cap,
  body: plain strings are paragraphs. ("h", heading), ("ul", [..]), ("table", [head], [rows]), ("pic", name, caption), ("quote", words, note). [text](/link/) and **bold** work everywhere.
  ("vid", file, seconds, caption, name, description, (width, height)): one of our films in the page, with its poster and captions. It gets a VideoObject by itself.
  In the lists: [Name](go:key) links to a product through data/partners.py, and is marked “paid link” once that program pays Zac. ("pay",) is the line that says how the page makes money: any page with a go: link must have it.
  ("mine", heading, words, button, link) is Zac’s own offer in a box of its own, never ranked among the others. who: a line of its own under “Who says?”.
  qa: related questions, worded so they make sense alone, because they also appear on /faq/. src: where the facts come from. rel: three other articles.
Rules: check every fact and list the source. First person only for things Zac has said or done. Prices and pay need a month and a year in the text. No page without something of Zac's own in it: a match, a guest, a photo, a number.
"""
import json, re, sys, unicodedata
from shell import CTA, DATA, IMAGES, ROOT, SITE, Z, crumbs, day, e_, faq, iso, person, pic, plain, press, render, website
sys.path.insert(0, str(DATA / "articles"))
import alts, arts, mat, biz, trips, web
import partners
nl = "\n"
HUB = SITE + "/articles/"
UP = "2026-12-25"
GROUPS = [("arts", "Southeast Asia’s fighting arts", "Kun Khmer, Lethwei, Bokator and Vovinam, and how to tell them apart."),
          ("mat", "On the mat", "Wrestling, jiu-jitsu and everything in between."),
          ("biz", "The fight business", "Getting in the cage, getting on the mic and getting paid."),
          ("trips", "Going on a trip?", "Camps, gyms and one very bendy road."),
          ("web", "Building a website", "What it costs, how long it takes and who should build it.")]
ALL = arts.ARTICLES + mat.ARTICLES + biz.ARTICLES + trips.ARTICLES + web.ARTICLES + alts.ARTICLES
BY = {a["slug"]: a for a in ALL}
# Who's answering, under every article. The website ones rest on this site, not on his wrestling.
WHO = {"": "I’m Zac Crush. I wrestled at NCAA Division I level, I’ve had 250+ matches, and I call fights, host shows and coach in Southeast Asia.",
       "web": "I’m Zac Crush. I host shows and interview people for a living. This site is my example: more than a hundred pages, and I checked every one."}
def url(a): return f"{HUB}{a['slug']}/"
def og(a): return f"{SITE}/assets/og/article-{a['slug']}.jpg"
norm = lambda q: re.sub(r"[^a-z0-9 ]", "", unicodedata.normalize("NFD", q.lower())).strip()
def rich(t):
    t = re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", e_(t))
    t = re.sub(r"\[([^\]]+)\]\(go:([a-z0-9-]+)\)", lambda m: partners.link(m[2], m[1].replace("&amp;", "&").replace("&#x27;", "'")), t)
    return re.sub(r"\[([^\]]+)\]\(([^)]+)\)", lambda m: f'<a href="{m[2]}"' + (' target="_blank" rel="noopener"' if m[2].startswith("http") else "") + f">{m[1]}</a>", t)
def ask(q): return e_(q).replace("no-gi", '<span class="nobr">no-gi</span>')
def slug(h): return re.sub(r"[^a-z0-9]+", "-", re.sub(r"[\u0300-\u036f]", "", unicodedata.normalize("NFD", h.lower().replace("đ", "d").replace("’", "")))).strip("-")
def block(b):
    if isinstance(b, str): return f"          <p>{rich(b)}</p>"
    k = b[0]
    if k == "h": return f'          <h2 id="{slug(b[1])}">{e_(b[1])}</h2>'
    if k == "ul": return "          <ul>\n" + nl.join(f"            <li>{rich(x)}</li>" for x in b[1]) + "\n          </ul>"
    if k == "table":
        head = "".join(f'<th scope="col">{rich(x)}</th>' if x else "<td></td>" for x in b[1])
        wide = len(b[1]) > 3   # four columns stack on a phone, so each cell carries the name of its column
        rows = nl.join("              <tr>" + f'<th scope="row">{rich(r[0])}</th>' + "".join(f'<td data-l="{e_(h)}">{rich(x)}</td>' if wide else f"<td>{rich(x)}</td>" for h, x in zip(b[1][1:], r[1:])) + "</tr>" for r in b[2])
        return f'          <div class="tbl" tabindex="0" role="region" aria-label="Table: {e_(", ".join(x for x in b[1] if x))}"><table class="{'pile' if len(b[1]) > 3 else f'c{len(b[1])}'}">\n              <thead><tr>{head}</tr></thead>\n              <tbody>\n{rows}\n              </tbody></table></div>'
    if k == "pic":
        m = IMAGES[b[1]]; tall = " up" if m["h"] > m["w"] * 1.05 else ""
        return f'          <figure class="shot-in{tall}">{pic(b[1], "(max-width: 960px) 100vw, 760px")}<figcaption>{e_(b[2])}</figcaption></figure>'
    if k == "vid":   # ("vid", file in assets/video, seconds, caption, name, description): one of our own films, playing in the page
        import hashlib; ver = lambda n: f"/assets/video/{n}?v={hashlib.sha1((ROOT / 'assets/video' / n).read_bytes()).hexdigest()[:8]}"; w, h = b[6]
        cc = f'<track kind="captions" srclang="en" label="English" src="{ver(b[1] + ".vtt")}">' if (ROOT / f"assets/video/{b[1]}.vtt").exists() else ""
        return f'          <figure class="shot-in{" up" if h > w else ""}" id="{b[1]}"><video controls playsinline preload="none" width="{w}" height="{h}" poster="{ver(b[1] + ".jpg")}" src="{ver(b[1] + ".mp4")}" aria-label="{e_(b[4])}">{cc}</video><figcaption>{e_(b[3])}</figcaption></figure>'
    if k == "pay": return f'          <p class="pays">{e_(partners.money(a_keys))}</p>'
    if k == "mine": return f'          <aside class="mine t-deep" aria-label="Zac’s own offer"><h2 id="{slug(b[1])}">{e_(b[1])}</h2><p>{rich(b[2])}</p><p><a class="btn primary" href="{b[4]}">{e_(b[3])}</a></p></aside>'
    if k == "quote": return f'          <figure class="say-it"><blockquote><p>{rich(b[1])}</p></blockquote><figcaption>{e_(b[2])}</figcaption></figure>'
    raise SystemExit(f"articles.py: what is {k}?")
def words(a):
    out = [a["short"]]
    for b in a["body"]:
        if isinstance(b, str): out.append(b)
        elif b[0] in ("h", "quote"): out.append(b[1])
        elif b[0] == "mine": out += [b[1], b[2]]
        elif b[0] == "ul": out += b[1]
        elif b[0] == "table": out += [x for r in [b[1], *b[2]] for x in r]
    out += [x for q in a["qa"] for x in q]
    return len(re.sub(r"\]\([^)]+\)", "", " ".join(out)).split())
def card(a, h="h3"):
    return f'''          <li><a href="/articles/{a['slug']}/">{pic(a['pic'], "(max-width: 680px) 100vw, (max-width: 1100px) 50vw, 33vw", alt="")}<{h}>{ask(a['q'])}</{h}></a></li>'''

# questions the FAQ page already marks up itself: shown here too, but only marked up there
s = (ROOT / "faq/index.html").read_text(); d = json.loads(re.search(r'<script type="application/ld\+json">\s*(.*?)\s*</script>', s, re.S)[1])
TAKEN = {norm(q["name"].replace("'", "’")) for n in d["@graph"] if n.get("@type") == "FAQPage" for q in n["mainEntity"]}

def keys(a):
    """The products an article links to through partners.py."""
    flat = lambda x: [x] if isinstance(x, str) else [y for z in x for y in flat(z)] if isinstance(x, (list, tuple)) else []
    return sorted(set(re.findall(r"\]\(go:([a-z0-9-]+)\)", " ".join(flat(a["body"]) + flat(a["qa"])))))
a_keys = []
for a in ALL:
    a_keys = keys(a)
    if a_keys and not any(not isinstance(b, str) and b[0] == "pay" for b in a["body"]): raise SystemExit(f"articles.py: {a['slug']} links to products but doesn’t say how the page makes money: add (\"pay\",)")
    if bad := [k for k in a_keys if k not in partners.PARTNERS]: raise SystemExit(f"articles.py: {a['slug']} links to {bad}, which isn’t in data/partners.py")
    U = url(a); n = words(a); mins = max(2, round(n / 220)); m = IMAGES[a["pic"]]; d = a.get("up", UP)
    heads = [b[1] for b in a["body"] if not isinstance(b, str) and b[0] in ("h", "mine")]
    toc = nl.join(f'            <li><a href="#{slug(h)}">{e_(h)}</a></li>' for h in heads)
    srcs = nl.join(f'          <li><a href="{u}"' + (' target="_blank" rel="noopener"' if u.startswith("http") else "") + f">{e_(t)}</a></li>" for t, u in a["src"])
    main = f'''    <article>
    <section class="page-hero hero-pic {a['tone']}" aria-labelledby="h-art">
      <div class="wrap">
        <div>
          <nav class="crumbs" aria-label="Breadcrumb"><a href="/articles/">Articles</a></nav>
          <h1 id="h-art" class="ask">{ask(a['q'])}</h1>
          <p class="lede" id="short-answer">{e_(a['short'])}</p>
          <p class="byline"><a href="/about/" rel="author">By Zac Crush</a><time datetime="{d}">{day(d)}</time><span>{mins} min read</span></p>
        </div>
        <figure>{pic(a['pic'], "(max-width: 960px) 100vw, 50vw", "", "eager")}<figcaption>{e_(a['cap'])}</figcaption></figure>
      </div>
    </section>

    <section class="essay" id="article" aria-label="The full answer">
      <div class="wrap">
        <nav class="here" aria-label="On this page">
          <p>On this page</p>
          <ol>
{toc}
            <li><a href="#answers">More questions</a></li>
          </ol>
        </nav>
        <div class="col">
{nl.join(block(b) for b in a['body'])}
        </div>
      </div>
    </section>

    <section id="answers" aria-labelledby="h-qa">
      <div class="wrap">
        <h2 id="h-qa">People also ask</h2>
        <div class="answers">
{nl.join(f'          <div><h3>{e_(q)}</h3><p>{rich(x)}</p></div>' for q, x in a['qa'])}
        </div>
      </div>
    </section>

    <section class="t-mist who-says" aria-labelledby="h-who">
      <div class="wrap">
        {pic("on-set-smile", "(max-width: 800px) 40vw, 240px")}
        <div>
          <h2 id="h-who">Who says?</h2>
          <p>{a.get('who') or WHO.get(a['g'], WHO[''])} <a href="/about/">More about me</a></p>
          <p>Where the facts come from:</p>
          <ul class="srcs">
{srcs}
          </ul>
          <p class="note">Checked {day(a.get('up', UP))}. Rules and prices change. Found a mistake? <a href="/book/#ask">Tell me</a> and I’ll fix it.</p>
        </div>
      </div>
    </section>
    </article>

    <section id="read-next" aria-labelledby="h-next">
      <div class="wrap">
        <div class="head-row"><h2 id="h-next">Read next</h2><p><a class="lnk" href="/articles/">All {len(ALL)} articles</a></p></div>
        <ul class="reads">
{nl.join(card(BY[r]) for r in a['rel'])}
        </ul>
      </div>
    </section>

{CTA}'''
    qas = [(a["q"], a["short"])] + [(q, re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", x)) for q, x in a["qa"]]
    qas = [(q, x) for q, x in qas if norm(q) not in TAKEN]
    group = next(g for g in GROUPS if g[0] == a["g"])
    art = {"@type": "Article", "@id": U + "#article", "headline": a["title"], "alternativeHeadline": a["q"], "description": a["desc"], "abstract": a["short"], "url": U, "mainEntityOfPage": {"@id": U + "#page"}, "inLanguage": "en",
           "image": [og(a), f"{SITE}/assets/img/z/{a['pic']}-{m['widths'][-1]}.webp"], "author": Z, "publisher": Z, "datePublished": d, "dateModified": d, "wordCount": n, "articleSection": group[1], "isPartOf": {"@id": HUB + "#page"},
           "citation": [{"@type": "CreativeWork", "name": t, "url": u if u.startswith("http") else SITE + u} for t, u in a["src"]]}
    page = {"@type": "WebPage", "@id": U + "#page", "url": U, "name": a["title"], "description": a["desc"], "inLanguage": "en", "isPartOf": {"@id": website["@id"]}, "primaryImageOfPage": {"@type": "ImageObject", "url": art["image"][1], "width": m["w"], "height": m["h"]},
            "breadcrumb": {"@id": U + "#breadcrumb"}, "datePublished": d, "dateModified": d, "mainEntity": {"@id": U + "#article"}, "hasPart": {"@id": U + "#answers"}}
    films = [{"@type": "VideoObject", "@id": f"{U}#{b[1]}-video", "name": b[4], "description": b[5], "thumbnailUrl": f"{SITE}/assets/video/{b[1]}.jpg", "contentUrl": f"{SITE}/assets/video/{b[1]}.mp4", "url": f"{U}#{b[1]}", "uploadDate": d + "T00:00:00+07:00", "duration": iso(b[2]), "inLanguage": "en", "isFamilyFriendly": True, "creator": Z, "publisher": Z} for b in a["body"] if not isinstance(b, str) and b[0] == "vid"]
    if films: page["video"] = [{"@id": f["@id"]} for f in films]
    render(f"articles/{a['slug']}/index.html", U, a["title"], a["desc"], "article", og(a), f"{a['q']} Answered by Zac Crush",
           [person, website, page, art, *films, faq(U, qas), *press, crumbs([("Zac Crush", SITE + "/"), ("Articles", HUB), (a["q"], U)])], main, "", {"t-red": "a-red"}.get(a["tone"], "a-blue"))

TITLE = "Articles: Fight Questions Answered by Zac Crush"
DESC = f"{len(ALL)} straight answers about Kun Khmer, Lethwei, wrestling, jiu-jitsu, fighter pay, training in Southeast Asia and building a website, from a wrestler who works there."
def shelf(g, k):
    return f'''    <section id="{g[0]}" aria-labelledby="h-{g[0]}">
      <div class="wrap">
        <div class="head-row"><h2 id="h-{g[0]}">{e_(g[1])}</h2><p>{e_(g[2])}</p></div>
        <ul class="reads">
{nl.join(card(a) for a in ALL if a['g'] == g[0])}
        </ul>
      </div>
    </section>'''
main = f'''    <section class="page-hero hero-pic t-blue" aria-labelledby="h-hub">
      <div class="wrap">
        <div>
          <h1 id="h-hub">You asked Google. I’ll answer.</h1>
          <p class="lede">{len(ALL)} questions people keep typing about fighting, training and traveling out here, and about building a website like this one. The short answer is always at the top. The rest is what I’ve learned on the mat, at ringside and from the people I’ve interviewed.</p>
          <nav class="toc" aria-label="Topics">{"".join(f'<a href="#{g[0]}">{e_(g[1])}</a>' for g in GROUPS)}</nav>
        </div>
        {pic("suit-smile", "(max-width: 960px) 100vw, 50vw", "", "eager")}
      </div>
    </section>

{(nl + nl).join(shelf(g, k) for k, g in enumerate(GROUPS))}

    <section class="half flip t-red" id="your-question" aria-labelledby="h-yq">
      <div>
        <h2 id="h-yq">Got a better one?</h2>
        <p class="lede">Send me the question nobody will answer straight. If I don’t know, I’ll find somebody who does and put a microphone in front of them.</p>
        <div class="btns"><a class="btn primary" href="/book/#ask">Ask me</a><a class="btn" href="/faq/">Short answers</a></div>
      </div>
      <div class="pic">{pic("pp-laugh", "(max-width: 800px) 100vw, 47vw")}</div>
    </section>

{CTA}'''
lst = {"@type": "ItemList", "@id": HUB + "#list", "name": "Articles by Zac Crush", "numberOfItems": len(ALL), "itemListElement": [{"@type": "ListItem", "position": k, "name": a["q"], "url": url(a)} for k, a in enumerate(ALL, 1)]}
page = {"@type": "CollectionPage", "@id": HUB + "#page", "url": HUB, "name": TITLE, "headline": "You asked Google. I’ll answer.", "description": DESC, "inLanguage": "en", "isPartOf": {"@id": website["@id"]}, "author": Z, "breadcrumb": {"@id": HUB + "#breadcrumb"}, "datePublished": UP, "dateModified": UP, "mainEntity": {"@id": HUB + "#list"}}
render("articles/index.html", HUB, TITLE, DESC, "website", f"{SITE}/assets/og/articles.jpg", "Articles by Zac Crush: fight questions, answered", [person, website, page, lst, *press, crumbs([("Zac Crush", SITE + "/"), ("Articles", HUB)])], main, "", "a-blue")
print(f"built Articles: {len(ALL)}, {sum(words(a) for a in ALL):,} words, {sum(len(a['qa']) for a in ALL)} more questions")
