"""What Zac charges, in US dollars, and what a sponsor gets. The one place to change either: the booking page, the sponsor page, the homepage, Da Lat Superfights and The Jungle Grind all read it.

The training prices and the $1,000 package must match thejunglegrind.com/mma#prices.
QUOTES: real words from people who booked Zac, with their OK to publish. Never write, edit or guess one. The section stays off the page while the list is empty.
"""
DAY = 400            # commentary or hosting, a day, travel on top
SEMINAR = 300        # one seminar, travel on top
JOURNEY = 1000       # Document Your Journey: training and a room are separate
TRAINING = [("A day", 15), ("A week", 90), ("A month", 280), ("A private", 35)]
REPLY = "I answer within two days."
LOGO_BY = "January 25, 2027"
# (key, name, price, how many, line, what they get)
PACKAGES = [
    ("gym", "The gym wall", 150, "For gyms and local businesses", ["Your banner on the wall on fight day", "Your name and link on the event page", "A thank you from me on the mic"]),
    ("match", "Your match", 400, "One sponsor for each match", ["Everything in the $150 package", "I say your name when I introduce the match", "Your name beside that match on the event page", "A short video of it, yours to post"]),
    ("title", "The whole event", 1000, "One sponsor only", ["Everything in the $150 package", "“Da Lat Superfights, presented by” you", "Your logo on the event poster", "An interview with me about what you do, on my channels"]),
]
# dict(words="…", name="…", role="…, …", when="…")
QUOTES = []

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
