"""Fills /faq/ with every question on the site (Zac, December 24, 2026: “add all questions from all pages”).

Where the questions come from:
1. The first 81 are written by hand in faq/index.html, in <section>s without data-auto. Edit them there.
2. Every other page's own quick answers. They're read from the page's FAQPage data at build time, so a new or changed question shows up here by itself. Never copy them by hand.
   data/faq_words.py gives them wording that makes sense in a long list (“What did he win?” becomes “What did Zac Crush win in Thailand?”) and drops the ones that say the same thing.
   A page that isn't named in PAGES below still gets in, at the end, under “More from around the site”.
3. data/faq_more.json: questions from kf-arena.com and thejunglegrind.com that weren't in the first 81. s: the section, or the page whose group it joins. u: where it came from.
Only 1 and 3 go into this page's FAQPage data, because Google wants each question marked up on one page only.
"""
import html, json, re, sys, unicodedata
from shell import DATA, ROOT, SITE, e_, plain
from nav import site_pages
sys.path.insert(0, str(DATA))
from faq_words import ANSWER, REWORD
from articles import ALL as ARTICLES
nl = "\n"
BARE = True      # Zac, Dec 28, 2026: bare bones. The page holds 40 hand-written questions; each page keeps its own answers. False brings every page’s questions back.
F = ROOT / "faq/index.html"; HERE = SITE + "/faq/"
MORE = json.loads((DATA / "faq_more.json").read_text())
SSF, VGP, BTF = "saigon-superfights", "vietnam-grappling-podcast", "beyond-the-fight"
# (id, heading, line, what the link at the end of a group says, pages in order; * is every page under that one, by episode number)
PAGES = [
    ("big-questions", "The big questions", "What people type into Google about fighting and training out here. Every group has a full article behind it.", "Read the article", [f"articles/{a['slug']}" for a in ARTICLES if a["g"] != "web"]),
    ("websites", "Building a website", "What a website costs, how long it takes, and how Zac builds one that tells your story.", "Read more", ["websites", *(f"articles/{a['slug']}" for a in ARTICLES if a["g"] == "web")]),
    ("play", "The story games", "Bam Bam’s story and Zac’s own, played in the browser.", "Play them", ["play"]),
    ("tools", "Free tools", "The fight poster maker and the website cost calculator.", "Open the tool", ["fight-poster-maker", "website-cost-calculator"]),
    ("events", "Events and dates", "The fight nights Zac has put on, and where to find him next.", "See the page", ["schedule", "road-to-vortex", "vortex-pro", "afc-ho-tram", "da-lat-superfights", "sponsor", "crush-combat", "fights-by-request", SSF, f"{SSF}/i", f"{SSF}/ii", f"{SSF}/iii", f"{SSF}/iv", f"{SSF}/v", f"{SSF}/thursday-night", "vietnam-grappling-invitational"]),
    ("grappling-events", "Grappling events in Southeast Asia", "Who runs them, where they are and when the next one is.", "See the page", ["grappling-events", "grappling-events/street-jiu-jitsu", "grappling-events/vietnam", "grappling-events/cambodia", "grappling-events/thailand", "grappling-events/malaysia"]),
    ("countries", "Zac Crush in six countries", "What he did there, what he won and who he met.", "See the page", ["vietnam", "cambodia", "thailand", "malaysia", "indonesia", "myanmar"]),
    ("on-the-mat", "Zac Crush on the mat", "His matches, his medals, the highlight film and the high school tapes.", "See the page", ["highlights", "techniques", "techniques/front-headlock-seminar", "techniques/leg-locks", "high-school"]),
    ("gyms", "Where to train in Southeast Asia", "Gyms in Vietnam, Cambodia, Malaysia and Indonesia.", "See the gyms", ["gyms/vietnam", "gyms/vietnam/lien-phong", "gyms/vietnam/ocean-club", "gyms/vietnam/arkain-grappling", "gyms/vietnam/team-shark-saigon", "gyms/vietnam/ram-muay-thai", "gyms/vietnam/gisdio", "gyms/vietnam/dragon-mma", "gyms/vietnam/soi-jiu-jitsu", "gyms/vietnam/thao-dien-jiu-jitsu", "gyms/vietnam/10th-planet-saigon", "gyms/vietnam/bjj-hoi-an", "gyms/vietnam/renzo-gracie-da-nang", "gyms/vietnam/ronin-bjj", "gyms/vietnam/vietnam-top-team", "gyms/vietnam/jiboia-martial-arts", "gyms/vietnam/saigon-sports-club", "gyms/cambodia", "gyms/cambodia/kick-center", "gyms/cambodia/cambodian-top-team", "gyms/cambodia/kiri-jiu-jitsu", "gyms/cambodia/mekong-grappling-club", "gyms/cambodia/coach-jackson", "gyms/cambodia/kong-mma", "gyms/cambodia/kingdom-fight-gym", "gyms/cambodia/kun-khmer-club", "gyms/malaysia", "gyms/indonesia"]),
    ("shows", "GMA Beyond The Fight", "Thirteen long talks with fighters, coaches and promoters, and what they said.", "Watch the episode", [BTF, BTF + "/*"]),
    ("podcast", "Vietnam Grappling Podcast", "54 episodes on the people who build grappling in Vietnam.", "Watch the episode", [VGP, VGP + "/*"]),
    ("face-to-face", "Face to Face", "Short interviews, one question at a time.", "Watch the interview", ["johnny-tri-nguyen", "interviews/*"]),
    ("vietnam-pro-wrestling", "Vietnam Pro Wrestling", "VPW, a partner, and Carey Wass, who called two Saigon Superfights.", "See the page", ["vietnam-pro-wrestling"]),
    ("jason-cavness", "Jason Cavness", "The host of The Jason Cavness Experience, and a partner.", "See the page", ["jason-cavness"]),
    ("combat-matrix", "Combat Matrix", "How fighters make money between fights.", "See the page", ["combat-matrix"]),
]
# sections that only hold questions from data/faq_more.json: (id, heading, line, goes after)
EXTRA = [
    ("sov-men", "Sov Men, The Ring and Khmer Flow", "KF Arena’s other co-founder, his gym in Phnom Penh and his Kun Khmer brand.", "kf-arena"),
    ("fight-promotions", "Fights in Cambodia", "Vortex, Interclub, Kiri Super Fights, and how to get on a card.", "sov-men"),
    ("cambodia-or-thailand", "Cambodia or Thailand?", "Two good places to train. Here’s what each one costs.", "plan-your-trip"),
]
norm = lambda q: re.sub(r"[^a-z0-9 ]", "", unicodedata.normalize("NFD", q.lower())).strip()
curl = lambda q: q.replace("'", "’")
used = set()
def slug(q):
    s = re.sub(r"[^a-z0-9]+", "-", re.sub(r"[\u0300-\u036f]", "", unicodedata.normalize("NFD", q.lower().replace("đ", "d")))).strip("-"); k, n = s, 2
    while k in used: k = f"{s}-{n}"; n += 1
    used.add(k); return k
def link(m): return f'<a href="{html.escape(m[2])}"' + (' target="_blank" rel="noopener"' if m[2].startswith("http") else "") + f">{m[1]}</a>"
def rich(t): return re.sub(r"\[([^\]]+)\]\(([^)]+)\)", link, e_(t))
def secs(t): n = 0; [n := n * 60 + int(x) for x in t.split(":")]; return n
def one(q, a, h="h3", src=""):
    return f'''          <details class="qa" id="{slug(q)}">
            <summary><{h}>{e_(q)}</{h}><span class="pm" aria-hidden="true"></span></summary>
            <div class="ans">
              <p>{a}</p>{src}
            </div>
          </details>'''
def source(u): return f'\n              <p class="src"><a href="{u}" target="_blank" rel="noopener">More on {u.split("/")[2]}</a></p>'
def section(i, head, line, body): return f'''    <section id="{i}" aria-labelledby="h-{i}" data-auto>
      <div class="wrap faq-wrap">
        <div class="faq-side">
          <h2 id="h-{i}">{e_(head)}</h2>
          <p class="lede">{e_(line)}</p>
        </div>
        <div class="faq-list">
{body}
        </div>
      </div>
    </section>'''

# ---------- the page as it is, without anything this script added last time ----------
s = F.read_text()
s = re.sub(r"    <section [^>]*data-auto>.*?</section>\n\n", "", s, flags=re.S)
s = re.sub(r"\n<!--more-->.*?<!--/more-->", "", s, flags=re.S)
main = s[s.index("<main"):s.index("</main>")]
used |= set(re.findall(r'\sid="([^"]+)"', main))
seen = {norm(html.unescape(plain(q))) for q in re.findall(r'<details class="qa".*?<h3>(.*?)</h3>', main, re.S)}

# ---------- the questions on every other page ----------
def read(p):
    qa, name = [], ""
    for x in re.findall(r'<script type="application/ld\+json">(.*?)</script>', (ROOT / p / "index.html").read_text(), re.S):
        for n in json.loads(x).get("@graph", []):
            if n.get("@type") == "FAQPage": qa += [(curl(html.unescape(q["name"])), html.unescape(q["acceptedAnswer"]["text"])) for q in n["mainEntity"]]
            if n.get("@type") == "BreadcrumbList": name = n["itemListElement"][-1].get("name", "")
    return qa, html.unescape(name)
found = {p[:-11]: read(p[:-11]) for p in site_pages() if p not in ("index.html", "faq/index.html") and not p.endswith("/vi/index.html")}   # this page is in English
found = {p: v for p, v in found.items() if v[0]}
def group(p, link_text, bare=False):
    qa, name = found.pop(p); words, answers, rows = REWORD.get(p, {}), ANSWER.get(p, {}), []
    for q, a in qa:
        q2 = words.get(q, q)
        if q2 is None or norm(q2) in seen: continue
        seen.add(norm(q2)); rows.append(one(q2, rich(answers.get(q, a)), "h3" if bare else "h4"))
    for x in [x for x in MORE if x["s"] == p and norm(x["q"]) not in seen]:
        seen.add(norm(x["q"])); a = re.sub(r"\(((?:\d+:)?\d{1,2}:\d{2})\)", lambda m: f'(<a href="/{p}/?t={secs(m[1])}">{m[1]}</a>)', rich(x["a"])); rows.append(one(x["q"], a, "h3" if bare else "h4")); more_ld.append(x)
    if not rows or bare: return nl.join(rows)
    return f'''          <details class="grp" id="from-{p.replace('/', '-')}">
            <summary><h3>{e_(name)}</h3><span class="n">{len(rows)}</span><span class="pm" aria-hidden="true"></span></summary>
            <div class="in">
{nl.join(rows)}
              <p class="go"><a class="lnk" href="/{p}/">{link_text}</a></p>
            </div>
          </details>'''
more_ld = []
def number(p): m = re.search(r"Ep\. (\d+)", found[p][1]); return (int(m[1]) if m else 0, p)
def batch(link_text, pages):
    out = []
    for p in pages:
        if p.endswith("/*"): out += [group(x, link_text) for x in sorted([x for x in found if x.startswith(p[:-1])], key=number)]
        elif p in found: out.append(group(p, link_text, bare=p in (BTF, VGP, "combat-matrix")))
    return nl.join(x for x in out if x)

# ---------- put it together ----------
def extra(sec):
    rows = []
    for x in [x for x in MORE if x["s"] == sec and norm(x["q"]) not in seen]:
        seen.add(norm(x["q"])); more_ld.append(x); rows.append(one(x["q"], rich(x["a"]), src=source(x["u"])))
    return nl.join(rows)
hand = re.findall(r'<section id="([^"]+)"', main)
if BARE: MORE, EXTRA, PAGES, found = [], [], [], {}
for sec in hand:                                   # more questions at the end of the hand-written sections
    rows = extra(sec)
    if rows:
        i = s.index("        </div>\n      </div>\n    </section>", s.index(f'<section id="{sec}"'))
        s = s[:i].rstrip("\n") + f"\n<!--more-->\n{rows}\n<!--/more-->\n" + s[i:]
def after(sec): i = s.index("    </section>\n", s.index(f'<section id="{sec}"')); return i + len("    </section>\n\n")
for i, head, line, prev in EXTRA:
    k = after(prev); s = s[:k] + section(i, head, line, extra(i)) + "\n\n" + s[k:]
new = [section(i, head, line, batch(text, pages)) for i, head, line, text, pages in PAGES]
if found:
    print("FAQ: put these pages in PAGES in faqpage.py:", ", ".join(found))
    new.append(section("around-the-site", "More from around the site", "The newest pages.", batch("See the page", sorted(found))))
if new: k = after("zac-crush"); s = s[:k] + new.pop(0) + "\n\n" + s[k:]      # the big questions come second, right after who Zac is
if new: k = s.index("    <!--cta-->"); s = s[:k] + "\n\n".join(new) + "\n\n" + s[k:]
lost = [x["q"] for x in MORE if x not in more_ld]
if lost: sys.exit(f"BUILD STOPPED\n - faq_more.json: no place on the page for {lost}")
vague = [] if BARE else [q for q in re.findall(r"<h[34]>(.*?)</h[34]>", s[s.index("data-auto"):]) if re.match(r"(?:What|Where|When|Why|How|Who|Did|Does|Do|Has|Is|Was|Can)\b[^?]*\b(?:he|she|they|him|her|them|this(?! site))\b", re.sub("“.*?”", "", q)) and not re.search(r"Zac|[A-Z]\w+ [A-Z]", q[4:])]
if vague: print("FAQ: these need fuller wording in data/faq_words.py:", vague)

# ---------- the list of sections, the counts and the structured data ----------
def count(sec): a = s.index(f'<section id="{sec}"'); return s[a:s.index("    </section>", a)].count('class="qa"')
heads = re.findall(r'<section id="([^"]+)".*?<h2 id="h-[^"]+">(.*?)</h2>', s, re.S)
toc = nl.join(f'          <a href="#{i}">{h}<span class="n">{count(i)}</span></a>' for i, h in heads)
s = re.sub(r'(<nav class="toc"[^>]*>\n).*?(\n        </nav>)', lambda m: m[1] + toc + m[2], s, count=1, flags=re.S)
N = s.count('class="qa"')
m = re.search(r'<script type="application/ld\+json">\s*(.*?)\s*</script>', s, re.S); d = json.loads(m[1])
page = next(n for n in d["@graph"] if n.get("@type") == "FAQPage"); mine = {x["q"] for x in MORE}
page["mainEntity"] = [q for q in page["mainEntity"] if q["name"] not in mine] + [{"@type": "Question", "@id": HERE + "#" + re.search(rf'<details class="qa" id="([^"]+)">\s*<summary><h\d>{re.escape(e_(x["q"]))}</h', s)[1], "name": x["q"],
    "acceptedAnswer": {"@type": "Answer", "text": re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", x["a"])}} for x in more_ld]
s = s[:m.start()] + '<script type="application/ld+json">\n' + json.dumps(d, indent=2, ensure_ascii=False) + "\n  </script>" + s[m.end():]
def counted(t): return re.sub(r"\b\d+ answers\b(?= (?:about|on|in one)|</a>)", f"{N} answers", t)
s = counted(s)
if s != F.read_text(): F.write_text(s)
for f in ("about/index.html", "book/index.html", "llms.txt"):
    t = (ROOT / f).read_text(); t2 = counted(t)
    if t2 != t: (ROOT / f).write_text(t2)
if BARE: print(f"FAQ: {N} questions")
else:
    f = ROOT / "llms-full.txt"; t = f.read_text(); head = "### Also asked on kf-arena.com and thejunglegrind.com"
    if head in t: t = t[:t.index(head)]
    t = re.sub(r"^## Frequently asked questions \(\d+\)", f"## Frequently asked questions ({len(page['mainEntity'])})", t.rstrip(), flags=re.M)
    t += f"\n\n{head}\n\n" + "\n\n".join(f"**Q: {x['q']}**\n\n" + re.sub(r"\]\(/", f"]({SITE}/", x["a"]) for x in more_ld) + "\n"
    if t != f.read_text(): f.write_text(t)
    print(f"FAQ: {N} questions, {len(page['mainEntity'])} of them marked up here")
