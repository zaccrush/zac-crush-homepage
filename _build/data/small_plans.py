"""The films on /small-plans/, strongest first. secs: the length. tall: an upright film. wh: its size, if it isn't 9 by 16. Each moment of footage is used in one film only, so note what was used."""
FILMS = [
    dict(key="fn-traffic", name="Bad Traffic", secs=89, where="Vietnam, Malaysia and Cambodia", tall=True, wh=(1080, 1350), swears=True,
         line="The plan: avoid the traffic. Every line is real. The story is completely made up.",
         alt="Alexander Liu scratches his head and laughs while Zac Crush holds the microphone"),
         # used: Zac Interviews: Alexander Liu (187-190, 199-204, 218-221), GMA 05 clip 23 (49-60), Anna and Sam (130-134), Pickleball Dave (5-15), Team Shark open mat (46-50), Bao (108-116),
         # Chris Kennedy the lesson (208-210), GMA 05 clip 5 (123-129), Hun Chanreach (196-200, 278-281), Sava (44-52), Hoai (342-347), Fight Stories Ep. 2 (1775-1778, 1811-1814), Dave Leduc 1 (257-259), Walt Power (101-105, 252-254)
    dict(key="fn-the-lake", name="The Lake", secs=153, where="Ratanakiri, Cambodia", tall=True,
         line="The plan: walk to a lake. Then I blew out a flip-flop, and it became a survival story.",
         alt="Zac Crush sits on the jungle floor and holds up a broken flip-flop"),
         # used: Raw Clips/1 IMG_1501, 1502, 1506, 1507, 1508, 1511, 1515, 1516, 1516 2, 1519, 1522 (0-5s), 1524, 1601, 1602, 1607 (29-37, 313-318, 367-370), 1703 (10-15)
    dict(key="fn-the-main-event", name="The Main Event", secs=113, where="KF Arena, Phnom Penh", tall=True,
         line="The plan: cover a fight night. Then I met the chicken sandwich.",
         alt="Zac Crush stands barefoot in the ring at KF Arena and interviews a chef about a chicken sandwich"),
         # used: KF Arena/IMG_0560 (3-31, 45-54), IMG_0593 (0-17, 24-32, 52-70), fight 2 (26-30, 35-38, 63-68), fight 4 (48-51)
    dict(key="fn-every-day", name="Every Day", secs=145, where="Saigon, Vietnam",
         line="The plan: pass guard. A friend describes how that has been going.",
         alt="A friend throws his arm in the air on a couch while Zac Crush holds his head"),
         # used: podcast f9dc3687 (4280-4515), Vung Tau 2024 (39-42), Las Vegas 2022 (87-93), RAM vs Michael Cox 2025 (371-382), Broadcast clip 4 (2-7)
    dict(key="fn-field-guide", name="Field Guide", secs=55, where="Ratanakiri, Cambodia", tall=True,
         line="The plan: live off the land. It takes three steps and a scooter.",
         alt="Zac Crush talks to the camera in the forest while Bam Bam looks up at the sun"),
         # used: Raw Clips/5 IMG_3472 (3-12), IMG_3479 (5-17), IMG_3436 (all), Raw Clips/7 IMG_4139 (13-22)
         # taken off Dec 31, 2026: "The Headache" (Cambodia Massage 1 to 3), the same moment as the Jungle Grind Short "The Headache"
         # already on YouTube, don't use: the mushroom (IMG_3488), two drinks (IMG_3447)
    dict(key="fn-live", name="Live", secs=58, where="Saigon, Vietnam", swears=True,
         line="The plan: a quiet round with a friend. Then somebody started commentating.",
         alt="Zac Crush faces Coach Mike in a boxing ring while a third man talks between them"),
         # used: Phnom Penh Training and Interviews/zac vs coach mike (3-6, 15-27, 30-40, 45-58, 68-77). Leave out 11-14
    dict(key="fn-the-promoter", name="The Promoter", secs=98, where="Saigon Superfights I",
         line="The plan: put on a fight night. It finished on time, nobody got hurt, and I only forgot one thing.",
         alt="Zac Crush smiles as he is told his event was expected to fail"),
         # used: podcast 390db2a5 (108-134, 997-1004, 1031-1068, 1095-1116, 1125-1140, 1296-1302), Superfight 5 (62-67, 94-99), Match 1 (154-159), Match clip 1019 (0-4), Zac vs Cory Ou (60-68)
    dict(key="fn-community", name="Community", secs=94, where="Saigon and Ratanakiri",
         line="The plan: use one word a little more often. It got out of hand.",
         alt="Zac Crush looks sideways at his co-host, who is holding the microphone"),
         # used: Descript 0fb534b0 (35-59), 3a6e4213 (53-56, 112-116, 200-202), 0ce9592b (108-114), cca65406 (416-423, 449-451, 530-532), ea58c86b (541-545, 805-808, 941-947), 999365ad (1647-1651), My New House In The Jungle (80-87), Pizza Shack 05 NOV (29-36, 53-60)
    dict(key="fn-say-anything", name="Say Anything", secs=108, where="Vietnam and Cambodia",
         line="The plan: interview some fighters. It has four lessons, and I learned all of them the hard way.",
         alt="Zac Crush holds a microphone and laughs while a training partner leans in to speak"),
         # used: Descript 3c1ddb33 (365-399), What is your name (10-20), Anna and Sam (147-159), Guest in the red cap (57-71), The day I spoke Vietnamese (153-190)
         # Zac took a lesson out on Dec 31, 2026 (Ringside talk, 149-171): never use that moment anywhere
]
