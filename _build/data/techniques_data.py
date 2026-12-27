"""Everything on /techniques/ (Zac asked for the page on Dec 27, 2026). Filmed at his seminar at SBG Borneo in Kuching, November 30, 2024, except the competition clips.

To add a lesson: KEY.mp4 (under 100 MB), KEY.vtt and KEY.jpg in assets/video/, a poster in images.json, and a block here. LONG are the lessons with chapters, SHORTS the one-move clips (9:16).
Zac's rule (Dec 27, 2026: "really take a look at the videos and don't make that mistake again"): before a move gets a name, work out who Zac is, who starts the attack and who ends on top, frame by frame. The words here are what he teaches in the clips: don't add advice he doesn't give.
"""
DATE = "2026-12-27"
LONG = [
 dict(key="tech-takedowns", name="Takedowns without shooting", secs=299, pic="tq-takedowns",
      line="If anything goes wrong on the way, we’re just standing. A bad shot is different. Now he’s choking me.",
      desc="Zac Crush teaches a low-risk takedown system for jiu-jitsu and no-gi: inside tie and collar tie, the duck under, the snap down to the back, blocking the elbow, and how to feel a shot before you see it. Opens with the same moves in his matches on UFC Fight Pass and at the ADCC Asian Open.",
      chapters=[(0, "In competition: sprawl, back, front headlock"), (12, "Two safe places to go"), (64, "The duck under"), (90, "Let him push"), (125, "The snap down"), (167, "Block the elbow"), (183, "Feel the shot"), (253, "Eyes closed, eyes open")]),
 dict(key="tech-front-headlock", name="The front headlock", secs=169, pic="tq-headlock",
      line="We’ve gone from standing to submission by doing, like, almost nothing.",
      desc="Zac Crush teaches the front headlock for jiu-jitsu and no-gi: the gable grip, why you never lace your fingers, taking the elbow off the mat, going to the anaconda without changing the grip, and what to do when the elbow comes up.",
      chapters=[(0, "Standing to submission"), (9, "Get to the front headlock"), (29, "The gable grip"), (46, "Never lace your fingers"), (58, "Pressure on the triceps"), (79, "No space"), (100, "The anaconda"), (130, "When his elbow comes up"), (152, "At full speed")]),
]
# (key, name on the card, seconds, poster, what it shows, for search and screen readers)
SHORTS = [
 ("tech-standing-to-submission", "Standing to submission by doing almost nothing", 34, "tq-s-standing", "Zac Crush waits with his hands inside, snaps his partner down when he shoots, and goes to the anaconda without changing his grip."),
 ("tech-feel", "You can feel faster than you can see", 38, "tq-s-feel", "Zac Crush closes his eyes and stops a takedown by feel, then opens them, drops his hands and gets taken down."),
 ("tech-duck-under", "If you’re pulling, you’re doing it wrong", 32, "tq-s-duck", "Zac Crush teaches the duck under: push, let him push back, and go under his arm to the back."),
 ("tech-snap-down", "Snap him down. Take the back.", 25, "tq-s-snap", "Zac Crush teaches the snap down from an inside tie and collar tie, and walks around to a seat belt."),
 ("tech-block-the-elbow", "The mistake that gives up your legs", 17, "tq-s-elbow", "Zac Crush shows why you block the elbow when you go behind from a snap down: if you don’t, he grabs your leg."),
 ("tech-why-not-shoot", "Why you don’t need to shoot", 29, "tq-s-shoot", "Zac Crush compares a failed duck under, which leaves you standing, with a bad shot, which gets you choked."),
 ("tech-never-grip", "Never grip like this", 27, "tq-s-grip", "Zac Crush shows the gable grip for a front headlock and why you never lace your fingers."),
 ("tech-top-pressure", "Once he’s down, he stays down", 20, "tq-s-top", "Zac Crush keeps his hip on his partner’s head to hold him down, then shows what happens when he sits back: he sits up, or goes out the back door."),
 ("tech-elbow-comes-up", "He lifts his elbow. Now what?", 26, "tq-s-lift", "Zac Crush comes up underneath to an underhook when his partner lifts the elbow to escape a front headlock."),
]
MOVES = [
 ("Duck under", ["One hand inside his arm, the other behind his neck.", "Push into him. Wait until he pushes back.", "Put your head under his armpit. Stay tight to him.", "Hand to his hip, and you’re on his back."], "If he’s standing still, you can’t do it. If you’re pulling or jerking, you’re not doing it right."),
 ("Snap down", ["Same ties: inside tie, collar tie.", "Push until he pushes back.", "Snap him down with his own momentum.", "Block his near elbow, walk around, seat belt."], "Skip the elbow and he can grab your leg."),
 ("Stop the shot", ["Both hands inside his arms.", "Keep your elbows bent. A straight arm is easy to clear.", "Don’t wait to see it. You’ll feel it first."], "Hands down and eyes open, he’s on your legs before you can react."),
 ("Front headlock", ["The arm on his neck faces down. The other faces up.", "Gable grip, palm to palm. Never lace your fingers.", "Arms in shallow: one on the neck, one in the armpit.", "Press on the back of his triceps until his elbow leaves the mat."], "Leave space and he can do all kinds of things."),
 ("Anaconda", ["Start from the front headlock.", "Don’t change your grip at all.", "Get tight, then roll."], "Get tight first. If it’s loose when you roll, he ends up on top."),
 ("Hold him down", ["He’s on his knees and you’re on top.", "Put your hip on his head.", "He moves, you move. Keep the pressure there."], "Sit back and he sits up, or goes out the back door."),
 ("When his elbow comes up", ["He lifts his elbow to get out. Let the grip go.", "Come up underneath it.", "Underhook, inside control. Right where you want to be."], "It’s called a cowcatcher, or a pancake. You hear all the words."),
]
PROOF = [("hl-sprawl", "Sprawl, take the back", "UFC Fight Pass, Phuket 2024", "Zac Crush sprawls on his opponent’s shot and takes his back at the ADCC Thailand Superfights"),
         ("hl-front-headlock", "Front headlock", "ADCC Asian Open, Bangkok 2024", "Zac Crush holds a front headlock and walks his opponent down to the mat"),
         ("hl-sprawl-phuket", "Sprawl", "ADCC Phuket Open 2024", "An opponent in orange shoots a double leg and Zac Crush stops it with a sprawl and lands on top at the ADCC Phuket Open"),
         ("hl-rear-naked-choke", "Rear naked choke", "Roll Pro 1, overtime", "Zac Crush finishes a rear naked choke in overtime at Roll Pro 1")]
# Seminars with a page of their own: (href, picture, name, line, place and date)
SEMINARS = [("/techniques/front-headlock-seminar/", "dg-finish", "The front headlock, with Hiep Nguyen", "Stop his shot, take his head, finish three ways. Two films and ten short ones.", "Dragon MMA, Saigon, September 2024"),
            ("/techniques/leg-locks/", "pl-straight", "Leg locks, with Pato", "The straight foot lock, 50/50 and the heel hook. All 46 minutes, and six short lessons.", "Dragon MMA, Saigon, July 2024"),
            ("/interviews/michael-hillebrand/", "iv-hillebrand", "After Michael Hillebrand’s seminar", "He came from Oakland to teach us no-gi. I asked him how he breaks a move down.", "Saigon, January 2025")]
OTHERS = [("/gyms/cambodia/kick-center/", "kc-leg", "The leg drag, by Chris Kennedy", "Phnom Penh"),
          ("/interviews/chris-kennedy/", "chris-lesson", "The lesson Chris Kennedy gave me", "Phnom Penh"),
          ("/gyms/vietnam/lien-phong/", "lp-foot-locks", "Foot locks at Liên Phong", "Saigon"),
          ("/malaysia/#aeon-mall", "my-mall", "Takedown games in a shopping mall", "Kuching")]
# Shown on /techniques/ too, from the seminar with Hiep Nguyen; their VideoObjects stay on that page
FROM_DRAGON = ["dragon-thumb", "dragon-pancake", "dragon-read-his-elbow"]
QA = [("How do you take someone down without shooting?", "Zac Crush teaches two ways: the duck under and the snap down. Both start from an inside tie and a collar tie, and both work when the other person pushes back into you. If either one fails, you’re still standing, which isn’t true of a bad shot."),
      ("How do you do a duck under?", "Get an inside tie and a collar tie, and push. When he pushes back, put your head under his armpit, stay tight and take his back. If you find yourself pulling or jerking, wait: it only works on someone who is moving into you."),
      ("What do you do after a snap down?", "Block his near elbow, walk around to his back and take a seat belt, with one arm over the shoulder and one under the arm. If you don’t block the elbow, he can grab your leg. You can also stay in front with a front headlock."),
      ("What is a gable grip?", "It’s a palm-to-palm grip without laced fingers. In the front headlock, the hand of the arm around the neck faces down and the other one faces up."),
      ("How do you get an anaconda choke from a front headlock?", "Keep the same grip. Get tight, with one arm on the neck and one in the armpit, then roll. If it’s loose when you roll, he can end up on top."),
      ("Where can I watch a whole grappling seminar for free?", "On this site: the front headlock with Zac Crush and Hiep Nguyen, and 46 minutes of leg locks with Pato of Arkain Grappling. Both were filmed at Dragon MMA in Ho Chi Minh City in 2024."),
      ("Where were these lessons filmed?", "Most of them at a wrestling seminar Zac Crush taught at SBG Borneo in Kuching, Malaysia, on November 30, 2024. The competition clips are from his own matches in Phuket, Bangkok and the Dominican Republic."),
      ("Can Zac Crush teach a wrestling seminar at my gym?", "Yes. He teaches wrestling for jiu-jitsu and no-gi around Southeast Asia, for all levels. Send the gym, the city and the dates from the booking page.")]
