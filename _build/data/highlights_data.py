"""Everything on /highlights/: the reel, the move loops, the medals, the lines from the broadcasts and the quick answers.

The reel is cut from Zac's own match recordings, his family's camcorder tapes from 2003 and the events' broadcasts, which he says he is cleared to use. Real footage only, nothing blurred.
Second cut, Dec 25, 2026, after Zac's notes on the first: it is a story now (2003, the run of wins, Rafael Raimond, why), and nothing is credited to him that wasn't his.
Third cut, Dec 26, 2026, after his notes on the second ("more serious and cinematic", "no playful background music", finish his last sentence, "much smoother", "don't take anything out"):
same shots and order; a new score in D minor; no white flashes, shakes or punch zooms; every spoken line starts and ends between words, which is checked by having speech recognition
listen to each clip as cut and again with more room on both sides (a gap inside a word can look like a pause), and his own sentences run to their end (so the third coaching line now ends "when you're on top");
every real-speed shot shows real frames only, so the 25-frames-a-second broadcasts (Roll Pro, C88) run a fifth fast instead of repeating frames, and slow motion gets in-between frames worked out from the real ones.
Rafael Raimond is the one opponent named on the picture, because Zac asked the film to say it was an honor to share the mat with him. Nobody else is named.
Move names are our reading of the footage, so Zac corrects them. In the film a move has a name only where a commentator says it. A medal goes on the list once the site has its date, place and division; the rest of his 17+ golds are added as he sends them.
To change the film: put the new files under the same names in assets/video/ and build. The page adds ?v= to their addresses, so nobody is shown the old cut.
"""
REEL = dict(
    key="highlights-reel", secs=114, date="2026-12-25",
    name="The Wrestler: Zac Crush’s competition highlights",
    desc="Two minutes of Zac Crush on the mat, told as a story: his family’s camcorder in a Virginia high school gym in 2003, the takedowns and a rear naked choke in overtime twenty years later, two matches with Rafael Raimond of Dagestan, and why he wrestles. From Roll Pro 1, the ADCC Asian Open, the ADCC Thailand Superfights on UFC Fight Pass, ADCC Malaysia, C88 and Saigon Fight Factory 008, with the commentators’ own words and an original score.")

# The loops under the film: assets/video/KEY.mp4 (silent, a few seconds, 4:5) and KEY.jpg.
MOVES = [
    dict(key="hl-body-lock", name="Body lock", where="Roll Pro 1, Dominican Republic", alt="Zac Crush locks his arms around a bigger opponent and throws him to the mat at Roll Pro 1"),
    dict(key="hl-double-leg", name="Double leg", where="ADCC Asian Open, Bangkok 2024", alt="Zac Crush drives through a double leg takedown in the final of the ADCC Asian Open"),
    dict(key="hl-sprawl-phuket", name="Sprawl", where="ADCC Phuket Open 2024", alt="An opponent in orange shoots a double leg and Zac Crush stops it with a sprawl and lands on top at the ADCC Phuket Open"),
    dict(key="hl-front-headlock", name="Front headlock", where="ADCC Asian Open, Bangkok 2024", alt="Zac Crush holds a front headlock and walks his opponent down to the mat"),
    dict(key="hl-sprawl", name="Sprawl, take the back", where="UFC Fight Pass, Phuket 2024", alt="Zac Crush sprawls on his opponent’s shot and takes his back at the ADCC Thailand Superfights"),
    dict(key="hl-guard-pass", name="Top pressure", where="C88 Championship, Saigon 2023", alt="Zac Crush walks a seated opponent onto his back and stays on top in the C88 final"),
    dict(key="hl-submission", name="Submission", where="UFC Fight Pass, Phuket 2024", alt="Zac Crush finishes a submission from the top at the ADCC Thailand Superfights, and the referee steps in to stop it"),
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
    ("What is on Zac Crush’s highlight reel?", "Just under two minutes, told as a story. It opens on his family’s camcorder in a Virginia high school gym in 2003, moves to his takedowns, sprawls and a rear naked choke in overtime twenty years later, stops for his two matches with Rafael Raimond of Dagestan, and ends on why he wrestles. The footage is from Roll Pro 1 in the Dominican Republic, the ADCC Asian Open in Bangkok, the ADCC Thailand Superfights on UFC Fight Pass, ADCC Malaysia, ASJJF Malaysia, the ADCC Phuket Open, C88 in Saigon, the beach in Vũng Tàu and Saigon Fight Factory 008."),
    ("What happened when Zac Crush faced Rafael Raimond?", "They met twice, and Raimond won both. Zac says Raimond took him down seven or eight times in each match while going at maybe thirty percent, and that it was an honor to share the mat with him. The film tells it that way, and both matches play in full under it."),
    ("How many matches has Zac Crush had?", "More than 250, across wrestling, jiu-jitsu, submission wrestling and grappling. He wrestled at NCAA Division I level before he moved to Southeast Asia."),
    ("What has Zac Crush won in grappling?", "17+ gold medals across Southeast Asia since 2023. Four are listed here with dates: the ADCC Indonesian Open in Bali in 2023, and the ADCC Phuket Open, ADCC Malaysia and the ADCC Asian Open in 2024."),
    ("Whose voices are in Zac Crush’s highlight reel?", "His own, the ring announcer at Roll Pro 1, the commentators on the ADCC Thailand broadcasts and at Roll Pro 1, and a high school gym in Virginia in 2003, where his father is cheering behind the camera. Nothing was recorded again for the film."),
    ("Is the footage in the highlight reel real?", "Yes. Every shot is from a real match or from his own recordings, and the 2003 pictures are from his family’s tapes. No shot is generated and nothing is blurred. Where the film slows down, and where a recording of a broadcast had skipped a frame, the frames in between are worked out from the real ones on either side. Some broadcast footage runs slightly fast, so that each of its frames is a real one. The music was written for the film."),
    ("Where can I watch Zac Crush’s full matches?", "On the highlights page, under the film. Eleven matches play there from start to finish, and not all of them are wins."),
]
