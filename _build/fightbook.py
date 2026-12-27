"""Builds /fightbook-mma/: FightBook MMA, the US media partner. Their newest stories, and every one that names Zac Crush.

The page updates itself from /api/fightbook (netlify/functions/fightbook.mjs): the newest six stories, and new ones that name Zac or
The Jungle Grind. What's below is the saved copy that search engines read,
and what everyone sees while FightBook's firewall refuses our server (403 on Dec 23, 2026; Roberto Villa's team would have to allow it). To refresh the newest six in data/fightbook.json:
    node -e 'import("./netlify/functions/fightbook.mjs").then(async m => console.log(JSON.stringify((await (await m.default()).json()).latest, null, 1)))' > _build/data/fightbook.json
New story about Zac: add it to STORIES with one line in our own words. Headlines are FightBook's. Zac asked for their photos (Dec 23, 2026), but they
show fighters we have no pictures of, so nothing of theirs is copied: the page uses his own photos, and name tape for the people he interviewed.
When he sends his own footage of an interview, add the still to data/images.json and name it in PHOTOS: the story gets the picture by itself.
"""
import json
from shell import CTA, DATA, SITE, Z, crumbs, day, e_, person, pic, render, website
from nav import FIGHTBOOK_LINKS

U = f"{SITE}/fightbook-mma/"
F = "https://www.fightbookmma.com/"
CHECKED = "2026-12-24"
MINE = F + "zac-crush/"   # their page about Zac, linked in their header since Dec 23, 2026
# (group, date, address, FightBook's headline, one line of ours). All by Roberto Villa.
STORIES = [
    ("new", "2026-12-23", "jungle-grind-free-mma-training-cambodia/", "The Gym at the End of the Road", "Free training in Banlung, and how Bam Bam got from the coconut trees to a pro fight."),
    ("new", "2026-12-23", "zac-crush-saigon-superfights-vietnam/", "He Lost Nearly All of His First 50 Matches. Then He Built a Stage for Everyone Else.", "That’s me. From a very bad first year of wrestling to Saigon Superfights."),
    ("new", "2026-12-23", "bam-media-bam-bam-cambodia-mma-story/", "One Fighter, Two Languages: The Media Team Making Cambodia Care About a Coconut Farmer", "BAM tells his story in Khmer. I tell it in English."),
    ("new", "2026-12-23", "cambodia-vietnam-mma-fight-road/", "The Fight Road Between Saigon and Phnom Penh", "How Cambodian fighters started winning in Vietnam, with my part in it at GMA."),
    ("new", "2026-12-23", "hun-chanreach-cambodia-vortex-mma/", "From Brooklyn to the Cage in Phnom Penh: Hun ChanReach Is Building the MMA League Cambodia Needed", "The coach behind Cambodian Top Team and Vortex."),
    ("new", "2026-12-23", "road-to-vortex-december-28-2026-fight-card/", "Road to Vortex Opens the Door: Cambodia’s Local MMA Fighters Get Their Shot on December 28", "All nine fights, with Bam Bam’s pro debut among them."),
    ("new", "2026-12-23", "how-to-fight-cambodia-road-to-vortex/", "Want to Fight in Cambodia? How Road to Vortex Takes Local Fighters to the International Stage", "How to get on a card here, step by step."),
    ("talks", "2026-07-21", "lfc-lethwei-global-expansion-bare-knuckle-boxing/", "Lethwei Is Coming for the World: Inside LFC’s Plan to Make Bare-Knuckle Burmese Boxing a Global Force", "Nick Chapman tells me where he wants to take Lethwei next."),
    ("talks", "2026-07-06", "no-bridge-just-brawlers-dave-leduc-kong-mma/", "No Bridge, Just Brawlers: Dave Leduc’s Unfiltered Vision for Kong MMA", "I took a camera to Koh Rong and Dave Leduc walked me around his half-built gym."),
    ("talks", "2026-06-24", "dave-leduc-kun-khmer-cambodia-combat-sports-global-rise/", "Dave Leduc Explains Why Kun Khmer Is Ready for a Global Breakthrough", "I asked Dave why so few people outside Cambodia know Kun Khmer."),
    ("talks", "2026-06-24", "nick-chapman-kf-arena-01-kun-khmer-lethwei-fighting-championship/", "Nick Chapman Flying to KF Arena 01: “When You Pay a Fighter, They’re There to Fight”", "A Sunday morning talk in Hồ Tràm, the day after a fight night."),
    ("talks", "2026-06-23", "martin-avery-amanda-meltzer-kf-arena-five-rounds-kun-khmer/", "KF Arena 01: Coach Martin Avery Reveals the Vision Behind Amanda Meltzer’s Historic Five-Round Fight", "Amanda Meltzer’s coach tells me why he pushed for five rounds."),
    ("me", "2026-07-07", "kf-arena-02-professional-mma-cambodia-mainstream/", "KF Arena 02 Makes History as Professional MMA Arrives in Cambodia’s Mainstream Combat Sports Scene", "Roberto interviews me about putting pro MMA on a Kun Khmer card."),
    ("me", "2026-05-18", "kf-arena-kun-khmer-cambodia-global-expansion/", "KF Arena Is Doing What No Kun Khmer Promotion Has Done Before — And It’s Only Getting Started", "The first one: my podcast, KF Arena, and how the partnership began."),
    ("kf", "2026-06-26", "kf-arena-01-results-kun-khmer-phnom-penh-cambodia/", "KF Arena 01 Results: Kun Khmer Makes International Debut in Historic Cambodia Fight Event", "Results from the first night."),
    ("kf", "2026-06-26", "kf-arena-01-kun-khmer-global-debut-cambodia/", "KF Arena 01 Live Stream- Cambodia’s Kun Khmer Promotion Makes Global Debut in Phnom Penh", "Fight day, and how to watch from the US."),
    ("kf", "2026-06-14", "kf-arena-01-badboybert-khmer-culture-kun-khmer-bokator-phnom-penh/", "KF Arena Signs BadBoyBert for Debut Event — Celebrating Khmer Culture with Kun Khmer & Bokator", "BadBoyBert joins the show."),
    ("kf", "2026-06-11", "dave-leduc-kf-arena-01-kun-khmer-future/", "Dave Leduc’s KF Arena 01 Attendance Signals a Bigger Future for Kun Khmer", "A Lethwei champion takes a seat at our debut."),
    ("kf", "2026-06-09", "fightbook-mma-official-usa-streaming-partner-kf-arena/", "FightBook MMA Named Official USA Streaming Partner for KF Arena’s Historic Kun Khmer Events", "The streaming deal, announced."),
    ("kf", "2026-06-09", "kf-arena-lethwei-fighting-championship-partnership/", "KF Arena and Lethwei Fighting Championship Unite to Bring Ancient Martial Arts to Global Audiences", "Cambodia and Myanmar’s old arts team up."),
]
# who the story is about, for the name tape; and Zac's own stills, once we have them (address: name in data/images.json)
_who = {"bam-media-bam-bam": "Bam Bam", "cambodia-vietnam": "Rin Saroth", "hun-chanreach": "Hun ChanReach", "lfc-lethwei": "Nick Chapman", "no-bridge": "Dave Leduc", "dave-leduc-kun": "Dave Leduc", "nick-chapman": "Nick Chapman", "martin-avery": "Martin Avery"}
WHO = {s[2]: n for s in STORIES for k, n in _who.items() if s[2].startswith(k)}; assert len(WHO) == len(_who)
PHOTOS = {}
GROUPS = [("new", "Seven in one day", "December 23, 2026: the gym, Bam Bam, Vortex and me.", "jg-team"),
          ("talks", "They started with my interviews", "I asked the questions. FightBook wrote the story.", "jtn"),
          ("me", "Roberto interviews me", "Same job, other chair.", "on-set-listen"),
          ("kf", "KF Arena, fight by fight", "I’m in these as co-founder.", "kf-amanda")]
WORDS = {13: "Thirteen", 14: "Fourteen", 15: "Fifteen", 16: "Sixteen", 17: "Seventeen", 18: "Eighteen", 19: "Nineteen", 20: "Twenty"}
N = len(STORIES); assert len({s[2] for s in STORIES}) == N and {s[0] for s in STORIES} == {g[0] for g in GROUPS}
talks = sum(s[0] == "talks" for s in STORIES); assert talks == 5
TITLE = "FightBook MMA x Zac Crush | US media partner"
DESC = f"FightBook MMA is Zac Crush’s US media partner. Read its latest fight news, and all {N} stories that name him: The Jungle Grind, Bam Bam, Vortex, KF Arena and Kun Khmer."
nl = "\n"
def latest(s):
    return f'''          <a href="{e_(s["link"])}" target="_blank" rel="noopener"><span class="src">{e_(s["tag"])}</span><span class="hl">{e_(s["title"])}</span><time datetime="{s["date"]}">{day(s["date"], True)}</time></a>'''
def row(s):
    _, d, u, t, line = s
    return f'''            <li><a href="{F}{u}" target="_blank" rel="noopener"{' class="has"' if u in PHOTOS else ''}>{pic(PHOTOS[u], "(max-width: 560px) 100vw, 240px", alt="") if u in PHOTOS else ''}<time datetime="{d}">{day(d, True)}</time><span>{f'<span class="nametape">{WHO[u]}</span>' if u in WHO else ''}<b>{e_(t)}</b><span class="line">{e_(line)}</span></span></a></li>'''
def group(k, head, line, photo):
    return f'''        <div class="fb" id="{k}">
          <div>{pic(photo, "(max-width: 960px) 100vw, 27vw")}<h3>{head}</h3><p>{line}</p></div>
          <ul>
{nl.join(row(s) for s in STORIES if s[0] == k)}
          </ul>
        </div>'''
saved = json.loads((DATA / "fightbook.json").read_text()); assert len(saved) == 6
main = f'''    <section class="page-hero hero-pic t-blue" aria-labelledby="h-fb">
      <div class="wrap">
        <div>
        <h1 id="h-fb">America reads it on FightBook.</h1>
        <p class="lede">FightBook MMA is our US media partner. BAM tells our story in Khmer. FightBook tells it to American fight fans.</p>
        <div class="meta"><span>Rio Rancho, New Mexico</span><span>{N} stories with Zac in them</span></div>
        <div class="btns"><a class="btn primary" href="#zac-crush">Stories about Zac</a><a class="btn" href="{MINE}" target="_blank" rel="noopener">My page on FightBook</a></div>
        </div>
        {pic("gma-stage", "(max-width: 960px) 100vw, 50vw", "", "eager")}
      </div>
    </section>

    <section id="latest" aria-labelledby="h-latest">
      <div class="wrap">
        <div class="head-row">
          <h2 id="h-latest">New on FightBook</h2>
          <p>Straight from their newsroom. Tap a headline to read it there.</p>
        </div>
        <div class="wire" id="fb-latest">
{nl.join(latest(s) for s in saved)}
        </div>
      </div>
    </section>

    <section class="t-mist" id="zac-crush" aria-labelledby="h-zac">
      <div class="wrap">
        <div class="head-row">
          <h2 id="h-zac">{WORDS[N]} stories with my name in them</h2>
          <p>Five of them began with an interview I did. Roberto Villa published every one.</p>
        </div>
        <div class="fb" id="fb-new" hidden>
          <div><h3>Just in</h3><p>New stories about me or the gym.</p></div>
          <ul></ul>
        </div>
{nl.join(group(*g) for g in GROUPS)}
      </div>
    </section>

    <section class="half t-deep" id="how-it-started" aria-labelledby="h-start">
      <div class="pic wide">{pic("suit-hand", "(max-width: 800px) 100vw, 47vw")}</div>
      <div>
        <h2 id="h-start">It started with a podcast.</h2>
        <p class="lede">Roberto found KF Arena through my show, GMA Beyond The Fight. He wrote about it in May 2026, we got talking, and by June FightBook was KF Arena’s official streaming partner in the United States.</p>
        <div class="btns"><a class="btn" href="/articles/how-to-get-media-coverage-as-a-fighter/">How to get your own story told</a><a class="btn" href="/beyond-the-fight/">GMA Beyond The Fight</a><a class="btn" href="/work/#kf-arena">KF Arena</a></div>
      </div>
    </section>

    <section class="half flip" id="the-jungle-grind" aria-labelledby="h-tjg">
      <div>
        <h2 id="h-tjg">The Jungle Grind</h2>
        <p class="lede">FightBook is the gym’s media partner in the United States too. Read about it there, then come and watch it happen.</p>
        <div class="btns"><a class="btn primary" href="/the-jungle-grind/">Watch The Jungle Grind</a><a class="btn" href="{F}{STORIES[0][2]}" target="_blank" rel="noopener">Read the gym’s story</a></div>
      </div>
      <div class="pic">{pic("kayak", "(max-width: 800px) 100vw, 53vw")}</div>
    </section>

    <section class="t-mist" id="who" aria-labelledby="h-who">
      <div class="wrap split">
        <div>
          <h2 id="h-who">Who FightBook is</h2>
          <div class="prose">
            <p>FightBook MMA is a combat sports news site from Rio Rancho, New Mexico. It covers MMA, boxing, bare knuckle, Muay Thai, kickboxing, jiu-jitsu and wrestling, with results, interviews and a live show called Sitting Ringside.</p>
          </div>
          <p class="note">Headlines belong to FightBook MMA and open on their site. Story list checked {day(CHECKED)}.</p>
        </div>
        <div>
          <h3 class="find">Find FightBook</h3>
          <ul class="qlist">
{nl.join(f'            <li><a href="{u}" target="_blank" rel="noopener">{e_(n)}</a></li>' for n, u in FIGHTBOOK_LINKS)}
          </ul>
        </div>
      </div>
    </section>

{CTA}'''
org = {"@type": "NewsMediaOrganization", "@id": U + "#fightbook", "name": "FightBook MMA", "alternateName": "FightBookMMA", "url": F, "description": "Combat sports news site from Rio Rancho, New Mexico, and US media partner of Zac Crush.",
       "address": {"@type": "PostalAddress", "addressLocality": "Rio Rancho", "addressRegion": "NM", "addressCountry": "US"}, "sameAs": [u for _, u in FIGHTBOOK_LINKS if "fightbookmma.com" not in u]}
page = {"@type": "CollectionPage", "@id": U + "#page", "url": U, "name": TITLE, "description": DESC, "inLanguage": "en", "isPartOf": {"@id": website["@id"]}, "about": [Z, {"@id": U + "#fightbook"}],
        "author": Z, "breadcrumb": {"@id": U + "#breadcrumb"}, "dateModified": CHECKED, "mainEntity": {"@id": U + "#list"}}
items = {"@type": "ItemList", "@id": U + "#list", "name": "FightBook MMA stories that name Zac Crush", "numberOfItems": N, "itemListElement": [
    {"@type": "ListItem", "position": k, "item": {"@type": "NewsArticle", "headline": t, "url": F + u, "datePublished": d, "author": {"@type": "Person", "name": "Roberto Villa"}, "publisher": {"@id": U + "#fightbook"}, "mentions": Z}}
    for k, (_, d, u, t, _) in enumerate(sorted(STORIES, key=lambda s: s[1], reverse=True), 1)]}
SCRIPT = r'''    (function () {
      var MONTHS = 'Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec'.split(' ');
      function el(tag, cls, words) { var n = document.createElement(tag); if (cls) n.className = cls; if (words) n.textContent = words; return n; }
      function link(s) { var a = el('a'); a.href = s.link; a.target = '_blank'; a.rel = 'noopener'; return a; }
      function when(s, cls) { var p = s.date.split('-'), t = el('time', cls, MONTHS[p[1] - 1] + ' ' + (+p[2]) + ', ' + p[0]); t.dateTime = s.date; return t; }
      function row(s) { var li = el('li'), a = link(s), w = el('span'); w.append(el('b', '', s.title)); a.append(when(s), w); li.append(a); return li; }
      fetch('/api/fightbook').then(function (r) { if (!r.ok) throw 0; return r.json(); }).then(function (d) {
        var box = document.getElementById('fb-latest');
        if (d.latest.length === 6) box.replaceChildren.apply(box, d.latest.map(function (s) {
          var a = link(s); a.append(el('span', 'src', s.tag), el('span', 'hl', s.title), when(s)); return a;
        }));
        var have = [].map.call(document.querySelectorAll('.fb a'), function (a) { return a.href; });
        var fresh = d.zac.concat(d.jungle).filter(function (s, i, all) { return have.indexOf(s.link) < 0 && all.findIndex(function (o) { return o.link === s.link; }) === i; }), top = document.getElementById('fb-new');
        if (fresh.length) { top.querySelector('ul').append.apply(top.querySelector('ul'), fresh.map(row)); top.hidden = false; }
      }).catch(function () {});   // the saved list stays
    })();'''
render("fightbook-mma/index.html", U, TITLE, DESC, "website", f"{SITE}/assets/og/fightbook-mma.jpg", "Zac Crush in a black suit on the mic in the ring, beside the Cambodian flag", [person, website, page, org, items, crumbs([("Home", SITE + "/"), ("FightBook MMA", U)])], main, SCRIPT, "a-blue")
print("built the FightBook page")
