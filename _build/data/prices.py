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
