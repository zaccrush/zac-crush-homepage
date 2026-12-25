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
