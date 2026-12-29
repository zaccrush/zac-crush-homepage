"""Builds the Khmer versions of the Vortex pages: /km/road-to-vortex/ and /km/vortex-pro/ (Zac, Dec 27, 2026: "make the pages about vortex and bam bam's page in khmer").

Each one is the English page with every visible line swapped for the Khmer line in KM, so the two always match. Change a line in vortex.py or vortexpro.py and
this file stops the build until KM has the new line too. Names of people, clubs and shows stay in Latin letters.
Bam Bam's own Khmer page is on the other site: https://thejunglegrind.com/km/bam-bam (tools/build-bam-bam.py there).
The Khmer is Claude's: a native speaker should read it.
"""
import html, json, re
import vortex, vortexpro, fightweek
from shell import ROOT, SITE, crumbs, e_, person, press, render, website

KM = {
 # after the fight, Dec 29, 2026
 "Nine MMA fights in Phnom Penh. One of them was Bam Bam’s first as a professional. He went all three rounds and lost the decision.": "MMA ៩ គូនៅភ្នំពេញ។ មួយក្នុងនោះ ជាការប្រកួតអាជីពលើកដំបូងរបស់ Bam Bam។ គាត់ប្រកួតគ្រប់ ៣ ទឹក ហើយចាញ់ពិន្ទុ។",
 "Bam Bam on the scale in traditional dress with a crossbow on his shoulder, in front of the Road to Vortex wall": "Bam Bam លើជញ្ជីង ក្នុងសម្លៀកបំពាក់ប្រពៃណី កាន់ស្នាលើស្មា នៅមុខផ្ទាំង Road to Vortex",
 "The full fight": "ការប្រកួតពេញ", "Watch the full fight": "មើលការប្រកួតពេញ", "Play Bam Bam’s full fight": "ចាក់មើលការប្រកួតពេញរបស់ Bam Bam",
 "This is Road to Vortex’s own livestream. Bam Bam walks out at 1:27:53, round one starts at 1:34:41 and the decision is at 1:57:16.": "នេះជាការផ្សាយផ្ទាល់របស់ Road to Vortex។ Bam Bam ដើរចេញនៅនាទី 1:27:53 ទឹកទី ១ ចាប់ផ្តើមនៅ 1:34:41 ហើយលទ្ធផលប្រកាសនៅ 1:57:16។",
 "Not playing, or starting at the beginning?": "មិនដំណើរការ ឬចាប់ផ្តើមពីដើម?", "Open it on Facebook": "បើកនៅ Facebook", "and go to 1:27:53.": "ហើយទៅកាន់នាទី 1:27:53។",
 "How it went": "លទ្ធផលប្រកួត",
 "Bam Bam fought all three rounds and lost the decision. That makes him 0-1 as a professional. He won Takedown of the Night.": "Bam Bam ប្រកួតគ្រប់ ៣ ទឹក ហើយចាញ់ពិន្ទុ។ ប្រវត្តិអាជីពរបស់គាត់គឺ ០-១។ គាត់ឈ្នះរង្វាន់ Takedown of the Night។",
 "The referees kept standing them up when he was on top. The official result is a win for Varantak Chanreach. Hun ChanReach, the promoter, told me about Bam Bam on camera: “Technically no experience, and then he took on almost an elite striker. So he did good.”": "អាជ្ញាកណ្តាលឱ្យពួកគេក្រោកឈរជាច្រើនដង ពេលគាត់នៅខាងលើ។ លទ្ធផលផ្លូវការគឺ Varantak Chanreach ឈ្នះ។ Hun ChanReach អ្នករៀបចំកម្មវិធី បាននិយាយក្នុងវីដេអូថា៖ «ជាក់ស្តែង គាត់គ្មានបទពិសោធន៍ទេ ហើយគាត់ប្រកួតជាមួយអ្នកវាយប្រហារស្ទើរតែកម្រិតកំពូល។ ដូច្នេះ គាត់ធ្វើបានល្អ»។",
 "I’m grateful to Hun ChanReach for letting Bam Bam in. He treated him well, and he treated our team well. We can’t wait for the next one.": "ខ្ញុំអរគុណ Hun ChanReach ដែលឱ្យ Bam Bam ចូលរួម។ គាត់រាក់ទាក់ចំពោះ Bam Bam និងក្រុមរបស់យើង។ យើងទន្ទឹងរង់ចាំកម្មវិធីបន្ទាប់។",
 "Varantak Chanreach and Bam Bam face to face under the lights at the Road to Vortex weigh-in": "Varantak Chanreach និង Bam Bam ប្រឈមមុខគ្នា នៅពិធីថ្លឹងទម្ងន់ Road to Vortex",
 "Two months ago Bam Bam had never trained. On December 28 he went the distance in a professional MMA fight.": "ពីរខែមុន Bam Bam មិនធ្លាប់ហ្វឹកហាត់ទេ។ ថ្ងៃទី ២៨ ធ្នូ គាត់ប្រកួត MMA អាជីពបានគ្រប់ទឹក។",
 "Two months to a pro fight": "ពីរខែ មុនប្រកួតអាជីព",
 "Who did you pick?": "អ្នកបានទាយអ្នកណា?",
 "Picks closed when the fights started. Varantak won by decision.": "ការទាយបានបិទពេលការប្រកួតចាប់ផ្តើម។ Varantak ឈ្នះពិន្ទុ។",
 "Lost by decision, three rounds": "ចាញ់ពិន្ទុ ក្រោយ ៣ ទឹក",
 "The official poster": "ផ្ទាំងរូបភាពផ្លូវការ",
 "Nine fights in one night, and entry was free.": "៩ គូក្នុងមួយយប់ ហើយចូលមើលឥតគិតថ្លៃ។",
 "His first grappling match went badly. He got on the night bus home, and he came back to the mats. On December 28 he fought Varantak Chanreach at MPL Arena, at 53 kg. He went three rounds, lost the decision and won Takedown of the Night.": "ការប្រកួតចាប់ចងលើកដំបូងរបស់គាត់មិនល្អទេ។ គាត់ជិះឡានយប់ទៅផ្ទះ ហើយត្រឡប់មកហ្វឹកហាត់វិញ។ ថ្ងៃទី ២៨ ធ្នូ គាត់ប្រកួតជាមួយ Varantak Chanreach នៅ MPL Arena ទម្ងន់ ៥៣ គីឡូ។ គាត់ប្រកួតគ្រប់ ៣ ទឹក ហើយចាញ់ពិន្ទុ។ គាត់ឈ្នះរង្វាន់ Takedown of the Night។",
 "Leave him a few words after his first pro fight.": "ផ្ញើពាក្យពីរបីម៉ាត់ទៅគាត់ ក្រោយការប្រកួតអាជីពលើកដំបូង។",
 "Who fought at Road to Vortex on December 28, 2026?": "អ្នកណាខ្លះបានប្រកួតនៅ Road to Vortex ថ្ងៃទី ២៨ ធ្នូ ២០២៦?",
 "Did Bam Bam win at Road to Vortex?": "តើ Bam Bam ឈ្នះនៅ Road to Vortex ទេ?",
 "No. He went all three rounds with Varantak Chanreach at 53 kg and lost the decision. It was Bam Bam’s first professional MMA fight. His coach, Zac Crush, says the referees kept standing the fight up when Bam Bam was on top. Bam Bam won Takedown of the Night.": "ទេ។ គាត់ប្រកួតគ្រប់ ៣ ទឹកជាមួយ Varantak Chanreach ទម្ងន់ ៥៣ គីឡូ ហើយចាញ់ពិន្ទុ។ វាជាការប្រកួត MMA អាជីពលើកដំបូងរបស់ Bam Bam។ គ្រូរបស់គាត់ Zac Crush និយាយថា អាជ្ញាកណ្តាលឱ្យពួកគេក្រោកឈរជាច្រើនដង ពេល Bam Bam នៅខាងលើ។ Bam Bam ឈ្នះរង្វាន់ Takedown of the Night។",
 "When and where was Road to Vortex?": "Road to Vortex ធ្វើនៅពេលណា និងនៅឯណា?",
 "On Monday, December 28, 2026, at MPL Arena on 60 Metre Road in Phnom Penh. Entry was free.": "ថ្ងៃចន្ទ ទី ២៨ ធ្នូ ២០២៦ នៅ MPL Arena ផ្លូវ ៦០ ម៉ែត្រ ភ្នំពេញ។ ចូលមើលឥតគិតថ្លៃ។",
 "Nine fights for new Cambodian talent, with our own Bam Bam. He went three rounds and lost the decision.": "៩ គូសម្រាប់អ្នកប្រយុទ្ធកម្ពុជាថ្មីៗ មាន Bam Bam របស់យើងផង។ គាត់ប្រកួតគ្រប់ ៣ ទឹក ហើយចាញ់ពិន្ទុ។",
 # shared
 "Breadcrumb": "ទីតាំងទំព័រ", "Schedule": "ប្រតិទិន", "Follow the fighters": "តាមដានអ្នកប្រយុទ្ធ", "against": "ទល់នឹង", "Know the page? Send it": "ស្គាល់ទំព័រទេ? ផ្ញើមក",
 "Every fighter we could find. If one is missing and you know the page, tap it and send it to me.": "អ្នកប្រយុទ្ធទាំងអស់ដែលយើងរកឃើញ។ បើខ្វះនរណាម្នាក់ ហើយអ្នកស្គាល់ទំព័ររបស់គាត់ សូមចុចផ្ញើមកខ្ញុំ។",
 "His record": "ប្រវត្តិប្រកួត", "Her record": "ប្រវត្តិប្រកួត", "His page": "ទំព័ររបស់គាត់", "Play his story": "លេងរឿងរបស់គាត់", "Quick answers": "ចម្លើយខ្លីៗ", "Sources": "ប្រភព", "Read in Khmer": "Read in English", "អានជាភាសាខ្មែរ": "Read in English",
 "Nov 28": "២៨ វិច្ឆិកា", "Dec 28": "២៨ ធ្នូ", "Jan 29": "២៩ មករា", "What’s next": "បន្ទាប់ទៀត", "Hun ChanReach, the founder": "Hun ChanReach ស្ថាបនិក",
 # who wins?
 "Who wins?": "អ្នកណាឈ្នះ?", "Bam Bam or Varantak? One tap and you’re in. Just for fun, no money.": "Bam Bam ឬ Varantak? ចុចតែម្តងគឺរួចហើយ! លេងសប្បាយប៉ុណ្ណោះ គ្មានលុយកាក់ទេ។", "Who wins? Predict": "អ្នកណាឈ្នះ? ចុចទាយ", "Everybody’s picks": "ជម្រើសរបស់អ្នកទាំងអស់គ្នា",
 # Road to Vortex
 "Nine MMA fights in Phnom Penh. One of them is Bam Bam’s first as a professional. Two months ago he was picking coconuts.": "MMA ៩ គូនៅភ្នំពេញ។ មួយក្នុងនោះ ជាការប្រកួតអាជីពលើកដំបូងរបស់ Bam Bam។ ពីរខែមុន គាត់នៅបេះដូង។",
 "Monday, December 28, 2026": "ថ្ងៃចន្ទ ទី ២៨ ខែធ្នូ ឆ្នាំ ២០២៦", "Gates 6:30 pm, fights 7:30 pm. Free entry": "បើកទ្វារ ម៉ោង ៦:៣០ ល្ងាច ប្រកួត ម៉ោង ៧:៣០ យប់។ ចូលមើលឥតគិតថ្លៃ", "MPL Arena, 60 Metre Road, Phnom Penh": "MPL Arena ផ្លូវ ៦០ ម៉ែត្រ ភ្នំពេញ",
 "Time until the first fight": "រយៈពេលនៅសល់មុនការប្រកួតដំបូង", "Watch the weigh-in": "មើលថ្លឹងទម្ងន់", "See the fights": "មើលគូប្រកួត",
 "Bam Bam walks to the scale in traditional dress with a crossbow, then faces his opponent": "Bam Bam ដើរទៅជញ្ជីងក្នុងសម្លៀកបំពាក់ប្រពៃណី កាន់ស្នា រួចប្រឈមមុខនឹងដៃគូ",
 "The weigh-in": "ពិធីថ្លឹងទម្ងន់", "December 27, 2026. Most people bring a towel. Bam Bam brought a crossbow.": "ថ្ងៃទី ២៧ ធ្នូ ២០២៦។ គេភាគច្រើនយកកន្សែងមក។ Bam Bam យកស្នាមក។",
 "Fighters on the scale, ChanReach in the middle of it, and Bam Bam dressed for home.": "អ្នកប្រយុទ្ធឡើងជញ្ជីង ChanReach នៅកណ្តាល ហើយ Bam Bam ស្លៀកពាក់តាមស្រុកកំណើត។", "Bam Bam walks in": "Bam Bam ដើរចូល",
 "Red headband, white beads, crossbow. Then he steps on the scale.": "ក្រមាក្រហម អង្កាំស និងស្នា។ រួចគាត់ឡើងជញ្ជីង។", "The whole face-off": "ការប្រឈមមុខពេញលេញ", "Straight off the phone, no cuts, the way the room saw it.": "ថតពីទូរស័ព្ទ មិនកាត់ត ដូចដែលមនុស្សនៅទីនោះបានឃើញ។",
 "Straight off the phone": "ថតពីទូរស័ព្ទផ្ទាល់", "Ten more clips from the same day, uncut.": "វីដេអូ ១០ ទៀតពីថ្ងៃដដែល មិនកាត់ត។", "Phone clips from the weigh-in": "វីដេអូទូរស័ព្ទពីពិធីថ្លឹងទម្ងន់", "On the scale": "នៅលើជញ្ជីង", "Early in the day, in the event shirt.": "ពេលព្រឹក ក្នុងអាវកម្មវិធី។",
 "The man who started it all, in Khmer.": "បុរសដែលចាប់ផ្តើមរឿងទាំងអស់នេះ និយាយជាភាសាខ្មែរ។", "The press table": "តុសន្និសីទ", "All the fighters in one line.": "អ្នកប្រយុទ្ធទាំងអស់ក្នុងជួរតែមួយ។", "The briefing": "ការណែនាំ", "The fighters line up and listen.": "អ្នកប្រយុទ្ធតម្រង់ជួរស្តាប់។",
 "Shoulder to shoulder": "ស្មាទល់ស្មា", "Look at the backs of those shirts.": "មើលខ្នងអាវទាំងនោះ។", "Next up": "អ្នកបន្ទាប់", "Fists up for the camera.": "លើកកណ្តាប់ដៃឱ្យកាមេរ៉ា។", "Checking the number": "ពិនិត្យលេខ", "Three people with one list.": "មនុស្សបីនាក់ បញ្ជីមួយ។",
 "Made it": "ជាប់ហើយ", "Still as a statue.": "ឈរស្ងៀមដូចរូបចម្លាក់។", "Shirt off": "ដោះអាវ", "Every gram counts.": "រាល់ក្រាមសុទ្ធតែសំខាន់។", "The room": "ក្នុងសាល", "Fighters, coaches and a lot of phones.": "អ្នកប្រយុទ្ធ គ្រូបង្វឹក និងទូរស័ព្ទជាច្រើន។",
 "The fight card": "គូប្រកួត", "Every weight is a catchweight. Every name is on the way up.": "គ្រប់គូប្រកួតតាមទម្ងន់ព្រមព្រៀងគ្នា។ គ្រប់ឈ្មោះកំពុងឡើង។", "Our fighter. His pro debut": "អ្នកប្រយុទ្ធរបស់យើង។ អាជីពលើកដំបូង",
 "53 kg. Our fighter": "៥៣ គីឡូ។ អ្នកប្រយុទ្ធរបស់យើង", "56 kg. Saw Jedidiah": "៥៦ គីឡូ។ Saw Jedidiah", "65 kg. “The Python”": "៦៥ គីឡូ។ “The Python”",
 "The official fight card post on Facebook": "ប្រកាសផ្លូវការនៅ Facebook", "The official Road to Vortex poster: nine fights, December 28, MPL Arena": "ផ្ទាំងរូបភាពផ្លូវការ Road to Vortex៖ ៩ គូ ថ្ងៃទី ២៨ ធ្នូ MPL Arena",
 "Send this to a friend": "ផ្ញើទៅមិត្តម្នាក់", "The official poster. It’s free to get in, so there’s no good excuse for staying home.": "ផ្ទាំងរូបភាពផ្លូវការ។ ចូលមើលឥតគិតថ្លៃ ដូច្នេះគ្មានលេសនៅផ្ទះទេ!", "The post on Facebook": "ប្រកាសនៅ Facebook", "The preview on FightBook": "អានមុនប្រកួតនៅ FightBook",
 "Bam Bam at the press table in a red headband and white beads, with a man in the same dress standing behind him": "Bam Bam នៅតុសន្និសីទ ពាក់ក្រមាក្រហម និងអង្កាំស មានបុរសម្នាក់ក្នុងសម្លៀកបំពាក់ដូចគ្នាឈរពីក្រោយ",
 "I met him on a coconut farm on the Sesan River. He had never trained a day in his life.": "ខ្ញុំជួបគាត់នៅចម្ការដូងមាត់ទន្លេសេសាន។ គាត់មិនធ្លាប់ហ្វឹកហាត់សូម្បីមួយថ្ងៃ។",
 "He’s Tampuon, from Ratanakiri in the far northeast of Cambodia. I offered him a deal: swim to that island with me, wrestle me, and if you’ve got it, you can be a fighter. Then we jumped in the river.": "គាត់ជាជនជាតិទំពួន មកពីរតនគិរី ភាគឦសាននៃកម្ពុជា។ ខ្ញុំប្រាប់គាត់ថា៖ ហែលទៅកោះនោះជាមួយខ្ញុំ ចំបាប់ជាមួយខ្ញុំ បើឯងមានសមត្ថភាព ឯងអាចក្លាយជាអ្នកប្រយុទ្ធ។ រួចយើងលោតចូលទន្លេ។",
 "His first grappling match went badly. He got on the night bus home, and he came back to the mats. Now he walks into a cage at MPL Arena against Varantak Chanreach, at 53 kg.": "ការប្រកួតចាប់ចងលើកដំបូងរបស់គាត់មិនល្អទេ។ គាត់ជិះឡានយប់ទៅផ្ទះ ហើយត្រឡប់មកហ្វឹកហាត់វិញ។ ឥឡូវគាត់ចូលទ្រុងនៅ MPL Arena ទល់នឹង Varantak Chanreach ទម្ងន់ ៥៣ គីឡូ។",
 "BAM Media, his sponsor": "BAM Media អ្នកឧបត្ថម្ភគាត់", "How he got here": "គាត់មកដល់ទីនេះដោយរបៀបណា", "Four days from the last two months.": "បួនថ្ងៃ ក្នុងរយៈពេលពីរខែចុងក្រោយ។", "Bam Bam’s story in four videos": "រឿងរបស់ Bam Bam ក្នុងវីដេអូ ៤", "The deal": "កិច្ចសន្យា",
 "The day we met. Swim to that island, wrestle me, and you can be a fighter.": "ថ្ងៃដែលយើងជួបគ្នា។ ហែលទៅកោះនោះ ចំបាប់ជាមួយខ្ញុំ ហើយឯងអាចក្លាយជាអ្នកប្រយុទ្ធ។", "Seven weeks later": "ប្រាំពីរសប្តាហ៍ក្រោយមក", "He struggled to swim 300 meters. Now it’s 800 across the lake and 800 back.": "ពីមុន ហែល ៣០០ ម៉ែត្រក៏ពិបាក។ ឥឡូវ ៨០០ ម៉ែត្រឆ្លងបឹង និង ៨០០ ម៉ែត្រមកវិញ។",
 "His old job": "ការងារចាស់របស់គាត់", "No rope. One coconut in his teeth.": "គ្មានខ្សែ។ ខាំដូងមួយក្នុងមាត់។", "He saves my life": "គាត់សង្គ្រោះជីវិតខ្ញុំ", "I found a beautiful mushroom. He had an opinion.": "ខ្ញុំរកឃើញផ្សិតស្អាតមួយ។ គាត់មានយោបល់។",
 "The last two weeks": "ពីរសប្តាហ៍ចុងក្រោយ", "From The Jungle Grind’s YouTube, in order.": "ពី YouTube របស់ The Jungle Grind តាមលំដាប់។", "Play them all": "ចាក់ទាំងអស់", "The road to the fight, on YouTube": "ផ្លូវទៅការប្រកួត នៅ YouTube",
 "Are we crazy for doing this?": "យើងឆ្កួតទេដឹង?", "Twelve days out": "នៅ ១២ ថ្ងៃទៀត", "By kayak to a fight on an island": "ជិះកាយ៉ាក់ទៅប្រកួតនៅលើកោះ", "All of Ratanakiri is behind him": "រតនគិរីទាំងមូលគាំទ្រគាត់", "Thanks, ChanReach": "អរគុណ ChanReach", "What it means to the Tampuon": "អត្ថន័យសម្រាប់ជនជាតិទំពួន", "There are more of us coming": "នៅមានពួកយើងមកទៀត", "Coconut farmer to pro fighter": "ពីកសិករដូង ទៅអ្នកប្រយុទ្ធអាជីព",
 # his corner
 "Catch like Bam Bam": "ចាប់ដូងដូច Bam Bam", "He climbs the palm with no rope and comes down with a coconut in his teeth. You get 30 seconds, and you can use your hands.": "គាត់ឡើងដើមដូងដោយគ្មានខ្សែ ហើយចុះមកវិញទាំងខាំដូង។ អ្នកមាន ៣០ វិនាទី ហើយអាចប្រើដៃបាន។",
 "Coconut game. Move Bam Bam left and right to catch coconuts and stay away from the mushrooms.": "ហ្គេមដូង។ រំកិល Bam Bam ឆ្វេងស្តាំ ដើម្បីចាប់ដូង ហើយគេចពីផ្សិត។", "30 seconds. Go.": "៣០ វិនាទី។ ទៅ!", "Coconut": "ដូង", "Golden coconut": "ដូងមាស", "Mushroom": "ផ្សិត",
 "Drag him with your finger or your mouse, or use the arrow keys.": "អូសគាត់ដោយម្រាមដៃ ឬម៉ៅស៍ ឬប្រើគ្រាប់ចុចព្រួញ។", "Play": "លេង", "Watch the full livestream": "មើលការផ្សាយផ្ទាល់ទាំងមូល", "Say something to Bam Bam": "ផ្ញើសារទៅ Bam Bam", "Leave him a few words for his first pro fight.": "ផ្ញើពាក្យពីរបីម៉ាត់ សម្រាប់ការប្រកួតអាជីពលើកដំបូងរបស់គាត់។",
 "Start with one of these": "ចាប់ផ្តើមជាមួយពាក្យទាំងនេះ", "Go Bam Bam!": "Bam Bam តស៊ូ!", "Hands up, chin down.": "លើកដៃ ឱនចង្កា។", "All of Ratanakiri is behind you.": "រតនគិរីទាំងមូលគាំទ្រឯង។", "Bring me a coconut.": "យកដូងមកឱ្យខ្ញុំមួយផង។",
 "Your message": "សាររបស់អ្នក", "Your name": "ឈ្មោះរបស់អ្នក", "(only if you want)": "(ដាក់ក៏បាន មិនដាក់ក៏បាន)", "Website": "គេហទំព័រ", "Send it": "ផ្ញើ", "No account and no email. I read each one first, and then it goes up.": "មិនបាច់មានគណនី ឬអ៊ីមែលទេ។ ខ្ញុំអានសារនីមួយៗមុន រួចទើបបង្ហាញ។",
 "Got it. Thank you.": "ទទួលបានហើយ។ អរគុណ!", "Say something else": "ផ្ញើសារផ្សេងទៀត", "From his corner": "ពីអ្នកគាំទ្រគាត់",
 # the names
 "Zac Crush in a black suit on the mic in the ring at GMA 09, interviewing Rin Saroth beside the Cambodian flag": "Zac Crush ពាក់អាវធំខ្មៅ កាន់មីក្រូក្នុងសង្វៀន GMA 09 សម្ភាស Rin Saroth ក្បែរទង់ជាតិកម្ពុជា", "He headlined the very first Vortex card, on November 28, 2026.": "គាត់ជាគូឯកក្នុងកម្មវិធី Vortex លើកដំបូង ថ្ងៃទី ២៨ វិច្ឆិកា ២០២៦។",
 "He fights for Cambodian Top Team. He has won in ONE Championship, and on December 27, 2025 he went five rounds with Vietnam’s Nguyen Vu to take the Gods of Martial Arts title at 63 kg. The photo is from GMA 09, a fight earlier: that’s me with the mic, asking him how a win feels.": "គាត់ប្រកួតឱ្យ Cambodian Top Team។ គាត់ធ្លាប់ឈ្នះនៅ ONE Championship ហើយនៅថ្ងៃទី ២៧ ធ្នូ ២០២៥ គាត់ប្រកួត ៥ ទឹកជាមួយ Nguyen Vu ពីវៀតណាម ដណ្តើមបានខ្សែក្រវាត់ Gods of Martial Arts ទម្ងន់ ៦៣ គីឡូ។ រូបនេះមកពី GMA 09 មួយប្រកួតមុន៖ អ្នកកាន់មីក្រូគឺខ្ញុំ កំពុងសួរគាត់ថាឈ្នះហើយមានអារម្មណ៍យ៉ាងណា។",
 "All of Vortex Pro": "ទំព័រ Vortex Pro", "More fighters from Vortex and Cambodian Top Team": "អ្នកប្រយុទ្ធផ្សេងទៀតពី Vortex និង Cambodian Top Team", "Beat Amir Abdoli in the first round in the co-main event.": "ឈ្នះ Amir Abdoli ក្នុងទឹកទីមួយ ក្នុងគូឯករង។", "On the first card with Rin Saroth, from ChanReach’s team.": "ប្រកួតក្នុងកម្មវិធីដំបូងជាមួយ Rin Saroth មកពីក្រុមរបស់ ChanReach។",
 "Came to Phnom Penh to headline against Rin Saroth.": "មកភ្នំពេញ ប្រកួតគូឯកទល់នឹង Rin Saroth។", "Came from Iran for the co-main event.": "មកពីអ៊ីរ៉ង់ ប្រកួតគូឯករង។", "ChanReach’s fighter. A winner in ONE Championship in 2018.": "អ្នកប្រយុទ្ធរបស់ ChanReach។ ឈ្នះនៅ ONE Championship ឆ្នាំ ២០១៨។", "The same year, the same team, another win in ONE.": "ឆ្នាំដដែល ក្រុមដដែល ឈ្នះមួយទៀតនៅ ONE។",
 "Hun ChanReach, Face to Face with Zac Crush": "Hun ChanReach ជួបផ្ទាល់ជាមួយ Zac Crush", "Hun Chanreach and Zac Crush on a red sofa in front of the Cambodian Top Team trophy shelves, with a cat asleep beside them": "Hun Chanreach និង Zac Crush នៅលើសាឡុងក្រហម មុខធ្នើពានរង្វាន់ Cambodian Top Team មានឆ្មាមួយគេងក្បែរ",
 "Born in Brooklyn to Khmer parents. Moved to Cambodia in 2011, when there was almost no MMA here. So he built it.": "កើតនៅ Brooklyn ឪពុកម្តាយជាខ្មែរ។ មករស់នៅកម្ពុជាឆ្នាំ ២០១១ ពេលដែលទីនេះស្ទើរតែគ្មាន MMA។ ដូច្នេះគាត់បង្កើតវាឡើង។",
 "First the gym, Cambodian Top Team. Then the league, Vortex. Next is a second gym of more than a hectare in Phnom Penh’s Sen Sok district, planned for the end of 2027.": "ដំបូងបង្កើតក្លឹប Cambodian Top Team។ បន្ទាប់មកលីក Vortex។ បន្ទាប់ទៀតគឺក្លឹបទីពីរ ទំហំជាងមួយហិកតា នៅខណ្ឌសែនសុខ ភ្នំពេញ គ្រោងនៅចុងឆ្នាំ ២០២៧។",
 "He gave Bam Bam his shot. Press play and meet him. There’s a cat.": "គាត់ផ្តល់ឱកាសឱ្យ Bam Bam។ ចុចចាក់ដើម្បីស្គាល់គាត់។ មានឆ្មាមួយផង។", "ChanReach on Facebook": "ChanReach នៅ Facebook", "Inside his gym": "ក្នុងក្លឹបរបស់គាត់", "Follow everybody": "តាមដានទាំងអស់គ្នា",
 "The people who put on the fights, and the people who tell you about them.": "អ្នករៀបចំការប្រកួត និងអ្នកប្រាប់រឿងទាំងនេះដល់អ្នក។", "The official fight card": "គូប្រកួតផ្លូវការ", "Bokator Club, Siem Reap: three on this card": "Bokator Club សៀមរាប៖ បីនាក់ក្នុងកម្មវិធីនេះ", "The Battle Ground, Phnom Penh": "The Battle Ground ភ្នំពេញ",
 "Win here, go there": "ឈ្នះនៅទីនេះ ទៅទីនោះ", "A card every month: local, then international. That’s the road.": "កម្មវិធីមួយរៀងរាល់ខែ៖ ក្នុងស្រុក រួចអន្តរជាតិ។ នោះហើយជាផ្លូវ។", "The first card. Cambodians against fighters from India, Iran and the Philippines.": "កម្មវិធីដំបូង។ កម្ពុជាទល់នឹងឥណ្ឌា អ៊ីរ៉ង់ និងហ្វីលីពីន។",
 "Nine fights for new Cambodian talent, at MPL Arena.": "៩ គូសម្រាប់អ្នកប្រយុទ្ធកម្ពុជាថ្មីៗ នៅ MPL Arena។", "The international card. Do well at Road to Vortex and you could be on it.": "កម្មវិធីអន្តរជាតិ។ ធ្វើបានល្អនៅ Road to Vortex អ្នកអាចបានឡើងប្រកួត។", "Want to fight?": "ចង់ប្រកួតទេ?",
 "Message ChanReach. Or come and train with us in Ratanakiri: it’s free for locals, and The Jungle Grind is a Vortex partner gym.": "ផ្ញើសារទៅ ChanReach។ ឬមកហ្វឹកហាត់ជាមួយយើងនៅរតនគិរី៖ ឥតគិតថ្លៃសម្រាប់អ្នកក្នុងតំបន់ ហើយ The Jungle Grind ជាក្លឹបដៃគូរបស់ Vortex។", "Message ChanReach": "ផ្ញើសារទៅ ChanReach", "Talk to me": "និយាយជាមួយខ្ញុំ",
 "Read more on FightBook MMA": "អានបន្ថែមនៅ FightBook MMA", "The fight card, and how to be there": "គូប្រកួត និងរបៀបទៅមើល", "From Brooklyn to the cage in Phnom Penh: Hun ChanReach": "ពី Brooklyn មកទ្រុងនៅភ្នំពេញ៖ Hun ChanReach", "How to get a fight in Vortex": "ធ្វើម៉េចទើបបានប្រកួតនៅ Vortex", "The media team that made Cambodia care about Bam Bam": "ក្រុមព័ត៌មានដែលធ្វើឱ្យកម្ពុជាស្គាល់ Bam Bam", "Our gym at the end of the road": "ក្លឹបរបស់យើងនៅចុងផ្លូវ",
 "Who is fighting at Road to Vortex on December 28, 2026?": "អ្នកណាខ្លះប្រកួតនៅ Road to Vortex ថ្ងៃទី ២៨ ធ្នូ ២០២៦?", "Who is Bam Bam fighting at Road to Vortex?": "Bam Bam ប្រកួតជាមួយអ្នកណា?",
 "Varantak Chanreach, at 53 kg. It is Bam Bam’s first professional MMA fight. He is a coconut farmer from Ratanakiri who trains with Zac Crush at The Jungle Grind.": "Varantak Chanreach ទម្ងន់ ៥៣ គីឡូ។ នេះជាការប្រកួត MMA អាជីពលើកដំបូងរបស់ Bam Bam។ គាត់ជាកសិករដូងមកពីរតនគិរី ហ្វឹកហាត់ជាមួយ Zac Crush នៅ The Jungle Grind។",
 "Do I need a ticket for Road to Vortex?": "ត្រូវការសំបុត្រទេ?", "No. Entry is free for everyone. The gates open at 6:30 pm and the fights start at 7:30 pm, at MPL Arena on 60 Metre Road in Phnom Penh.": "មិនបាច់ទេ។ ចូលមើលឥតគិតថ្លៃសម្រាប់ទាំងអស់គ្នា។ បើកទ្វារម៉ោង ៦:៣០ ល្ងាច ប្រកួតម៉ោង ៧:៣០ យប់ នៅ MPL Arena ផ្លូវ ៦០ ម៉ែត្រ ភ្នំពេញ។",
 "What is the difference between Road to Vortex and Vortex Pro League?": "Road to Vortex និង Vortex Pro League ខុសគ្នាដូចម្តេច?", "Road to Vortex is the local card, made to build new Cambodian fighters. Vortex Pro League is the international card. A fighter who does well on the first can earn a place on the second. The next Vortex Pro League card is January 29, 2027.": "Road to Vortex ជាកម្មវិធីក្នុងស្រុក បង្កើតអ្នកប្រយុទ្ធកម្ពុជាថ្មីៗ។ Vortex Pro League ជាកម្មវិធីអន្តរជាតិ។ អ្នកដែលធ្វើបានល្អនៅកម្មវិធីទីមួយ អាចបានឡើងកម្មវិធីទីពីរ។ Vortex Pro League បន្ទាប់គឺថ្ងៃទី ២៩ មករា ២០២៧។",
 "Who are the biggest names to fight for Vortex so far?": "អ្នកណាល្បីជាងគេដែលធ្លាប់ប្រកួតនៅ Vortex?", "Rin Saroth headlined the first card on November 28, 2026, against Iboyaima. He won the Gods of Martial Arts title at 63 kg in December 2025, and he has won in ONE Championship. Koromak Chanreach beat Amir Abdoli in the first round the same night.": "Rin Saroth ជាគូឯកក្នុងកម្មវិធីដំបូង ថ្ងៃទី ២៨ វិច្ឆិកា ២០២៦ ទល់នឹង Iboyaima។ គាត់ឈ្នះខ្សែក្រវាត់ Gods of Martial Arts ទម្ងន់ ៦៣ គីឡូ ខែធ្នូ ២០២៥ ហើយធ្លាប់ឈ្នះនៅ ONE Championship។ យប់ដដែលនោះ Koromak Chanreach ឈ្នះ Amir Abdoli ក្នុងទឹកទីមួយ។",
 "The official Road to Vortex fight card, posted by Hun ChanReach (Facebook)": "គូប្រកួតផ្លូវការ Road to Vortex ប្រកាសដោយ Hun ChanReach (Facebook)", "The Road to Vortex fight card (FightBook MMA)": "គូប្រកួត Road to Vortex (FightBook MMA)", "Hun ChanReach’s story (FightBook MMA)": "រឿងរបស់ Hun ChanReach (FightBook MMA)", "How Road to Vortex leads to Vortex Pro League (FightBook MMA)": "ពី Road to Vortex ទៅ Vortex Pro League (FightBook MMA)",
 "Before the first Vortex card (Kampuchea Thmey, in Khmer)": "មុនកម្មវិធី Vortex ដំបូង (កម្ពុជាថ្មី)", "Koromak Chanreach’s first-round win (Kampuchea Thmey, in Khmer)": "Koromak Chanreach ឈ្នះក្នុងទឹកទីមួយ (កម្ពុជាថ្មី)", "The second gym in Sen Sok (Kampuchea Thmey, in Khmer)": "ក្លឹបទីពីរនៅសែនសុខ (កម្ពុជាថ្មី)", "Rin Saroth’s record (Tapology)": "ប្រវត្តិប្រកួតរបស់ Rin Saroth (Tapology)", "Rin Saroth’s GMA title (My Kun Khmer)": "ខ្សែក្រវាត់ GMA របស់ Rin Saroth (My Kun Khmer)",
 # Vortex Pro
 "Cambodia has its own pro MMA league. The first card brought in fighters from India, Iran, Angola and the Philippines.": "កម្ពុជាមានលីក MMA អាជីពផ្ទាល់ខ្លួនហើយ។ កម្មវិធីដំបូងមានអ្នកប្រយុទ្ធមកពីឥណ្ឌា អ៊ីរ៉ង់ អង់ហ្គោឡា និងហ្វីលីពីន។", "Next card: Friday, January 29, 2027": "កម្មវិធីបន្ទាប់៖ ថ្ងៃសុក្រ ទី ២៩ មករា ២០២៧", "Fighters and venue still to be announced": "អ្នកប្រយុទ្ធ និងទីកន្លែង នឹងប្រកាសតាមក្រោយ", "Watch the first card": "មើលកម្មវិធីដំបូង",
 "November 28, 2026, MPL Cambodia Arena in Phnom Penh. Seven fights.": "ថ្ងៃទី ២៨ វិច្ឆិកា ២០២៦ MPL Cambodia Arena ភ្នំពេញ។ ៧ គូ។", "Cambodia": "កម្ពុជា", "India": "ឥណ្ឌា", "Iran": "អ៊ីរ៉ង់", "Angola": "អង់ហ្គោឡា", "Philippines": "ហ្វីលីពីន", "The main event. Cambodia": "គូឯក។ កម្ពុជា", "Won in LION Championship on December 19": "ឈ្នះនៅ LION Championship ថ្ងៃទី ១៩ ធ្នូ", "The co-main event. Cambodia": "គូឯករង។ កម្ពុជា",
 "Takhellambam Netajit. India": "Takhellambam Netajit។ ឥណ្ឌា", "The main event. India": "គូឯក។ ឥណ្ឌា", "The co-main event. Iran": "គូឯករង។ អ៊ីរ៉ង់", "Watch it": "មើលការប្រកួត", "I won’t tell you who won. Pick a fight and find out.": "ខ្ញុំមិនប្រាប់ថាអ្នកណាឈ្នះទេ។ ជ្រើសរើសមួយ ហើយមើលខ្លួនឯង។", "The weigh-in and every face-off": "ថ្លឹងទម្ងន់ និងការប្រឈមមុខទាំងអស់",
 "The official poster of VPL 1, The Beginning: Rin Saroth against Iboyaima, November 28, MPL Cambodia Arena": "ផ្ទាំងរូបភាពផ្លូវការ VPL 1៖ Rin Saroth ទល់នឹង Iboyaima ថ្ងៃទី ២៨ វិច្ឆិកា MPL Cambodia Arena", "How it started": "ចាប់ផ្តើមដោយរបៀបណា", "Hun ChanReach was born in Brooklyn and moved to Cambodia in 2011. First he built the gym. Then he built the league.": "Hun ChanReach កើតនៅ Brooklyn ហើយមករស់នៅកម្ពុជាឆ្នាំ ២០១១។ ដំបូងគាត់បង្កើតក្លឹប។ បន្ទាប់មកគាត់បង្កើតលីក។",
 "There are two kinds of card. Road to Vortex is the local one, for new Cambodian fighters. Do well there and you can end up on Vortex Pro, against somebody who flew in to beat you.": "មានកម្មវិធីពីរប្រភេទ។ Road to Vortex ជាកម្មវិធីក្នុងស្រុក សម្រាប់អ្នកប្រយុទ្ធកម្ពុជាថ្មីៗ។ ធ្វើបានល្អនៅទីនោះ អ្នកអាចឡើងទៅ Vortex Pro ទល់នឹងអ្នកដែលជិះយន្តហោះមកដើម្បីយកឈ្នះអ្នក។",
 "The poster has a mistake, by the way. The woman who fought Chakora is Brookshield Imperial. They printed somebody else’s name under her.": "ផ្ទាំងរូបភាពនេះមានកំហុសមួយ។ នារីដែលប្រកួតជាមួយ Chakora គឺ Brookshield Imperial។ គេបោះពុម្ពឈ្មោះអ្នកផ្សេងក្រោមរូបនាង។", "See Road to Vortex": "មើល Road to Vortex", "Meet ChanReach": "ស្គាល់ ChanReach", "One card a month: local, then international.": "មួយខែមួយកម្មវិធី៖ ក្នុងស្រុក រួចអន្តរជាតិ។",
 "Seven fights. The videos are up there.": "៧ គូ។ វីដេអូនៅខាងលើ។", "Nine fights for new Cambodian talent, with our own Bam Bam. Free entry.": "៩ គូសម្រាប់អ្នកប្រយុទ្ធកម្ពុជាថ្មីៗ មាន Bam Bam របស់យើង។ ចូលមើលឥតគិតថ្លៃ។", "Back to the international card. The names go here as soon as they’re out.": "ត្រឡប់ទៅកម្មវិធីអន្តរជាតិ។ ឈ្មោះនឹងដាក់នៅទីនេះ ពេលគេប្រកាស។", "Follow the league": "តាមដានលីក",
 "What is Vortex Pro MMA League?": "Vortex Pro MMA League ជាអ្វី?", "Cambodia’s professional MMA league, started in 2026 by Hun ChanReach, who founded Cambodian Top Team in Phnom Penh. It puts Cambodian fighters against fighters from abroad.": "លីក MMA អាជីពរបស់កម្ពុជា ចាប់ផ្តើមឆ្នាំ ២០២៦ ដោយ Hun ChanReach ស្ថាបនិក Cambodian Top Team នៅភ្នំពេញ។ វានាំអ្នកប្រយុទ្ធកម្ពុជាទៅប្រកួតជាមួយអ្នកប្រយុទ្ធបរទេស។",
 "Who fought on the first Vortex Pro card?": "អ្នកណាខ្លះប្រកួតក្នុងកម្មវិធី Vortex Pro ដំបូង?", "When is the next Vortex Pro League card?": "កម្មវិធី Vortex Pro League បន្ទាប់ថ្ងៃណា?", "January 29, 2027. The fighters and the venue haven’t been announced yet.": "ថ្ងៃទី ២៩ មករា ២០២៧។ មិនទាន់ប្រកាសអ្នកប្រយុទ្ធ និងទីកន្លែងទេ។", "What does VPL stand for?": "VPL មានន័យថាអ្វី?", "Vortex Pro League. VPL 1 was the first card.": "Vortex Pro League។ VPL 1 ជាកម្មវិធីដំបូង។",
 "How does a fighter get on Vortex Pro League?": "ធ្វើម៉េចទើបបានប្រកួតនៅ Vortex Pro League?", "Do well at Road to Vortex, the local card that feeds it, or message Hun ChanReach. Joining a partner gym helps: The Jungle Grind in Ratanakiri is one, and training there is free for locals.": "ធ្វើឱ្យបានល្អនៅ Road to Vortex ឬផ្ញើសារទៅ Hun ChanReach។ ចូលក្លឹបដៃគូក៏ជួយដែរ៖ The Jungle Grind នៅរតនគិរីជាក្លឹបមួយក្នុងចំណោមនោះ ហើយអ្នកក្នុងតំបន់ហ្វឹកហាត់ឥតគិតថ្លៃ។",
 "Hun ChanReach’s story, with the VPL 1 poster (FightBook MMA)": "រឿងរបស់ Hun ChanReach និងផ្ទាំងរូបភាព VPL 1 (FightBook MMA)",
}
# stays in Latin letters: people, clubs, shows, networks
NAMES = {n for b in vortex.BOUTS for n in b[1:3]} | {n for b in vortexpro.BOUTS for n in (b[1], b[3])} | {n for n, _ in vortex.NAMES} | {"/", ".", "VS", "+1", "+5", "−3", "Road to Vortex", "Road to", "Vortex", "Vortex Pro", "Pro MMA League", "Hun ChanReach", "Rin Saroth", "TikTok", "Facebook", "Instagram", "YouTube", "ONE Championship",
    "Cambodian Top Team", "The Jungle Grind", "BAM Media", "FightBook MMA", "Zac Crush", "VPL 1, The Beginning", "Vortex Pro League", "My Kun Khmer", "AsiaWillTheKill"}
DIGITS = str.maketrans("0123456789", "០១២៣៤៥៦៧៨៩")
missing = []
def line(t):
    """One visible line in Khmer. Anything unknown is collected, and the build stops."""
    a, b = re.match(r"\s*", t)[0], re.search(r"\s*$", t)[0]; s = t.strip()
    if not s: return t
    def go(s):
        if s in KM: return KM[s]
        if s in NAMES: return s
        if s.startswith("Play: "): return "ចាក់៖ " + go(s[6:])
        if s.startswith("Filmed by "): return "ថតដោយ " + s[10:]
        if s.endswith(":") and s[:-1] in NAMES: return s
        if re.fullmatch(r"\((.+)\)", s) and s[1:-1] in NAMES: return s
        if (m := re.fullmatch(r"(\d+) seconds", s)): return m[1].translate(DIGITS) + " វិនាទី"
        if (m := re.fullmatch(r"(Main event, )?([\d.]+) kg", s)): return ("គូឯក " if m[1] else "") + m[2].translate(DIGITS) + " គីឡូ"
        if " vs " in s and all(x in NAMES for x in s.split(" vs ")): return s
        if s.startswith("Nine MMA fights: ") or s.startswith("VPL 1, “The Beginning”"):
            rows = vortex.BOUTS if s[0] == "N" else [(b[0], b[1], b[3]) for b in vortexpro.BOUTS]
            return ("MMA ៩ គូ៖ " if s[0] == "N" else "VPL 1 មាន ៧ គូ ថ្ងៃទី ២៨ វិច្ឆិកា ២០២៦ នៅភ្នំពេញ៖ ") + "; ".join(f"{r[1]} ទល់នឹង {r[2]} ({r[0].split()[0].translate(DIGITS)} គីឡូ)" for r in rows) + "។"
        missing.append(s); return s
    return a + go(s) + b
def translate(h):
    out = []
    for part in re.split(r"(<[^>]*>)", h):
        if part.startswith("<"):
            part = re.sub(r'\b(alt|aria-label|data-title|data-cheer)="([^"]+)"', lambda m: f'{m[1]}="{e_(line(html.unescape(m[2])))}"', part)
        elif part.strip(): part = e_(line(html.unescape(part)), quote=False)
        out.append(part)
    return "".join(out)
def links(h, me):   # the Khmer pages lead to each other, and back to English
    h = h.replace(f'href="/km/{me}/"', 'href="@@"').replace('href="/road-to-vortex/', 'href="/km/road-to-vortex/').replace('href="/vortex-pro/', 'href="/km/vortex-pro/').replace("https://thejunglegrind.com/bam-bam", "https://thejunglegrind.com/km/bam-bam")
    return h.replace('href="@@"', f'href="/{me}/"').replace('lang="km" hreflang="km"', 'lang="en" hreflang="en"').replace('data-lang="both"', 'data-lang="km"')
JS = {"'days'": "'ថ្ងៃ'", "'hours'": "'ម៉ោង'", "'min'": "'នាទី'", "'sec'": "'វិនាទី'", "'Time. '": "'អស់ម៉ោង! '", "'Play again'": "'លេងម្តងទៀត'", "'Send it'": "'ផ្ញើ'", "'Sending'": "'កំពុងផ្ញើ'", "'Someone'": "'អ្នកគាំទ្រម្នាក់'", "'Write your message first.'": "'សូមសរសេរសារសិន។'",
      "'That’s your best so far.'": "'ពិន្ទុល្អបំផុតរបស់អ្នក!'", "'Your best is '": "'ពិន្ទុល្អបំផុតរបស់អ្នកគឺ '", "'That didn’t send. Check your connection and try again. Your words are still here.'": "'ផ្ញើមិនទាន់បានទេ។ ពិនិត្យអ៊ីនធឺណិត ហើយសាកម្តងទៀត។ សាររបស់អ្នកនៅទីនេះដដែល។'",
      "'You could work on the farm.'": "'អ្នកអាចធ្វើការនៅចម្ការដូងបានហើយ។'", "'Not bad. He’d still make you do it again.'": "'មិនអន់ទេ។ ប៉ុន្តែគាត់នឹងឱ្យអ្នកធ្វើម្តងទៀត។'", "'Bam Bam is being very polite about it.'": "'Bam Bam មិនហ៊ាននិយាយអ្វីទេ។'"}
def script(s):
    for a, b in JS.items(): s = s.replace(a, b)
    return s

PAGES = [("road-to-vortex", vortex, "Road to Vortex៖ គូប្រកួត វីដេអូថ្លឹងទម្ងន់ និងអ្នកប្រយុទ្ធ | Zac Crush", "Road to Vortex ថ្ងៃទី ២៨ ធ្នូ ២០២៦ នៅ MPL Arena ភ្នំពេញ៖ លទ្ធផលប្រកួតអាជីពលើកដំបូងរបស់ Bam Bam គូប្រកួតទាំង ៩ និងវីដេអូថ្លឹងទម្ងន់។", vortex.SCRIPT + "\n" + fightweek.GAME_JS),
         ("vortex-pro", vortexpro, "Vortex Pro MMA League៖ អ្នកប្រយុទ្ធ កម្មវិធីដំបូង និងវីដេអូ | Zac Crush", "Vortex Pro MMA League នៅភ្នំពេញ៖ អ្នកប្រយុទ្ធទាំងអស់ក្នុងកម្មវិធីដំបូង វីដេអូប្រកួត និងកម្មវិធីបន្ទាប់ ថ្ងៃទី ២៩ មករា ២០២៧។", vortexpro.SCRIPT)]
def alternates(rel):
    f = ROOT / rel; s = f.read_text(); base = rel.replace("km/", "").replace("index.html", "")
    tags = "".join(f'\n  <link rel="alternate" hreflang="{l}" href="{SITE}/{p}{base}">' for l, p in (("en", ""), ("km", "km/"), ("x-default", "")))
    s = re.sub(r'(<link rel="canonical"[^>]*>)', lambda m: m[1] + tags, s, count=1)
    if rel.startswith("km/"): s = s.replace('<html lang="en">', '<html lang="km">', 1)
    f.write_text(s)
for key, mod, title, desc, js in PAGES:
    U = f"{SITE}/km/{key}/"
    page = {"@type": "WebPage", "@id": U + "#page", "url": U, "name": title, "description": desc, "inLanguage": "km", "isPartOf": {"@id": website["@id"]}, "translationOfWork": {"@id": f"{SITE}/{key}/#page"}, "author": {"@id": SITE + "/#zac"}, "breadcrumb": {"@id": U + "#breadcrumb"}, "datePublished": "2026-12-27", "dateModified": "2026-12-27", "primaryImageOfPage": mod.OG}
    main = links(translate(re.sub(r'\n *<p class="km-[hp]" lang="km">[^<]*</p>', '', mod.main)), key)   # the Khmer under the English is for the English page
    if missing: raise SystemExit("khmer.py needs a Khmer line for:\n  " + "\n  ".join(dict.fromkeys(missing)))
    render(f"km/{key}/index.html", U, title, desc, "website", mod.OG, KM["Who wins?"] if False else title, [person, website, page, *press, crumbs([("Zac Crush", SITE + "/"), (title.split("៖")[0], U)])], main, script(js), "vx")
    alternates(f"{key}/index.html"); alternates(f"km/{key}/index.html")
print("built the Khmer Vortex pages")
