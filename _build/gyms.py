"""Builds /gyms/ (Where to train) and /gyms/vietnam|cambodia|malaysia|indonesia/. Zac asked for them on December 23, 2026. The gyms are in data/gyms.py."""
import sys
from urllib.parse import quote_plus
from shell import CTA, DATA, ROOT, SITE, Z, crumbs, e_, faq, person, pic, press, render, website
sys.path.insert(0, str(DATA))
from gyms_data import COUNTRIES
import gyms_vi as VI
from dalat_text import BAND

HUB, UP, nl = f"{SITE}/gyms/", "2026-12-23", "\n"
def link(label, u): return f'<a href="{e_(u)}"' + (' target="_blank" rel="noopener"' if u.startswith("http") else "") + f'>{e_(label)}</a>'
def row(x, h="h4"):
    go = [link(*m) for m in x["more"]] + ([link("Website" if "facebook" not in x["web"] and "smoothcomp" not in x["web"] else "Facebook page" if "facebook" in x["web"] else "Club page", x["web"])] if x["web"] else []) + ([link("Map", "https://www.google.com/maps/search/?api=1&query=" + quote_plus(x["geo"]))] if x["geo"] != "none" else [])
    where = ", ".join(p for p in (x["at"], x["area"]) if p)
    return f'''            <li><{h}>{e_(x["name"])}</{h}><p class="does">{e_(x["does"])}</p><p>{e_(x["line"])}</p><p class="where">{e_(where)}</p><p class="go">{"".join(go)}</p></li>'''
def group(place, photo, note, gyms): return f'''        <div class="fb gy">
          <div>{pic(photo, "(max-width: 960px) 100vw, 26vw") if photo else ""}<h3>{e_(place)}</h3><p>{e_(note)}</p></div>
          <ul>
{nl.join(row(x) for x in gyms)}
          </ul>
        </div>'''
def tile(c): return f'''        <li><a class="who" href="/gyms/{c['key']}/"><span class="pic">{pic(c['pic'], "(max-width: 680px) 50vw, 25vw", alt="")}</span><h3>{e_(c['name'])}</h3><p>{e_(c['card'])}</p></a></li>'''
def all_of(c): return ([c["lead"]] if c.get("lead") else []) + [x for g in c["know"] for x in g[3]] + c["more"]
def node(u, c, x, k):
    n = {"@type": "SportsActivityLocation", "@id": f"{u}#gym-{k}", "name": x["name"], "description": x["does"], "address": {"@type": "PostalAddress", **({"streetAddress": x["at"]} if x["at"] else {}), "addressLocality": x["area"], "addressCountry": c["name"]}}
    if x["web"]: n["url"] = x["web"]
    return n

def LANGS(vi):      # Tiếng Việt / English, on the Vietnam page and its Vietnamese twin
    on = ' aria-current="true"'
    return f'<nav class="langs" aria-label="{VI.T["langs"] if vi else "Language"}"><a href="/gyms/vietnam/vi/" lang="vi" hreflang="vi"{on if vi else ""}>Tiếng Việt</a><a href="/gyms/vietnam/" lang="en" hreflang="en"{"" if vi else on}>English</a></nav>'
def twins(out, vi):      # tells Google the two pages are the same page in two languages
    f = ROOT / out; s = f.read_text(); en, v = HUB + "vietnam/", HUB + "vietnam/vi/"; canon = f'<link rel="canonical" href="{v if vi else en}">'
    assert canon in s
    s = s.replace(canon, canon + "".join(f'\n  <link rel="alternate" hreflang="{h}" href="{x}">' for h, x in (("en", en), ("vi", v), ("x-default", en))))
    if vi: s = s.replace('<html lang="en">', '<html lang="vi">', 1).replace('<meta property="og:locale" content="en_US">', '<meta property="og:locale" content="vi_VN">\n  <meta property="og:locale:alternate" content="en_US">', 1)
    f.write_text(s)

for c in COUNTRIES:
    U = HUB + c["key"] + "/"; know = c["know"]; extra = ""
    if c.get("lead"):
        x = c["lead"]
        extra = f'''    <section class="gy-lead t-blue" id="bali-mma" aria-labelledby="h-lead">
      <div class="wrap two">
        <div>
          <h2 id="h-lead">{e_(x["name"])}</h2>
          <p class="lede">{e_(x["line"])}</p>
          <div class="btns"><a class="btn primary" href="{x['web']}" target="_blank" rel="noopener">Visit their site</a><a class="btn" href="https://www.google.com/maps/search/?api=1&amp;query={quote_plus(x['geo'])}" target="_blank" rel="noopener">Find it on the map</a></div>
        </div>
        <dl class="facts"><div><dt>Teaches</dt><dd>{e_(x["does"])}</dd></div><div><dt>Where</dt><dd>{e_(x["at"])}, {e_(x["area"])}</dd></div><div><dt>Open since</dt><dd>2014</dd></div></dl>
      </div>
    </section>

'''
    if know:
        extra = f'''    <section class="t-mist" id="gyms-i-know" aria-labelledby="h-know">
      <div class="wrap">
        <div class="head-row"><h2 id="h-know">Gyms I know</h2><p>Every one of these has a story on this site. Tap through and meet the people.</p></div>
{nl.join(group(*g) for g in know)}
      </div>
    </section>

'''
    if c.get("feature"):
        x = c["feature"]
        extra = f'''    <section class="half t-deep" id="{x['id']}" aria-labelledby="h-{x['id']}">
      <div class="pic wide">{pic(x['pic'], "(max-width: 800px) 100vw, 47vw")}</div>
      <div>
        <h2 id="h-{x['id']}">{e_(x['h'])}</h2>
        <p class="lede">{e_(x['p'])}</p>
        <div class="btns"><a class="btn primary" href="{x['go'][0]}">{e_(x['go'][1])}</a><a class="btn" href="{x['more'][0]}">{e_(x['more'][1])}</a></div>
      </div>
    </section>

''' + extra
    main = f'''    <section class="page-hero hero-pic {c['cls']}" aria-labelledby="h-gym">
      <div class="wrap">
        <div>
          {LANGS(False) if c['key'] == 'vietnam' else ''}<nav class="crumbs" aria-label="Breadcrumb"><a href="/gyms/">Where to train</a><span aria-hidden="true">/</span><span aria-current="page">{c['name']}</span></nav>
          <h1 id="h-gym">{e_(c['h1'])}</h1>
          <p class="lede">{e_(c['lede'])}</p>
          <div class="btns"><a class="btn primary" href="#{'gyms-i-know' if know else 'bali-mma'}">See the gyms</a>{f'<a class="btn" href="{c["back"][0]}">{e_(c["back"][1])}</a>' if c["back"] else ''}</div>
        </div>
        {pic(c['pic'], "(max-width: 960px) 100vw, 50vw", "", "eager")}
      </div>
    </section>

{extra}    <section id="more-gyms" aria-labelledby="h-mg">
      <div class="wrap">
        <div class="head-row"><h2 id="h-mg">{"More places to train" if know else "More of Bali, and Jakarta"}</h2><p>{"I don’t have a story from these yet. Maybe you’ll bring me one." if know else "Gyms move and timetables change. Send them a message before you turn up."}</p></div>
        <ul class="gy-more">
{nl.join(row(x, "h3") for x in c["more"])}
        </ul>
        <p class="note">{"Gyms move and timetables change, so send a message before you turn up. " if know else ""}Run a gym here? <a href="/book/">Tell me about it</a>.</p>
      </div>
    </section>

    <section id="answers" aria-labelledby="h-qa">
      <div class="wrap">
        <h2 id="h-qa">Quick answers</h2>
        <div class="answers">
{nl.join(f'          <div><h3>{e_(q)}</h3><p>{e_(a)}</p></div>' for q, a in c["qa"])}
        </div>
      </div>
    </section>

    <section class="more-people" id="next-country" aria-labelledby="h-nc">
      <div class="wrap head-row"><h2 id="h-nc">Going further?</h2><p>The gyms in the next country over.</p></div>
      <ul class="wall three places-to-train">
{nl.join(tile(o) for o in COUNTRIES if o is not c)}
      </ul>
    </section>

{CTA}'''
    place = {"@type": "Country", "@id": U + "#country", "name": c["name"], "sameAs": c["wiki"]}
    gs = [node(U, c, x, k) for k, x in enumerate(all_of(c), 1)]
    lst = {"@type": "ItemList", "@id": U + "#list", "name": f"Martial arts gyms in {c['name']}", "numberOfItems": len(gs), "itemListElement": [{"@type": "ListItem", "position": k, "item": {"@id": n["@id"]}} for k, n in enumerate(gs, 1)]}
    page = {"@type": "CollectionPage", "@id": U + "#page", "url": U, "name": c["title"], "headline": c["h1"], "description": c["desc"], "inLanguage": "en", "isPartOf": {"@id": website["@id"]}, "about": {"@id": place["@id"]}, "author": Z, "mainEntity": {"@id": lst["@id"]},
            "breadcrumb": {"@id": U + "#breadcrumb"}, "datePublished": UP, "dateModified": UP, "hasPart": {"@id": U + "#answers"}}
    render(f"gyms/{c['key']}/index.html", U, c["title"], c["desc"], "article", f"{SITE}/assets/og/gyms-{c['key']}.jpg", f"Where to train in {c['name']}, by Zac Crush",
           [person, website, page, place, lst, *gs, faq(U, c["qa"]), *press, crumbs([("Zac Crush", SITE + "/"), ("Where to train", HUB), (c["name"], U)])], main, "", c["tone"])

twins("gyms/vietnam/index.html", False)

def vietnamese():
    """/gyms/vietnam/vi/: the same gyms in Vietnamese. Words in data/gyms_vi.py."""
    c = next(x for x in COUNTRIES if x["key"] == "vietnam"); T, UV = VI.T, HUB + "vietnam/vi/"; n = len(all_of(c)); title, desc = T["title"].format(n=n), T["desc"].format(n=n)
    def one(x, h="h4"):
        area, line, does, labels = VI.GYMS[x["name"]]; assert len(labels) == len(x["more"]), x["name"]
        go = [link(l, m[1]) for l, m in zip(labels, x["more"])]
        if x["web"]: go.append(link(T["fb"] if "facebook" in x["web"] else T["club"] if "smoothcomp" in x["web"] else T["web"], x["web"]))
        go.append(link(T["map"], "https://www.google.com/maps/search/?api=1&query=" + quote_plus(x["geo"])))
        at = x["at"].replace(", District 10, and ", ", Quận 10, và ").replace(", and ", ", và ").replace("Alley 274", "Ngõ 274").replace("Block ", "Block ").replace("Rạch Miễu Sports Center", "Trung tâm Thể thao Rạch Miễu").replace("140–142 Street 11", "140–142 Đường số 11")
        return f'''            <li><{h}>{e_(x["name"])}</{h}><p class="does">{e_(does)}</p><p>{e_(line)}</p><p class="where">{e_(", ".join(p for p in (at, area) if p))}</p><p class="go">{"".join(go)}</p></li>'''
    def grp(place, photo, note, gyms):
        h, p = VI.GROUPS[place]
        return f'''        <div class="fb gy">
          <div>{pic(photo, "(max-width: 960px) 100vw, 26vw", alt="")}<h3>{e_(h)}</h3><p>{e_(p)}</p></div>
          <ul>
{nl.join(one(x) for x in gyms)}
          </ul>
        </div>'''
    band = CTA
    for a, b in BAND: assert a in band, a; band = band.replace(a, b)
    f, lp, cp = c["feature"], T["lp"], T["compete"]
    main = f'''    <section class="page-hero hero-pic t-blue" aria-labelledby="h-gym">
      <div class="wrap">
        <div>
          {LANGS(True)}<nav class="crumbs" aria-label="Breadcrumb"><a href="/gyms/">{T["train"]}</a><span aria-hidden="true">/</span><span aria-current="page">{T["vn"]}</span></nav>
          <h1 id="h-gym">{T["h1"]}</h1>
          <p class="lede">{T["lede"]}</p>
          <div class="btns"><a class="btn primary" href="#gyms-i-know">{T["see"]}</a><a class="btn" href="/da-lat-superfights/vi/">{cp[2]}</a></div>
        </div>
        {pic(c["pic"], "(max-width: 960px) 100vw, 50vw", "", "eager")}
      </div>
    </section>

    <section class="half t-deep" id="lien-phong" aria-labelledby="h-lien-phong">
      <div class="pic wide">{pic(f["pic"], "(max-width: 800px) 100vw, 47vw")}</div>
      <div>
        <h2 id="h-lien-phong">{lp[0]}</h2>
        <p class="lede">{lp[1]}</p>
        <div class="btns"><a class="btn primary" href="{f["go"][0]}">{lp[2]}</a><a class="btn" href="{f["more"][0]}">{lp[3]}</a></div>
      </div>
    </section>

    <section class="t-mist" id="gyms-i-know" aria-labelledby="h-know">
      <div class="wrap">
        <div class="head-row"><h2 id="h-know">{T["know"][0]}</h2><p>{T["know"][1]}</p></div>
{nl.join(grp(*g) for g in c["know"])}
      </div>
    </section>

    <section id="more-gyms" aria-labelledby="h-mg">
      <div class="wrap">
        <div class="head-row"><h2 id="h-mg">{T["more"][0]}</h2><p>{T["more"][1]}</p></div>
        <ul class="gy-more">
{nl.join(one(x, "h3") for x in c["more"])}
        </ul>
        <p class="note">{T["note"]} {T["run"]} <a href="/book/">{T["tell"]}</a>.</p>
      </div>
    </section>

    <section id="answers" aria-labelledby="h-qa">
      <div class="wrap">
        <h2 id="h-qa">{T["qa_h"]}</h2>
        <div class="answers">
{nl.join(f'          <div><h3>{e_(q)}</h3><p>{e_(a)}</p></div>' for q, a in VI.QA)}
        </div>
      </div>
    </section>

    <section class="t-mist" id="thi-dau" aria-labelledby="h-td">
      <div class="wrap"><h2 id="h-td">{cp[0]}</h2><p class="lede">{cp[1]}</p><div class="btns"><a class="btn primary" href="/da-lat-superfights/vi/">{cp[2]}</a></div></div>
    </section>

{band}'''
    page = {"@type": "CollectionPage", "@id": UV + "#page", "url": UV, "name": title, "headline": T["h1"], "description": desc, "inLanguage": "vi", "isPartOf": {"@id": website["@id"]}, "author": Z, "translationOfWork": {"@id": HUB + "vietnam/#page"}, "breadcrumb": {"@id": UV + "#breadcrumb"}, "datePublished": "2026-12-27", "dateModified": "2026-12-27"}
    render("gyms/vietnam/vi/index.html", UV, title, desc, "article", f"{SITE}/assets/og/gyms-vietnam.jpg", T["ogalt"], [person, website, page, *press, crumbs([("Zac Crush", SITE + "/"), (T["train"], HUB), (T["vn"], UV)])], main, "", c["tone"])
    twins("gyms/vietnam/vi/index.html", True)
vietnamese()

TITLE = "BJJ & MMA Gyms in Southeast Asia: Where to Train | Zac Crush"
DESC = "Martial arts gyms in Vietnam, Cambodia, Malaysia and Indonesia: jiu-jitsu, MMA, Muay Thai and Kun Khmer, picked by Zac Crush, who has fought, coached and filmed there."
total = sum(len(all_of(c)) for c in COUNTRIES)
main = f'''    <section class="page-hero hero-pic t-blue" aria-labelledby="h-hub">
      <div class="wrap">
        <div>
          <nav class="crumbs" aria-label="Breadcrumb"><a href="/travels/">Travels</a><span aria-hidden="true">/</span><span aria-current="page">Where to train</span></nav>
          <h1 id="h-hub">Where to train in Southeast Asia</h1>
          <p class="lede">Packing a mouthguard? Here are {total} gyms in four countries. Most of them I know because I’ve fought there, taught there or put a microphone in front of the coach.</p>
          <div class="btns"><a class="btn primary" href="#countries">Pick a country</a></div>
        </div>
        {pic("champion", "(max-width: 960px) 100vw, 50vw", "", "eager")}
      </div>
    </section>

    <section class="more-people" id="countries" aria-labelledby="h-c">
      <div class="wrap head-row"><h2 id="h-c">Four countries</h2><p>Tap one to see its gyms.</p></div>
      <ul class="wall four places-to-train">
{nl.join(tile(c) for c in COUNTRIES)}
      </ul>
    </section>

    <section class="half t-deep" id="my-gym" aria-labelledby="h-mine">
      <div class="pic">{pic("kayak", "(max-width: 800px) 100vw, 47vw")}</div>
      <div>
        <h2 id="h-mine">Or come to mine.</h2>
        <p class="lede">Jungle Grind MMA is in Banlung, in Cambodia’s far northeast. We wrestle in the morning, and sometimes we take kayaks to the fight.</p>
        <div class="btns"><a class="btn primary" href="/the-jungle-grind/">The Jungle Grind</a><a class="btn" href="/schedule/">Where I’ll be next</a></div>
      </div>
    </section>

{CTA}'''
page = {"@type": "CollectionPage", "@id": HUB + "#page", "url": HUB, "name": TITLE, "description": DESC, "inLanguage": "en", "isPartOf": {"@id": website["@id"]}, "author": Z, "breadcrumb": {"@id": HUB + "#breadcrumb"}, "datePublished": UP, "dateModified": UP, "mainEntity": {"@id": HUB + "#list"}}
lst = {"@type": "ItemList", "@id": HUB + "#list", "name": "Martial arts gyms in Southeast Asia, by country", "numberOfItems": len(COUNTRIES), "itemListElement": [{"@type": "ListItem", "position": k, "name": c["name"], "url": f"{HUB}{c['key']}/"} for k, c in enumerate(COUNTRIES, 1)]}
render("gyms/index.html", HUB, TITLE, DESC, "website", f"{SITE}/assets/og/gyms.jpg", "Where to train in Southeast Asia, by Zac Crush", [person, website, page, lst, *press, crumbs([("Zac Crush", SITE + "/"), ("Travels", SITE + "/travels/"), ("Where to train", HUB)])], main, "", "a-blue")
print(f"built Where to train: {total} gyms in {len(COUNTRIES)} countries")
