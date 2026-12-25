"""Everything on /high-school/: Zac's wrestling at Alleghany High School in Virginia, 2002 to 2003, from his family's tapes and the public results.

Two kinds of source, and the page keeps them apart:
- The results are Mat Talk Online's archive of Virginia high school wrestling (archives.mattalkonline.com). Every line in LOG and POST is a line on one of the pages in SOURCES.
- The dates and times are the clock the camcorder burned into the picture. A row has a date only when a tape shows it.
Rules for this page: everybody else in these videos was a high school student, so no opponent or teammate is named, only schools. No ages. Nothing blurred. Real footage only.
A tape goes in TAPES only once we know which wrestler is Zac in it. He is the one in the red Alleghany singlet with bleached hair in 2002 to 2003 (he confirmed the Salem tape on Dec 25, 2026),
but several teammates bleached their hair too, so a match also has to fit a result: its length, how it ends, and where it comes in the dual.
To add a tape: assets/video/KEY.mp4 (640x480, under 100 MB, metadata stripped) and KEY.jpg, then a line in TAPES. The page adds ?v= to the addresses.

The film at the top is "Senior year" (Zac asked for a showcase video of his high school career, Dec 25, 2026): senior-year.mp4 (wide), senior-year-tall.mp4
(9:16, also the cut for Instagram and TikTok), senior-year.vtt and the posters hs-film and hs-film-phone (the phone one is drawn for the page, see CLAUDE.md). Same rules as the page, and the story is the one Zac told that evening:
STORY below is Claude's wording of his messages, so it is his to change. Where his memory and the record differ (he remembers 16-4 against Covington, the results say 15-4), the page goes with the record.
"""

UP = "2026-12-25"          # the day the page and its videos went up

FILM = dict(
    key="senior-year", secs=90, date=UP,
    name="Senior year: Zac Crush’s last high school season",
    desc="A minute and a half from the Crush family’s camcorder tapes of the 2002-03 season at Alleghany High School in Virginia: the first match of the year, at home against Covington; a 10-7 win at Salem over a wrestler Zac says was ranked second in the state; a pin with eight seconds left; second in the district and the region; and the state tournament. With the gyms’ own sound and an original score.")

# The story as Zac told it on Dec 25, 2026, in the first person. His to edit.
STORY = [
    "I was captain of the Alleghany Mountaineers. The first match of the season was at home against Covington, and their captain was across from me. It was his senior year too.",
    "Two years earlier, in one of my first matches, he pinned me in the first period. This time I won 15-4. It’s still one of my favorite moments.",
    "In January we went to Salem. Their 135-pounder was ranked second in Virginia. My old coach came to watch. I won 10-7, and you can hear my dad on the tape when the referee raises my hand.",
    "He got me back in the district final, and again in the region final.",
]

# key, seconds, the day on the camcorder's clock, heading, the line under it, what happened, longer description for search engines
TAPES = [
    dict(key="hs-salem-2003", secs=488, date="2003-01-08", b="At Salem", line="The whole match, to the raised hand.", won="Won 10-7",
         name="Zac Crush wins 10-7 at Salem High School, January 8, 2003",
         desc="The whole 135-pound match from Alleghany’s dual meet at Salem High School on January 8, 2003, filmed by Zac Crush’s family. He wins 10-7 and the referee raises his hand."),
    dict(key="hs-covington-2002", secs=321, date="2002-12-09", b="Covington, at home", line="First dual of the winter on tape.", won="Won 15-4",
         name="Zac Crush wins 15-4 against Covington, December 9, 2002",
         desc="Zac Crush’s 135-pound match in Alleghany High School’s home dual with Covington on December 9, 2002. He wins by major decision, 15-4."),
    dict(key="hs-northside-2003", secs=451, date="2003-01-29", b="Northside", line="Eight seconds left when the referee slaps the mat.", won="Pin, 5:52",
         name="Zac Crush pins Northside’s 135-pounder, January 29, 2003",
         desc="Zac Crush’s 135-pound match against Northside High School on January 29, 2003. He wins by pin at 5:52 of a six-minute match."),
    dict(key="hs-region-2003", secs=45, date="2003-02-22", b="The region final and the podium", line="The last seconds, then the second step.", won="Second in Region III",
         name="Zac Crush on the Region III podium, February 22, 2003",
         desc="The last seconds of the 135-pound final at Virginia’s Region III tournament on February 22, 2003, and the medal ceremony. Zac Crush of Alleghany finished second."),
    dict(key="hs-states-2003", secs=440, date="2003-03-07", b="State tournament, first round", line="Filmed from the stands, the whole six minutes.", won="Won 10-1",
         name="Zac Crush wins his first match at the Virginia state tournament, March 7, 2003",
         desc="Zac Crush’s first-round match at 135 pounds in Virginia’s Group AA state wrestling tournament on March 7, 2003, filmed from the stands. He wins by major decision, 10-1."),
]

# The season on the record. (month heading, [(opponent's school, where and when if a tape shows it, weight, result, tape key or "")])
LOG = [
    ("December 2002", [
        ("Covington", "At home, December 9", 135, "Won 15-4, a major decision", "hs-covington-2002"),
        ("Buffalo Gap", "", 140, "Won by forfeit", ""),
    ]),
    ("January 2003", [
        ("Wilson Memorial", "", 140, "Pin, 3:25", ""),
        ("Eastern Montgomery", "", 135, "Won by forfeit", ""),
        ("George Wythe", "", 145, "Pin, 0:27", ""),
        ("Liberty, Bedford", "", 135, "Won by forfeit", ""),
        ("Brentsville District", "", 135, "Pin, 0:48", ""),
        ("George Mason", "", 135, "Technical fall, 4:25", ""),
        ("Madison County", "", 135, "Pin, 2:44", ""),
        ("Essex", "", 135, "Won by forfeit", ""),
        ("Salem", "Away, January 8", 135, "Won 10-7", "hs-salem-2003"),
        ("Lord Botetourt", "", 140, "Technical fall, 17-1", ""),
        ("Hidden Valley", "", 135, "Won by forfeit", ""),
        ("Northside", "January 29", 135, "Pin, 5:52", "hs-northside-2003"),
    ]),
]
# The tournaments at the end. (year for the big number, event, when and where, what happened, tape key or "")
POST = [
    ("2nd", "Blue Ridge District", "135 pounds", "Lost the final to Salem, 16-6", ""),
    ("2nd", "Region III", "February 22, 2003, 135 pounds", "Lost the final to Salem, 12-6", "hs-region-2003"),
    ("1-2", "Group AA state tournament", "March 7, 2003, seeded second from Region III", "Beat Stone Bridge 10-1. Lost to Virginia High 16-8, then to Courtland 8-2.", "hs-states-2003"),
]
WINS = dict(total=14, pins=5, techs=2, majors=1, decisions=1, forfeits=5)      # counted from LOG: keep in step with it

# Where each fact comes from. (what, address)
SOURCES = [
    ("Mat Talk Online: dual meets, December 2002", "https://archives.mattalkonline.com/dualresults0203.html"),
    ("Mat Talk Online: dual meets, January 2003", "https://archives.mattalkonline.com/dualresults0203jan.html"),
    ("Mat Talk Online: Blue Ridge District tournament, 2003", "https://archives.mattalkonline.com/blueridge0203.html"),
    ("Mat Talk Online: Region III tournament, 2003", "https://archives.mattalkonline.com/regionIII0203.html"),
    ("Mat Talk Online: Group AA state tournament, 2003", "https://archives.mattalkonline.com/aastates0203.html"),
    ("Mat Talk Online: Blue Ridge District tournament, 2002", "https://archives.mattalkonline.com/blueridge0102.html"),
    ("Mat Talk Online: Region III tournament, 2002", "https://archives.mattalkonline.com/regioniii0102.html"),
    ("VMI wrestling media guide, 2003-04", "https://vmi_ftp.sidearmsports.com/www.nmnathletics.com/pdf4/124224.pdf"),
]

QA = [
    ("Where did Zac Crush go to high school?", "Alleghany High School in Alleghany County, Virginia. VMI’s 2003-04 wrestling guide lists him as Zach Crush of Clifton Forge, Virginia, from Alleghany."),
    ("What weight did Zac Crush wrestle in high school?", "Mostly 135 pounds in his last season, 2002 to 2003, with matches at 140 and 145. The season before, he placed in his district at 130."),
    ("How did Zac Crush do in his last high school season?", "He finished second at 135 pounds in the Blue Ridge District and in Virginia’s Region III, and won his first match at the Group AA state tournament 10-1. The dual-meet results that survive show 14 wins: five pins, two technical falls, a major decision, a 10-7 decision and five forfeits."),
    ("Did Zac Crush place at the Virginia state tournament?", "No. In March 2003 he won his first-round match at 135 pounds 10-1, lost in the quarterfinals and lost his next match in the consolation bracket."),
    ("Is there video of Zac Crush wrestling in high school?", "Yes. His family filmed his matches on a camcorder. A short film of the season, Senior year, opens his high school page. Five recordings from December 2002 to March 2003 play under it, among them a whole match at Salem High School that he won 10-7."),
    ("Was Zac Crush a team captain in high school?", "Yes. He says he was captain of the Alleghany Mountaineers in his senior year, 2002 to 2003."),
    ("Who was Zac Crush’s rival in high school?", "Salem’s 135-pounder, who Zac says was ranked second in Virginia when Zac beat him 10-7 at Salem on January 8, 2003. The results show Salem won both rematches that winter, in the Blue Ridge District final and the Region III final."),
    ("Where do Zac Crush’s high school wrestling results come from?", "From Mat Talk Online’s archive of Virginia high school wrestling, which kept the dual-meet, district, region and state results from those seasons. The dates come from the clock on the family’s camcorder."),
    ("Did Zac Crush wrestle in college?", "Yes, at NCAA Division I level. He was on the Virginia Military Institute’s roster as a freshman in 2003-04."),
]
