"""Everything on /highlights/: the reel, the move loops, the medals, the lines from the broadcasts and the quick answers.

The reel is cut from Zac's own match recordings and from the events' broadcasts, which he says he is cleared to use. Real footage only, nothing blurred, no opponent named on the picture.
Move names are our reading of the footage, so Zac corrects them. A medal goes on the list once the site has its date, place and division; the rest of his 17+ golds are added as he sends them.
To change the film: put the new files under the same names in assets/video/ and build. The page adds ?v= to their addresses, so nobody is shown the old cut.
"""
REEL = dict(
    key="highlights-reel", secs=92, date="2026-12-25",
    name="The Wrestler: Zac Crush’s competition highlights",
    desc="Ninety seconds of Zac Crush on the mat: takedowns, rides and a rear naked choke in overtime, from Roll Pro 1, the ADCC Asian Open, the ADCC Thailand Superfights on UFC Fight Pass, ADCC Malaysia, C88, Saigon Fight Factory 008 and more. With the commentators’ own words and an original score.")

# The loops under the film: assets/video/KEY.mp4 (silent, a few seconds, 4:5) and KEY.jpg.
MOVES = [
    dict(key="hl-body-lock", name="Body lock", where="Roll Pro 1, Dominican Republic", alt="Zac Crush locks his arms around a bigger opponent and throws him to the mat at Roll Pro 1"),
    dict(key="hl-double-leg", name="Double leg", where="ADCC Asian Open, Bangkok 2024", alt="Zac Crush drives through a double leg takedown in the final of the ADCC Asian Open"),
    dict(key="hl-blast-double", name="Blast double", where="ADCC Phuket Open 2024", alt="Zac Crush runs through his opponent with a blast double at the ADCC Phuket Open"),
    dict(key="hl-sprawl", name="Sprawl", where="UFC Fight Pass, Phuket 2024", alt="Zac Crush sprawls on a takedown attempt and spins behind his opponent at the ADCC Thailand Superfights"),
    dict(key="hl-front-headlock", name="Front headlock", where="ADCC Asian Open, Bangkok 2024", alt="Zac Crush holds a front headlock and walks his opponent down to the mat"),
    dict(key="hl-back-ride", name="Back ride", where="Saigon Fight Factory 008, 2025", alt="Zac Crush rides on his opponent’s back at Saigon Fight Factory 008"),
    dict(key="hl-guard-pass", name="Guard pass", where="C88 Championship, Saigon 2023", alt="Zac Crush steps over his opponent’s legs and passes the guard in the C88 final"),
    dict(key="hl-rear-naked-choke", name="Rear naked choke", where="Roll Pro 1, overtime", alt="Zac Crush finishes a rear naked choke in overtime at Roll Pro 1"),
]

# (year, event, when and where, what he won, the page with the rest of the story)
MEDALS = [
    ("2024", "ADCC Asian Open", "August 24, Bangkok", "First place, masters pro absolute", "/thailand/"),
    ("2024", "ADCC Malaysia", "June 2, Tropicana Gardens Mall", "Gold, 76 kg masters", "/malaysia/"),
    ("2024", "ADCC Phuket Open", "March 9, Phuket", "Gold at 76 kg, silver in the absolute", "/thailand/"),
    ("2023", "ADCC Indonesian Open", "November 11, Denpasar, Bali", "Gold at 76 kg, bronze in the absolute", "/indonesia/"),
]

# (photo in images.json, what it is)
PODIUM = [
    ("my-podium", "ADCC Malaysia, 2024"),
    ("id-podium", "ADCC Indonesian Open, Bali, 2023"),
    ("my-match-asjjf", "ASJJF Malaysia, 2023"),
    ("hl-colombia", "Colombia, 2022"),
]

# One short line from each broadcast, as it was said. (words, who said it and where)
SAID = [
    ("Knowing Zac, he would actively be trying to look for a takedown.", "Commentary, ADCC Asian Open final"),
    ("Zac immediately sprawled, took his back.", "Commentary, ADCC Thailand Superfights"),
    ("The fight is over.", "Commentary at Roll Pro 1, in Spanish"),
]

QA = [
    ("What is on Zac Crush’s highlight reel?", "Ninety seconds of his matches: takedowns, sprawls, rides and a rear naked choke in overtime. The footage is from Roll Pro 1 in the Dominican Republic, the ADCC Asian Open in Bangkok, the ADCC Thailand Superfights on UFC Fight Pass, ADCC Malaysia, ASJJF Malaysia, the ADCC Phuket Open, C88 in Saigon, the beach in Vũng Tàu, Saigon Fight Factory 008 and training in Colombia."),
    ("How many matches has Zac Crush had?", "More than 250, across wrestling, jiu-jitsu, submission wrestling and grappling. He wrestled at NCAA Division I level before he moved to Southeast Asia."),
    ("What has Zac Crush won in grappling?", "17+ gold medals across Southeast Asia since 2023. Four are listed here with dates: the ADCC Indonesian Open in Bali in 2023, and the ADCC Phuket Open, ADCC Malaysia and the ADCC Asian Open in 2024."),
    ("Whose voices are in Zac Crush’s highlight reel?", "His own, the ring announcer at Roll Pro 1, and the commentators on the ADCC Thailand broadcasts and at Roll Pro 1. Nothing was recorded again for the film."),
    ("Is the footage in the highlight reel real?", "Yes. Every shot is from a real match or a real training session. Nothing is generated and nothing is blurred. The music was written for the film."),
    ("Where can I watch Zac Crush’s full matches?", "On the highlights page, under the film. Eleven matches play there from start to finish, and not all of them are wins."),
]
