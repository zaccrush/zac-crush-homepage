"""The Kick Center, Phnom Penh: everything on /gyms/cambodia/kick-center/. Built by _build/kickcenter.py.

Zac took the Jungle Grind team there on November 14, 2026, and Chris Kennedy coached all of them. Files: assets/video/kick-center-* and chris-kennedy*.
The page is in Khmer and English at the same time, side by side, with no language switch. Every text here is a pair: (Khmer, English).
Headings and our own words: Khmer first. What somebody said on camera: their own words are the heavy line (English here), the Khmer is the translation.
The Khmer was written by Claude and still wants a read by a native speaker (BAM, or Chris's students). Fix it here; nothing else needs to change.
Nobody but Chris and Zac is named: not the student who helps in the leg drag clip, not the two who box.
"""
D = "2026-11-14"
# lines: (start, end, Khmer, English) in seconds of the finished file. q: the two lines on the card.
COACH = [
    dict(key="interview", who="Chris Kennedy", s="en", file="chris-kennedy", secs=580, pic="chris", title=("បទសម្ភាសន៍ ៩ នាទី", "The interview, 9 minutes"),
         q=("អ្វីដែលយើងត្រូវការ គឺគ្រូបន្ថែមទៀត ហើយយើងនឹងមានតាមពេលវេលា។", "All we need are more teachers, and we will get that in time."), lines=[
        (18.1, 24.0, "រីករាយណាស់ដែលបានទទួលពួកអ្នក។ គួរសម ហើយខំប្រឹងណាស់។", "It was great having you guys. Very respectful, hard workers."),
        (105.4, 110.3, "បើគេមិនមែនជាសិស្សថ្មីទេ ខ្ញុំឲ្យគេបន្ថែមរសជាតិផ្ទាល់ខ្លួន។", "If they aren’t so new, I allow them to add in their own little flavor."),
        (206.9, 209.3, "ត្រូវមានភាពច្របូកច្របល់ខ្លះ ហើយត្រូវមានសិល្បៈខ្លះ។", "You have to have some chaos and you have to have some art."),
        (409.5, 412.0, "អ្វីដែលយើងត្រូវការ គឺគ្រូបន្ថែមទៀត ហើយយើងនឹងមានតាមពេលវេលា។", "All we need are more teachers, and we will get that in time.")]),
    dict(key="lesson", s="en", file="chris-kennedy-teaching", secs=363, pic="chris-lesson", title=("ដំបូង គាត់បង្វឹកខ្ញុំ", "First, he coached me"),
         q=("បច្ចេកទេសទីមួយស្ទើរតែមិនដែលបានផលទេ។", "The first technique almost never works."), lines=[
        (206.3, 211.1, "បច្ចេកទេសទីមួយស្ទើរតែមិនដែលបានផលទេ។", "The first technique almost never works."),
        (250.7, 254.9, "យ៉ាងហោចណាស់ ត្រូវមានពីរក្បាច់សម្រាប់គ្រប់ទីតាំង។", "At least two moves for every position.")]),
]
LEG = dict(key="leg-drag", secs=133, pic="kc-leg", cls="t-deep", t=("កុំប្រើកម្លាំង។ រំកិលខ្លួនឯង។", "Don’t use strength. Move yourself."), go=("មើលថ្នាក់រៀន", "Watch the class"), s="en",
    d="Chris Kennedy teaches the leg drag guard pass at The Kick Center in Phnom Penh, then lies down and has a student do it to him.",
    p=("គាត់បង្ហាញក្បាច់ leg drag ម្តង យឺតៗ។ រួចគាត់ដេកចុះ ឲ្យសិស្សធ្វើលើគាត់វិញ។ ចុងក្រោយ គាត់ប្រគល់ការងារឲ្យសិស្សនោះ៖ បកប្រែឲ្យអ្នកដទៃ ហើយធ្វើជាជំនួយការរបស់គាត់។",
       "He shows the leg drag once, slowly. Then he lies down and lets the student do it to him. At the end he gives that student a job: translate for the others, and be his assistant."), lines=[
        (23.7, 26.9, "យើងមិនចង់ប្រើល្បឿន ឬកម្លាំងទេ។", "So we don’t want to use speed or strength."),
        (41.0, 44.1, "ខ្ញុំមិនរុញគេទេ ខ្ញុំរំកិលខ្លួនឯង។", "I’m not going to move him, I’m going to move myself."),
        (120.5, 124.6, "នេះហៅថា leg drag។ សាមញ្ញ ហើយត្រង់។", "This is called a leg drag. Simple and direct."),
        (132.1, 133.3, "ខ្ញុំនឹងឲ្យអ្នកធ្វើជាជំនួយការ។", "I’m going to use you as an assistant.")])
BOX = dict(key="boxing", secs=102, pic="kc-box", cls="t-blue", t=("ប្រដាល់មួយទឹក រួចមេរៀនមួយ", "One round of boxing, then a lesson"), go=("មើលគាត់វិភាគ", "Watch him break it down"), s="en",
    d="Two visitors box a round at The Kick Center, then coach Chris Kennedy tells Zac Crush what he would have them practise: slower boxing, and jabs only.",
    p=("ភ្ញៀវម្នាក់ និងក្មេងម្នាក់របស់ខ្ញុំពាក់ស្រោមដៃប្រដាល់។ ពេលចប់ ខ្ញុំហុចមីក្រូឲ្យ Chris។ ដំបូន្មានរបស់គាត់៖ យឺតៗ ហើយចេញ jab ប្រាំបួនដងដែលមិនចំ សម្រាប់មួយដងដែលចំ។",
       "A visitor and one of my guys put the gloves on. When it was over I handed Chris the microphone. His advice: slow down, and throw nine jabs that miss for every one that lands."), lines=[
        (30.6, 32.8, "ខ្ញុំគិតថាយើងត្រូវប្រដាល់ឲ្យយឺតជាងនេះច្រើន។", "I think we need a lot slower boxing."),
        (44.4, 48.5, "បើពួកគេជាសិស្សរបស់ខ្ញុំ ខ្ញុំនឹងឲ្យទាំងពីរហាត់តែ jab ប៉ុណ្ណោះ។", "If they were my students, I would have them both practice jabs only."),
        (70.4, 75.8, "ការប្រកួតភាគច្រើនមិនមែនជាការវាយចំទេ។ វាជាចលនា និងការរៀបចំ រួចទើបវាយចំ។", "Most fighting is not connection. Most fighting is movement and setups, and then a connection."),
        (95.3, 101.4, "ពេលខ្លះ ប្រុសៗគ្រាន់តែចង់ដាក់គ្នាមួយទឹក ហើយនោះក៏មិនអីដែរ។", "Sometimes dudes just need to throw hands, and that’s okay too.")])
GIFTS = [
    ("១", ("ចាប់ផ្តើមពីសាមញ្ញ", "A simple place to start"), ("គ្រប់ថ្នាក់តែងមានអ្នកថ្មី ដូច្នេះអ្វីដែលគាត់បង្រៀនមុនគេ គឺជាអ្វីដែលអ្នកទើបចាប់ផ្តើមធ្វើបាន។", "Every class has somebody brand new in it, so the first thing he teaches is always something a beginner can do.")),
    ("២", ("កន្លែងសម្រាប់ស្ទីលរបស់អ្នក", "Room for your own style"), ("គាត់មិនបង្ខំឲ្យគ្រប់គ្នាលេងដូចគ្នាទេ។ រៀនក្បាច់សិន រួចបន្ថែមរសជាតិផ្ទាល់ខ្លួន។", "He doesn’t make everyone roll the same way. Learn the move, then add your own flavor.")),
    ("៣", ("ពេលវេលារបស់គាត់", "His time"), ("គាត់ផ្អាកការហាត់របស់យើងម្តងហើយម្តងទៀត ដើម្បីកែកំហុសរបស់ខ្ញុំ។ គ្មានអ្នកណាសុំគាត់ទេ។", "He stopped our roll again and again to fix what I was doing wrong. Nobody asked him to.")),
    ("៤", ("ឱកាសក្លាយជាគ្រូ", "A chance to teach"), ("គាត់ធ្វើឲ្យសិស្សក្លាយជាជំនួយការ។ គាត់ថាកម្ពុជាមិនត្រូវការអ្វីពិសេសទេ គ្រាន់តែត្រូវការគ្រូបន្ថែម។", "He turns students into assistants. He says Cambodia doesn’t need anything fancy, just more teachers.")),
]
COMMUNITY = [
    ("Chris លេងចំបាប់បាន ២៥ ឆ្នាំ ហើយធ្វើគ្រូប្រហែល ១៥ ឆ្នាំ។ គាត់ធ្លាប់លេងចំបាប់នៅ New Jersey និង Utah។ ក្នុងពីរឆ្នាំចុងក្រោយ គាត់ឡើងប្រដាល់បីប្រកួត ព្រោះគាត់ថាគាត់ត្រូវតែមានអ្វីមួយដើម្បីប្រកួត។",
     "Chris has been grappling for 25 years and coaching for about 15. He wrestled in New Jersey and Utah. In the last two years he has taken three boxing matches, because he says he has to compete at something."),
    ("KF Arena បានប្រកាសគាត់ជាអ្នកពណ៌នាភាសាអង់គ្លេស ក្នុងខែមិថុនា ឆ្នាំ២០២៦។ មួយខែក្រោយមក Phnom Penh Superfights បានប្រកាសគូឯក៖ Chris Kennedy ទល់នឹងខ្ញុំ ក្រោមច្បាប់ពិសេស។",
     "KF Arena introduced him as its English commentator in June 2026. A month later Phnom Penh Superfights announced its main event: Chris Kennedy against me, under special rules."),
    ("ពេលខ្ញុំសួរថាចំបាប់នៅទីនេះត្រូវការអ្វី គាត់មិនបានសុំអ្វីសម្រាប់ខ្លួនឯងទេ។ គាត់ថា៖ ក្លឹបបន្ថែម គ្រូបន្ថែម ការប្រកួតបន្ថែម។ ពេលនោះថ្នាក់របស់គាត់ទើបបើកបានបួនសប្តាហ៍ ហើយមានមនុស្សប្រាំបួននាក់ដែលមិនធ្លាប់ហាត់ពីមុន បានចុះឈ្មោះរួចហើយ។",
     "When I asked what grappling here needs, he didn’t ask for anything for himself. He said more gyms, more teachers, more tournaments. His class had been open four weeks then, and nine people who had never trained before had already signed up."),
]
SAID = ("មនុស្សចូលចិត្តចំបាប់ណាស់។", "People love to wrestle, love to grapple.")
QA = [
    (("The Kick Center នៅឯណា?", "Where is The Kick Center?"), ("ជាន់ទី៥ នៃ Sorya Center Point ផ្លូវលេខ ៦៣ រាជធានីភ្នំពេញ ប្រទេសកម្ពុជា។", "On Level 5 of Sorya Center Point, Street 63, Phnom Penh, Cambodia.")),
    (("Chris Kennedy ជានរណា?", "Who is Chris Kennedy?"), ("គ្រូបង្វឹកចំបាប់នៅភ្នំពេញ។ គាត់លេងចំបាប់បាន ២៥ ឆ្នាំ និងធ្វើគ្រូប្រហែល ១៥ ឆ្នាំ។", "A grappling and wrestling coach in Phnom Penh, with 25 years on the mat and about 15 as a coach.")),
    (("អ្នកទើបចាប់ផ្តើមអាចហាត់ជាមួយ Chris Kennedy បានទេ?", "Can beginners train with Chris Kennedy?"), ("បាន។ គាត់និយាយថាគ្រប់ថ្នាក់តែងមានអ្នកថ្មី ដូច្នេះគាត់ចាប់ផ្តើមពីអ្វីដែលសាមញ្ញជានិច្ច។", "Yes. He says every class has somebody brand new in it, so he always starts with something simple.")),
    (("Zac Crush ទៅ The Kick Center ពេលណា?", "When did Zac Crush visit The Kick Center?"), ("ថ្ងៃទី១៤ ខែវិច្ឆិកា ឆ្នាំ២០២៦ ជាមួយក្រុម Jungle Grind មកពីខេត្តរតនគិរី។", "On November 14, 2026, with the Jungle Grind team from Ratanakiri.")),
]
