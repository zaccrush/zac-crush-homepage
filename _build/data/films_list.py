"""The short films on /films/, newest first. To add one: put its files in assets/video/ (KEY.mp4 under 100 MB, KEY.vtt, KEY.jpg), its poster in images.json, and a block here. Then build and look.

Real recordings only, and every line in a film is one somebody really said. swears=True puts "Strong language" next to the length.
"""
FILMS = [
 dict(key="one-take", name="One Take", date="2026-12-25", secs=177, pic="film-one-take", swears=True, place="Saigon",
      line="On April 4, 2024, I sat down with my co-host Adam to record a one-minute video about our podcast. It took us twenty days.",
      desc="A short film by Zac Crush. On April 4, 2024, he and his co-host Adam sit down in Saigon to record a one-minute video about their podcast. It goes badly. Every line comes from the real tapes.",
      head=["27 minutes of tape.", "27 seconds of video."],
      story=["Every podcast needs a short video that says what it is. A minute, two at most. I had a microphone, a chair, and Adam off camera reading me the questions.",
             "I started with a speech about community. It ran for a while. Then I tried again, and again, and at some point I stopped knowing what to do with my hands.",
             "Twenty days later we had the finished video. Since then I’ve interviewed fighters all over Southeast Asia. I like to think it’s going better."],
      facts=[("Filmed", "Saigon, from 2024"), ("The plan", "One minute"), ("The second attempt", "27 minutes"), ("The finished video", "27 seconds"), ("On screen", "Zac Crush"), ("Off screen", "Adam, asking the questions")]),
]
