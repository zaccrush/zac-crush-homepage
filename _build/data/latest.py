"""The "Latest interview" section on the homepage. To change it: new words, photos and video here, then build.

VIDEO: `id` for a YouTube video, or `src` (and `captions`) for our own file in assets/video/. If the interview goes up on YouTube later,
swap `src` for `id` and the section plays it from there. `up` is the day it went online, `date` the day it was filmed.
PHOTO: add it to the site's photos first (data/images.json), then name it in `pic`. `thumb` is the still search engines show.
LESSON: the second video beside it. Set it to None if there isn't one.
"""
LATEST = dict(
    guest="Chris Kennedy", place="Phnom Penh", date="2026-11-14", up="2026-12-22", secs=580, pic="chris",
    src="/assets/video/chris-kennedy.mp4", captions="/assets/video/chris-kennedy.vtt", thumb="/assets/video/chris-kennedy.jpg",
    title="Chris Kennedy on teaching jiu-jitsu in Cambodia, with Zac Crush",
    quote="People love to wrestle, love to grapple.",
    line="Chris has wrestled and grappled for 25 years and coached for 15. I asked him how he teaches.",
    words=["Chris has 25 years on the mat and 15 as a coach. I brought my team down from Ratanakiri to train with him at The Kick Center in Phnom Penh, then sat down with him to ask how he does it.",
           "He keeps the basics simple, then tells everyone to go and experiment. He says that’s how he learned most of his own game."],
    desc="Zac Crush sits down with grappling and wrestling coach Chris Kennedy on the mat in Phnom Penh, Cambodia: 25 years of grappling, wrestling in New Jersey and Utah, how he teaches beginners, and what Cambodian grappling needs next.")
LESSON = dict(
    guest="Chris Kennedy", date="2026-11-14", up="2026-12-22", secs=363, pic="chris-lesson",
    src="/assets/video/chris-kennedy-teaching.mp4", captions=None, thumb="/assets/video/chris-kennedy-teaching.jpg",
    title="Chris Kennedy teaches Zac Crush: two moves for every position",
    head="First, he coached me.",
    words=["We rolled, and he kept stopping to make me better. His rule: have two moves for every position, because the first one almost never works."],
    desc="Before their interview, coach Chris Kennedy rolls with Zac Crush in Phnom Penh, Cambodia, and stops to teach: turning wrestling into submissions, and having two moves ready for every position.")
