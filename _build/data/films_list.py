"""The short films on /films/, newest first. To add one: put its files in assets/video/ (KEY.mp4 under 100 MB, KEY.vtt, KEY.jpg), its poster in images.json, and a block here. A film with a cut for phones held upright has tall=True, KEY-tall.mp4 and a second poster named PIC-tall. Then build and look.

Real recordings only, and every line in a film is one somebody really said. swears=True puts "Strong language" next to the length.
"""
FILMS = [
 dict(key="the-coach", name="The Coach", date="2026-12-26", secs=116, pic="film-the-coach", tall=True, place="Kuching", genre=["Documentary"],
      line="At the end of a seminar I line the whole class up. Every one of them has to take me down and submit me. It’s the only way I know they’ve got it.",
      desc="A short film by Zac Crush about how he coaches. At the end of a seminar at SBG Borneo in Kuching, Malaysia, he lines up the class, and every student has to take him down and submit him. Told in his own words.",
      head=["I have to feel it.", "Then I know."],
      story=["I teach a few simple things that work on the mat, in the ring and on the street. I don’t sit and talk much. I don’t know a lot of jiu-jitsu, and I say so.",
             "What I do is check. Watching isn’t enough, so at SBG Borneo in Kuching I lined up the room, and one after another they took me down and choked me.",
             "Coach Doreen almost had it the first time. Almost isn’t it, so I didn’t give it to her. She came back and did it right, and the whole gym chanted her name."],
      facts=[("Filmed", "Kuching, November 2024, and Saigon"), ("Where", "SBG Borneo"), ("With", "Coach Doreen, Coach Eric and the students of SBG Borneo"), ("Voices", "Zac Crush and the gym’s own commentator")],
      links=[("/malaysia/", "The weekend at SBG Borneo")]),
 dict(key="5000-years", name="5,000 Years", date="2026-12-25", secs=314, pic="film-5000-years", swears=True, place="Saigon",
      line="In April 2024 I set out to run the first Saigon Superfights. Almost nobody had signed up. I was also in the main event, in a gi, with a belt I had just bought.",
      desc="A short film by Zac Crush about the first Saigon Superfights, May 4, 2024 at Dragon MMA in Saigon: two people had signed up, then a full gym walked in, and the promoter fought a black belt in the main event. It ends with the four events that followed. Every line comes from the real recordings.",
      head=["Two people signed up.", "The whole city came."],
      story=["We called it the first Saigon Superfights in Vietnam’s 5,000-year history. That part was true. Nine days before, the word on the street was that no one was doing it.",
             "Then Sighmaan stood up from the commentary table, looked behind him, and the gym was full. Everyone he had ever trained with or learned from was sitting there.",
             "I fought Cory Ou in the main event. He’s a black belt and I had just bought my belt. I had one goal, which was not to get submitted. We’ve done four more since."],
      facts=[("Filmed", "Saigon, April and May 2024"), ("Where", "Dragon MMA, Phú Nhuận"), ("Main event", "Cory Ou 10, Zac Crush 0"), ("Champion", "Trần Triệu Vĩ, 66 kg"), ("With", "Cory Ou, Sighmaan, Vince, Rob Degle and Adam Oscienny"), ("Photos", "cgto and PD"), ("Piano", "Salamander Grand Piano by Alexander Holm, CC BY 3.0")],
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
