"""Where Zac and the Jungle Grind team will be next. This one list feeds /schedule/, the "Next stops" band on the homepage, the calendar file and llms.txt.

Add a date: copy an entry, keep them in date order, then build. A row hides itself the day after "ends", but take old ones out now and then.
"gates" and "live" are optional local times, 24-hour: when the doors open and when the live show starts (Zac, Dec 23, 2026). "free" adds “Free entry.” hours() turns them into words.
"logo" is the promotion’s own logo, shown above the name on /schedule/: (file, width, height, whose). "plain" replaces "words" outside the page (calendar, llms files), where "I" would be confusing. "ends" only needs to be exact when "fixed" is True; otherwise it is the last day the event could be. Facts: Zac (Dec 23, 2026), plus the sources in _build/schedule.py.
"""
WA = "https://wa.me/15406180904?text="
def clock(t): h, m = map(int, t.split(":")); return f"{h % 12 or 12}:{m:02d}\u00a0{'pm' if h > 11 else 'am'}"
def hours(d): return " ".join(f"{a} {clock(d[k])}." for k, a in (("gates", "Gates open at"), ("live", "Live from")) if k in d) + (" Free entry." if d.get("free") else "")
DATES = [
    dict(key="road-to-vortex", start="2026-12-28", ends="2026-12-28", fixed=True, big="28", rest="December 2026", weekday="Monday", short="Dec 28", tone="t-deep",
         name="Road to Vortex", venue="MPL Arena", city="Phnom Penh", country="KH", place="MPL Arena, Phnom Penh, Cambodia", sport="Mixed martial arts",
         gates="18:30", live="19:30", free=True,
         pic="bam-team", pos="50% 14%", line="Bam Bam’s first professional fight. Live at 7:30\u00a0pm",
         words="Bam Bam, the coconut farmer from Ratanakiri, makes his professional MMA debut. He fights Varantak Chanreach at 53\u00a0kg. "
               "Hun Chanreach, the CEO of Cambodian Top Team, organizes the night. It’s for the next generation of Khmer MMA fighters, with a few legends coming back to the cage.",
         links=[("Fights and weigh-in videos", "/road-to-vortex/"), ("Meet Bam Bam", "https://thejunglegrind.com/bam-bam"), ("The fight card", "https://www.facebook.com/kun.khmer.3/posts/the-official-road-to-vortex-fight-card-rtv-dont-forget-to-come-and-join-our-even/29531036316553947/"),
                ("The preview on FightBook", "https://www.fightbookmma.com/road-to-vortex-december-28-2026-fight-card/")]),
    dict(key="cambodia-nationals", start="2027-02", ends="2027-02-15", fixed=False, big="Early", rest="February 2027", weekday="", short="Early Feb", tone="t-mist",
         name="Cambodia Jiu-Jitsu National Championships", venue="", city="", country="KH", place="Cambodia. Venue and exact dates to come", sport="Jiu-jitsu",
         pic="sch-jasper", pos="50% 30%", line="Run by Jasper Paas",
         words="Run by Jasper Paas, the founder of Kiri Jiu Jitsu in Phnom Penh. The last one drew a record 230 entries.",
         links=[("My interview with Jasper", "/interviews/jasper-paas/")]),
    dict(key="da-lat-superfights", start="2027-02-20", ends="2027-02-20", fixed=True, big="20", rest="February 2027", weekday="Saturday", short="Feb 20", tone="t-viet",
         name="Da Lat Superfights", venue="Jiu-Jitsu Ocean Club", city="Tân Hà Lâm Hà", country="VN", place="Jiu-Jitsu Ocean Club, Lâm Đồng, Vietnam", sport="Grappling",
         pic="dl-coach", pos="42% 16%", line="Every gym in Vietnam is invited",
         words="This one’s mine, up in the hills at Ocean Club. Sign up in a minute, then call out who you want.",
         plain="Zac Crush’s own grappling event. Anyone can sign up on the page, in English or Vietnamese, and then call out who they want to face. A parent signs up anyone under 18.",
         links=[("Sign up", "/da-lat-superfights/#join"), ("Tiếng Việt", "/da-lat-superfights/vi/")]),
    dict(key="street-jiu-jitsu-saigon", start="2027-02-27", ends="2027-02-27", fixed=True, big="27", rest="February 2027", weekday="Saturday", short="Feb 27", tone="t-blue",
         name="Street Jiu Jitsu Saigon", venue="", city="Ho Chi Minh City", country="VN", place="Saigon, Vietnam. Venue to come", sport="Jiu-jitsu",
         pic="vn-shark-mic", pos="50% 22%", line="Korea, Vietnam and Cambodia on one mat",
         words="A Korean promotion, hosted in Saigon by Alex Jung and Team Shark. Grapplers are flying in from all over, many of them from Korea. "
               "Jasper Paas and Kiri Jiu Jitsu are coming too, which makes it a huge day for Vietnam’s and Cambodia’s martial arts communities, side by side.",
         logo=("/assets/img/street-jiu-jitsu-graffiti.webp", 572, 323, "Street Jiu-Jitsu"),
         links=[("Meet Street Jiu Jitsu", "/grappling-events/street-jiu-jitsu/"), ("Alex on my podcast", "/vietnam-grappling-podcast/alex-jung/")]),
]
