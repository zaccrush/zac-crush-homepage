"""Builds /work/ from templates/work.html."""
import json, re, sys
from nav import KF_PRESS, PRESS, css_tag, footer_html, header_html, update_person
from shell import DATA, HERE, ROOT, expand
sys.path.insert(0, str(DATA))
from matches import MATCHES, YT, tape_items, title as mtitle

TODAY = "2026-12-21"

# ---- build /work/ from template, borrowing shared CSS/header/footer from /about/ (before renav) ----
about = (ROOT / "about/index.html").read_text()
about_ld = json.loads(re.search(r'<script type="application/ld\+json">\s*(\{.*?\})\s*</script>', about, re.S).group(1))
person = next(n for n in about_ld["@graph"] if n.get("@type") == "Person" and n.get("@id") == "https://zaccrush.com/#zac")
person = update_person(json.loads(json.dumps(person)))
website = next(n for n in about_ld["@graph"] if n.get("@type") == "WebSite")
tjg = next(n for n in about_ld["@graph"] if n.get("@id") == "https://thejunglegrind.com/#org")
kf = json.loads(json.dumps(next(n for n in about_ld["@graph"] if n.get("@id") == "https://kf-arena.com/#org")))
kf["subjectOf"] = [{"@id": p["@id"]} for p in KF_PRESS]
Z = {"@id": "https://zaccrush.com/#zac"}
W = "https://zaccrush.com/work/"
gma = {"@type": "SportsOrganization", "@id": W + "#gma", "name": "Gods of Martial Arts", "alternateName": "GMA",
       "url": "https://gmafight.com/", "sport": "Mixed martial arts",
       "founder": {"@type": "Person", "@id": "https://zaccrush.com/johnny-tri-nguyen/#johnny", "name": "Johnny Tri Nguyen"},
       "location": {"@type": "Place", "name": "Ho Chi Minh City, Vietnam"}}
works = [
    {"@type": "PodcastSeries", "@id": W + "#vietnam-grappling-podcast", "name": "Vietnam Grappling Podcast",
     "description": "Vietnam's grappling podcast, founded and hosted by Zac Crush.", "creator": Z, "actor": Z, "inLanguage": "en",
     "about": ["Submission grappling", "Brazilian jiu-jitsu", "Grappling in Vietnam"]},
    {"@type": "EventSeries", "@id": W + "#saigon-superfights", "name": "Saigon Superfights", "url": "https://zaccrush.com/saigon-superfights/", "startDate": "2024-05-04", "endDate": "2025-11-09",
     "description": "Grassroots submission grappling superfights in Ho Chi Minh City, created by Zac Crush. Since 2024 it has put more than 250M VND of support into Vietnamese grapplers with sponsors including Shade Protocol and RAM Muay Thai.",
     "organizer": Z, "location": {"@type": "Place", "name": "Ho Chi Minh City, Vietnam"}},
    {"@type": "EventSeries", "@id": W + "#phnom-penh-superfights", "name": "Phnom Penh Superfights",
     "description": "Grassroots submission grappling superfights in Phnom Penh, created by Zac Crush.",
     "organizer": Z, "location": {"@type": "Place", "name": "Phnom Penh, Cambodia"}},
    {"@type": "EventSeries", "@id": W + "#gma-international-tournament-series", "name": "GMA International Tournament Series",
     "description": "Gods of Martial Arts international series that put Kun Khmer, Lethwei, Muay Thai and grappling on one stage. Zac Crush was Head of International Relations and matchmaker.",
     "startDate": "2024", "endDate": "2025", "organizer": {"@id": W + "#gma"}, "contributor": Z,
     "location": {"@type": "Place", "name": "Ho Chi Minh City, Vietnam"}},
    {"@type": "PodcastSeries", "@id": W + "#gma-beyond-the-fight", "name": "GMA Beyond The Fight",
     "url": "https://zaccrush.com/beyond-the-fight/", "numberOfEpisodes": 13,
     "description": "Gods of Martial Arts podcast hosted by Zac Crush: 13 interviews with fighters, coaches and promoters from across Southeast Asia.", "actor": Z, "publisher": {"@id": W + "#gma"}, "inLanguage": "en"},
    {"@type": "CreativeWorkSeries", "@id": W + "#fight-stories-uncut", "name": "Fight Stories, Uncut!", "actor": Z, "inLanguage": "en"},
    {"@type": "SportsEvent", "@id": W + "#kf-arena-01-day-one", "name": "KF Arena 01: Day One", "sport": "Kun Khmer",
     "startDate": "2026-06-26", "eventAttendanceMode": "https://schema.org/OfflineEventAttendanceMode",
     "location": {"@type": "Place", "name": "Aquation Theatre", "address": {"@type": "PostalAddress", "addressLocality": "Phnom Penh", "addressCountry": "KH"}},
     "organizer": {"@id": "https://kf-arena.com/#org"}, "contributor": Z,
     "description": "Debut event of KF Arena, the Kun Khmer promotion co-founded by Zac Crush and Sov Men. BAM Media was the exclusive local broadcaster and FightBookMMA the international broadcast partner."},
    {"@type": "Service", "@id": "https://zaccrush.com/fights-by-request/#service", "name": "Fights by Request", "serviceType": "Fight matchmaking", "provider": Z, "url": "https://zaccrush.com/fights-by-request/",
     "description": "Zac Crush sets up a fight for someone who asks: he finds the opponent, the ring and the referee, and films it."},
    {"@type": "SportsEvent", "@id": "https://zaccrush.com/da-lat-superfights/#event", "name": "Da Lat Superfights", "url": "https://zaccrush.com/da-lat-superfights/", "sport": "Grappling",
     "startDate": "2027-02-20", "endDate": "2027-02-20", "eventAttendanceMode": "https://schema.org/OfflineEventAttendanceMode", "eventStatus": "https://schema.org/EventScheduled",
     "location": {"@type": "Place", "name": "Jiu-Jitsu Ocean Club", "address": {"@type": "PostalAddress", "addressLocality": "Tân Hà Lâm Hà", "addressRegion": "Lâm Đồng", "addressCountry": "VN"}},
     "organizer": Z, "image": "https://zaccrush.com/assets/og/da-lat-superfights.jpg", "description": "Grappling superfights in the hills outside Đà Lạt, Vietnam, created by Zac Crush. Grapplers put up their own challenges, and somebody takes them."},
]
list_ids = [w["@id"] for w in works[:5]] + [W + "#gma-beyond-the-fight", W + "#fight-stories-uncut", "https://kf-arena.com/#org", W + "#kf-arena-01-day-one", "https://thejunglegrind.com/#org", "https://zaccrush.com/fights-by-request/#service", "https://zaccrush.com/da-lat-superfights/#event"]
list_ids = list(dict.fromkeys(list_ids))
graph = [
    {"@type": "CollectionPage", "@id": W + "#page", "url": W, "name": "The Work of Zac Crush",
     "description": "Every project Zac Crush has built in Southeast Asian combat sports.", "inLanguage": "en",
     "dateCreated": TODAY, "dateModified": TODAY, "isPartOf": {"@id": "https://zaccrush.com/#website"},
     "about": Z, "mainEntity": {"@id": W + "#list"}, "breadcrumb": {"@id": W + "#breadcrumb"},
     "primaryImageOfPage": "https://zaccrush.com/assets/og/zac-crush-work.jpg"},
    {"@type": "BreadcrumbList", "@id": W + "#breadcrumb", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Zac Crush", "item": "https://zaccrush.com/"},
        {"@type": "ListItem", "position": 2, "name": "Work", "item": W}]},
    {"@type": "ItemList", "@id": W + "#list", "name": "Projects by Zac Crush", "numberOfItems": len(list_ids),
     "itemListElement": [{"@type": "ListItem", "position": i, "item": {"@id": x}} for i, x in enumerate(list_ids, 1)]},
    person, website, gma, kf, tjg, *works, *PRESS, *KF_PRESS,
]
ld = json.dumps({"@context": "https://schema.org", "@graph": graph}, indent=2, ensure_ascii=False)

videos = []
for m in MATCHES:
    i, opp, ev, tags, ch, chu = m
    videos.append({"@type": "VideoObject", "@id": W + "#match-" + i, "name": mtitle(m) + " — " + ev.replace(", Win", ""),
        "description": f"Grappling match film: {mtitle(m)}. {ev}. Video by {ch}.",
        "thumbnailUrl": [f"https://i.ytimg.com/vi/{i}/maxresdefault.jpg", f"https://i.ytimg.com/vi/{i}/hqdefault.jpg"],
        "embedUrl": f"https://www.youtube.com/embed/{i}", "url": f"https://www.youtube.com/watch?v={i}",
        "author": {"@type": "Organization", "name": ch, "url": chu}, "actor": Z, "genre": "Grappling", "inLanguage": "en",
        "uploadDate": YT[i][0], "duration": "PT%dM%dS" % divmod(YT[i][1], 60)})
graph.append({"@type": "ItemList", "@id": W + "#match-film", "name": "Zac Crush match film", "numberOfItems": len(videos),
    "itemListElement": [{"@type": "ListItem", "position": k, "item": {"@id": v["@id"]}} for k, v in enumerate(videos, 1)]})
graph.extend(videos)
EPISODES = [("6teQ-U7zbQI", 6, "Liam Resnekov: How Vietnam’s Heritage Could Reshape Combat Sports", "2025-05-18", "Liam Resnekov, a Brazilian jiu-jitsu black belt and MMA coach", "PT1H17M53S"),
            ("SLMkuglan28", 10, "Tommy Hayden: The Architect of Thailand MMA", "2025-07-13", "Tommy Hayden, a former UFC fighter", "PT24M59S")]
BTFU = {6: "https://zaccrush.com/beyond-the-fight/liam-resnekov/", 10: "https://zaccrush.com/beyond-the-fight/tommy-hayden/"}
for i, num, t, up, guest, length in EPISODES:
    vid = {"@type": "VideoObject", "@id": BTFU[num] + "#video", "name": "GMA Beyond The Fight Ep. %d: %s" % (num, t),
           "description": "Zac Crush hosts %s, on GMA Beyond The Fight." % guest, "uploadDate": up + "T00:00:00+07:00", "duration": length,
           "thumbnailUrl": "https://i.ytimg.com/vi/%s/maxresdefault.jpg" % i, "embedUrl": "https://www.youtube.com/embed/" + i,
           "url": "https://www.youtube.com/watch?v=" + i, "inLanguage": "en", "actor": Z, "publisher": {"@id": W + "#gma"}}
    graph.append({"@type": "PodcastEpisode", "@id": BTFU[num] + "#episode", "name": vid["name"], "episodeNumber": num, "datePublished": up,
                  "url": BTFU[num], "partOfSeries": {"@id": W + "#gma-beyond-the-fight"}, "actor": Z, "video": {"@id": vid["@id"]}})
    graph.append(vid)
for n in graph:
    if n.get("@type") == "CollectionPage": n["hasPart"] = {"@id": W + "#match-film"}
    if n.get("@id") == W + "#vietnam-grappling-podcast": n.update({"sameAs": ["https://www.youtube.com/@vietnam-grappling-podcast", "https://open.spotify.com/show/0ZoDCNsaqzHQCTpnQiKMo2"], "url": "https://zaccrush.com/vietnam-grappling-podcast/", "alternateName": ["The Saigon Saga Podcast", "The Saigon Saga"], "numberOfEpisodes": 54})
ld = json.dumps({"@context": "https://schema.org", "@graph": graph}, indent=2, ensure_ascii=False)

tpl = (HERE / "templates/work.html").read_text()
m0 = MATCHES[0]
from offers import PAID, evolve
tpl = (tpl.replace("__EVOLVE__", evolve("work")).replace("__PAID__", PAID).replace("__TAPE__", tape_items(MATCHES)).replace("__N__", str(len(MATCHES)))
          .replace("__FIRST_TITLE__", mtitle(m0)).replace("__FIRST__", m0[0]))
work = (expand(tpl).replace("__CSS__", css_tag()).replace("__JSONLD__", ld)
        .replace("__HEADER__", header_html("/work/")).replace("__FOOTER__", footer_html("/work/")))
(ROOT / "work").mkdir(exist_ok=True)
(ROOT / "work/index.html").write_text(work)
print("work built")
