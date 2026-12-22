"""Builds /cambodia/ from templates/cambodia.html."""
import html, json, re
from shell import HERE, ROOT
TODAY = "2026-12-22"
U = "https://zaccrush.com/cambodia/"
Z = {"@id": "https://zaccrush.com/#zac"}

FAQ = [
 ("who-is-zac-crush-in-cambodia", "Who is Zac Crush in Cambodia?",
  ["Zac Crush is an American combat sports broadcaster, Kun Khmer promoter and grappling coach based in Banlung, Ratanakiri, Cambodia. He co-founded KF Arena in Phnom Penh, created Phnom Penh Superfights and founded The Jungle Grind, where he is head coach of Jungle Grind MMA."]),
 ("where-does-zac-crush-live-in-cambodia", "Where does Zac Crush live in Cambodia?",
  ["Zac is based in Banlung, the capital of Ratanakiri Province in northeast Cambodia, near the Vietnam and Laos borders. His gym, Jungle Grind MMA, is there. He travels to Phnom Penh and across Southeast Asia for events."]),
 ("why-did-zac-crush-move-to-cambodia", "Why did Zac Crush move to Cambodia?",
  ["In June 2025 Zac hosted Sov Men, a Cambodian-French fight team manager and entrepreneur, on episode 7 of GMA Beyond The Fight. The conversation showed him how special Kun Khmer and Khmer fight culture are, and he moved to Cambodia to help give local fighters real opportunities: training, events, media exposure and international sponsorship."]),
 ("what-is-zac-crush-s-connection-to-kun-khmer", "What is Zac Crush's connection to Kun Khmer?",
  ["Zac co-founded KF Arena, a Kun Khmer promotion in Phnom Penh, with Sov Men, and built its media, international relations and storytelling. Earlier, as Head of International Relations at Gods of Martial Arts, he helped put Kun Khmer on the GMA International Tournament Series in Vietnam."]),
 ("what-is-kf-arena", "What is KF Arena?",
  ["KF Arena is a Kun Khmer promotion in Phnom Penh, Cambodia, co-founded by Zac Crush and Sov Men to present Cambodia's national fighting art as a premium, international product. KF Arena 01: Day One took place on June 26, 2026 at the Aquation Theatre in Phnom Penh, with BAM Media as exclusive local broadcaster and FightBookMMA as international partner."]),
 ("what-is-the-jungle-grind-in-cambodia", "What is The Jungle Grind?",
  ["The Jungle Grind is Zac Crush's gym, fight team and YouTube channel in Banlung, Ratanakiri. Jungle Grind MMA trains local Cambodians for free in MMA, wrestling, BJJ and no-gi grappling, and the channel films their rise, starting with BAM BAM. It is a partner gym of Vortex, the MMA promotion partnered with Cambodian Top Team and supported by BAM Media."]),
 ("can-i-train-with-zac-crush-in-cambodia", "Can I train with Zac Crush in Cambodia?",
  ['Yes. Visitors can train MMA, wrestling and grappling with Zac at Jungle Grind MMA in Banlung and join hosted adventures around Ratanakiri. Details and trip planning are on <a href="https://thejunglegrind.com/">thejunglegrind.com</a>.']),
 ("how-do-i-book-zac-crush-for-an-event-in-cambodia", "How do I book Zac Crush for an event in Cambodia?",
  ['Message Zac on WhatsApp at +1 540 618 0904 or use the <a href="/book/">booking page</a>. He works in English as a fight commentator, event and show host, seminar coach and brand partner for promotions, gyms and brands in Cambodia and across Southeast Asia.']),
]
def strip(s): return re.sub(r"<[^>]+>", "", s)

def faq_html():
    out = []
    for i, (slug, q, ans) in enumerate(FAQ):
        op = " open" if i == 0 else ""
        ps = "".join(f"<p>{a}</p>" for a in ans)
        out.append(f'''          <details class="qa" id="{slug}"{op}>
            <summary><h3>{html.escape(q)}</h3><span class="pm" aria-hidden="true"></span></summary>
            <div class="ans">{ps}</div>
          </details>''')
    return "\n".join(out)

about = (ROOT / "about/index.html").read_text()
css = re.search(r"<style>\n(.*?)\n  </style>", about, re.S).group(1).split("    .about-hero .wrap")[0].rstrip()
header = re.search(r"(  <header class=\"site-header\">.*?</header>)", about, re.S).group(1)
header = header.replace(' aria-current="page"', '')
footer = re.search(r"(  <footer class=\"site-footer.*?</footer>)", about, re.S).group(1)
g = json.loads(re.search(r'<script type="application/ld\+json">\s*(\{.*?\})\s*</script>', about, re.S).group(1))["@graph"]
person = next(n for n in g if n.get("@type") == "Person")
website = next(n for n in g if n.get("@type") == "WebSite")
keep = {n["@id"]: n for n in g if n.get("@id") in ("https://kf-arena.com/#org", "https://thejunglegrind.com/#org") or str(n.get("@id","")).startswith("https://zaccrush.com/work/#press")}

places = [
 {"@type": "Country", "@id": U + "#cambodia", "name": "Cambodia", "sameAs": ["https://en.wikipedia.org/wiki/Cambodia", "https://www.wikidata.org/wiki/Q424"]},
 {"@type": "AdministrativeArea", "@id": U + "#ratanakiri", "name": "Ratanakiri Province", "sameAs": "https://en.wikipedia.org/wiki/Ratanakiri_province", "containedInPlace": {"@id": U + "#cambodia"}},
 {"@type": "City", "@id": U + "#banlung", "name": "Banlung", "sameAs": "https://en.wikipedia.org/wiki/Banlung", "containedInPlace": {"@id": U + "#ratanakiri"},
  "geo": {"@type": "GeoCoordinates", "latitude": 13.7428125, "longitude": 106.9898125}},
 {"@type": "City", "@id": U + "#phnom-penh", "name": "Phnom Penh", "sameAs": "https://en.wikipedia.org/wiki/Phnom_Penh", "containedInPlace": {"@id": U + "#cambodia"}},
 {"@type": "Thing", "@id": U + "#kun-khmer", "name": "Kun Khmer", "description": "Cambodia's national combat sport (Cambodian kickboxing).", "sameAs": "https://en.wikipedia.org/wiki/Kun_Khmer"},
]
gym = {"@type": ["SportsActivityLocation", "ExerciseGym"], "@id": U + "#jungle-grind-mma", "name": "Jungle Grind MMA",
       "description": "Martial arts gym in Banlung, Ratanakiri, Cambodia, founded by Zac Crush. Trains local Cambodians for free in MMA, wrestling, BJJ and no-gi grappling.",
       "url": "https://thejunglegrind.com/", "parentOrganization": {"@id": "https://thejunglegrind.com/#org"}, "founder": Z, "employee": Z,
       "address": {"@type": "PostalAddress", "addressLocality": "Banlung", "addressRegion": "Ratanakiri", "addressCountry": "KH"},
       "geo": {"@type": "GeoCoordinates", "latitude": 13.7428125, "longitude": 106.9898125},
       "hasMap": "https://www.google.com/maps/search/?api=1&query=13.7428125,106.9898125",
       "containedInPlace": {"@id": U + "#banlung"}}
graph = [
 {"@type": ["WebPage", "AboutPage"], "@id": U + "#page", "url": U, "name": "Zac Crush in Cambodia",
  "headline": "Zac Crush in Cambodia: Kun Khmer, KF Arena & Jungle Grind MMA",
  "description": "Zac Crush is an American combat sports broadcaster based in Banlung, Ratanakiri, Cambodia: co-founder of KF Arena in Phnom Penh, Kun Khmer storyteller and head coach of Jungle Grind MMA.",
  "inLanguage": "en", "dateCreated": TODAY, "dateModified": TODAY, "isPartOf": {"@id": "https://zaccrush.com/#website"},
  "about": [Z, {"@id": U + "#cambodia"}, {"@id": U + "#kun-khmer"}], "mainEntity": Z,
  "mentions": [{"@id": "https://kf-arena.com/#org"}, {"@id": "https://thejunglegrind.com/#org"}, {"@id": U + "#jungle-grind-mma"}, {"@id": U + "#banlung"}, {"@id": U + "#phnom-penh"}],
  "contentLocation": {"@id": U + "#banlung"}, "spatialCoverage": {"@id": U + "#cambodia"},
  "breadcrumb": {"@id": U + "#breadcrumb"}, "primaryImageOfPage": "https://zaccrush.com/assets/og/zac-crush-cambodia-og.png",
  "speakable": {"@type": "SpeakableSpecification", "cssSelector": ["#h-kh", ".kh-hero .prose p:first-child"]}},
 {"@type": "BreadcrumbList", "@id": U + "#breadcrumb", "itemListElement": [
   {"@type": "ListItem", "position": 1, "name": "Zac Crush", "item": "https://zaccrush.com/"},
   {"@type": "ListItem", "position": 2, "name": "Cambodia", "item": U}]},
 {"@type": "FAQPage", "@id": U + "#faq", "isPartOf": {"@id": U + "#page"}, "mainEntity": [
   {"@type": "Question", "name": q, "url": U + "#" + s, "acceptedAnswer": {"@type": "Answer", "text": " ".join(strip(a) for a in ans)}} for s, q, ans in FAQ]},
 {"@type": "VideoObject", "@id": U + "#trailer", "name": "A Coconut Farmer, a River Swim, and a Big Dream: Welcome to The Jungle Grind!",
  "description": "Trailer for The Jungle Grind With Zac, filmed in Ratanakiri, Cambodia.", "thumbnailUrl": "https://i.ytimg.com/vi/5tVYYxE5B3c/maxresdefault.jpg",
  "embedUrl": "https://www.youtube.com/embed/5tVYYxE5B3c", "url": "https://www.youtube.com/watch?v=5tVYYxE5B3c", "duration": "PT1M1S",
  "contentLocation": {"@id": U + "#banlung"}, "actor": Z},
 person, website, gym, *places, *keep.values(),
]
# existing trailer node elsewhere may carry uploadDate; copy if present
tjg = (ROOT / "the-jungle-grind/index.html").read_text()
m = re.search(r'"uploadDate":\s*"([^"]+)"', tjg)
if m: graph[3]["uploadDate"] = m.group(1)
ld = json.dumps({"@context": "https://schema.org", "@graph": graph}, indent=2, ensure_ascii=False)
t = (HERE / "templates/cambodia.html").read_text()
t = t.replace("__SHARED_CSS__", css).replace("__JSONLD__", ld).replace("__HEADER__", header).replace("__FOOTER__", footer).replace("__FAQ__", faq_html())
(ROOT / "cambodia").mkdir(exist_ok=True)
(ROOT / "cambodia/index.html").write_text(t)
print("built", len(t), "uploadDate" in ld)
