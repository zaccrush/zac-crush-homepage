"""Crush News Now: the stories on /news/ and the one under the opening film on the homepage (Zac, Dec 29, 2026: "Make its own page, and it should update ... at least once a week").

To add a story: a new block at the TOP of NEWS, then build. The first one is the lead story here and on the homepage; the rest move down by themselves.
  key     a short name for its address, /news/#key; never change it later      tag    what kind of news, two or three words
  date    the day it happened                                                  tick   the headline in a few words, for the moving strip
  head    the headline: who did what                                           facts  up to four (label, answer), for results only
  text    one or two short sentences                                           pic    a name from images.json; pos moves the crop to the faces
  film    a film from films_list.py: it plays in the lead story instead of the photo, and on the homepage it stands in for the facts
  front   True keeps a story on the homepage and at the top of /news/ while newer ones go under it. Without one, it is the newest
  homepos where the faces are in the wide crop on the homepage
  home    a shorter headline for the homepage, where the story is only the logo, the film or photo, this line and one button
  links   the first one is the main button and the photo's link: where the whole story is, or the source

Only what really happened, and only with a page, a video or an outside report to link to. No filler: a week with nothing new gets no new story. A result: the official one comes first.
Names of competitors under 18 stay out, and so does anything Zac hasn't made public. Whoever is quoted said it on a recording.
"""
NEWS = [
    dict(key="zac-returns-to-ratanakiri", tag="Ratanakiri", date="2026-12-29", tick="Zac returns to Ratanakiri after Bam Bam’s fight",
         head="Zac Returns to Ratanakiri Following a Tragic Story of Bam Bam", text="Bam Bam lost the decision in his first professional MMA fight. The day after, I took the night bus back to where it started.",
         pic="jg-team", pos="50% 34%", links=[("/news/zac-returns-to-ratanakiri/", "Read the story"), ("/road-to-vortex/#full-fight", "Watch the full fight")]),
    dict(key="road-to-vortex-results", tag="Road to Vortex results", date="2026-12-28", tick="Bam Bam loses the decision at Road to Vortex and wins Takedown of the Night",
         head="Bam Bam goes three rounds, loses the decision and wins Takedown of the Night",
         facts=[("Winner", "Varantak Chanreach"), ("How", "Decision, three rounds"), ("Weight", "53 kg"), ("Takedown of the Night", "Bam Bam")],
         text="It was his first professional MMA fight. Thank you to Hun ChanReach, the promoter, who let Bam Bam in and treated our team well.",
         pic="vx-faceoff", pos="62% 84%", homepos="50% 60%", film="coconut-farmer-to-fighter", front=True,
         home="Bam Bam loses the decision and wins Takedown of the Night",
         links=[("/road-to-vortex/#full-fight", "Watch the full fight"), ("/road-to-vortex/#result", "How it went")]),
    dict(key="play-bam-bam", tag="New on the site", date="2026-12-27", tick="Bam Bam’s story is now a game",
         head="You can play Bam Bam’s story", text="Eight chapters, from the coconut trees to the cage door. Mine has five. Both run in your browser.",
         pic="play-bam", pos="50% 30%", links=[("/play/", "Play it")]),
    dict(key="ocean-club-bao-loc", tag="Vietnam", date="2026-12-26", tick="Ocean Club and Bảo Lộc Sport Club share a mat in Lâm Đồng",
         head="Ocean Club and Bảo Lộc Sport Club share a mat", text="Wrestling, jiu-jitsu and boxing in the hills of Lâm Đồng, then an open mat for everybody. Six matches and four films are up.",
         pic="oc-meet-intro", pos="50% 40%", links=[("/gyms/vietnam/ocean-club/", "Watch the day")]),
    dict(key="mirko-horn", tag="Interview", date="2026-12-25", tick="Mirko Horn talks pool jitsu on Christmas Day",
         head="Mirko Horn on pool jitsu and a Christmas on the mat", text="We wrestled with the whole class at Ocean Club on Christmas Day. Then I asked my best friend how it went.",
         pic="iv-mirko", pos="50% 14%", links=[("/interviews/mirko-horn/", "Watch the interview")]),
    dict(key="fightbook-seven", tag="Press", date="2026-12-23", tick="FightBook MMA publishes seven stories from Cambodia and Vietnam",
         head="FightBook MMA publishes seven stories in one day", text="The free gym in Banlung, Bam Bam, BAM Media, Hun ChanReach, the Vortex card and how I got here. All by Roberto Villa.",
         pic="jg-team", pos="50% 34%", links=[("/fightbook-mma/", "Read them")]),
    dict(key="chris-kennedy", tag="Interview", date="2026-12-22", tick="Chris Kennedy on 25 years of grappling",
         head="Chris Kennedy on 25 years of grappling", text="He coaches at The Kick Center in Phnom Penh. He also stopped our roll to teach me, and that’s on film too.",
         pic="chris", pos="50% 16%", links=[("/interviews/chris-kennedy/", "Watch the interview")]),
    dict(key="kiri-super-fights-6", tag="Kiri Super Fights", date="2026-12-11", tick="Meng of Mekong Grappling Club armbars Bam Bam at Kiri Super Fights",
         head="Meng armbars Bam Bam in Bam Bam’s first official match", text="It was at the sixth Kiri Super Fights in Phnom Penh. Meng trains at Mekong Grappling Club. Seventeen days later Bam Bam fought MMA.",
         pic="cc-bam", pos="50% 26%", links=[("/gyms/cambodia/mekong-grappling-club/", "Meet Meng’s gym"), ("/gyms/cambodia/kiri-jiu-jitsu/", "Kiri Jiu Jitsu")]),
]
