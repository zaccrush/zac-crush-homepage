"""The short films on /films/, newest first. To add one: put its files in assets/video/ (KEY.mp4 under 100 MB, KEY.vtt, KEY.jpg), its poster in images.json, and a block here. Then build and look.

Real recordings only, and every line in a film is one somebody really said. swears=True puts "Strong language" next to the length.
"""
FILMS = [
 dict(key="5000-years", name="5,000 Years", date="2026-12-25", secs=361, pic="film-5000-years", swears=True, place="Saigon",
      line="In April 2024 I set out to run the first Saigon Superfights. Almost nobody had signed up. I was also in the main event, in a gi, with a belt I had just bought.",
      desc="A short film by Zac Crush about the first Saigon Superfights, May 4, 2024 at Dragon MMA in Saigon: twenty days of planning, a black belt matched with a blue belt, and a main event in which the promoter sat down on purpose in front of a black belt. Every line comes from the real recordings.",
      head=["Twenty days to plan it.", "Ten points to nothing."],
      story=["We called it the first Saigon Superfights in Vietnam’s 5,000-year history. That part was true. Nine days before, the word on the street was that no one was doing it.",
             "Then more than a hundred people walked in. A blue belt went the distance with a black belt. Rob Degle refereed, and got compared to a Nintendo character. And I sat down on purpose in front of Cory Ou, who is also a black belt.",
             "We finished on time. I forgot to give out the medals."],
      facts=[("Filmed", "Saigon, April and May 2024"), ("Where", "Dragon MMA, Phú Nhuận"), ("Main event", "Cory Ou 10, Zac Crush 0"), ("Champion", "Trần Triệu Vĩ, 66 kg"), ("With", "Rob Degle, Cory Ou, Sighmaan, Vince and Adam Oscienny"), ("Photos", "cgto")],
      links=[("/saigon-superfights/i/", "All the results from that day"), ("/saigon-superfights/", "Every Saigon Superfights")]),
 dict(key="one-take", name="One Take", date="2026-12-25", secs=177, pic="film-one-take", swears=True, place="Saigon",
      line="On April 4, 2024, I sat down with my co-host Adam to record a one-minute video about our podcast. It took us twenty days.",
      desc="A short film by Zac Crush. On April 4, 2024, he and his co-host Adam sit down in Saigon to record a one-minute video about their podcast. It goes badly. Every line comes from the real tapes.",
      head=["27 minutes of tape.", "27 seconds of video."],
      story=["Every podcast needs a short video that says what it is. A minute, two at most. I had a microphone, a chair, and Adam off camera reading me the questions.",
             "I started with a speech about community. It ran for a while. Then I tried again, and again, and at some point I stopped knowing what to do with my hands.",
             "Twenty days later we had the finished video. Since then I’ve interviewed fighters all over Southeast Asia. I like to think it’s going better."],
      facts=[("Filmed", "Saigon, from 2024"), ("The plan", "One minute"), ("The second attempt", "27 minutes"), ("The finished video", "27 seconds"), ("On screen", "Zac Crush"), ("Off screen", "Adam, asking the questions")]),
]
