"""Builds /gyms/ (Where to train) and /gyms/vietnam|cambodia|malaysia|indonesia/. Zac asked for them on December 23, 2026. The gyms are in data/gyms.py."""
import sys
from urllib.parse import quote_plus
from cinema import JS
from shell import CTA, DATA, PLAY, ROOT, SITE, Z, crumbs, e_, faq, person, pic, press, render, tc, website
sys.path.insert(0, str(DATA))
from gyms_data import COUNTRIES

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
SHAPE = {"wide": " data-wide", "tall": " data-tall", "four": ""}
def video(x, inside, cls="", title=""):   # a button play.js understands (see cinema.py)
    cc = f' data-captions-src="/assets/video/{x["src"]}.vtt" data-cc-label="English"' if x["cc"] else ""
    if x["src"]: assert (ROOT / f"assets/video/{x['src']}.mp4").exists() and (not x["cc"] or (ROOT / f"assets/video/{x['src']}.vtt").exists()), x["src"]
    where = f'data-id="{x["id"]}"' if x["id"] else f'data-src="/assets/video/{x["src"]}.mp4"{cc}'
    return f'<button type="button"{f' class="{cls}"' if cls else ""} {where}{SHAPE[x["shape"]]} data-title="{e_(title or x["t"])}">{inside}</button>'
def own_page(n): return "See The Jungle Grind" if n.startswith("Jungle") else f"See {n}’s page" if n.startswith("Coach") else f"See inside {n}"
def person_card(x):
    """One gym, led by the person who runs it."""
    go = [link(*m) for m in x["more"]] + ([link("Website", x["web"])] if x["web"] else []) + ([link("Map", "https://www.google.com/maps/search/?api=1&query=" + quote_plus(x["geo"]))] if x["geo"] != "none" else [])
    at, p = ", ".join(q for q in (x["at"], x["area"]) if q), x.get("play")
    if x.get("pic"): im = pic(x["pic"], "(max-width: 680px) 100vw, (max-width: 1100px) 50vw, 33vw").replace("<img ", f'<img style="object-position:{x["pos"]}" ', 1)
    elif x.get("thumb"): im = f'<img src="https://i.ytimg.com/vi/{x["thumb"]}/maxresdefault.jpg" alt="Training at {e_(x["name"])}, from the gym’s own video" width="1280" height="720" loading="lazy" decoding="async">'
    else: im = ""
    say = f'<b>{e_(p["t"])}{", " + tc(p["secs"]) if p["secs"] else ""}</b>' if p else ""
    top = video(p, f'<span class="pic">{im}{PLAY}</span>{say}', "face", f"{p['t']}, {x['name']}") if p else f'<div class="face none"><span class="pic">{"".join(f"<span class={chr(34)}nametape{chr(34)}>{e_(n)}</span>" for n in x["names"])}<a class="lnk" href="/book/">Is this your gym? Send me a photo.</a></span></div>'
    if x.get("page") and not p: top = f'<a class="face none" href="{x["page"]}"><span class="pic">{"".join(f"<span class={chr(34)}nametape{chr(34)}>{e_(n)}</span>" for n in x["names"])}</span></a>'
    who = (f'<p class="nametape">{e_(x["boss"])}</p><p class="role">{e_(x["role"])}</p>' if x.get("boss") else "")
    if x.get("seal"): who = f'<img class="crest" src="/assets/img/coach-jackson-eagle.webp" alt="His eagle" width="720" height="720" loading="lazy" decoding="async">' + who
    watch = f'<p class="watch"><span>Watch</span>{"".join(video(w, f"<b>{e_(w["t"])}</b>", "", f"{w["t"]}, {x["name"]}") for w in x["watch"])}</p>' if x.get("watch") else ""
    title = e_(x["name"]) if x["name"] != x.get("boss") else "Train with " + e_(x["name"])
    return f'''        <li id="{x["name"].lower().replace(" ", "-")}">{top}{who}{f'''<a class="open" href="{x["page"]}"><h3>{title}</h3><p class="does">{e_(x["does"])}</p><p>{e_(x["line"])}</p><p class="where">{e_(at)}</p><span class="btn primary">{e_(own_page(x["name"]))}</span></a>''' if x.get("page") else f'''<h3>{title}</h3><p class="does">{e_(x["does"])}</p><p>{e_(x["line"])}</p><p class="where">{e_(at)}</p>'''}{watch}<p class="go">{"".join(go)}</p></li>'''
def tile(c): return f'''        <li><a class="who" href="/gyms/{c['key']}/"><span class="pic">{pic(c['pic'], "(max-width: 680px) 50vw, 25vw", alt="")}</span><h3>{e_(c['name'])}</h3><p>{e_(c['card'])}</p></a></li>'''
def all_of(c): return ([c["lead"]] if c.get("lead") else []) + [x for g in c["know"] for x in g[3]] + c["more"]
def node(u, c, x, k):
    n = {"@type": "SportsActivityLocation", "@id": f"{u}#gym-{k}", "name": x["name"], "description": x["does"], "address": {"@type": "PostalAddress", **({"streetAddress": x["at"]} if x["at"] else {}), "addressLocality": x["area"], "addressCountry": c["name"]}}
    if x["web"]: n["url"] = x["web"]
    if x.get("boss"): n["employee"] = Z if x["boss"] == "Zac Crush" else {"@type": "Person", "name": x["boss"], "jobTitle": x["role"]}
    return n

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
    people = [x for q in know for x in q[3]] + c["more"] if c.get("people") else []
    if people:
        extra = f'''    <section class="gym-people" id="gyms-i-know" aria-labelledby="h-know">
      <div class="wrap head-row"><h2 id="h-know">Meet the coaches</h2><p>Tap a face to play the video. Tap a name to open their page.</p></div>
      <div class="wrap"><ul class="gym-index">{"".join(f'<li><a href="{x["page"]}"><b>{e_(x["name"])}</b><span>{e_(x["area"].split(", ")[-1] if x["area"] != "Banlung, Ratanakiri" else "Banlung")}</span></a></li>' for x in people if x.get("page"))}</ul></div>
      <ul class="gym-wall">
{nl.join(map(person_card, people))}
      </ul>
      <div class="wrap"><p class="note">Gyms move and timetables change, so send a message before you turn up. Run a gym here? <a href="/book/">Tell me about it</a>.</p></div>
    </section>

'''
    elif know:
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
    more = "" if people else f'''    <section id="more-gyms" aria-labelledby="h-mg">
      <div class="wrap">
        <div class="head-row"><h2 id="h-mg">{"More places to train" if know else "More of Bali, and Jakarta"}</h2><p>{"I don’t have a story from these yet. Maybe you’ll bring me one." if know else "Gyms move and timetables change. Send them a message before you turn up."}</p></div>
        <ul class="gy-more">
{nl.join(row(x, "h3") for x in c["more"])}
        </ul>
        <p class="note">{"Gyms move and timetables change, so send a message before you turn up. " if know else ""}Run a gym here? <a href="/book/">Tell me about it</a>.</p>
      </div>
    </section>

'''
    main = f'''    <section class="page-hero hero-pic {c['cls']}" aria-labelledby="h-gym">
      <div class="wrap">
        <div>
          <nav class="crumbs" aria-label="Breadcrumb"><a href="/gyms/">Where to train</a><span aria-hidden="true">/</span><span aria-current="page">{c['name']}</span></nav>
          <h1 id="h-gym">{e_(c['h1'])}</h1>
          <p class="lede">{e_(c['lede'])}</p>
          <div class="btns"><a class="btn primary" href="#{'gyms-i-know' if know else 'bali-mma'}">See the gyms</a>{f'<a class="btn" href="{c["back"][0]}">{e_(c["back"][1])}</a>' if c["back"] else ''}</div>
        </div>
        {pic(c['pic'], "(max-width: 960px) 100vw, 50vw", "", "eager")}
      </div>
    </section>

{extra}{more}    <section id="answers" aria-labelledby="h-qa">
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
           [person, website, page, place, lst, *gs, faq(U, c["qa"]), *press, crumbs([("Zac Crush", SITE + "/"), ("Where to train", HUB), (c["name"], U)])], main, JS if people else "", c["tone"])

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
