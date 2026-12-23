"""What Zac sells and what it costs. One list feeds /book/ (the packages and their Offer data), /fighters/ (the fighter packages) and llms-full.txt.

Prices are in US dollars. Change a price here, run the build, and every page that shows it follows.
key: the anchor on /book/ (/book/#key). who: the group it's listed under. price: a number; "from" when it's a starting price.
unit: what the price buys ("per event"). gets: what's included, one short line each. Keep the Jungle Grind prices on thejunglegrind.com, not here.
DRAFT, Dec 23, 2026: every price below is a suggestion for Zac to confirm before this goes live.
"""
GROUPS = [
    ("events", "For promoters and events"),
    ("fighters", "For fighters and gyms"),
    ("brands", "For brands and sponsors"),
    ("you", "For you"),
]

PACKAGES = [
    dict(key="commentary", who="events", name="Fight commentary", price=350, unit="per event",
         gets=["English play-by-play and colour, first bout to last", "MMA, Kun Khmer, Muay Thai, Lethwei or grappling", "Notes on every fighter before the night"],
         note="Outside my city, add travel and a room."),
    dict(key="fight-night", who="events", name="Fight night host", price=900, unit="per event", best=True,
         gets=["Commentary for the whole card", "In-ring interviews with the winners", "Three fight-week videos on my channels"],
         note="Outside my city, add travel and a room."),
    dict(key="matchmaking", who="events", name="Matchmaking", price=500, unit="per card", start=True,
         gets=["Opponents found for your card", "Fighters from across Southeast Asia", "The same work behind the GMA International Tournament Series"]),
    dict(key="seminar", who="events", name="Wrestling seminar", price=300, unit="per session", start=True,
         gets=["Two hours of takedowns, defense and top control", "For grapplers, MMA fighters or youth teams", "Two-day camps on request"],
         note="Outside my city, add travel and a room."),
    dict(key="profile", who="fighters", name="Fighter profile", price=99, unit="one time",
         gets=["Your page on zaccrush.com", "Your photo, gym, record and best fight", "Shared once on my Instagram and Facebook"]),
    dict(key="story", who="fighters", name="Your story", price=299, unit="one time", best=True,
         gets=["A sit-down interview, filmed raw", "The full interview on YouTube", "Three short clips, plus your fighter profile"]),
    dict(key="fight-week", who="fighters", name="Fight week", price=650, unit="per fight",
         gets=["Weigh-in, walkout and result, on camera", "A recap video after the fight", "Your story interview and fighter profile"],
         note="Outside Vietnam and Cambodia, add travel."),
    dict(key="gym", who="fighters", name="Gym feature", price=399, unit="one time",
         gets=["A filmed tour of your gym", "An interview with your head coach", "Your gym on Where to train"]),
    dict(key="sponsor-episode", who="brands", name="Show sponsor", price=250, unit="per episode",
         gets=["Your brand read on the show, in my words", "Your logo at the start and the end", "A link under the video"]),
    dict(key="series", who="brands", name="Sponsored series", price=1200, unit="per month", best=True,
         gets=["Four videos with your product in them", "On YouTube, Instagram, TikTok and Facebook", "A fighter or gym you choose, or one I pick"]),
    dict(key="call", who="you", name="Fight career call", price=49, unit="45 minutes",
         gets=["One video call with me", "Sponsors, social media, or finding fights in Southeast Asia", "Notes after the call"]),
]

# How people pay. The site shows this under the packages. Zac chose these four on Dec 23, 2026.
PAY = "Half up front holds your date, and the rest is due on the day. Fighter and gym packages, and the call, are paid up front. Pay by Wise, Cash App, Zelle or Venmo: I send the request after we agree on what you need."

def price(p): return ("From " if p.get("start") else "") + f"${p['price']:,}"
