"""The bloopers page: every clip and its words. Zac asked for it on December 23, 2026. Built by _build/bloopers.py.

file: a video in assets/video/ (bl-* was cut for this page; the others are also used elsewhere). A clip shows up once its video is there. tall: filmed upright. link: where the whole thing plays.
The joke is on Zac or on something the guest would laugh at too. No swearing, no children by name, nothing that would embarrass somebody.
"""
MIC = [
    dict(key="why", secs=25, b="His name is Why", line="It isn’t. It’s Hoài. I’d known him for a month and this was my best effort.", date="2024-09-27", link="/gyms/vietnam/lien-phong/", alt="Zac Crush cracking up next to Nguyễn Vũ Phương Hoài at Liên Phong"),
    dict(key="take-two", secs=60, b="Take two", line="Chanreach, about a minute before our interview: “I’m about to sleep.”", date="2026-06-08", link="/interviews/#hun-chanreach", alt="Hun Chanreach finishing his iced coffee while Zac Crush sets up the camera"),
    dict(key="glasses", secs=37, b="“Where are your glasses?”", line="He couldn’t think of a single word. So we sent for his glasses.", date="2024-09-27", link="/gyms/vietnam/lien-phong/", alt="Zac Crush miming a pair of glasses with his fingers"),
    dict(key="shy", secs=31, b="“I got shy”", line="Robyn chokes people for fun. Then I pointed a microphone at her.", date="2024-08-10", link="/interviews/#robyn-lucas", alt="Robyn Lucas laughing at the start of her interview with Zac Crush"),
    dict(key="free-drinks", secs=17, b="We didn’t order these", line="Nick is explaining the most violent sport he knows. Then the drinks arrive.", date="2026-06-21", link="/interviews/#nick-chapman", alt="Zac Crush and Nick Chapman tasting drinks they didn’t order"),
    dict(key="dropped-dave", secs=21, tall=1, b="What happened to Dave?", line="She told me Muay Thai is relaxing. Dave was on the floor.", date="2024-12", link="/interviews/#first-timer", alt="Zac Crush asking a first-time Muay Thai student what happened to Dave"),
    dict(key="message", secs=23, b="A message for young fighters", line="Sinh took his time with this one. Ten weeks later he won a belt, so he may be right.", date="2024-09-27", link="/gyms/vietnam/lien-phong/", alt="Bùi Trường Sinh thinking very hard about Zac Crush’s question"),
    dict(key="claim-to-fame", secs=15, tall=1, b="His claim to fame", line="It’s me. I’m as surprised as you are.", date="2026-09-26", link="/interviews/#alexis", alt="Zac Crush grinning as Alexis introduces himself at a GMA fight night"),
    dict(key="no-escape", secs=34, tall=1, b="“You know you can’t get away, right?”", line="Lucky hadn’t slept for 28 hours. I had questions.", date="2024-12-07", link="/interviews/#lucky", alt="Lucky telling Zac Crush about 28 hours without sleep at the GMA finals"),
    dict(key="yum", secs=11, b="A question about his coach", line="“She’s not abusing you, is she?” He had to think about it.", date="2024-11-06", link="/interviews/#christian", alt="Christian thinking about Zac Crush’s question beside the ring"),
    dict(key="teachers", secs=23, b="“I hope the teachers are not listening”", line="Alinka goes over everything she learned on day one. She’s fairly sure that’s what it was called.", date="2024-08-10", link="/interviews/#alinka", alt="Zac Crush throwing his head back laughing beside Alinka"),
    dict(key="lost-it", secs=27, tall=1, b="“I lost what I want to say”", line="Grapplers fell on Sava all night and he kept filming. One question from me and he was gone.", date="2025-02-20", link="/interviews/#sava", alt="Sava lost for words next to Zac Crush in front of the ring"),
    dict(key="monster", secs=28, b="Why I came to Vietnam", line="Here I’m the biggest guy in the room. Hoài says that used to be him.", date="2024-09-27", link="/gyms/vietnam/lien-phong/", alt="Nguyễn Vũ Phương Hoài and Zac Crush laughing about who is bigger"),
    dict(key="no-talking", secs=15, b="“Hey! No talking!”", line="Somebody was having fun behind us. Not for long.", date="2024-09-27", link="/gyms/vietnam/lien-phong/", alt="Zac Crush turning his back to the camera to yell across the gym"),
    dict(key="drink-water", secs=12, b="Five minutes, drink water!", line="The coach at Liên Phong does his impression of me. It’s perfect.", date="2024-09-27", link="/gyms/vietnam/lien-phong/", alt="The Liên Phong coach with an arm around a laughing Zac Crush"),
]
FLIP = [
    dict(key="flip-flop-1", secs=36, tall=1, b="Fixed", line="3:35 in the afternoon. One broken flip-flop, one vine and a lot of confidence.", date="2026-10-31", alt="Zac Crush in the jungle holding up a flip-flop he fixed with a vine"),
    dict(key="flip-flop-2", secs=36, tall=1, b="Not fixed", line="4:12. Same afternoon, same flip-flop.", date="2026-10-31", alt="Zac Crush smiling on a jungle road at the end of a long walk"),
    dict(key="flip-flop-3", secs=56, tall=1, b="Gone", line="Two days later I wore flip-flops on a zip line. Watch the landing too.", date="2026-11-02", alt="Zac Crush in a pink helmet on a zip line over a lake"),
]
REST = [
    dict(key="straws", secs=26, tall=1, b="Two drinks, one director", line="They wanted a sip from each, quickly. It’s harder than it sounds.", date="2026-12-01", alt="Zac Crush drinking from two iced drinks at once"),
    dict(key="break", file="lp-break", pic="lp-break", secs=43, tall=1, b="Water break", line="Wait for the face.", date="2024-09-24", link="/gyms/vietnam/lien-phong/"),
    dict(key="photo", file="lp-last-class", pic="lp-last-class-photo", secs=61, b="One photo, many tries", line="It would have been quicker without the dog. It would also have been worse.", date="2024-09-26", link="/gyms/vietnam/lien-phong/"),
    dict(key="street", file="michael-hillebrand-street", pic="iv-street", secs=22, square=1, cc=1, b="Crossing the street in Saigon", line="Michael is a third-degree black belt. This is what scared him.", date="2025-01-11", link="/interviews/michael-hillebrand/"),
]
