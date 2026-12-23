"""Builds /travels/ from templates/travels.html. Dates, times and places of the drone photos come from Zac's own camera roll."""
from shell import HERE, PLAY, SCRIPT, SITE, IMAGES, Z, crumbs, person, press, render, website

U = SITE + "/travels/"
def photo(name, cap, place, when=None):
    w = IMAGES[name]["widths"][-1]
    n = {"@type": "ImageObject", "contentUrl": f"{SITE}/assets/img/z/{name}-{w}.webp", "caption": cap, "contentLocation": {"@type": "Place", "name": place}, "creator": Z, "creditText": "Zac Crush", "copyrightNotice": "Zac Crush", "acquireLicensePage": SITE + "/book/"}
    if when: n["dateCreated"] = when
    return n
PHOTOS = [photo("bay", "Hundreds of floating fish and lobster farms in Vũng Rô Bay, Vietnam, from the air", "Vũng Rô Bay, Vietnam", "2020-02-29"),
          photo("farms", "Floating lobster farms on turquoise water in Vũng Rô Bay, Vietnam, from straight above", "Vũng Rô Bay, Vietnam", "2020-02-29"),
          photo("valley", "A rocky hill above fields and rooftops in Ninh Thuận, Vietnam", "Ninh Thuận, Vietnam", "2020-02-25T09:25:00+07:00"),
          photo("sunfield", "Rice fields and palms under a low sun at Bồng Sơn, Vietnam", "Bồng Sơn, Vietnam", "2020-02-28"),
          photo("village", "Tiled roofs and palms among rice fields, from straight above, Vietnam", "Vietnam"),
          photo("highway", "Highway 1 running between rice fields and red roofs at Bồng Sơn, Vietnam", "Bồng Sơn, Vietnam", "2020-02-28T16:30:00+07:00"),
          photo("field", "Rice fields and mountains from the air at Bồng Sơn, Vietnam", "Bồng Sơn, Vietnam", "2020-02-28T16:23:00+07:00"),
          photo("headland", "A green headland and boulders above the sea at Đại Lãnh, Vietnam", "Đại Lãnh, Vietnam", "2020-02-29T15:37:00+07:00"),
          photo("lagoon", "Fish ponds and mangroves beside Highway 1 on Vietnam's south central coast", "Vietnam", "2020-02-29T16:42:00+07:00"),
          photo("turbines", "Wind turbines over green fields at Ninh Hải, Vietnam", "Ninh Hải, Vietnam", "2020-03-01T11:43:00+07:00")]
TITLE = "Zac Crush’s Travels | Motorbikes, Drones & Fights in Southeast Asia"
DESC = "Zac Crush on the road: motorbikes in Hà Giang, a drone over Highway 1, a seminar in Borneo, gold in Bali and Phuket, Lethwei in Yangon and kayaks in Cambodia."
graph = [
    {"@type": "WebPage", "@id": U + "#page", "url": U, "name": "Zac Crush’s Travels", "description": DESC, "isPartOf": {"@id": SITE + "/#website"}, "about": Z, "author": Z, "inLanguage": "en",
     "dateModified": "2026-12-22", "breadcrumb": {"@id": U + "#breadcrumb"}, "primaryImageOfPage": PHOTOS[0], "image": PHOTOS,
     "mentions": [{"@type": "Place", "name": n} for n in ("Hà Giang, Vietnam", "Hội An, Vietnam", "Kuching, Malaysia", "Bali, Indonesia", "Bangkok, Thailand", "Phuket, Thailand", "Yangon, Myanmar", "Banlung, Ratanakiri, Cambodia", "Sesan River", "Yeak Laom")]},
    crumbs([("Zac Crush", SITE + "/"), ("Travels", U)]), person, website, *press]
render("travels/index.html", U, TITLE, DESC, "website", SITE + "/assets/og/zac-crush-travels.jpg", "Zac Crush’s travels in Southeast Asia, with a drone photo of the Vietnamese coast", graph, (HERE / "templates/travels.html").read_text().rstrip().replace("{{play}}", PLAY), SCRIPT)
print("travels built")
