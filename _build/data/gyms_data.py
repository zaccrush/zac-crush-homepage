"""Where to train: the gyms behind /gyms/ and its four country pages. Built by _build/gyms.py.

A country can have a "feature": one gym with a page of its own, in a big band above the list.
A country has "know" (gyms Zac has a real story with) and "more" (gyms he hasn't told us about). Never move one to "know" without a fact from Zac, the podcast or the Superfights pages.
A gym: name, area, line (one or two sentences; first person only in "know"), does (what they teach), at (address, only from the gym's own page or a current listing), web, more [(label, link)], geo (what to search for on the map; default is name + area).
Addresses, sites and what they teach were read on December 23, 2026. No prices or class times, because they change; the exceptions are our own gym's.
Still to confirm with each gym: street addresses for Dragon MMA, Vietnam Top Team, Ronin BJJ and Hornbill Grappling (Zac says all four are open). Zac has trained at Bali MMA and has video of it somewhere: add it when it turns up. Chris Kennedy teaches at The Kick Center (Zac).
"""
def g(name, area, line, does, at="", web="", more=(), geo=""): return dict(name=name, area=area, line=line, does=does, at=at, web=web, more=list(more), geo=geo or f"{name} {area}")

COUNTRIES = [
 dict(key="vietnam", name="Vietnam", demonym="Vietnamese", wiki="https://en.wikipedia.org/wiki/Vietnam", pic="corner", cls="t-blue", tone="a-blue", back=("/vietnam/", "Zac Crush in Vietnam"),
  title="Martial Arts Gyms in Vietnam | BJJ, MMA & Muay Thai", desc="Where to train in Vietnam: jiu-jitsu, MMA and Muay Thai gyms in Saigon, Hội An, Đà Nẵng, Hanoi and Lâm Đồng, from Zac Crush, who has put on fights there since 2024.",
  h1="Where to train in Vietnam", lede="I coached here, competed here and put on five Superfights here. Most of these gyms sent me their fighters. In Saigon you can train at a different one every day and nobody calls you a traitor.",
  card="Saigon, Hội An, Đà Nẵng, Hanoi and the highlands.",
  feature=dict(id="lien-phong", pic="lp-team", h="I spent a month at Liên Phong.", p="Johnny Tri Nguyen’s gym in Saigon, with a cage in the corner and a dog on the mat. I taught wrestling. Then I took the mic around the room, and three of the people I talked to were champions ten weeks later.", go=("/gyms/vietnam/lien-phong/", "Watch the 12 interviews"), more=("/gyms/vietnam/lien-phong/#on-the-mat", "See the training")),
  know=[("Saigon", "mic", "The gyms here train with each other. That’s the best thing about the city.", [
     g("Arkain Grappling", "District 7", "Pato is head coach, and he started it with Hiep Nguyen, who teaches the wrestling. Their fighters have been on my cards since the first one.", "Jiu-jitsu in the gi, no-gi and wrestling", "Riverside Residence Block C, 192 Nguyễn Lương Bằng", "https://www.facebook.com/arkaingrappling/", [("My interview with Pato", "/interviews/pato/"), ("Hiep on the podcast", "/vietnam-grappling-podcast/?ep=9")]),
     g("Team Shark Saigon", "An Khánh", "Alex Jung opened it in 2021, right before lockdown, and trained alone for months. Now it’s full of kids. Over/Under Submission Grappling trains here too.", "Jiu-jitsu in the gi and no-gi, kids’ classes", "Paris Hoàng Kim Block B, 31 Đường số 1", "https://www.teamsharksaigon.com/", [("Alex on the podcast", "/vietnam-grappling-podcast/alex-jung/")]),
     g("RAM Muay Thai", "Thảo Điền", "Saigon Superfights lives in their ring. So do my Thursday nights. If you’ve never thrown a kick, start here.", "Muay Thai, for beginners too", "33 Võ Trường Toản", "https://rammuaythai.com/", [("Superfights in their ring", "/saigon-superfights/v/")]),
     g("Gisdio", "District 1", "Gi only, and serious about teaching kids. I met Pato here at their Summer Gathering.", "Jiu-jitsu in the gi, kids’ classes", "42 Đặng Dung", "https://gisdio.com/", [("My film about Gisdio", "https://www.youtube.com/watch?v=WpeMnO5O3qY")]),
     g("Dragon MMA", "Phú Nhuận", "They lent us the gym for the first two Saigon Superfights and asked for nothing in return. I don’t forget that.", "MMA, jiu-jitsu, wrestling and kickboxing", more=[("The first Superfights", "/saigon-superfights/i/")]),
     g("Liên Phong", "District 7", "Johnny Tri Nguyen’s gym. I taught wrestling here for a month in 2024 and interviewed everybody on the mat. Three of them won belts ten weeks later.", "MMA", more=[("My month at Liên Phong", "/gyms/vietnam/lien-phong/"), ("My interviews with Johnny", "/johnny-tri-nguyen/")], geo="Lien Phong Training Center Ho Chi Minh City"),
     g("Sói Jiu-Jitsu", "Ho Chi Minh City", "A real brotherhood. Quách Vĩ Minh came out of here and won the 66 kg bracket at Superfights II.", "Jiu-jitsu", "35 hẻm 373 Lý Thường Kiệt", more=[("The Sói episode", "/vietnam-grappling-podcast/?ep=36")], geo="Soi BJJ 373 Ly Thuong Kiet Ho Chi Minh City"),
     g("Thao Dien Jiu Jitsu", "Thảo Điền", "Kai Bro trains here. He reached the final at 66 kg at Superfights II.", "Jiu-jitsu, with classes for kids and beginners", "40 Quốc Hương", more=[("Superfights II", "/saigon-superfights/ii/")], geo="Thao Dien Jiu Jitsu 40 Quoc Huong Ho Chi Minh City"),
     g("10th Planet Saigon", "Thủ Đức", "Vietnam’s first official 10th Planet gym. It opened after Michael Hillebrand came from Oakland to teach a seminar for us.", "No-gi jiu-jitsu, kids’ classes", "1/789D Trần Não", "https://10thplanetsaigon.com/en", [("My interview with Michael", "/interviews/michael-hillebrand/")])]),
   ("Central Vietnam", "hoian", "We held the first Vietnam Grappling Invitational here, in a bamboo ring.", [
     g("BJJ Hoi An", "Hội An", "You train under the trees. We co-founded the Invitational together, and it’s about as pretty as grappling gets.", "Jiu-jitsu and Muay Thai", "45 Cửa Đại", more=[("The Invitational", "/vietnam-grappling-invitational/")], geo="Brazilian Jiu Jitsu Hoi An 45 Cua Dai"),
     g("Renzo Gracie Da Nang", "Đà Nẵng", "The other half of the Invitational. One of their guys, Ivan, won his match with a calf slicer.", "Jiu-jitsu", "Chi Lăng Stadium, Ngô Gia Tự", "https://smoothcomp.com/en/club/42572", [("The matches", "/vietnam-grappling-invitational/")], geo="Renzo Gracie Vietnam Da Nang")]),
   ("The highlands", "dl-coach", "The home of Da Lat Superfights, on February 20, 2027.", [
     g("Jiu-Jitsu Ocean Club", "Tân Hà Lâm Hà, Lâm Đồng", "A huge open mat, a row of heavy bags and whole families training together. I taught two days of wrestling here. It’s about 53 km from the middle of Đà Lạt.", "Jiu-jitsu", more=[("Christmas Day at the club", "/gyms/vietnam/ocean-club/"), ("Take the tour", "/da-lat-superfights/#videos")], geo="Jiu-Jitsu Ocean Club Tân Hà Lâm Hà")]),
   ("Hanoi", "g-lepont", "When Dung Pham moved here in 2014, the city had one jiu-jitsu gym.", [
     g("Ronin BJJ", "Hanoi", "Arnaud Lepont founded it. He went from bank accountant to ONE Championship, and he told me the whole story.", "Jiu-jitsu", web="https://smoothcomp.com/en/club/11509", more=[("My interview with Arnaud", "/beyond-the-fight/arnaud-lepont/")]),
     g("Vietnam Top Team", "Hanoi", "Phạm Lê Hoàng Linh came down from here and won the main event at Superfights II.", "MMA and jiu-jitsu", more=[("Superfights II", "/saigon-superfights/ii/")])])],
  more=[g("Saigon Sports Club", "District 7, Saigon", "A big club with a bit of everything under one roof.", "Boxing, Muay Thai, MMA and no-gi grappling", "514B Huỳnh Tấn Phát", "https://www.saigonsportsclub.com/"),
        g("Jiboia C88", "An Phú An Khánh, Saigon", "A full weekly timetable, with a strength area next to the mats.", "Jiu-jitsu in the gi and no-gi, boxing, Muay Thai and MMA", web="https://jiboia.vn/en", geo="Jiboia Martial Arts An Phu An Khanh")],
  qa=[("Where can I train jiu-jitsu in Ho Chi Minh City?", "Arkain Grappling in District 7, Team Shark Saigon, Thao Dien Jiu Jitsu, Sói Jiu-Jitsu, Gisdio in District 1 and 10th Planet Saigon all teach it. Gisdio trains in the gi only, and 10th Planet is no-gi only."),
      ("Can I visit more than one gym?", "Yes. Saigon’s gyms are known for training together and sharing open mats. Send a message before you drop in."),
      ("Where can I train outside Saigon?", "BJJ Hoi An in Hội An, Renzo Gracie Da Nang in Đà Nẵng, Jiu-Jitsu Ocean Club in Lâm Đồng, and Ronin BJJ and Vietnam Top Team in Hanoi."),
      ("Where can I compete in Vietnam?", "Da Lat Superfights is on February 20, 2027, and Street Jiu Jitsu is in Saigon on February 27, 2027.")]),

 dict(key="cambodia", name="Cambodia", demonym="Cambodian", wiki="https://en.wikipedia.org/wiki/Cambodia", pic="yard", cls="t-deep", tone="a-blue", back=("/cambodia/", "Zac Crush in Cambodia"),
  title="Martial Arts Gyms in Cambodia | MMA, BJJ & Kun Khmer", desc="Where to train in Cambodia: MMA, jiu-jitsu, grappling and Kun Khmer gyms in Banlung, Phnom Penh, Siem Reap and Koh Rong, from Zac Crush, who runs one of them.",
  h1="Where to train in Cambodia", lede="Full disclosure: one of these is mine. The others are run by people I’d send you to anyway. Kun Khmer is the national sport, and grappling is growing fast behind it.",
  card="Banlung, Phnom Penh, Siem Reap and an island.",
  know=[("Banlung", "swim", "This is home. The nearest crater lake is part of the warm-up.", [
     g("Jungle Grind MMA", "Banlung, Ratanakiri", "My gym, and I coach it. Local Cambodians train for free, and visitors pay from $15 a day. Bam Bam started here two months before his first pro fight.", "MMA, wrestling, jiu-jitsu and grappling", web="https://thejunglegrind.com/mma", more=[("The Jungle Grind", "/the-jungle-grind/"), ("The story on FightBook", "https://www.fightbookmma.com/jungle-grind-free-mma-training-cambodia/")])]),
   ("Phnom Penh", "sch-jasper", "Most of the country’s grappling happens in the capital.", [
     g("Kiri Jiu Jitsu", "Phnom Penh and Siem Reap", "I called it the dopest rooftop gym in Asia. Jasper Paas built it, and he runs Kiri Super Fights and coaches the national team too.", "Jiu-jitsu, kickboxing and MMA", web="https://www.kiri-jiujitsu.com/", more=[("Inside the gym", "/gyms/cambodia/kiri-jiu-jitsu/"), ("My interview with Jasper", "/interviews/jasper-paas/")]),
     g("The Kick Center", "Phnom Penh", "Chris Kennedy teaches grappling here, on the fifth floor of a shopping mall. I brought the jungle team down to train with him, and he ended up coaching me.", "Grappling and wrestling, plus karate for kids", "Level 5, Sorya Center Point, Street 63", more=[("A day in his class", "/gyms/cambodia/kick-center/"), ("My interview with Chris", "/interviews/chris-kennedy/")], geo="The Kick Center Sorya Center Point Phnom Penh"),
     g("Mekong Grappling Club", "Phnom Penh", "One of their guys, Meng, slammed Bam Bam and armbarred him in his first official match. So I can tell you the coaching works.", "No-gi jiu-jitsu", "113 Street 105", "https://www.mekonggrapplingclub.com/", more=[("The day we came", "/gyms/cambodia/mekong-grappling-club/")]),
     g("Cambodian Top Team", "Toul Tompoung, Phnom Penh", "Hun Chanreach’s team. He also organizes Road to Vortex, where Bam Bam turns pro.", "MMA", "Street 468", more=[("Inside the cage", "/gyms/cambodia/cambodian-top-team/"), ("Road to Vortex", "/schedule/"), ("The story on FightBook", "https://www.fightbookmma.com/hun-chanreach-cambodia-vortex-mma/")])]),
   ("Koh Rong", None, "An island with no excuse to skip the morning run.", [
     g("Kong MMA", "Koh Rong", "Dave Leduc’s camp. I took a camera there while it was half built, and he walked me around it.", "Kun Khmer, Lethwei, jiu-jitsu and MMA", web="https://www.kongmma.com/", more=[("Dave shows me around", "/interviews/#dave-leduc"), ("The story on FightBook", "https://www.fightbookmma.com/no-bridge-just-brawlers-dave-leduc-kong-mma/"), ("Kong and us, compared", "/faq/#how-much-does-a-month-of-mma-training-in-cambodia-cost")])])],
  more=[g("Kingdom Fight Gym", "Siem Reap and Phnom Penh", "Kun Khmer for complete beginners and experienced fighters.", "Kun Khmer and kickboxing", web="https://www.kingdomfightgym.com/"),
        g("Kun Khmer Club", "Siem Reap", "Used to travelers. You can walk in and take one class.", "Kun Khmer", web="https://www.kunkhmerclub.com/")],
  qa=[("Where can I train MMA in Cambodia?", "Jungle Grind MMA in Banlung, Cambodian Top Team in Phnom Penh and Kong MMA on Koh Rong. Zac Crush runs Jungle Grind MMA."),
      ("Where can I train jiu-jitsu in Phnom Penh?", "Kiri Jiu Jitsu teaches gi and no-gi classes on a rooftop. Mekong Grappling Club specializes in no-gi."),
      ("Where can I try Kun Khmer in Siem Reap?", "Kingdom Fight Gym and Kun Khmer Club both teach beginners there."),
      ("Is there a free gym for Cambodians?", "Yes. Jungle Grind MMA in Banlung trains local Cambodians for free.")]),

 dict(key="malaysia", name="Malaysia", demonym="Malaysian", wiki="https://en.wikipedia.org/wiki/Malaysia", pic="my-coach", cls="t-blue", tone="a-blue", back=("/malaysia/", "Zac Crush in Malaysia"),
  title="Martial Arts Gyms in Malaysia | BJJ & MMA in KL and Borneo", desc="Where to train in Malaysia: jiu-jitsu and MMA gyms in Kuching, Borneo and Kuala Lumpur, from Zac Crush, who taught at SBG Borneo and won gold at ADCC Malaysia.",
  h1="Where to train in Malaysia", lede="I flew to Borneo to teach wrestling for a weekend and left with a second family. Then there’s Kuala Lumpur, where I keep turning up for tournaments.",
  card="Kuching in Borneo, and Kuala Lumpur.",
  know=[("Kuching, Borneo", "my-shake", "Three days, one seminar, and takedowns in a shopping mall.", [
     g("SBG Borneo", "Kuching, Sarawak", "Part of Straight Blast Gym, and built around families. There’s an orangutan painted on the mat. I wore their shirt when I competed in Kuala Lumpur.", "Jiu-jitsu in the gi and no-gi, with kids’ and women’s classes", "The Laksamana Commercial Suites, Jalan Laksamana Cheng Ho", "https://sbgborneo.com/", [("My weekend there", "/malaysia/")]),
     g("Hornbill Grappling", "Kuching, Sarawak", "A club that runs on volunteers. Ken, the president, came on the podcast and explained how they raise the money.", "Jiu-jitsu", more=[("Ken on the podcast", "/vietnam-grappling-podcast/borneo/")])])],
  more=[g("Leverage BJJ", "TTDI, Kuala Lumpur", "Aaron Goh’s academy, and the Malaysian affiliate of Lucas Lepri.", "Jiu-jitsu in the gi and no-gi, kids’ classes", "17 Lorong Datuk Sulaiman 7", "https://leveragebjj.com/"),
        g("Monarchy MMA", "Kuala Lumpur", "Gyms in the city center, Bangsar and Kota Damansara.", "MMA, jiu-jitsu, Muay Thai, boxing and wrestling", "Wisma New Asia, Jalan Raja Chulan (City Centre)", "https://monarchymma.com/")],
  qa=[("Where can I train jiu-jitsu in Kuching?", "At SBG Borneo, part of Straight Blast Gym International, and at Hornbill Grappling."),
      ("Where can I train in Kuala Lumpur?", "Leverage BJJ in TTDI teaches jiu-jitsu. Monarchy MMA has several gyms and also teaches Muay Thai, boxing, wrestling and MMA."),
      ("Has Zac Crush taught in Malaysia?", "Yes. He taught a wrestling seminar at SBG Borneo in Kuching on November 30, 2024.")]),

 dict(key="indonesia", name="Indonesia", demonym="Indonesian", wiki="https://en.wikipedia.org/wiki/Indonesia", pic="float", cls="t-deep", tone="a-blue", back=("/indonesia/", "Zac Crush in Indonesia"),
  title="Martial Arts Gyms in Indonesia | Bali MMA, BJJ & Muay Thai", desc="Where to train in Indonesia: Bali MMA, where Zac Crush has trained, Soma Fight Club, Lions MMA and Woven Jiu-Jitsu around Canggu, plus Alliance Sattva in Jakarta.",
  h1="Where to train in Indonesia", lede="Start in Canggu. Bali MMA has been there since 2014, and there are more gyms a short scooter ride away. Then there’s Jakarta, with a jiu-jitsu scene of its own.",
  card="Bali MMA, more of Canggu, and Jakarta.",
  know=[],
  lead=g("Bali MMA", "Canggu, Bali", "I’ve trained here. It’s been open since 2014, with first-timers and pros in the same building. One of the founders, Don Carlo-Clauss, wrestled in NCAA Division I before he fought in Strikeforce and Bellator. A wrestler who moved to Southeast Asia and opened a gym. I can relate.", "MMA, Muay Thai, jiu-jitsu, boxing and fitness", "Jalan Raya Padonan 6", "https://balimma.com/"),
  more=[g("Soma Fight Club", "Canggu, Bali", "A competition ring, a recovery area and its own fight nights.", "Boxing, Muay Thai, kickboxing and jiu-jitsu", "Jalan Raya Canggu, Tibubeneng", "https://somafightclub.com/"),
        g("Lions MMA Bali", "Pererenan, Bali", "Founded by Theodorus Ginting, one of the big names of Indonesian MMA.", "MMA and conditioning", "Jalan Raya Pererenan Tanah Lot 3", "https://lionsmmabali.com/"),
        g("Woven Jiu-Jitsu", "Pererenan, Bali", "An independent studio that does one thing.", "Jiu-jitsu in the gi and no-gi, kids’ classes", "Jalan Munduk Kedungu 19", "https://wovenjiujitsu.com/"),
        g("Alliance Sattva", "South Jakarta", "In the middle of the business district, with classes from morning to night.", "Jiu-jitsu in the gi and no-gi", "Setiabudi One, Jalan H.R. Rasuna Said", "https://www.alliancesattva.com/")],
  qa=[("What is Bali MMA?", "A martial arts gym in Canggu, Bali, founded in 2014. It teaches MMA, Muay Thai, jiu-jitsu, boxing and fitness to beginners and professionals."),
      ("Has Zac Crush trained in Bali?", "Yes, at Bali MMA in Canggu."),
      ("Where can I train jiu-jitsu in Bali?", "Bali MMA, Soma Fight Club and Woven Jiu-Jitsu all teach it around Canggu and Pererenan."),
      ("Where can I train in Jakarta?", "Alliance Sattva teaches jiu-jitsu in Kuningan, South Jakarta."),
      ("Is there an episode about Indonesia?", "Theo, a grappler from Jakarta who works in tech from Bali, was on episode 25 of the Vietnam Grappling Podcast.")]),
]
