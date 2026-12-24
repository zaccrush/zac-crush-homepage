"""Liên Phong: the interviews and clips behind /gyms/vietnam/lien-phong/. Built by _build/lienphong.py.

Filmed by Zac in September 2024, the month he taught wrestling there. Files: assets/video/ (720p for interviews, 540p for clips), originals on Drive and on his Mac.
who: only names Zac has confirmed or the guest says on camera. For the others the card has a title instead; add who when Zac sends the name.
The captions are English and translate the Vietnamese answers. A short bit of Hoài's talk is cut because it's about somebody else's health. No ages, no schools.
Never name a child, and never blur anything.
"""
D = "2024-09-27"
TALKS = [
    dict(key="hoai", who="Nguyễn Vũ Phương Hoài", secs=409, line="I can’t say his name, so he has to do it. He’d never lost a fight, and he believes one day he’ll beat me too.", desc="Unbeaten Liên Phong fighter Nguyễn Vũ Phương Hoài on ground control, the lateral drop he learned from Zac Crush, and Mirko Horn coming to train with him six weeks after their fight.", belt="Black Panther belt, 63 kg"),
    dict(key="thach", who="Nguyễn Hoàng Thạch", secs=231, line="The smallest man in the room, and everybody he trains with is bigger. He calls grappling the foundation of the house.", desc="Liên Phong’s Nguyễn Hoàng Thạch tells Zac Crush what a month of wrestling changed for him, which chokes he trusts, and why grappling is the foundation of the house.", belt="Cobra belt, 55 kg"),
    dict(key="sinh", who="Bùi Trường Sinh", secs=86, line="I asked for a message to young Vietnamese fighters. He thought about it. “I don’t know yet.”", desc="Bùi Trường Sinh of Liên Phong talks to Zac Crush about five years of wrestling and jiu-jitsu, in English, a few weeks before he won a GMA belt.", belt="Golden Rooster belt, 57 kg"),
    dict(key="canh", who="Phạm Ngọc Cảnh", secs=109, line="A month earlier he didn’t really get chokes. Now he had a plan for them, and a GMA semifinal four weeks away.", desc="Phạm Ngọc Cảnh of Liên Phong tells Zac Crush how the ground game started to make sense, a month before his GMA semifinal."),
    dict(key="coach", b="The coach", secs=149, line="He wished we had more than a month. Then he did his impression of me in class: five minutes, drink water!", desc="A Liên Phong coach on how the fighters changed after a month of wrestling with Zac Crush."),
    dict(key="double-trouble", b="The double trouble", secs=174, line="Ask him about his favorite move and he tells you. Ask about anything else and he tells you again.", desc="A Liên Phong fighter tells Zac Crush how the gym gets him ready for fights, and about a move called the double trouble."),
    dict(key="neck", b="Get in close, take the neck", secs=154, line="What he’d use from our class in a real fight, step by step.", desc="A Liên Phong fighter explains to Zac Crush how he would use wrestling in an MMA fight: get in close, snap him down, control the neck."),
    dict(key="feel", b="The day I spoke Vietnamese", secs=194, line="Same guy, second talk. His favorite part of the month was the whole class going “ohhh” every time I tried.", desc="A Liên Phong fighter on his favorite moments of a month of wrestling with Zac Crush, and learning to feel what the other man is about to do."),
    dict(key="glasses", b="“Where are your glasses?”", secs=161, line="He had no idea what to say. Then somebody brought his glasses and it all came back.", desc="A Liên Phong student looks for his glasses, then tells Zac Crush how he’d use submissions against a better striker."),
    dict(key="last-class", b="Her last class", secs=194, line="She was leaving for college, so she got presents first and questions second.", desc="On her last class at Liên Phong, a grappler gets presents from Zac Crush and explains why MMA fighters need the ground."),
    dict(key="first-month", b="His first month of anything", secs=158, line="He’d never done martial arts before. I asked how he’d changed. “I eat more!”", desc="A complete beginner tells Zac Crush what his first month of martial arts at Liên Phong did for him."),
    dict(key="two-months", b="Taking people down, gently", secs=110, line="Two months in, and every time a move works she’s the happiest person in the building.", desc="Two months into training at Liên Phong, a grappler tells Zac Crush why takedowns make her happy."),
]
CLIPS = [
    dict(key="hoai-and-mirko", secs=39, date="2024-09-24", tall=1, b="Six weeks after the fight", line="Hoài stopped Mirko Horn in the third round. Then Mirko came to train with him."),
    dict(key="show-it", secs=33, date="2024-09-13", tall=1, b="First I show it", line="Then they do it to each other. Then to me."),
    dict(key="takedowns", secs=114, date="2024-09-18", tall=1, b="Takedowns", line="Again, and again, and again."),
    dict(key="break", secs=43, date="2024-09-24", tall=1, b="Water break", line="Wait for the face at the end."),
    dict(key="pummel", secs=207, date="2024-09-24", tall=1, b="Head to head", line="Whoever gets the inside gets to choose."),
    dict(key="morning-crew", secs=53, date="2024-09-24", b="The morning crew", line="Everybody flex."),
    dict(key="leg-locks", secs=104, date="2024-09-24", tall=1, b="Down on the mat", line="Somebody’s ankle, somebody else’s good mood."),
    dict(key="choke", secs=21, date="2024-09-26", tall=1, b="A choke, from very close", line="I put the camera right in there."),
    dict(key="warm-up", secs=20, date="2024-09-26", b="Warming up", line="Stay low, all the way across the hall."),
    dict(key="foot-locks", secs=55, date="2024-09-26", tall=1, b="Foot locks", line="Tap early. You need that foot tomorrow."),
    dict(key="foot-lock-circle", secs=317, date="2024-09-26", b="The dog walks through", line="Five minutes of technique in a circle. He supervises."),
    dict(key="last-class-photo", file="lp-last-class", secs=61, date="2024-09-26", b="One photo, many tries", line="It would have been quicker without the dog."),
]
MATCHES = [
    dict(n=1, secs=71, wide=1, t=20), dict(n=2, secs=544, t=60), dict(n=3, secs=255, t=235, line="I got in this one myself."), dict(n=4, secs=203, t=75, line="With a short visit from the dog."), dict(n=5, secs=409, t=120),
]
SOURCES = [
    ("The five GMA champions, December 7, 2024 (Tiền Phong, in Vietnamese)", "https://tienphong.vn/xac-dinh-5-nha-vo-dich-giai-mma-chuyen-nghiep-than-vo-viet-nam-post1698673.tpo"),
    ("Hoài beats Mirko Horn at LION Championship 16 (Lao Động)", "https://news.laodong.vn/photo/hang-loat-don-siet-co-tai-mma-lion-championship-16-1378914.ldo"),
    ("Nguyễn Vũ Phương Hoài, “the neck hunter” (Tiền Phong, in Vietnamese)", "https://tienphong.vn/tho-san-co-cua-vo-duong-lien-phong-nham-toi-dai-vo-dich-thu-hai-tai-gods-of-martial-arts-post1662171.tpo"),
    ("The GMA semifinals of October 26, 2024 (Việt Nam News)", "https://vietnamnews.vn/sports/1665691/gods-of-martial-arts-fighters-to-take-part-in-thrilling-semi-finals.html"),
    ("Sinh’s knockout at LION Championship 32, June 2026 (Văn Hóa, in Vietnamese)", "https://baovanhoa.vn/the-thao/hoc-tro-johnny-tri-nguyen-thang-knockout-vo-si-philippines-chi-sau-2-phut-234844.html"),
    ("Sinh’s knockout at LION Championship 36, October 2026 (Tiền Phong, in Vietnamese)", "https://tienphong.vn/lion-championship-36-nha-vo-dich-le-van-tuan-that-bai-bui-truong-sinh-phuc-han-post1884195.tpo"),
]
QA = [
    ("What is Liên Phong?", "An MMA gym in Ho Chi Minh City, run by the actor and martial artist Johnny Tri Nguyen. It carries the name of the style his grandfather created. Liên Phong means “connecting winds.”"),
    ("Did Zac Crush coach at Liên Phong?", "Yes. He taught wrestling and grappling there for a month in September 2024. These interviews were filmed on September 27, 2024."),
    ("Which Liên Phong fighters won belts at Gods of Martial Arts?", "Nguyễn Hoàng Thạch, Bùi Trường Sinh and Nguyễn Vũ Phương Hoài, on December 7, 2024. They took three of the first five belts."),
    ("Are the interviews in English?", "Some are, and some answers are in Vietnamese. Every interview has English captions. If they’re off, turn them on in the player."),
    ("Who is Mirko Horn?", "A German fighter who lost to Phương Hoài at LION Championship 16 on August 10, 2024. Six weeks later he came to Liên Phong to train with him. He’s also the guest on episode 7 of the Vietnam Grappling Podcast."),
    ("Where can I hear more from Johnny Tri Nguyen?", "Zac interviewed him twice in 2024, at the GMA semifinals and at the finals. Both videos are on the Johnny Tri Nguyen page."),
]
