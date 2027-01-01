"""Builds /road-to-vortex/ (Zac, Dec 27, 2026: "put all the videos on the website under a new page called Vortex, the Road to Vortex. Make this page the same colors and scheme
and everything about Vortex", link Hun ChanReach, Cambodian Top Team and the rest, "pull all the major fighters from that promotion", "make it look awesome").

- The one page in Vortex's own black, red and gold (`body.vx` in site.css), taken from the official poster. Header and footer turn black with it. No blue booking band here.
- Films have no words on the picture (Zac, Dec 27). The phone clips are small Telegram copies: swap in the originals under the same names if he sends them.
- The card, weights and order come from the official poster; the fighters' pictures are cut from it. BOUTS is the list.
- Bam Bam's result (Zac, Dec 29, 2026): all three rounds, an official loss. RESULT prints it under his bout and #result tells it. The official result always comes first; the stand-ups are Zac's own account.
  What the promoter says there is from Zac's recorded interview with him, word for word. What he said off camera stays off the site (Zac, Dec 29, 2026). He won Takedown of the Night (Zac, the same day). No other bout has a result yet. His opponent is young: be kind, and never give an age.
- The man beside Bam Bam at the weigh-in isn't named: Zac hasn't said who he is.
- Fighters' accounts (Zac, Dec 27, 2026: "add social profiles of all the fighters of the road to vortex and put them on the page"): WHO. Link one only when it is clearly the fighter's own (tagged or linked by ChanReach, the team, a promotion or a record site).
  Same-name profiles are not enough. Nobody who may be under 18 gets a personal link: the team page stands in. A fighter with no page gets a "Know the page?" link that opens a WhatsApp message to Zac.
- /vortex-pro/ (vortexpro.py) borrows the pieces below: btn, who, tube9, SCRIPT.
"""
import hashlib, json
from urllib.parse import quote
from interviews import answers, sources
from shell import DATA, PLAY, ROOT, SITE, Z, crumbs, e_, faq, iso, person, pic, press, render, website
import fightweek, nav

nl = "\n"; U = f"{SITE}/road-to-vortex/"; UP = "2026-12-27"; V = "/assets/video/"
TITLE = "Road to Vortex: Bam Bam’s Result, Fight Card & Videos | Zac Crush"
DESC = "Road to Vortex, December 28, 2026, MPL Arena, Phnom Penh: how Bam Bam’s first pro fight went, the nine MMA fights, the weigh-in videos and the people behind Vortex."
OG = f"{SITE}/assets/og/road-to-vortex.jpg"
RESULT = "Lost by decision, three rounds"      # Zac, Dec 29, 2026
FB_CHAN = "https://www.facebook.com/HunChanReachOfficial/"; FB_CTT = "https://www.facebook.com/CambodianTopTeam/"; IG_CTT = "https://www.instagram.com/cambodiantopteam/"
POST = "https://www.facebook.com/kun.khmer.3/posts/the-official-road-to-vortex-fight-card-rtv-dont-forget-to-come-and-join-our-even/29531036316553947/"
FBK = "https://www.fightbookmma.com/"
def ver(n): return f"{V}{n}?v={hashlib.sha1((ROOT / 'assets/video' / n).read_bytes()).hexdigest()[:8]}"

# (weight, left, right, pictures), in the poster's order
BOUTS = [("45 kg", "Sambath Kimleang", "Deth Srey Yal", "kimleang", "srey-yal"), ("56 kg", "Srun Mesa", "Meas Seyha", "mesa", "seyha"),
         ("48 kg", "Bhimantak Chanreach", "Toun Makara", "bhimantak", "makara"), ("48 kg", "Vamanak Chanreach", "Mom Rotha", "vamanak", "rotha"),
         ("53 kg", "Varantak Chanreach", "Bam Bam", "varantak", "bam-bam"), ("51 kg", "Den Nenfung", "Ricky Vannada", "nenfung", "vannada"),
         ("65 kg", "Chan Heng", "Sarith Bunnin", "heng", "bunnin"), ("70 kg", "Hat Phy", "Nam Morak", "phy", "morak"), ("56 kg", "Morn Daneth", "Jedi", "daneth", "jedi")]
# our films: (file, seconds, heading, line, structured-data name and description)
FILMS = [("vortex-weigh-in", 42, "The weigh-in", "Fighters on the scale, ChanReach in the middle of it, and Bam Bam dressed for home.", "Road to Vortex weigh-in in Phnom Penh, December 27, 2026", "The Road to Vortex weigh-in at MPL Arena in Phnom Penh on December 27, 2026: the fighters on the scale, Hun ChanReach, and Bam Bam’s face-off with Varantak Chanreach."),
         ("vortex-bam-bam-walks-in", 23, "Bam Bam walks in", "Red headband, white beads, crossbow. Then he steps on the scale.", "Bam Bam walks into the Road to Vortex weigh-in", "Bam Bam walks into the Road to Vortex weigh-in in traditional dress with a crossbow, steps on the scale and faces Varantak Chanreach."),
         ("vortex-raw-face-off", 53, "The whole face-off", "Straight off the phone, no cuts, the way the room saw it.", "Bam Bam and Varantak Chanreach face off, uncut", "The uncut phone video of Bam Bam’s walk-in, weigh-in and face-off with Varantak Chanreach before Road to Vortex, December 27, 2026.")]
RAW = [("vortex-raw-bam-bam-scale", 24, "On the scale", "Early in the day, in the event shirt."), ("vortex-raw-chanreach", 13, "Hun ChanReach", "The man who started it all, in Khmer."), ("vortex-raw-press-table", 82, "The press table", "All the fighters in one line."),
       ("vortex-raw-briefing", 18, "The briefing", "The fighters line up and listen."), ("vortex-raw-gathered", 7, "Shoulder to shoulder", "Look at the backs of those shirts."), ("vortex-raw-scale-1", 19, "Next up", "Fists up for the camera."),
       ("vortex-raw-scale-2", 6, "Checking the number", "Three people with one list."), ("vortex-raw-scale-3", 7, "Made it", "Still as a statue."), ("vortex-raw-scale-4", 11, "Shirt off", "Every gram counts."), ("vortex-raw-crowd", 12, "The room", "Fighters, coaches and a lot of phones.")]
STORY = [("bam-bam-the-deal", 49, "The deal", "The day we met. Swim to that island, wrestle me, and you can be a fighter.", "The day Zac Crush met Bam Bam, a coconut farmer in Ratanakiri", "At a coconut farm on the Sesan River in Ratanakiri, Cambodia, Zac Crush offers Bam Bam a deal: swim to the island, wrestle, and he can become a fighter."),
         ("bam-bam-swim", 31, "Seven weeks later", "He struggled to swim 300 meters. Now it’s 800 across the lake and 800 back.", "Bam Bam’s morning swim across Yeak Laom", "Just after daybreak at Yeak Laom lake in Ratanakiri, Zac Crush explains how far Bam Bam has come in the water in seven weeks."),
         ("bam-bam-coconut", 32, "His old job", "No rope. One coconut in his teeth.", "Bam Bam climbs down a palm with a coconut in his teeth", "Bam Bam climbs down a palm tree in Ratanakiri with a coconut in his mouth, and Zac Crush drinks it in a hammock."),
         ("bam-bam-mushroom", 15, "He saves my life", "I found a beautiful mushroom. He had an opinion.", "Bam Bam stops Zac Crush from eating a mushroom", "In the forest in Ratanakiri, Zac Crush finds a mushroom and Bam Bam tells him no.")]
# on The Jungle Grind's YouTube: (id, seconds, date, short title, description), oldest first
TUBE = [("JSbZ8FUWVfo", 85, "2026-12-14", "Are we crazy for doing this?", "Fourteen days before Road to Vortex, Zac Crush asks if Bam Bam is ready for his pro MMA debut."), ("CcElYtIz4PA", 32, "2026-12-16", "Twelve days out", "Bam Bam trains takedowns, the heavy bag and the lake, twelve days before his pro MMA debut."),
        ("BRkm3U8KRhk", 49, "2026-12-17", "By kayak to a fight on an island", "Zac Crush and Bam Bam kayak down the Sesan River for a fight on Koh Rai Island."), ("2KcOKHHd9bA", 23, "2026-12-21", "All of Ratanakiri is behind him", "The team in Banlung sends Bam Bam off to Road to Vortex."),
        ("2xo4qQam8m4", 84, "2026-12-23", "Thanks, ChanReach", "Zac Crush thanks Hun ChanReach for putting Bam Bam on the Road to Vortex card."), ("XPTmuAVczN4", 32, "2026-12-25", "What it means to the Tampuon", "Why Bam Bam’s pro debut matters to the Tampuon people of Ratanakiri."),
        ("YYQDNzWUKZU", 91, "2026-12-25", "Coconut farmer to pro fighter", "Bam Bam’s road from a coconut farm to Road to Vortex in under two months."),
        ("nACpicLzPs4", 38, "2026-12-27", "There are more of us coming", "In Khmer: Bam Bam came from Ratanakiri to fight in Phnom Penh, and more fighters from the province are on their way.")]
NAMES = [("Koromak Chanreach", "Beat Amir Abdoli in the first round in the co-main event."), ("Athichey Chanreach", "On the first card with Rin Saroth, from ChanReach’s team."), ("Iboyaima", "Came to Phnom Penh to headline against Rin Saroth."),
         ("Amir Abdoli", "Came from Iran for the co-main event."), ("Sor Sey", "ChanReach’s fighter. A winner in ONE Championship in 2018."), ("Khon Sichan", "The same year, the same team, another win in ONE.")]
FOLLOW = [("big", "Facebook", "Hun ChanReach", FB_CHAN), ("big", "Facebook", "Cambodian Top Team", FB_CTT),
          ("", "Instagram", "Cambodian Top Team", IG_CTT), ("", "Facebook", "The official fight card", POST), ("", "YouTube", "The Jungle Grind", "https://www.youtube.com/@TheJungleGrindWithZac"), ("", "TikTok", "The Jungle Grind", "https://www.tiktok.com/@thejunglegrindwithzac"),
          ("", "Facebook", "The Jungle Grind", "https://www.facebook.com/thejunglegrindwithzac/"), ("", "Instagram", "The Jungle Grind", "https://www.instagram.com/thejunglegrindwithzac/"), ("", "TikTok", "BAM Media", nav.BAM_LINKS[0][1]), ("", "Facebook", "BAM Media", nav.BAM_LINKS[1][1]),
          ("", "Facebook", "Bokator Club, Siem Reap: three on this card", "https://www.facebook.com/profile.php?id=61551749613867"), ("", "Facebook", "The Battle Ground, Phnom Penh", "https://www.facebook.com/people/The-Battle-Ground/61584184846161/"), ("", "Facebook", "FightBook MMA", "https://www.facebook.com/FightBookMMA"), ("", "YouTube", "Zac Crush", "https://www.youtube.com/@zac_crush"), ("", "Instagram", "Zac Crush", "https://www.instagram.com/zaccrush_/"), ("", "Facebook", "Zac Crush", "https://www.facebook.com/crushza")]
READ = [("The fight card, and how to be there", FBK + "road-to-vortex-december-28-2026-fight-card/"), ("From Brooklyn to the cage in Phnom Penh: Hun ChanReach", FBK + "hun-chanreach-cambodia-vortex-mma/"), ("How to get a fight in Vortex", FBK + "how-to-fight-cambodia-road-to-vortex/"),
        ("The media team that made Cambodia care about Bam Bam", FBK + "bam-media-bam-bam-cambodia-mma-story/"), ("Our gym at the end of the road", FBK + "jungle-grind-free-mma-training-cambodia/")]
SRC = [("The official Road to Vortex fight card, posted by Hun ChanReach (Facebook)", POST), ("The Road to Vortex fight card (FightBook MMA)", READ[0][1]), ("Hun ChanReach’s story (FightBook MMA)", READ[1][1]), ("How Road to Vortex leads to Vortex Pro League (FightBook MMA)", READ[2][1]),
       ("Before the first Vortex card (Kampuchea Thmey, in Khmer)", "https://www.kampucheathmey.com/sports/1220368"), ("Koromak Chanreach’s first-round win (Kampuchea Thmey, in Khmer)", "https://www.kampucheathmey.com/sports/1221596"),
       ("The second gym in Sen Sok (Kampuchea Thmey, in Khmer)", "https://www.kampucheathmey.com/sports/1228701"), ("Rin Saroth’s record (Tapology)", "https://www.tapology.com/fightcenter/fighters/79040-ren-sarith"), ("Rin Saroth’s GMA title (My Kun Khmer)", "https://mykunkhmer.com/rin-saroth/")]
QA = [("Who fought at Road to Vortex on December 28, 2026?", "Nine MMA fights: " + "; ".join(f"{a} against {b} at {kg}" for kg, a, b, *_ in BOUTS) + ".", None),
      ("Did Bam Bam win at Road to Vortex?", "No. He went all three rounds with Varantak Chanreach at 53 kg and lost the decision. It was Bam Bam’s first professional MMA fight. His coach, Zac Crush, says the referees kept standing the fight up when Bam Bam was on top. Bam Bam won Takedown of the Night.", None),
      ("When and where was Road to Vortex?", "On Monday, December 28, 2026, at MPL Arena on 60 Metre Road in Phnom Penh. Entry was free.", None),
      ("What is the difference between Road to Vortex and Vortex Pro League?", "Road to Vortex is the local card, made to build new Cambodian fighters. Vortex Pro League is the international card. A fighter who does well on the first can earn a place on the second. The next Vortex Pro League card is January 29, 2027.", None),
      ("Who are the biggest names to fight for Vortex so far?", "Rin Saroth headlined the first card on November 28, 2026, against Iboyaima. He won the Gods of Martial Arts title at 63 kg in December 2025, and he has won in ONE Championship. Koromak Chanreach beat Amir Abdoli in the first round the same night.", None)]

def screen(f, label, eager=""):
    vtt = f' data-vtt="{V}{f}.vtt"' if (ROOT / f"assets/video/{f}.vtt").exists() else ""
    return f'<div class="screen9"><button class="facade" type="button" data-src="{ver(f + ".mp4")}"{vtt} data-title="{e_(label)}" aria-label="Play: {e_(label)}"><img src="{ver(f + ".jpg")}" alt="" width="540" height="960" loading="lazy" decoding="async">{PLAY}</button></div>'
def film(x): f, s, h, p, *_ = x; return f'          <li id="{f}">{screen(f, h)}<h3>{e_(h)}</h3><p>{e_(p)} <span class="len">{s} seconds</span></p></li>'
def tube(x): i, s, d, h, _ = x; return f'          <li><div class="screen9"><button class="facade" type="button" data-id="{i}" data-title="{e_(h)}" aria-label="Play: {e_(h)}"><img src="https://i.ytimg.com/vi/{i}/oar2.jpg" alt="" width="540" height="960" loading="lazy" decoding="async">{PLAY}</button></div><h3>{e_(h)}</h3></li>'
def bout(b):
    kg, x, y, a, c = b; ours = y == "Bam Bam"; W = json.loads((DATA / "vortex_faces.json").read_text())
    img = lambda n, k: f'<img class="{k}" src="/assets/img/z/vx-f-{n}.webp" alt="" width="{W[n]}" height="420" loading="lazy" decoding="async">'
    note = f"<small>{e_(RESULT or 'Our fighter. His pro debut')}</small>" if ours else ""
    return f'          <li class="vx-bout{" ours" if ours else ""}"><span class="kg"><span>{kg}</span></span>{img(a, "a")}<span class="vx-name">{e_(x)}</span><span class="vs" aria-label="against">VS</span><span class="vx-name">{e_(y)}{note}</span>{img(c, "b")}</li>'
CTT = [("Cambodian Top Team", FB_CTT)]
# whose page is whose: (picture, name, line, [(label, address)]). The ones we're sure of come first
WHO = [("bam-bam", "Bam Bam", "53 kg. Our fighter", [("His page", "https://thejunglegrind.com/bam-bam"), ("TikTok", "https://www.tiktok.com/@thejunglegrindwithzac"), ("Facebook", "https://www.facebook.com/thejunglegrindwithzac/")]),
       ("jedi", "Jedi", "56 kg. Saw Jedidiah", [("Facebook", "https://www.facebook.com/jedidiah.lay.5")]),
       ("heng", "Chan Heng", "65 kg. “The Python”", [("ONE Championship", "https://www.onefc.com/athletes/chan-heng/"), ("His record", "https://www.sherdog.com/fighter/Chan-Heng-140291")]),
       ("daneth", "Morn Daneth", "56 kg", [("His record", "https://www.tapology.com/fightcenter/fighters/592174-morn-daneth"), *CTT]),
       ("varantak", "Varantak Chanreach", "53 kg", CTT), ("bhimantak", "Bhimantak Chanreach", "48 kg", CTT), ("vamanak", "Vamanak Chanreach", "48 kg", CTT),
       *[(k, n, kg, []) for kg, a, b, x, y in BOUTS for n, k in ((a, x), (b, y)) if n in ("Sambath Kimleang", "Deth Srey Yal", "Srun Mesa", "Meas Seyha", "Toun Makara", "Mom Rotha", "Den Nenfung", "Ricky Vannada", "Sarith Bunnin", "Hat Phy", "Nam Morak")]]
def who(rows, show, faces="vortex_faces.json", pre="vx-f-"):
    """The fighters with their pages. No page yet: a link that opens a message to Zac."""
    W = json.loads((DATA / faces).read_text()); ask = lambda n: "https://wa.me/15406180904?text=" + quote(f"Hi Zac, this is the page for {n} from {show}: ")
    def links(n, ls): return "".join(f'<a href="{u}" target="_blank" rel="noopener"><span class="sr-only">{e_(n)}: </span>{e_(t)}</a>' for t, u in ls) or f'<a class="ask" href="{ask(n)}" target="_blank" rel="noopener">Know the page? Send it<span class="sr-only"> ({e_(n)})</span></a>'
    return f'''        <ul class="vx-who">
{nl.join(f'          <li><span class="face"><img src="/assets/img/z/{pre}{k}.webp" alt="" width="{W[k]}" height="420" loading="lazy" decoding="async"></span><span class="vx-name">{e_(n)}</span><p>{e_(p)}</p>{links(n, ls)}</li>' for k, n, p, ls in rows)}
        </ul>'''
KMBTN = lambda key: f'<a class="btn lang" href="/km/{key}/" lang="km" hreflang="km"><span>អានជាភាសាខ្មែរ</span></a>'
# "Who wins?" (Zac, Dec 27, 2026). The same game and the same count as thejunglegrind.com/bam-bam: assets/js/predict.js and css/predict.css are copies of that site's files. It closes itself at 7:30 pm on fight night.
# Everybody's picks (Zac, Dec 28, 2026: "allow share picks on the site for all to see, kinda like the da lat superfights", "khmer and english, khmer under"). Only people who press "Put me on the wall" are shown.
# UNDER is the Khmer line under an English one, on the English page only: khmer.py takes it out.
UNDER = lambda k, t: f'        <p class="km-{k}" lang="km">{t}</p>'
PREDICT = f'''    <section class="vx-pick" id="predict" aria-labelledby="h-pick">
      <link rel="stylesheet" href="/assets/css/predict.css?v={hashlib.sha1((ROOT / "assets/css/predict.css").read_bytes()).hexdigest()[:8]}">
      <div class="wrap">
        <h2 id="h-pick">Who did you pick?</h2>
{UNDER("h", "អ្នកបានទាយអ្នកណា?")}
        <p>Picks closed when the fights started. Varantak won by decision.</p>
{UNDER("p", "ការទាយបានបិទពេលការប្រកួតចាប់ផ្តើម។ Varantak ឈ្នះពិន្ទុ។")}
        <div data-predict data-wall data-lang="both" data-img="/assets/img/predict/" data-poster-a="/assets/img/z/vx-portrait-960.webp" data-poster-b="/assets/img/z/vx-faceoff-801.webp"></div>
      </div>
    </section>

    <section class="vx-pick vx-picks" id="picks" aria-labelledby="h-picks">
      <div class="wrap">
        <h2 id="h-picks">Everybody’s picks</h2>
{UNDER("h", "ជម្រើសរបស់អ្នកទាំងអស់គ្នា")}
        <div data-picks></div>
      </div>
      <script src="/assets/js/predict.js?v={hashlib.sha1((ROOT / "assets/js/predict.js").read_bytes()).hexdigest()[:8]}" defer></script>
    </section>'''
# The full fight (Zac, Dec 29, 2026: "add a full fight video of bam bam's fight"): the official livestream, played here from Bayon TV's own YouTube channel at Bam Bam's walkout. (Until Dec 31, 2026 it was the promotion's copy on Facebook, video 1797427822102602, which can't be embedded: its player stayed black. YouTube's times are 13 to 17 seconds later.) The broadcast belongs to them and BTV, so no copy of it is hosted here without their OK.
LIVE = "xRyDJPANL5w"
def btn(u, t, k="", out=False): return f'<a class="btn{" " + k if k else ""}" href="{u}"{" target=" + chr(34) + "_blank" + chr(34) + " rel=" + chr(34) + "noopener" + chr(34) if out else ""}><span>{e_(t)}</span></a>'
order = [b for b in BOUTS if b[2] == "Bam Bam"] + [b for b in BOUTS if b[2] != "Bam Bam"]

main = f'''    <section class="vx-hero" aria-labelledby="h-vx">
      <canvas id="vx-swirl" aria-hidden="true"></canvas>
      <div class="wrap">
        <div>
          <nav class="crumbs" aria-label="Breadcrumb"><a href="/schedule/">Schedule</a><span aria-hidden="true">/</span><span aria-current="page">Road to Vortex</span></nav>
          <h1 id="h-vx"><span>Road to </span><span>Vortex</span></h1>
          <p class="lede">Nine MMA fights in Phnom Penh. One of them was Bam Bam’s first as a professional. He went all three rounds and lost the decision.</p>
          <ul class="vx-when"><li><b>Monday, December 28, 2026</b></li><li>MPL Arena, 60 Metre Road, Phnom Penh</li></ul>
          <div class="btns">{btn("#result", "How it went", "primary")}{btn("#picks", "Everybody’s picks")}{btn("#weigh-in", "Watch the weigh-in")}{KMBTN("road-to-vortex")}</div>
        </div>
        <div class="vx-edge"><div class="vx-reel"><video id="vx-loop" muted loop playsinline preload="none" width="720" height="1280" poster="{ver("vortex-hero.jpg")}" data-src="{ver("vortex-hero.mp4")}" aria-label="Bam Bam walks to the scale in traditional dress with a crossbow, then faces his opponent"></video></div></div>
      </div>
    </section>

    <section id="result" aria-labelledby="h-res">
      <div class="wrap vx-two">
        <div class="vx-pic p45">{pic("vx-faceoff", "(max-width: 760px) 100vw, 47vw")}</div>
        <div>
          <h2 id="h-res">How it went</h2>
          <p class="lede">Bam Bam fought all three rounds and lost the decision. That makes him 0-1 as a professional. He won Takedown of the Night.</p>
          <p>The referees kept standing them up when he was on top. The official result is a win for Varantak Chanreach. Hun ChanReach, the promoter, told me about Bam Bam on camera: “Technically no experience, and then he took on almost an elite striker. So he did good.”</p>
          <p>Two months ago Bam Bam had never trained. On December 28 he went the distance in a professional MMA fight.</p>
          <p>I’m grateful to Hun ChanReach for letting Bam Bam in. He treated him well, and he treated our team well. We can’t wait for the next one.</p>
          <div class="btns">{btn("#full-fight", "Watch the full fight", "primary")}{btn("/bam-bam/", "Everything about Bam Bam")}{btn("/articles/how-long-to-train-before-first-mma-fight/", "Two months to a pro fight")}{btn("#bam-corner", "Say something to Bam Bam")}</div>
        </div>
      </div>
      <div class="wrap vx-full" id="full-fight">
        <h3>The full fight</h3>
        <p>This is the official livestream, from Bayon TV’s channel. Bam Bam walks out at 1:28:05, round one starts at 1:34:54 and the decision is at 1:57:25.</p>
        <div class="vx-stage"><button type="button" data-live="{LIVE}" data-t="5285" aria-label="Play Bam Bam’s full fight">{pic("vx-scale", "(max-width: 1240px) 100vw, 1160px")}{PLAY}</button></div>
        <p class="vx-else">Not playing? <a href="https://www.youtube.com/watch?v={LIVE}&amp;t=5285s" target="_blank" rel="noopener">Open it on YouTube</a>.</p>
      </div>
    </section>

{PREDICT}

    <section id="weigh-in" aria-labelledby="h-wi">
      <div class="wrap">
        <div class="head-row"><h2 id="h-wi">The weigh-in</h2><p>December 27, 2026. Most people bring a towel. Bam Bam brought a crossbow.</p></div>
        <ul class="vx-films">
{nl.join(film(x) for x in FILMS)}
        </ul>
        <div class="vx-sub"><h3>Straight off the phone</h3><p>Ten more clips from the same day, uncut.</p>
        <ul class="vx-rail" tabindex="0" aria-label="Phone clips from the weigh-in">
{nl.join(film(x) for x in RAW)}
        </ul></div>
      </div>
    </section>

    <section class="vx-glow" id="card" aria-labelledby="h-card">
      <div class="wrap">
        <div class="head-row"><h2 id="h-card">The fight card</h2><p>Every weight is a catchweight. Every name is on the way up.</p></div>
        <ul class="vx-card">
{nl.join(bout(b) for b in order)}
        </ul>
        <div class="vx-sub" id="follow-the-fighters"><h3>Follow the fighters</h3><p>Every fighter we could find. If one is missing and you know the page, tap it and send it to me.</p>
{who(WHO, "Road to Vortex")}
        </div>
        <div class="vx-post">
          <a class="pic" href="{POST}" target="_blank" rel="noopener" aria-label="The official fight card post on Facebook">{pic("vx-poster", "(max-width: 760px) 100vw, 45vw")}</a>
          <div><h2>The official poster</h2><p>Nine fights in one night, and entry was free.</p><div class="btns">{btn(POST, "The post on Facebook", "primary", True)}{btn(FBK + "road-to-vortex-december-28-2026-fight-card/", "The preview on FightBook", "", True)}</div></div>
        </div>
      </div>
    </section>

    <section id="bam-bam" aria-labelledby="h-bb">
      <div class="wrap">
        <div class="vx-two">
          <div class="vx-pic p45">{pic("vx-portrait", "(max-width: 760px) 100vw, 47vw")}</div>
          <div>
            <h2 id="h-bb">Bam Bam</h2>
            <p class="lede">I met him on a coconut farm on the Sesan River. He had never trained a day in his life.</p>
            <p>He’s Tampuon, from Ratanakiri in the far northeast of Cambodia. I offered him a deal: swim to that island with me, wrestle me, and if you’ve got it, you can be a fighter. Then we jumped in the river.</p>
            <p>His first grappling match went badly. He got on the night bus home, and he came back to the mats. On December 28 he fought Varantak Chanreach at MPL Arena, at 53 kg. He went three rounds, lost the decision and won Takedown of the Night.</p>
            <div class="btns">{btn("/play/", "Play his story", "primary")}{btn("https://thejunglegrind.com/bam-bam", "His page", "", True)}{btn("/the-jungle-grind/bam/", "BAM Media, his sponsor")}</div>
          </div>
        </div>
        <div class="vx-sub"><h3>How he got here</h3><p>Four days from the last two months.</p>
        <ul class="vx-rail" tabindex="0" aria-label="Bam Bam’s story in four videos">
{nl.join(film(x) for x in STORY)}
        </ul></div>
        <div class="vx-sub"><h3>The last two weeks</h3><p>From The Jungle Grind’s YouTube, in order. <a class="lnk" href="https://www.youtube.com/playlist?list=PLIDKPaYuivR0" target="_blank" rel="noopener">Play them all</a>.</p>
        <ul class="vx-rail" tabindex="0" aria-label="The road to the fight, on YouTube">
{nl.join(tube(x) for x in TUBE)}
        </ul></div>
      </div>
    </section>

{fightweek.corner()}

    <section class="vx-glow" id="fighters" aria-labelledby="h-rs">
      <div class="wrap">
        <div class="vx-two flip">
          <div class="vx-pic">{pic("gma-stage", "(max-width: 760px) 100vw, 50vw")}</div>
          <div>
            <h2 id="h-rs">Rin Saroth</h2>
            <p class="lede">He headlined the very first Vortex card, on November 28, 2026.</p>
            <p>He fights for Cambodian Top Team. He has won in ONE Championship, and on December 27, 2025 he went five rounds with Vietnam’s Nguyen Vu to take the Gods of Martial Arts title at 63 kg. The photo is from GMA 09, a fight earlier: that’s me with the mic, asking him how a win feels.</p>
            <div class="btns">{btn("https://www.tapology.com/fightcenter/fighters/79040-ren-sarith", "His record", "primary", True)}{btn("/vortex-pro/", "All of Vortex Pro")}</div>
          </div>
        </div>
        <ul class="vx-names" aria-label="More fighters from Vortex and Cambodian Top Team">
{nl.join(f'          <li><span class="vx-name">{e_(n)}</span><p>{e_(p)}</p></li>' for n, p in NAMES)}
        </ul>
      </div>
    </section>

    <section id="chanreach" aria-labelledby="h-hc">
      <div class="wrap vx-two">
        <div class="vx-pic p11" id="talk"><button class="facade" type="button" data-src="{V}talk-hun-chanreach.mp4" data-vtt="{V}talk-hun-chanreach.vtt" data-title="Hun ChanReach, Face to Face with Zac Crush" aria-label="Play: Hun ChanReach, Face to Face with Zac Crush">{pic("talk-hun-chanreach", "(max-width: 760px) 100vw, 47vw")}{PLAY}</button></div>
        <div>
          <h2 id="h-hc">Hun ChanReach</h2>
          <p class="lede">Born in Brooklyn to Khmer parents. Moved to Cambodia in 2011, when there was almost no MMA here. So he built it.</p>
          <p>First the gym, Cambodian Top Team. Then the league, Vortex. Next is a second gym of more than a hectare in Phnom Penh’s Sen Sok district, planned for the end of 2027.</p>
          <p>He gave Bam Bam his shot. Press play and meet him. There’s a cat.</p>
          <div class="btns">{btn(FB_CHAN, "ChanReach on Facebook", "primary", True)}{btn("/gyms/cambodia/cambodian-top-team/", "Inside his gym")}</div>
        </div>
      </div>
    </section>

    <section class="vx-glow" id="follow" aria-labelledby="h-fo">
      <div class="wrap">
        <div class="head-row"><h2 id="h-fo">Follow everybody</h2><p>The people who put on the fights, and the people who tell you about them.</p></div>
        <ul class="vx-follow">
{nl.join(f'          <li{" class=" + chr(34) + c + chr(34) if c else ""}><a href="{u}" target="_blank" rel="noopener"><span class="net">{n}</span><b>{e_(w)}</b></a></li>' for c, n, w, u in FOLLOW)}
        </ul>
      </div>
    </section>

    <section id="next" aria-labelledby="h-nx">
      <div class="wrap">
        <div class="head-row"><h2 id="h-nx">Win here, go there</h2><p>A card every month: local, then international. That’s the road.</p></div>
        <ol class="vx-road">
          <li><time datetime="2026-11-28">Nov 28</time><h3><a class="lnk" href="/vortex-pro/#card">VPL 1, The Beginning</a></h3><p>The first card. Cambodians against fighters from India, Iran and the Philippines.</p></li>
          <li class="here"><time datetime="2026-12-28">Dec 28</time><h3>Road to Vortex</h3><p>Nine fights for new Cambodian talent, at MPL Arena.</p></li>
          <li><time datetime="2027-01-29">Jan 29</time><h3><a class="lnk" href="/vortex-pro/">Vortex Pro League</a></h3><p>The international card. Do well at Road to Vortex and you could be on it.</p></li>
        </ol>
        <div class="vx-post">
          <div><h2>Want to fight?</h2><p>Message ChanReach. Or come and train with us in Ratanakiri: it’s free for locals, and The Jungle Grind is a Vortex partner gym.</p><div class="btns">{btn(FB_CHAN, "Message ChanReach", "primary", True)}{btn("/book/", "Talk to me")}</div></div>
          <div><h3>Read more on FightBook MMA</h3><ul class="srcs">
{nl.join(f'            <li><a href="{u}" target="_blank" rel="noopener">{e_(t)}</a></li>' for t, u in READ)}
          </ul></div>
        </div>
      </div>
    </section>

{answers(QA)}

{sources(SRC)}'''

SCRIPT = '''    // Videos: each loads only when someone presses play. One at a time.
    (function () {
      function hush(me) { document.querySelectorAll('main video[controls]').forEach(function (o) { if (o !== me) o.pause(); }); document.querySelectorAll('main iframe').forEach(function (f) { if (f !== me) f.src = 'about:blank'; }); }
      document.querySelectorAll('[data-live]').forEach(function (b) { b.addEventListener('click', function () {      // YouTube's own player, at Bam Bam's walkout
        var x = document.createElement('iframe'); hush(x); x.title = b.getAttribute('aria-label'); x.allow = 'autoplay; clipboard-write; encrypted-media; picture-in-picture; web-share; fullscreen'; x.allowFullscreen = true;
        x.referrerPolicy = 'strict-origin-when-cross-origin'; x.src = 'https://www.youtube-nocookie.com/embed/' + b.dataset.live + '?autoplay=1&playsinline=1&rel=0&enablejsapi=1&start=' + b.dataset.t; b.style.display = 'none'; b.after(x); x.focus({ preventScroll: true });
        new MutationObserver(function () { if (x.getAttribute('src') === 'about:blank') { x.remove(); b.style.display = ''; } }).observe(x, { attributes: true, attributeFilter: ['src'] });
      }); });
      document.querySelectorAll('.facade').forEach(function (b) { b.addEventListener('click', function () {
        var d = b.dataset, x;
        if (d.id) {
          x = document.createElement('iframe'); x.src = 'https://www.youtube-nocookie.com/embed/' + d.id + '?autoplay=1&playsinline=1&rel=0&enablejsapi=1'; x.title = d.title; x.allowFullscreen = true;
          x.allow = 'accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share; fullscreen'; x.referrerPolicy = 'strict-origin-when-cross-origin'; b.hidden = true; b.style.display = 'none'; hush(x); b.after(x);
          new MutationObserver(function () { if (x.getAttribute('src') === 'about:blank') { x.remove(); b.hidden = false; b.style.display = ''; } }).observe(x, { attributes: true, attributeFilter: ['src'] });
        } else {
          x = document.createElement('video'); x.controls = x.playsInline = true; x.setAttribute('playsinline', ''); x.setAttribute('aria-label', d.title);
          if (d.vtt) { var k = document.createElement('track'); k.kind = 'captions'; k.srclang = 'en'; k.label = 'English'; k.src = d.vtt; x.appendChild(k); }
          x.addEventListener('play', function () { hush(x); }); x.src = d.src; b.replaceWith(x); x.focus({ preventScroll: true }); var p = x.play(); if (p) p.catch(function () {});
        }
      }); });
      var calm = matchMedia('(prefers-reduced-motion: reduce)').matches, save = navigator.connection && navigator.connection.saveData;
      var v = document.getElementById('vx-loop'); if (v && !calm && !save) { v.src = v.dataset.src; new IntersectionObserver(function (e) { if (e[0].isIntersecting) { var p = v.play(); if (p) p.catch(function () {}); } else v.pause(); }, { threshold: .1 }).observe(v); }

      // the vortex behind the title: sparks falling into a spiral
      var c = document.getElementById('vx-swirl'), g = c.getContext('2d'), W, H, X, Y, R, P = [], on = true, last = 0;
      function size() { var r = Math.min(devicePixelRatio || 1, 1.5); W = c.clientWidth; H = c.clientHeight; c.width = W * r; c.height = H * r; g.setTransform(r, 0, 0, r, 0, 0); X = W * (W > 760 ? .6 : .5); Y = H * (W > 760 ? .46 : .3); R = Math.max(W, H) * .78; g.fillStyle = '#0b0304'; g.clearRect(0, 0, W, H); }
      function spark(p, far) { p.r = far ? R * (.5 + Math.random() * .6) : R * Math.random() * 1.05; p.a = Math.random() * 6.283; p.w = .6 + Math.random() * 2.2; p.h = Math.random(); p.v = .5 + Math.random(); return p; }
      function draw(dt) {
        g.globalCompositeOperation = 'destination-out'; g.fillStyle = 'rgba(0,0,0,.045)'; g.fillRect(0, 0, W, H); g.globalCompositeOperation = 'lighter'; g.lineCap = 'round';
        for (var i = 0; i < P.length; i++) {
          var p = P[i], a0 = p.a, r0 = p.r, k = R / (p.r + R * .1); p.a += dt * .00016 * k * p.v; p.r -= dt * .000055 * R * (.35 + p.v * .4); if (p.r < R * .04) { spark(p, true); continue; }
          var f = Math.min(1, (R * 1.1 - p.r) / (R * .3)); g.strokeStyle = p.h > .86 ? 'rgba(255,214,130,' + .8 * f + ')' : 'rgba(255,' + (46 + 60 * p.h | 0) + ',28,' + .6 * f + ')'; g.lineWidth = p.w;
          g.beginPath(); g.moveTo(X + Math.cos(a0) * r0, Y + Math.sin(a0) * r0 * .62); g.lineTo(X + Math.cos(p.a) * p.r, Y + Math.sin(p.a) * p.r * .62); g.stroke();
        }
      }
      size(); addEventListener('resize', size); for (var i = 0, n = innerWidth > 760 ? 760 : 320; i < n; i++) P.push(spark({}));
      for (i = 0; i < 110; i++) draw(24);
      if (calm) return;
      new IntersectionObserver(function (e) { on = e[0].isIntersecting; if (on) { last = 0; requestAnimationFrame(loop); } }).observe(c);
      function loop(t) { if (!on) return; draw(last ? Math.min(40, t - last) : 16); last = t; requestAnimationFrame(loop); }
    })();'''

own = lambda x: {"@type": "VideoObject", "@id": f"{U}#{x[0]}-video", "name": x[4], "description": x[5], "thumbnailUrl": f"{SITE}{V}{x[0]}.jpg", "contentUrl": f"{SITE}{V}{x[0]}.mp4", "url": f"{U}#{x[0]}", "uploadDate": UP + "T00:00:00+07:00", "duration": iso(x[1]), "inLanguage": "en", "isFamilyFriendly": True, "creator": Z, "publisher": Z}
yt = lambda x: {"@type": "VideoObject", "@id": f"{U}#yt-{x[0]}", "name": x[3], "description": x[4], "thumbnailUrl": f"https://i.ytimg.com/vi/{x[0]}/maxresdefault.jpg", "embedUrl": f"https://www.youtube.com/embed/{x[0]}", "uploadDate": x[2] + "T00:00:00+07:00", "duration": iso(x[1]), "inLanguage": "en", "creator": Z}
vids = [own(x) for x in FILMS + STORY] + [yt(x) for x in TUBE]
CHAN = {"@type": "Person", "@id": U + "#hun-chanreach", "name": "Hun ChanReach", "alternateName": ["Hun Chanreach", "Chan Reach"], "jobTitle": "Founder of Vortex and Cambodian Top Team", "sameAs": [FB_CHAN], "url": SITE + "/gyms/cambodia/cambodian-top-team/"}
VX = {"@type": "SportsOrganization", "@id": U + "#vortex", "name": "Vortex Pro MMA League", "alternateName": "Vortex", "sport": "Mixed martial arts", "founder": {"@id": CHAN["@id"]}, "foundingDate": "2026"}
SAME = {n: ls for _, n, _, ls in WHO if ls and ls is not CTT and n != "Bam Bam"}; SAME["Morn Daneth"] = SAME["Morn Daneth"][:1]
event = {"@type": "SportsEvent", "@id": U + "#event", "name": "Road to Vortex", "description": "Nine MMA fights for new Cambodian talent. Entry was free.", "sport": "Mixed martial arts", "startDate": "2026-12-28T19:30:00+07:00", "doorTime": "2026-12-28T18:30:00+07:00", "endDate": "2026-12-28T23:00:00+07:00", "eventStatus": "https://schema.org/EventScheduled",
         "eventAttendanceMode": "https://schema.org/OfflineEventAttendanceMode", "isAccessibleForFree": True, "url": U, "image": f"{SITE}/assets/img/z/vx-poster-1536.webp", "organizer": {"@id": VX["@id"]}, "location": {"@type": "Place", "name": "MPL Arena", "address": {"@type": "PostalAddress", "streetAddress": "60 Metre Road", "addressLocality": "Phnom Penh", "addressCountry": "KH"}}, "competitor": [{"@type": "Person", "name": n, **({"sameAs": [u for _, u in SAME[n]]} if SAME.get(n) else {})} for b in BOUTS for n in b[1:3]]}
del event["endDate"]
page = {"@type": "WebPage", "@id": U + "#page", "url": U, "name": TITLE, "headline": "Road to Vortex", "description": DESC, "inLanguage": "en", "isPartOf": {"@id": website["@id"]}, "about": [{"@id": event["@id"]}, {"@id": VX["@id"]}], "mainEntity": {"@id": event["@id"]}, "author": Z, "breadcrumb": {"@id": U + "#breadcrumb"},
        "datePublished": UP, "dateModified": "2026-12-29", "hasPart": {"@id": U + "#answers"}, "primaryImageOfPage": OG, "video": [{"@id": v["@id"]} for v in vids]}
render("road-to-vortex/index.html", U, TITLE, DESC, "website", OG, "Road to Vortex: Bam Bam in a red headband and white beads, with a man in the same dress behind him",
       [person, website, page, event, VX, CHAN, *vids, faq(U, QA), *press, crumbs([("Zac Crush", SITE + "/"), ("Schedule", SITE + "/schedule/"), ("Road to Vortex", U)])], main, SCRIPT + "\n" + fightweek.GAME_JS, "vx")
print("built Road to Vortex")
