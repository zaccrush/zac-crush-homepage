"""Grappling promotions and events in Southeast Asia: every word and date on /grappling-events/ and the pages under it (Zac asked, Dec 27, 2026).

COMING is the one list of dates; the hub shows all of it and each country its own. A row hides itself the day after "ends". Zac's own dates come from next_dates.py too: change both.
Other people's dates were read on CHECKED from the sources on each page. Recheck them together and move CHECKED. Smoothcomp wouldn't open that day, so dates that only appear there are left out.
First person only for what Zac has said or done. No result unless the site already has it. No children named. Text in [brackets](link) becomes a link.
"""
CHECKED = "2026-12-27"
AD, AS, GI = "https://adcombat.com/adcc-events/adcc-malaysia-championship-2027/", "https://asjjf.org/", "https://grapplingindustries.com/"
MYL, THL = "https://jiujitsublog.com/bjj-tournaments/malaysia", "https://jiujitsublog.com/bjj-tournaments/thailand"
# (country, date in words, ends, name, place, link, is Zac going)
COMING = [
 ("malaysia", "January 9", "2027-01-09", "Grappling Industries Malaysia", "Kuala Lumpur", MYL, False),
 ("cambodia", "Early February", "2027-02-15", "Cambodia Jiu-Jitsu National Championships", "Venue to come", "/schedule/#cambodia-nationals", True),
 ("vietnam", "February 20", "2027-02-20", "Da Lat Superfights", "Jiu-Jitsu Ocean Club, Lâm Đồng", "/da-lat-superfights/", True),
 ("vietnam", "February 27", "2027-02-27", "Street Jiu Jitsu Saigon", "Ho Chi Minh City. Venue to come", "/grappling-events/street-jiu-jitsu/", True),
 ("thailand", "March 13", "2027-03-13", "Grappling Industries Bangkok", "Bangkok", THL, False),
 ("malaysia", "March 20", "2027-03-20", "Junior Jiu Jitsu Festival", "Cyberjaya. For kids", MYL, False),
 ("malaysia", "May 15", "2027-05-15", "ASJJF Malaysia Open, gi and no-gi", "EkoCheras Mall, Kuala Lumpur", AS, False),
 ("malaysia", "May 29", "2027-05-29", "CombatChamps", "Cyberjaya", MYL, False),
 ("thailand", "May 29 and 30", "2027-05-30", "AFG Open International", "Bangkok", THL, False),
 ("malaysia", "August 8", "2027-08-08", "Grappling Industries Kuala Lumpur", "Kuala Lumpur", MYL, False),
 ("malaysia", "November 13", "2027-11-13", "ASJJF Malaysia International Open, gi and no-gi", "EkoCheras Mall, Kuala Lumpur", AS, False),
 ("malaysia", "November 14", "2027-11-14", "ADCC Malaysia Championship", "EkoCheras Mall, Kuala Lumpur", AD, False),
]
HUB_QA = [
 ("Where can I compete in grappling in Southeast Asia?", "Vietnam, Cambodia, Thailand and Malaysia all have regular events. Malaysia has the fullest calendar for 2027, with ADCC, ASJJF and Grappling Industries in Kuala Lumpur."),
 ("What is the next grappling event in Vietnam?", "Da Lat Superfights on February 20, 2027, in Lâm Đồng. Street Jiu Jitsu follows in Ho Chi Minh City a week later, on February 27."),
 ("Which grappling events in Southeast Asia does Zac Crush run?", "Saigon Superfights, the Vietnam Grappling Invitational, Phnom Penh Superfights and Da Lat Superfights. The other events on these pages belong to other people."),
 ("Can a promoter get a grappling event listed on zaccrush.com?", "Yes. Send Zac the name, the date, the city and a link on WhatsApp. It costs nothing."),
]
COUNTRIES = [
 dict(key="vietnam", name="Vietnam", pic="vn-hoian-ring", card="Superfights, Street Jiu Jitsu and a national federation.",
  title="BJJ Tournaments in Vietnam 2027: Gi, No-Gi and Grappling",
  desc="Who puts on grappling in Vietnam and when: Da Lat Superfights, Street Jiu Jitsu Saigon, Saigon Superfights, the national championships, with dates and match videos.",
  h1="BJJ and grappling events in Vietnam", lede="When I got here there were plenty of grapplers and very few places to compete. So a few of us started building them. This is who’s doing it now.",
  rows=[("Saigon Superfights", "Mine. Five cards between May 2024 and November 2025, first at Dragon MMA, then in the ring at RAM Muay Thai. [Every card and result](/saigon-superfights/)"),
        ("Da Lat Superfights", "Mine too, and the next one: February 20, 2027, up in the hills at Jiu-Jitsu Ocean Club. Any belt, or no belt. [Sign up](/da-lat-superfights/#join)"),
        ("Street Jiu Jitsu Saigon", "From Korea, hosted by Alex Jung and Team Shark. The first Saigon Open was in December 2023. [Who’s behind it, and six matches](/grappling-events/street-jiu-jitsu/)"),
        ("Vietnam Grappling Invitational", "One night in a bamboo ring at BJJ Hoi An, June 22, 2025. [What happened](/vietnam-grappling-invitational/)"),
        ("C88 Jiu-Jitsu Championship", "I competed at it in 2023, and it’s where I got my first job as an MC. The gym behind it is now called [Jiboia](/gyms/vietnam/jiboia-martial-arts/)."),
        ("NoGi Beach Battle", "ELAB Sport put the mats on the sand in Vũng Tàu, and I got to wrestle Hiep Nguyen with the sea behind us."),
        ("The national championships", "Run with the Vietnam Jujitsu Federation, where Nguyễn Mạnh Hùng is vice-president and general secretary. In April 2026 more than 300 coaches and athletes came to Thái Nguyên for the club championship. In December more than 200 met in Đồng Nai.")],
  watch_h="Watch before you sign up", watch_p="One from each kind of night.",
  qa=[("Where can I compete in grappling in Vietnam in 2027?", "At Da Lat Superfights in Lâm Đồng on February 20 and Street Jiu Jitsu in Ho Chi Minh City on February 27. More dates go on this page as they’re announced."),
      ("Can foreigners enter grappling events in Vietnam?", "Yes. Da Lat Superfights is open to anyone, Saigon Superfights has always mixed local and foreign grapplers, and the first Street Jiu Jitsu Saigon Open had its own registration deadline for athletes coming from abroad."),
      ("Who runs jiu-jitsu’s national championships in Vietnam?", "The Vietnam Sports Authority and the Vietnam Jujitsu Federation, together with a host province.")],
  src=[("The 2026 national championship opens in Đồng Nai (Báo Đồng Nai, in Vietnamese)", "https://baodongnai.com.vn/hon-200-van-dong-vien-tranh-tai-tai-giai-vo-dich-van-dong-vien-xuat-sac-jujitsu-quoc-gia-nam-2026-245029.html"),
       ("The 2026 club championship at Núi Cốc Lake (Công An Đà Nẵng, in Vietnamese)", "https://cadn.com.vn/khai-mac-giai-vo-dich-cac-clb-jujitsu-quoc-gia-nam-2026-post339466.html"),
       ("The first Street Jiu-Jitsu Saigon Open (Street Jiu-Jitsu)", "https://www.street-jiujitsu.com/%EB%B3%B5%EC%A0%9C-%EC%8A%A4%ED%8A%B8%EB%A6%BF41-%EC%84%9C%EC%9A%B8-%EC%98%A4%ED%94%88-1")],
  more=[("/vietnam/", "My years in Vietnam"), ("/gyms/vietnam/", "Where to train in Vietnam")]),
 dict(key="cambodia", name="Cambodia", pic="kiri-rooftop", card="A record 230 entries at the last nationals.",
  title="BJJ Tournaments in Cambodia 2027: Nationals and Superfights",
  desc="Grappling and jiu-jitsu events in Cambodia: the national championships in early February 2027, Kiri Super Fights, Phnom Penh Superfights, and the people who run them.",
  h1="BJJ and grappling events in Cambodia", lede="In Phnom Penh, a lot of it leads back to one rooftop. Jasper Paas runs the nationals and Kiri Super Fights, and he coaches the national team in between.",
  rows=[("National Championships", "Put on by the Ju-Jitsu Federation of Cambodia and run by [Jasper Paas](/interviews/jasper-paas/). The fourth one, on March 7 and 8, 2026, drew 230 entries, up from 160. The next is in early February 2027."),
        ("Kiri Super Fights", "Jasper’s own fight night, for grapplers. The sixth edition was on December 11, 2026. My man Bam Bam had his first official match there, against Meng of Mekong Grappling Club. Meng got the armbar. [More on Kiri](/gyms/cambodia/kiri-jiu-jitsu/)"),
        ("Phnom Penh Superfights", "Mine. I took what we’d built in Saigon and brought it to Cambodia. [What I’ve built here](/cambodia/)"),
        ("The 2023 SEA Games", "Jiu-jitsu in Phnom Penh, May 4 to 7, 2023. Cambodia finished with three golds. Jessa Khan won one of them in no-gi, at 52 kg.")],
  watch_h="Go up to the roof", watch_p="Kiri, where a good part of this gets organized.",
  qa=[("When are Cambodia’s jiu-jitsu nationals in 2027?", "In early February 2027. The exact dates and the venue haven’t been announced yet."),
      ("What is Kiri Super Fights?", "A grappling fight night in Phnom Penh, run by Jasper Paas of Kiri Jiu Jitsu. The sixth edition was on December 11, 2026."),
      ("Who runs jiu-jitsu in Cambodia?", "The Ju-Jitsu Federation of Cambodia. Jasper Paas, who founded Kiri Jiu Jitsu, is its vice-president and coaches the national team.")],
  src=[("Record entries for the 4th National Championship (Khmer Times)", "https://www.khmertimeskh.com/501855205/record-entries-give-a-fillip-to-upcoming-ju-jitsu-championship/"),
       ("4th Ju-Jitsu National Championship, March 7 and 8, 2026 (SportsBracket)", "https://sportsbracket.org/events/4th-ju-jitsu-national-championship-cambodia"),
       ("The Fight Road Between Saigon and Phnom Penh (FightBook MMA)", "https://www.fightbookmma.com/cambodia-vietnam-mma-fight-road/"),
       ("Jujitsu at the 2023 SEA Games (Wikipedia)", "https://en.wikipedia.org/wiki/Jujitsu_at_the_2023_SEA_Games")],
  more=[("/cambodia/", "What I do in Cambodia"), ("/gyms/cambodia/", "Where to train in Cambodia")]),
 dict(key="thailand", name="Thailand", pic="th-corner", card="ADCC in a mall, then ADCC in a nightclub.",
  title="BJJ Tournaments in Thailand 2027: ADCC, Bangkok, Phuket",
  desc="Grappling and jiu-jitsu events in Thailand: ADCC Thailand, Grappling Industries Bangkok, AFG Open and the Siam Cup, with 2027 dates and Zac Crush’s matches in Phuket.",
  h1="BJJ and grappling events in Thailand", lede="I’ve competed here in a shopping mall and in a nightclub on Bangla Road. Thailand takes the show part seriously.",
  rows=[("ADCC Thailand", "Three of my events in 2024 were theirs: the Phuket Open in March, the Asian Open in Bangkok on August 24, and the Superfights at Illuzion in Phuket a week later, on UFC Fight Pass. [How those went](/thailand/)"),
        ("Grappling Industries Bangkok", "Gi, no-gi and kids’ divisions, on March 13, 2027."),
        ("AFG Open International", "Two days in Bangkok, May 29 and 30, 2027. The organizer is listed as Thee Planet Co., Ltd."),
        ("Siam Cup", "A Bangkok tournament in the gi and without it. The 2026 one was set for December 19."),
        ("Copa de Bangkok", "This grew out of the BJJ Thailand Open in 2008. Bangkok Fight Lab, under Morgan Perkins, took over in 2016. Covid stopped it in 2020, and I haven’t found a new date.")],
  watch_h="My Thailand, win and loss", watch_p="Both matches from Illuzion, then two podcasts about ADCC Thailand.",
  qa=[("Where can I compete in jiu-jitsu in Thailand in 2027?", "In Bangkok, at Grappling Industries on March 13 and the AFG Open International on May 29 and 30. ADCC Thailand’s 2027 dates hadn’t turned up when this page was checked on December 27, 2026."),
      ("Has Zac Crush competed at ADCC Thailand?", "Yes, at three events in 2024. He won gold at 76 kg in the Phuket Open’s intermediate division, first place in the masters pro absolute at the Asian Open, and split two matches at the Superfights."),
      ("What is Copa de Bangkok?", "A Brazilian jiu-jitsu tournament that grew out of the BJJ Thailand Open in 2008 and was run by Bangkok Fight Lab from 2016. It stopped in 2020 because of Covid-19.")],
  src=[("Tournaments in Thailand (Jiu Jitsu Blog)", THL), ("ADCC Thailand Phuket Open 2024, results (ADCC)", "https://adcombat.com/adcc-events/adcc-thailand-phuket-open-2024/"), ("ADCC Asian Open Thailand 2024, results (ADCC)", "https://adcombat.com/adcc-events/adcc-asian-open-thailand-2024/"),
       ("ADCC Thailand Superfights 2024, results (ADCC)", "https://adcombat.com/adcc-events/adcc-thailand-superfights-2024/"), ("Siam Cup, December 19, 2026 (BJJ Comp Finder)", "https://www.bjjcompfinder.com/tournament/2026-07-25-siam-cup"), ("Copa de Bangkok (Wikipedia)", "https://en.wikipedia.org/wiki/COPA_de_Bangkok")],
  more=[("/thailand/", "My trips to Thailand"), ("/articles/adcc-rules/", "ADCC’s rules, explained")]),
 dict(key="malaysia", name="Malaysia", pic="my-podium", card="They put the mats in the mall. I love it.",
  title="BJJ Tournaments in Malaysia 2027: ADCC, ASJJF, Kuala Lumpur",
  desc="Grappling and jiu-jitsu tournaments in Malaysia with 2027 dates: ADCC Malaysia, ASJJF, Grappling Industries and more, plus Zac Crush’s matches in Kuala Lumpur.",
  h1="BJJ and grappling events in Malaysia", lede="Kuala Lumpur is where I’d send you for a full calendar. There’s a good chance you’ll wrestle in a shopping mall.",
  rows=[("ADCC Malaysia", "The first one was at Tropicana Gardens Mall on June 2, 2024. I won gold in the 76 kg masters. The next is on November 14, 2027, at EkoCheras Mall. [Divisions and sign-up](" + AD + ")"),
        ("ASJJF Malaysia", "Gi and no-gi, mostly at EkoCheras Mall. I was at their first Malaysia International Open in November 2023. In 2027 they’re back on May 15 and November 13. [ASJJF’s calendar](" + AS + ")"),
        ("Grappling Industries", "Kuala Lumpur was their first event in Southeast Asia, in February 2025. Two are listed for 2027, on January 9 and August 8."),
        ("International Copa Combat", "Two events in Cyberjaya in 2027: the Junior Jiu Jitsu Festival on March 20 and CombatChamps on May 29."),
        ("SBG Borneo", "Not a promotion, but the gym in Kuching that keeps bringing people to all of these. We ended up wrestling in a mall in Kuching too. [Three days in Borneo](/malaysia/#sbg-borneo)")],
  watch_h="What it looks like", watch_p="Three of mine, all in Kuala Lumpur.",
  qa=[("When is ADCC Malaysia 2027?", "Sunday, November 14, 2027, at EkoCheras Mall in Kuala Lumpur. ADCC lists November 8 as the last day to register."),
      ("Where can I compete in jiu-jitsu in Kuala Lumpur in 2027?", "Grappling Industries on January 9 and August 8, ASJJF on May 15 and November 13, and ADCC Malaysia on November 14."),
      ("Did Zac Crush win at ADCC Malaysia?", "Yes. He won gold in the 76 kg masters division at the first ADCC Malaysia, on June 2, 2024.")],
  src=[("ADCC Malaysia Championship 2027 (ADCC)", AD), ("Upcoming events (ASJJF)", AS), ("Tournaments in Malaysia (Jiu Jitsu Blog)", MYL), ("ADCC Malaysia Open 2024 (Smoothcomp)", "https://smoothcomp.com/en/event/15852")],
  more=[("/malaysia/", "My weekends in Malaysia"), ("/gyms/malaysia/", "Where to train in Malaysia")]),
]
# ---------- Street Jiu Jitsu ----------
# From their own channel, which is called STREET VIETNAM CHANNEL. Titles, teams and upload times were read from it on CHECKED. Every one of these six is an adult or masters match. Results aren't given: nobody has confirmed them.
FIGHTS = [
 ("VvF_l10zoZg", "Pato vs Jang Byungil", "Arkain Grappling against Exo Gym. No-gi, featherweight.", 335, "2023-12-20T02:36:05+00:00"),
 ("k8-cY7Zb8mc", "Jovidon vs Ji Sangwon", "Team Shark against Paraestra Ochang. No-gi, medium heavy.", 403, "2023-12-20T02:36:08+00:00"),
 ("WNdsNCb1fmw", "Đoàn Anh Tú vs Jang Joonhyuk", "ELAB against Mokpo Jiujitsu. Roosterweight.", 461, "2023-12-20T02:36:11+00:00"),
 ("jPfef_LKsiM", "Felipe Thanos vs Jeong Jihong", "Jiboia against Team Roots. Black belts, eleven minutes.", 658, "2023-12-20T02:36:16+00:00"),
 ("Fis6_0J35Cw", "Hisanori Kotani vs Kim Sungbae", "Overlimit Vietnam against Team Roots. Masters black belts.", 397, "2023-12-20T02:36:13+00:00"),
 ("ktEDIXco2HQ", "Denis Gurinenko vs Min Hyeonki", "Gracie Barra Nha Trang against Team Roots. The big men.", 432, "2023-12-20T02:42:17+00:00"),
]
ACCOUNTS = [("Street Vietnam on YouTube", "https://www.youtube.com/@Jiu-JitsuStreet"), ("Street Korea on YouTube", "https://www.youtube.com/channel/UCTS2QHwNcjkVgJZXTZfHGfA"), ("Instagram", "https://www.instagram.com/street_jiujitsu/"),
            ("Facebook", "https://www.facebook.com/Street-Jiu-Jitsu-Championship-104851831405838"), ("street-jiujitsu.com", "https://www.street-jiujitsu.com/")]
STREET_QA = [
 ("When is Street Jiu Jitsu in Saigon?", "Saturday, February 27, 2027, in Ho Chi Minh City. The venue hasn’t been announced yet."),
 ("Who runs Street Jiu Jitsu?", "Mun Bongjin (문봉진) heads Street Jiu-Jitsu in South Korea. Alex Jung and Team Shark are hosting the Saigon event in February 2027."),
 ("Has Street Jiu Jitsu been to Vietnam before?", "Yes. The first Street Jiu-Jitsu International Saigon Open was on December 2, 2023, at the District 7 Sport Complex in Ho Chi Minh City."),
 ("What are Street Jiu Jitsu’s rules?", "IBJJF rules, with one of their own: a tied match goes to overtime with no clock, and the first person to score wins."),
 ("Will Zac Crush be at Street Jiu Jitsu Saigon?", "Yes, with the Jungle Grind team. Come and say hello, and bring your story."),
]
STREET_SRC = [("Schedule and rules (Street Jiu-Jitsu, in Korean)", "https://www.street-jiujitsu.com/"),
 ("The first International Saigon Open, December 2, 2023 (Street Jiu-Jitsu)", "https://www.street-jiujitsu.com/%EB%B3%B5%EC%A0%9C-%EC%8A%A4%ED%8A%B8%EB%A6%BF41-%EC%84%9C%EC%9A%B8-%EC%98%A4%ED%94%88-1"),
 ("Street Jiu-Jitsu plans more than 30 tournaments in a year (SportsNJoy, in Korean)", "https://www.sportsnjoy.kr/news/articleView.html?idxno=70"),
 ("Mun Bongjin named as Street’s head (Changwon Convention Center, in Korean)", "https://www.ceco.co.kr/bbx/board.php?bx_table=01_01&wr_id=12695")]
