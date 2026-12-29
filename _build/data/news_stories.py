"""The news stories that have a page of their own, at /news/KEY/ (Zac, Dec 29, 2026: "Add this video to news and write and article"). Built by newsstory.py.
  key    the same key as the story in news.py, which holds its headline, date, tag and photo    title, desc   for Google
  short  what happened, in one or two sentences                                                  cap           the line under the photo
  film   a film from films_list.py that plays in the page, or None                                body, src     as in articles.py
Most news needs no page: only a story Zac asks for. First person only for what he has said or done.
"""
STORIES = [
    dict(key="zac-returns-to-ratanakiri", title="Zac Returns to Ratanakiri After Bam Bam’s First MMA Fight",
         desc="The day after Bam Bam’s first professional MMA fight, Zac Crush took the night bus back to Ratanakiri, Cambodia, where the story began two months earlier.",
         short="On December 29, 2026, the day after Bam Bam’s first professional MMA fight, I took the night bus back to Ratanakiri.",
         cap="With two of the team at The Jungle Grind in Banlung, Ratanakiri", film="farmer-to-fighter",   # until its own video is made and Zac has seen it (Dec 29, 2026)
         body=[
             "Bam Bam lost. Varantak Chanreach won the decision at Road to Vortex in Phnom Penh, after three rounds at 53 kg. Bam Bam went home with Takedown of the Night.",
             ("h", "Where it started"),
             "I met Bam Bam on a coconut farm on the Sesan River in Ratanakiri. He is Tampuon, and he had never trained a day. I offered him a deal: we swim to that island, we wrestle, and if you have what it takes, you can become a fighter.",
             "He said “Deal”, and we jumped in. That was two months before the fight.",
             ("h", "The first loss"),
             "On December 11 he had his first grappling match, in Phnom Penh. Meng of Mekong Grappling Club slammed him and finished with an armbar. Bam Bam took the night bus home and we went back to work.",
             "A week later he won a fight on an island in the Sesan. Then he swam across Yeak Laom lake and back. When we started he struggled to swim 300 meters.",
             ("h", "After the decision"),
             ("quote", "Now, he lost the fight officially. But he did great. I’m very proud of him. I’m proud of our team.", "What I said on camera after the fight"),
             "I’m grateful to Hun ChanReach, who runs Road to Vortex. He gave Bam Bam the chance and treated our team well.",
             ("h", "Back at the gym"),
             "The Jungle Grind, my gym, is in Banlung, the capital of Ratanakiri. Cambodians from the area train there for free, and [visitors are welcome](/the-jungle-grind/).",
         ],
         src=[("The full fight and the result", "/road-to-vortex/#full-fight"), ("How we trained for two months", "/articles/how-long-to-train-before-first-mma-fight/")]),
]
