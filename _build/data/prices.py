"""What Zac charges and what a sponsor pays. The one place to change a number: the booking page, the sponsor page (both languages), the homepage, Da Lat Superfights and The Jungle Grind all read it.

Sponsor prices are set in two currencies, US dollars and Vietnamese dong (Zac, Dec 26, 2026). Each is a round number of its own, not a conversion, so change both.
What each package includes is written once per language in data/sponsor_text.py.
The training prices and the $1,000 package must match thejunglegrind.com/mma#prices.
QUOTES: real words from people who booked Zac, with their OK to publish. Never write, edit or guess one. The section stays off the page while the list is empty.
"""
DAY = 400            # commentary or hosting, a day, travel on top
SEMINAR = 300        # one seminar, travel on top
JOURNEY = 1000       # Document Your Journey: training and a room are separate
TRAINING = [("A day", 15), ("A week", 90), ("A month", 280), ("A private", 35)]
# The camp in Banlung (Zac, Dec 28, 2026). Must match thejunglegrind.com/competition-camp. Training only: rooms are arranged case by case, so say only “from about $10 a night”, never how many there are.
# (key, name, days, price, start, what they get)
CAMP_WHEN = ("January 15 to 30, 2027", "2027-01-30")   # in words, and the last day it's shown
CAMPS = [
    ("start", "Three-Day Start", "3 days", 99, "Start any day, January 15 to 28", ["Every group session", "One private with me", "One round filmed and reviewed"]),
    ("week", "Competition Week", "7 days", 199, "Start any day, January 15 to 24", ["Every group session", "One private with me", "A filmed practice match", "A jungle day and a sunrise swim"]),
    ("camp", "Competition Camp", "14 days", 269, "Start January 15, 16 or 17", ["Every group session", "Two privates with me", "Two filmed practice matches", "Two jungle days"]),
]
REPLY = "I answer within two days."
LOGO_BY = "January 25, 2027"
REPORT_DAYS = 7      # every sponsor gets a report within this many days (Zac, Dec 26, 2026)
# Da Lat Superfights, February 20, 2027: (key, US dollars, Vietnamese dong)
PACKAGES = [("gym", 150, 4_000_000), ("match", 400, 10_000_000), ("title", 1000, 25_000_000)]
# The other three things a sponsor can buy, each with a starting price: key -> (US dollars, Vietnamese dong)
MIN_MONTHS = 3       # any monthly deal runs at least this long
YEAR_PAYS = 10       # a year paid ahead costs this many months
# Zac all year, two levels: (key, US dollars a month, Vietnamese dong a month). Proposed to Zac on Dec 26, 2026, from the benchmarks named on the page.
YEAR = [("partner", 1000, 25_000_000), ("presenting", 2500, 62_500_000)]
# The Jungle Grind has no price: Zac, Dec 26, 2026, "make a note that it is pending and take off price". None shows the pending note instead. Put a price back only with him.
FROM = {"jungle": None, "show": (250, 6_500_000), "year": (1000, 25_000_000)}      # $1,000 is 25 million dong here, as it is for the whole event
# dict(words="…", name="…", role="…, …", when="…")
QUOTES = []
# The sponsor spot on a free tool (/fight-poster-maker/, /website-cost-calculator/): one line under the headline, "Presented by" and a name with a link. A month, in US dollars and in dong; MIN_MONTHS applies.
# Claude's number, shown to Zac in the plan he approved on December 27, 2026. His to change.
TOOL_SPOT = (50, 1_300_000)

# Websites that tell a story (/websites/, Dec 26, 2026). Zac asked for prices "set from research": these are Claude's, checked against what builders, freelancers and agencies published that week. Zac's to change.
# (key, name, price, who it's for, what they get). "film" is plus travel. The same numbers are written by hand in llms.txt and llms-full.txt.
SITES = [
    ("page", "The page", 490, "You send it, I build it", ["Up to five pages on your own address", "Your photos, your videos, your words", "A first draft in three days", "Two rounds of changes", "Every file is yours to keep"]),
    ("story", "The story", 990, "I interview you first", ["Everything in The page", "An hour on a video call with me, recorded", "Your story written from what you said", "Up to ten pages", "The interview on your site, yours to post"]),
    ("film", "The film", 1900, "I come and film you", ["Everything in The story", "A day of filming with me in Southeast Asia", "A short film of your story", "Clips cut for your social pages", "Travel is on top"]),
]
CARE = 29            # a month: hosting, the domain set-up, security and one round of small changes
# (key, name, price, line)
EXTRAS = [
    ("lang", "A second language", 190, "Every page in two languages, side by side or with a switch"),
    ("form", "A sign-up form", 150, "People sign up or book, and you read the list on a private page"),
    ("answers", "Ten answer pages", 290, "The ten questions people search about you, each with a page of its own"),
    ("day", "Another day of filming", DAY, "For The film, when one day isn’t enough"),
]
SITE_DAYS = 7        # from the day I have your photos and answers, or the day after our call
SITE_SLOTS = 5       # new websites a month

# Getting control back: domains, Cloudflare, GitHub (/websites/#rescue). Zac, Dec 26, 2026: "specialized rates ... don't make it cheap". He named no numbers: these are Claude's, set above
# what emergency web support charged that week (agencies $150 to $300 an hour, one published emergency rate of $250) and domain brokers' flat fees (from $1,000). Zac's to change.
LOOK = 250           # paid first, and taken off the price of the job
# (key, name, price, line). Keys and short names are also in netlify/lib/story-kinds.mjs. The same numbers are written by hand in llms.txt and llms-full.txt.
RESCUE = [
    ("domain", "Your domain", 1500, "It expired, you’re locked out, or it sits in somebody else’s account. The price is for one domain."),
    ("cloudflare", "Cloudflare", 900, "Your domain’s settings move to an account in your name, with the website and the email still working."),
    ("github", "GitHub", 900, "Your code moves to an account you own, connected to your hosting again."),
    ("all", "All of it", 2900, "Domain, Cloudflare, code and hosting, in your name, with a written list of what you own and where it is."),
]
HOUR = 250; HOURS_MIN = 2   # anything else
RUSH = 50            # percent on top, to go ahead of other work
