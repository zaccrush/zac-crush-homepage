"""The “what can you use instead of …” lists (Zac, December 27, 2026: "top 10 alternatives to a certain product or software in my industry … also do it for websites"). Five to start: Riverside, StreamYard, Smoothcomp, Tiger Muay Thai and Wix.

They are articles like the others (see articles.py for the fields), with three things of their own:
  [Name](go:key) links to a product through data/partners.py, so a link becomes a marked, paid one the day a program accepts Zac, and not before.
  ("pay",) prints the line that says how the page makes money. Every list has it, right after the opening.
  ("mine", heading, words, button, link) is Zac's own offer, in a box of its own. It is never one of the ten.
Rules for these, on top of the article rules:
  Ten real options, each opened and read. A price comes from the company's own page where that page could be read, and the source list says where it didn't.
  The order is by fit for the reader, never by who pays. No "best", no "top", no star ratings.
  "I use" or "I used" only for what Zac has named: Riverside (he stopped because of the price), an iPhone 17 and a DJI Mavic 2 Pro. Everything else is read, not tested, and the page says so.
  Nothing here says how his own sites are made.
  Every price was read on CHECKED. Recheck a whole list at once, with the affiliate terms in partners.py, and move `up`.
"""
CHECKED = "December 27, 2026"; UP = "2026-12-27"

# --- sources, each opened on CHECKED unless it says otherwise ---
RIV = ("Riverside plans and pricing", "https://riverside.com/pricing")
HEY = ("Riverside alternatives, prices checked December 16, 2026 (HeyGen)", "https://www.heygen.com/blog/riverside-alternatives")
ZEN = ("Zencastr pricing", "https://zencastr.com/pricing")
WAV = ("Waveroom: what the free studio includes", "https://www.waveroom.com/")
SY = ("StreamYard plans and pricing", "https://streamyard.com/pricing")
DES = ("Descript pricing", "https://www.descript.com/pricing")
IRIS = ("Iris pricing", "https://iris.fm/")
IRISZ = ("Free podcast recording software, on Zoom’s recordings (Iris)", "https://iris.fm/blog/free-podcast-recording-software")
ASY = ("Async’s plans, on its own blog (prices dated August 10, 2026)", "https://async.com/blog/best-capcut-alternatives-for-desktop/")
RES = ("Restream pricing", "https://restream.io/pricing")
BOOM = ("Boomcaster pricing", "https://www.boomcaster.com/pricing")
ECAMM = ("Ecamm Live pricing", "https://appg2.ecamm.com/users/pricingplans")
ZOOM = ("Zoom Workplace Pro and Basic compared", "https://www.zoom.com/en/products/collaboration-tools/zoom-workplace-pro/")
SYOBS = ("Streaming software compared, on OBS being free (StreamYard)", "https://streamyard.com/blog/streaming-software-2026-comparison")
SWI = ("Switcher Studio pricing", "https://www.switcherstudio.com/pricing")
TALK = ("Streamlabs Talk Studio plans", "https://streamlabs.com/talk-studio/plans")
PRISM = ("PRISM Live Studio: Basic and Plus", "https://prismlive.com/en_us/plus.html")
PRISMS = ("iPhone live streaming apps, with PRISM Plus by the month (Switcher Studio)", "https://www.switcherstudio.com/blog/ios-live-streaming")
VMIX = ("vMix editions and prices", "https://www.vmix.com/purchase/")
VMIXT = ("vMix: licences and the free trial", "https://www.vmix.com/software/")
VMIXW = ("vMix system requirements", "https://www.vmix.com/software/supported-hardware.aspx")
VMIXR = ("vMix products, with replay", "https://www.vmix.com/products/")
WIRE = ("Wirecast pricing", "https://telestream.net/wirecast/pricing.htm")
YTM = ("YouTube Help: create a live stream on mobile", "https://support.google.com/youtube/answer/9228390")
SMOO = ("Smoothcomp: what it does and which software it works with", "https://smoothcomp.com/en")
SMOP = ("Smoothcomp credits and prices", "https://smoothcomp.com/en/features/judo")
SMOA = ("Smoothcomp: applying for organizer status", "https://support.smoothcomp.com/article/93-apply-for-organizer-status")
GYMD = ("Gymdesk: who runs events on Smoothcomp", "https://gymdesk.com/es/originals/smoothcomp")
GYMB = ("Gymdesk and Smoothcomp are one company (Gymdesk, November 4, 2026)", "https://gymdesk.com/blog/competition-management-software")
MM = ("MartialMatch pricing", "https://martialmatch.com/en/pricing")
MMH = ("MartialMatch: sports and features", "https://martialmatch.com/en/")
CHAL = ("Challonge plans", "https://challonge.com/")
TM = ("TourneyMaker pricing", "https://tourneymaker.app/pricing")
TMM = ("TourneyMaker for martial arts", "https://tourneymaker.app/sports/martial-arts")
NINJ = ("NinjaPanel pricing", "https://www.ninjapanel.com/pricing")
KIH = ("Kihapp pricing", "https://www.kihapp.com/pricing")
KIHH = ("Kihapp: what it does", "https://www.kihapp.com/")
SPD = ("Sportdata fees", "https://download.sportdata.org/sportdata-fees.pdf")
UVE = ("Uventex", "https://uventex.com/")
TTIG = ("TournamentTiger", "http://tournamenttiger.com/")
MATM = ("MatMaven on the App Store", "https://apps.apple.com/ca/app/matmaven/id6446363073")
BANG = ("Bangtao Muay Thai & MMA prices", "https://bangtaomuaythai.com/prices/")
BANGC = ("What it costs to train in Phuket (Bangtao Muay Thai & MMA)", "https://bangtaomuaythai.com/cost-to-train-muay-thai-mma-phuket/")
PTT = ("Phuket Top Team training prices", "https://www.phukettopteam.com/training")
FAIR = ("Fairtex Training Center prices", "https://fairtextrainingcenter.com/prices/")
BALI = ("Bali MMA memberships", "https://balimma.com/memberships/")
KONG = ("Kong MMA prices, read on December 22, 2026", "https://www.kongmma.com/prices")
WMT = ("Muay Thai camp cost in Thailand by region (World Muay Thai Magazine, October 2026)", "https://worldmuaythaimagazine.com/training/camp-cost-guide/")
WILD = ("Muay Thai camps in Thailand, with published prices (Wildcat Muay Thai)", "https://wildcatmuaythai.com/en/blog/best-muay-thai-camps-thailand")
JG = ("Jungle Grind MMA prices", "https://thejunglegrind.com/mma")
WIXP = ("Wix Premium plans (Wix, December 2026)", "https://www.wix.com/blog/wix-premium-plans")
WIXF = ("Is Wix free? What the free plan leaves out (Wix, December 2026)", "https://www.wix.com/blog/is-wix-free")
WIXX = ("Wix: exporting or embedding your Wix site elsewhere", "https://support.wix.com/en/article/exporting-or-embedding-your-wix-site-elsewhere")
SQ = ("Squarespace pricing", "https://www.squarespace.com/pricing")
SQJ = ("Squarespace’s price rise of July 2026 (NoJoke Agency)", "https://nojoke-agency.squarespace.com/insights/squarespace-pricing-2026")
WF = ("Webflow plans and pricing", "https://webflow.com/pricing")
WPC = ("WordPress.com plans", "https://wordpress.com/website-builder/")
WPD = ("How much does WordPress cost? DreamHost", "https://dreamhost.com/blog/wordpress-site-cost/")
HOST = ("Hostinger Website Builder plans", "https://www.hostinger.com/website-builder")
FRAM = ("Framer pricing", "https://www.framer.com/pricing")
CARD = ("Carrd’s plans, on a guide page hosted by Carrd", "https://startwith.carrd.co/")
CARDB = ("Link pages compared, with Carrd’s prices, checked November 2, 2026 (Beacons)", "https://beacons.ai/i/compare/linktree-alternatives")
SHOP = ("Shopify’s plans (Shopify, December 2026)", "https://www.shopify.com/blog/best-ecommerce-platforms")
GOD = ("GoDaddy Website Builder plans", "https://www.godaddy.com/websites/website-builder")
WEBFX = ("Website costs in 2026, WebFX", "https://www.webfx.com/blog/web-design/website-costs/")

ARTICLES = [
 dict(slug="riverside-alternatives", g="biz", up=UP, tone="t-blue", pic="mic", cap="Recording the Vietnam Grappling Podcast. In the same room, you need none of this",
  q="What can you use instead of Riverside?", title="10 Riverside Alternatives With Real Prices (Dec 2026)",
  desc="I recorded on Riverside until I couldn’t afford it. Ten other ways to record a guest in another country, from free to $29 a month, and the catch in each.",
  short="Zencastr and Waveroom record separate tracks for free. StreamYard’s free plan gives you two hours of local recording a month. Iris, Async and Descript start between $9 and $24 a month. Riverside’s cheapest plan is $29 a month, or $24 if you pay for the year, and its pricing page lists no free plan.",
  body=[
   f"I used to record on Riverside. I stopped because I couldn’t afford it. If that’s you too, here are ten other ways to record a guest who isn’t in the room. I haven’t used them all. I read every price on the company’s own page on {CHECKED}, and the sources at the bottom say where I couldn’t.",
   ("pay",),
   ("h", "What Riverside costs now"),
   "Pro is $29 a month, or $24 a month if you pay for a year, which is $288. It records each person separately in up to 4K, with a cap on the hours you can download each month. The next plan, Grow, is $39 a month and adds live streaming. The pricing page lists no free plan, only a 14-day trial.",
   ("h", "The ten, side by side"),
   ("table", ["", "The cheapest way in", "Good for", "The catch"], [
     ["[Zencastr](go:zencastr)", "Free", "A file for each person, up to six people, 4K video", "Its page says your recordings train AI"],
     ["[Waveroom](go:waveroom)", "Free", "Up to five people, WAV sound, video up to 1440p", "120 minutes at a stretch. Files are kept 90 days"],
     ["[StreamYard](go:streamyard)", "Free, then $18.99 a month", "A show that also goes out live", "Two hours of local recording a month on the free plan"],
     ["[Descript](go:descript)", "Free, then $24 a month", "Recording and editing in one place", "The free plan exports at 720p with a watermark"],
     ["[Iris](go:iris)", "$9 a month", "One link, separate tracks, nothing else to learn", "The free hour is a one-time trial"],
     ["[Async](go:async)", "$19.99 a month", "Recording with AI editing on top", "The free plan stops at one hour of recording"],
     ["[Restream](go:restream)", "Free, then $19 a month", "Going live on several platforms at once", "Their logo on the free plan"],
     ["[Boomcaster](go:boomcaster)", "$29 a month", "The closest match: 4K, separate tracks, 15 hours", "The same price as Riverside, and no free plan"],
     ["[Ecamm Live](go:ecamm)", "$20 a month", "A whole studio on a Mac", "Mac only"],
     ["[Zoom](go:zoom)", "Free", "Guests who already know how to join", "40 minutes a meeting, and one mixed recording"]]),
   ("h", "If you have no money"),
   "Start with **Zencastr** or **Waveroom**. Both record each person on their own computer and hand you separate files, for nothing.",
   "Zencastr’s free plan is the bigger one: 4K video, 48 kHz sound, up to six people, no cap on hours. Its pricing page also says “Your recordings train AI and you get paid”. It doesn’t say which recordings, how you’re paid or how to say no. Read the terms before you record a guest who trusts you.",
   "Waveroom gives you five people, WAV sound and video up to 1440p. A session runs 120 minutes and can be extended by another 120. Recordings stay on its servers for 90 days, so download them.",
   "**Zoom** is free too, for group meetings up to 40 minutes. It gives you one mixed recording, not a file per person, so one bad connection is in the whole episode.",
   ("pic", "ringside", "With a guest on the edge of the ring. If you can get in the same room, do that"),
   ("h", "If the show also goes out live"),
   "**StreamYard** is built for live shows and records them too. The free plan puts its logo on your stream and gives you two hours of local recording a month. Paid plans are $18.99, $44.99 and $88.99 a month, or $14.99, $35.99 and $68.99 if you pay for a year. Local recording is unlimited from the middle plan up.",
   "**Restream** sends one show to several platforms. Free covers two channels with Restream’s logo. Standard is $19 a month for three channels and no logo, and Professional is $49.",
   "**Ecamm Live** runs on a Mac and nothing else. Standard is $20 a month, or $16 a month paid yearly. There’s a 14-day trial that puts a watermark on your stream.",
   ("h", "If you just want it recorded properly"),
   "**Iris** is the plain one. Starter is $9 a month for five hours of recording, Pro is $19 for ten and Studio is $29 for twenty. You get one free hour to try it, once.",
   "**Boomcaster** is the nearest thing to Riverside: 4K video, WAV sound, a track per person, up to nine people and 15 hours a month. It’s $29 a month, or $23 a month paid yearly, with a 14-day trial and no free plan.",
   "**Descript** records and edits. The free plan gives you two hours of remote recording, but exports at 720p with a watermark. Hobbyist is $24 a month, or $16 paid yearly, with five hours of remote recording a month. Creator is $35 with fifteen.",
   "**Async** used to be called Podcastle. Its free plan includes one hour of recording. Essentials is $19.99 a month, or $11.99 a month paid yearly.",
   ("h", "What to check before you pay"),
   ("ul", ["How many hours you record in a month. Most of these plans count them", "Whether you get one file per person. That’s what makes editing easy", "What happens to your recordings: how long they’re kept, and who else gets to use them", "The monthly price. The big number on the page is usually the yearly one"]),
   ("mine", "Full disclosure: this one’s mine", "Got a story and no show to tell it on? I interview you on a recorded call, write your story from what you said and build the website that tells it. The interview is yours to post.", "See The story, $990", "/websites/#story"),
  ],
  qa=[("Does Riverside have a free plan?", f"Not on its pricing page as of {CHECKED}. It lists a 14-day trial, then Pro at $29 a month, or $24 a month paid yearly."),
      ("What is the cheapest way to record a podcast with a remote guest?", "Free. Zencastr and Waveroom both record each person separately at no cost. Read Zencastr’s terms first: its pricing page says recordings on the free plan are used to train AI."),
      ("Is StreamYard cheaper than Riverside?", "Yes. StreamYard’s first paid plan is $18.99 a month against Riverside’s $29, and StreamYard has a free plan with two hours of local recording a month."),
      ("Can you record a podcast on Zoom?", "Yes, and it’s free for group meetings up to 40 minutes. Zoom gives you one mixed recording, not a file for each person, so it’s harder to fix one person’s sound afterwards.")],
  who="I’m Zac Crush. I’ve hosted 67 episodes of two shows, the Vietnam Grappling Podcast and GMA Beyond The Fight. I recorded on Riverside until I couldn’t afford it. The ten here I’ve read up on, not tested.",
  src=[RIV, HEY, ZEN, WAV, SY, DES, IRIS, ASY, RES, BOOM, ECAMM, ZOOM, IRISZ],
  rel=["streamyard-alternatives-fight-night", "how-to-become-an-mma-commentator", "how-to-get-sponsored-as-a-fighter"]),

 dict(slug="streamyard-alternatives-fight-night", g="biz", up=UP, tone="t-deep", pic="pp-laugh", cap="At Phnom Penh Superfights, with a very small microphone",
  q="What can you use instead of StreamYard to stream a fight night?", title="10 StreamYard Alternatives for Streaming a Fight Night",
  desc="Ten ways to put a fight night on YouTube or Facebook without StreamYard, from a phone and the YouTube app to vMix, with prices read on December 27, 2026.",
  short="OBS Studio is free and does everything, if you can run it. Switcher Studio turns iPhones into cameras and sells a seven-day pass for $35. Streamlabs Talk Studio and Restream run in a browser from $9 and $19 a month. With 50 subscribers, the YouTube app on your phone costs nothing.",
  body=[
   f"More than 200 people came to Saigon Superfights II. The stream passed 3,000 views. That’s why a small show should stream. StreamYard is where most people start, because it runs in a browser. Here are ten other ways, with prices read on {CHECKED}. I film on an iPhone 17, so I care which of these work with a phone. I haven’t run a show on all of them.",
   ("pay",),
   ("h", "What StreamYard costs"),
   "There’s a free plan with StreamYard’s logo on your stream, six people on screen and two hours of local recording a month. Paid plans are $18.99, $44.99 and $88.99 a month, or $14.99, $35.99 and $68.99 a month if you pay for a year.",
   ("h", "The ten, side by side"),
   ("table", ["", "Costs", "Runs on", "Good for"], [
     ["[OBS Studio](go:obs)", "Free", "A computer", "Everything, if you set it all up yourself"],
     ["[Switcher Studio](go:switcher)", "$35 for seven days, or $45 a month", "iPhone, iPad, Mac", "Several phones as cameras"],
     ["[Streamlabs Talk Studio](go:talkstudio)", "$9 a month", "A browser", "A clean stream for the least money"],
     ["[Restream](go:restream)", "Free, then $19 a month", "A browser", "YouTube and Facebook at the same time"],
     ["[PRISM Live Studio](go:prism)", "Free, or $79.99 a year", "A phone or a computer", "Going live from a phone with graphics"],
     ["[Ecamm Live](go:ecamm)", "$20 a month", "A Mac", "One person running the whole show"],
     ["[vMix](go:vmix)", "$60 once, or $50 a month", "A Windows PC", "Replays, many cameras, a real control room"],
     ["[Wirecast](go:wirecast)", "$59 a month, or $34 paid yearly", "Mac or Windows", "Productions with a lot of cameras"],
     ["[Riverside](go:riverside)", "$39 a month", "A browser", "A talk show you also want recorded well"],
     ["[The YouTube app](go:youtube-live)", "Free", "Your phone", "One phone, one angle, no laptop"]]),
   ("h", "If you have a phone and nothing else"),
   "**The YouTube app** goes live from your phone for free. Your channel needs at least 50 subscribers and has to be verified, and the first time you may wait up to 24 hours before it lets you start. Do that a week before fight night, not on the day.",
   "**PRISM Live Studio** adds graphics from the phone. The free plan streams to one channel and shows ads, a watermark and an outro. PRISM Plus is $79.99 a year, or $9.99 a month, with a two-week trial.",
   "**Switcher Studio** is the one built for this: iPhones and iPads become the cameras, and one person switches between them. It’s $45 a month, but it also sells a Studio 7-Day Pass for $35, made for a single event. There’s a 14-day free trial and no free plan after it.",
   ("pic", "ssf2-wall", "Saigon Superfights II. Somebody has to point a camera at this"),
   ("h", "If you have a laptop at ringside"),
   "**OBS Studio** is free and open source. You build every scene yourself: the cameras, the overlays, the scoreboard. The cost is your time, because nothing is set up for you.",
   "**Streamlabs Talk Studio** runs in a browser. Standard is $9 a month, or $7.50 paid yearly: no watermark, 720p, one destination, up to five guests. Pro is $17 a month for 1080p and as many destinations as you want.",
   "**Restream** is free for two channels with its logo on. Standard is $19 a month for three channels without it, and Professional is $49.",
   "**Ecamm Live** is Mac only: $20 a month, or $16 a month paid yearly.",
   ("h", "If you want it to look like television"),
   "**vMix** is what a production crew brings. It runs on Windows. Basic HD is $60, once, for four inputs. HD is $350, 4K is $700 and Pro is $1,200, or you rent everything as vMix Max for $50 a month. vMix also sells slow-motion replay for up to eight cameras. The free trial runs 60 days with no watermark.",
   "**Wirecast** runs on Mac and Windows. Studio is $59 a month, or $34 a month paid yearly. Pro is $79 a month, or $42 paid yearly, and adds a separate recording of every camera.",
   "**Riverside** records a talk show in high quality and can go live while it does. That’s the Grow plan, $39 a month, or $34 a month paid yearly.",
   ("h", "Running a tournament too?"),
   "Smoothcomp, the tournament software, says its streaming works with Ecamm, OBS and vMix. If you’re choosing both at once, read [what you can use instead of Smoothcomp](/articles/smoothcomp-alternatives/) first.",
   "And if the card is set, [make the poster](/fight-poster-maker/). It’s free and takes a minute.",
   ("mine", "Full disclosure: this one’s mine", "A stream is better with a voice on it. I commentate and host fight nights across Southeast Asia, in a suit or a rash guard, from $400 a day plus travel.", "Book me for your show", "/book/#commentary"),
  ],
  qa=[("Is OBS Studio free?", "Yes. OBS Studio is free and open source. The cost is your time: you set up every camera, scene and overlay yourself."),
      ("Can you live stream a fight from a phone?", "Yes. The YouTube app goes live from a phone once your channel has at least 50 subscribers and is verified. PRISM Live Studio adds graphics, and Switcher Studio turns several iPhones into cameras."),
      ("How much does StreamYard cost?", f"StreamYard has a free plan with its logo on your stream. On {CHECKED} the paid plans were $18.99, $44.99 and $88.99 a month, or $14.99, $35.99 and $68.99 a month paid yearly."),
      ("What is the cheapest way to stream one event with several cameras?", "Switcher Studio sells a seven-day pass for $35 that turns iPhones and iPads into cameras. OBS Studio is free if you already have cameras and a computer that can take them.")],
  who="I’m Zac Crush. I call fights, host shows and run grassroots grappling events in Southeast Asia, and I film on an iPhone 17 and a DJI Mavic 2 Pro. I’ve read up on these ten, not run a show on each.",
  src=[SY, SYOBS, SWI, TALK, RES, PRISM, PRISMS, ECAMM, HEY, VMIX, VMIXT, VMIXW, VMIXR, WIRE, RIV, YTM, SMOO, ("Saigon Superfights II on this site", "/saigon-superfights/ii/")],
  rel=["riverside-alternatives", "smoothcomp-alternatives", "how-to-become-an-mma-commentator"]),

 dict(slug="smoothcomp-alternatives", g="biz", up=UP, tone="t-red", pic="vn-kai-bracket", cap="Kai Bro at Saigon Superfights II, with the bracket sheet on the mat beside him",
  q="What can you use instead of Smoothcomp to run a tournament?", title="10 Smoothcomp Alternatives for Running a Tournament",
  desc="Ten ways to run sign-ups, brackets and scoreboards without Smoothcomp, from a free bracket maker to software for federations, with what each one charges.",
  short="For grappling, MartialMatch is the closest: €0.70 for each paid registration, with brackets and scoreboards. Challonge makes brackets for free. NinjaPanel charges $2 to $5 an athlete and Kihapp takes 5% of entry fees. Smoothcomp itself costs €1.25 an athlete, or less if you buy credits in bulk.",
  body=[
   f"Smoothcomp runs most of the grappling tournaments you’ve heard of: ADCC, NAGA, Grappling Industries and AJP all use it. If you’re putting on something smaller, you may not need it. Here are ten other ways, with prices read from each company’s own page on {CHECKED}. I haven’t run an event on any of these ten. I’ve only read what they publish.",
   ("pay",),
   ("h", "What Smoothcomp costs"),
   "One credit for each athlete. A credit is €1.25 if you pay as you go, €0.90 if you buy 1,000 and €0.60 if you buy 5,000. Opening an organizer account costs €12.50 and comes with 20 credits. For that you get registration, brackets, scoreboards and a results page. Smoothcomp and the gym software Gymdesk are now one company.",
   ("h", "The ten, side by side"),
   ("table", ["", "Costs", "Built for", "The catch"], [
     ["[MartialMatch](go:martialmatch)", "€0.70 per paid registration", "BJJ, grappling, MMA, wrestling, judo", "An athlete in two categories counts twice"],
     ["[Challonge](go:challonge)", "Free, or $6.99 a month", "Brackets for any sport", "It’s a bracket maker, not a combat sports system"],
     ["[TourneyMaker](go:tourneymaker)", "Free for 16 people, or $12.99 a tournament", "A club tournament, run from a phone", "The free plan stops at 16 competitors"],
     ["[NinjaPanel](go:ninjapanel)", "$2, $3 or $5 an athlete", "Taekwondo, karate and martial arts tournaments", "Card fees come on top"],
     ["[Kihapp](go:kihapp)", "5% of entry fees", "Taekwondo, karate, pencak silat", "The fee grows with your entry price"],
     ["[Sportdata](go:sportdata)", "From €149 an event", "Federations with formal rules", "Extra help is billed by the hour"],
     ["[Uventex](go:uventex)", "No public price", "Karate and open martial arts tournaments", "You have to ask"],
     ["[TournamentTiger](go:tournamenttiger)", "No public price", "Taekwondo and karate", "You have to ask"],
     ["[MatMaven](go:matmaven)", "A free app, with purchases inside", "Scoring and timing jiu-jitsu on an iPad", "The App Store shows version 1.1"],
     ["A form and a spreadsheet", "Free", "A card where you already know who fights whom", "Every step is by hand"]]),
   ("h", "If you run grappling"),
   "Only one of the ten is built for our sport. **MartialMatch** covers BJJ, ADCC-style grappling, MMA, wrestling and judo, with registration, entry fees, brackets, a schedule, a live scoreboard and a results page. It charges €0.70 for each registration that has been paid, with no monthly fee and nothing up front: the invoice comes after the event. An athlete entered in gi and no-gi counts as two. It says it has run more than 700 events.",
   "**MatMaven** is an iPad app for scoring and timing jiu-jitsu matches, with brackets added in version 1.1. It’s free to download and sells extras inside the app.",
   ("pic", "site-dalat", "Sign-ups for Da Lat Superfights. No tournament software: a form on this site, and me saying yes to every match"),
   ("h", "If you just need brackets"),
   "**Challonge** is a bracket maker for any sport: single and double elimination, round robin and Swiss. It’s free with ads for up to 256 people in a tournament, and takes $0.75 from each paid sign-up. Premier is $6.99 a month, with no ads, up to 512 people and no fee.",
   "**TourneyMaker** is an app for phones and the web. You make one bracket per weight class or belt and group them into an event. Free covers five tournaments a month with up to 16 competitors each. A pass for one bigger tournament is $12.99, and Premium is $14.99 a month.",
   ("h", "If your event isn’t grappling"),
   "**NinjaPanel** charges per athlete: $2, $3 or $5 depending on the plan, with no set-up or monthly fee. The first 15 registrations are free for a new customer. Card processing is extra.",
   "**Kihapp** takes 5% of the entry fees, so €1.25 on a €25 entry. You pay after the tournament, and it says it won’t charge you if you weren’t satisfied. Its examples are taekwondo, karate and pencak silat.",
   "**Sportdata** is for federations. A tournament costs at least €149, and the premium level adds €1 an entry. That includes its event software, scoreboards and video review. Extra help is €19 an hour, or €140 a day on site. Its fee sheet has no date on it, so ask.",
   "**Uventex** and **TournamentTiger** don’t publish a price. Uventex lists karate and open martial arts tournaments. TournamentTiger is built for taekwondo and karate.",
   ("h", "Do you need software at all?"),
   "For a tournament with brackets, yes. For a superfight card, where every match is made by hand, no. You need a sign-up form, a list and a scoreboard.",
   "That’s how [Da Lat Superfights](/da-lat-superfights/) works. People sign up on a page of this site, call out who they want, and I confirm every match myself.",
   "Once a match is made, [make its poster](/fight-poster-maker/). That’s free too.",
   ("mine", "Full disclosure: this one’s mine", "I build event pages like the Da Lat one: the card, the sign-up form, the sponsors and the results, on your own address.", "See what I’d build for an event", "/websites/?for=event"),
  ],
  qa=[("How much does Smoothcomp cost for an organizer?", f"One credit per athlete. On {CHECKED} a credit was €1.25 if you pay as you go, €0.90 if you buy 1,000 and €0.60 if you buy 5,000. Opening an organizer account costs €12.50 and includes 20 credits."),
      ("Is there a free alternative to Smoothcomp?", "For brackets, yes. Challonge is free with ads for up to 256 people in a tournament, and TourneyMaker is free for up to 16. Neither is built for grappling: they make brackets and leave the rest to you."),
      ("What is the cheapest tournament software for a jiu-jitsu event?", "MartialMatch, at €0.70 for each paid registration, with no monthly fee and nothing to pay before the event. Smoothcomp’s pay-as-you-go price is €1.25 an athlete."),
      ("Do you need tournament software for a superfight card?", "No. A card of single matches needs a sign-up form, a list and a scoreboard. Da Lat Superfights takes sign-ups on a page of zaccrush.com, and Zac Crush confirms every match himself.")],
  who="I’m Zac Crush. I’ve had 250+ matches and I run grassroots grappling events in Vietnam. I’ve read what these ten publish, not run an event on them.",
  src=[SMOO, SMOP, SMOA, GYMD, GYMB, MM, MMH, CHAL, TM, TMM, NINJ, KIH, KIHH, SPD, UVE, TTIG, MATM, ("Da Lat Superfights on this site", "/da-lat-superfights/")],
  rel=["streamyard-alternatives-fight-night", "first-bjj-competition", "how-to-get-sponsored-as-a-fighter"]),

 dict(slug="tiger-muay-thai-alternatives", g="trips", up=UP, tone="t-blue", pic="id-wall", cap="Training at Bali MMA in Canggu",
  q="Where can you train instead of Tiger Muay Thai?", title="10 Alternatives to Tiger Muay Thai in Southeast Asia",
  desc="Ten places to train in Thailand, Cambodia, Indonesia and Vietnam instead of Tiger Muay Thai, with a month’s price at each, taken from the camps’ own lists.",
  short="In Phuket, Bangtao is 13,000 to 16,500 baht a month and Phuket Top Team is 8,700. Chiang Mai is cheaper: Lanna is 8,800. Outside Thailand, Bali MMA is 2.9 million rupiah a month and Kong MMA in Cambodia is $450. Tiger itself is about 13,500 baht a month plus tax.",
  body=[
   "Tiger Muay Thai in Phuket is the one everybody has heard of. It’s big, and it has MMA, Muay Thai, boxing and jiu-jitsu in one place. A month of training there is about 13,500 baht plus 7% tax, around $435. Here are ten other places. I’ve trained at one of them, filmed at two and run my events in another. The six in Thailand I know only from their price lists.",
   ("pay",),
   ("h", "The ten, side by side"),
   ("table", ["", "Where", "A month of training", "What it is"], [
     ["Bangtao Muay Thai & MMA", "Phuket, Thailand", "13,000 to 16,500 baht ($390 to $495)", "MMA, Muay Thai, BJJ, wrestling and boxing"],
     ["Phuket Top Team", "Phuket, Thailand", "8,700 baht ($260)", "An MMA camp that takes 60 students a month"],
     ["Sinbi Muay Thai", "Phuket, Thailand", "8,000 or 12,000 baht ($240 or $360)", "Muay Thai"],
     ["Fairtex Training Center", "Pattaya, Thailand", "16,500 baht ($495)", "Muay Thai, with jiu-jitsu if you pay more"],
     ["Lanna Muay Thai", "Chiang Mai, Thailand", "8,800 baht ($265)", "Muay Thai, twice a day"],
     ["Santai Muay Thai", "Chiang Mai, Thailand", "11,000 baht ($330)", "Muay Thai"],
     ["Bali MMA", "Canggu, Indonesia", "2,900,000 rupiah", "MMA, grappling and striking, with an ice bath"],
     ["Kong MMA", "Koh Rong, Cambodia", "$450", "Kun Khmer, Lethwei, jiu-jitsu and MMA on an island"],
     ["Cambodian Top Team", "Phnom Penh, Cambodia", "Ask them", "A working MMA fight team"],
     ["RAM Muay Thai", "Saigon, Vietnam", "Ask them", "Muay Thai, with beginners in the room"]]),
   f"Bangtao, Phuket Top Team, Fairtex and Bali MMA are from the camps’ own price pages, read on {CHECKED}. Kong’s is from its own list, read on December 22, 2026. Sinbi, Lanna, Santai and Tiger are from guides published between August and October 2026. Dollars are rounded at about 33 baht. Rooms and food are extra everywhere.",
   ("h", "If you want to stay in Phuket"),
   "**Bangtao Muay Thai & MMA** is the closest thing to Tiger: every art under one roof. All access is 5,000 baht a week or 16,500 a month, the other packages run from 13,000 to 15,000 a month, and a day pass is 900.",
   "**Phuket Top Team** is the cheap one. A week is 2,900 baht, a month is 8,700, and a month of training with a room is 20,000. It says it caps itself at 60 students a month.",
   "**Sinbi Muay Thai** is Muay Thai only, at 8,000 or 12,000 baht a month.",
   ("h", "If you’ll go somewhere else in Thailand"),
   "**Fairtex** in Pattaya is 16,500 baht for a month of unlimited Muay Thai, or 19,500 with unlimited jiu-jitsu and one Muay Thai session a day. One session is 800.",
   "**Lanna** and **Santai** are in Chiang Mai, where rooms and food cost less. Lanna is 8,800 baht a month, training twice a day. Santai is 11,000. For the whole month with a bed and food, see [what a Muay Thai camp in Thailand costs](/articles/muay-thai-camp-thailand-cost/).",
   ("pic", "ctt-hero", "On the cage floor at Cambodian Top Team in Phnom Penh"),
   ("h", "If you’ll leave Thailand"),
   "**Bali MMA** in Canggu is the one I’ve trained at, the week I won gold at the ADCC Indonesian Open in November 2023. A day is 300,000 rupiah, a week is 1,300,000 and a month is 2,900,000, with every class, the weights room, the ice bath and the sauna. [More gyms in Indonesia](/gyms/indonesia/).",
   "**Kong MMA** is on Koh Rong, an island in Cambodia. Lethwei champion Dave Leduc [showed me around it](/interviews/#dave-leduc) in June 2026, when it was half built. A month of everything is $450, and one discipline is $210.60. A dorm bed is $637.50 a month, so the island is the expensive part.",
   "**Cambodian Top Team** in Phnom Penh is Hun Chanreach’s team. It’s a room full of working fighters, and [I’ve wrestled in their cage](/gyms/cambodia/cambodian-top-team/). They don’t publish a price list that I could find.",
   "**RAM Muay Thai** in Saigon lent its ring to Saigon Superfights III, IV and V. Several people I interviewed there were in their first class or their second week, so [it’s a fine place to start](/gyms/vietnam/ram-muay-thai/). I didn’t find a public price.",
   ("mine", "Full disclosure: this one’s mine", "Jungle Grind MMA in Banlung, Cambodia. It’s wrestling, jiu-jitsu and MMA, not Muay Thai, and it’s in the jungle: $15 a day, $90 a week or $280 a month with two private lessons. If you want pads and pad men, go to Thailand. If you want takedowns and a crater lake, come see us.", "See The Jungle Grind", "/the-jungle-grind/"),
  ],
  qa=[("How much does a month at Tiger Muay Thai cost?", "About 13,500 baht plus 7% tax for a month of training, around $435, going by prices published between August and October 2026. A room and food are extra."),
      ("Is there a cheaper camp than Tiger Muay Thai in Phuket?", "Yes. Phuket Top Team lists a month of training at 8,700 baht and Sinbi Muay Thai at 8,000 or 12,000, against about 13,500 plus tax at Tiger."),
      ("Where can you train MMA in Southeast Asia outside Thailand?", "Bali MMA in Canggu, Indonesia. Kong MMA on Koh Rong and Cambodian Top Team in Phnom Penh, both in Cambodia. And Jungle Grind MMA in Banlung, Cambodia, which Zac Crush runs."),
      ("How much does Bali MMA cost?", f"On {CHECKED} Bali MMA listed a day at 300,000 rupiah, a week at 1,300,000 and a month at 2,900,000, with every class, the weights room, the ice bath and the sauna included.")],
  src=[BANG, BANGC, PTT, FAIR, BALI, KONG, WMT, WILD, JG, ("Zac Crush in Indonesia, on this site", "/indonesia/")],
  rel=["muay-thai-camp-thailand-cost", "mma-in-vietnam", "kun-khmer-vs-muay-thai"]),

 dict(slug="wix-alternatives", g="web", up=UP, tone="t-mist", pic="site-home", cap="The front page of this site. There’s no builder under it",
  q="What can you use instead of Wix?", title="10 Wix Alternatives With Real Prices (Dec 2026)",
  desc="Ten ways to get a website without Wix: nine other builders from $19 a year to $29 a month, and hiring somebody. Prices read on December 27, 2026.",
  short="Squarespace starts at $19 a month and Webflow at $15, both paid yearly. WordPress.com starts at $4 and Framer at $10. Carrd is $19 a year for one page, and Hostinger is $143.52 for four years. Wix itself is $17 to $39 a month, paid yearly. Or somebody builds it for you, from about $500.",
  body=[
   f"Wix is where a lot of people start, and it’s fine. People leave for three reasons: the price after the first year, wanting more control, and finding out a Wix site can’t be moved to another host. Here are ten other ways to get a website, with prices read on {CHECKED}. I don’t use any of the nine builders. This site has no builder under it.",
   ("pay",),
   ("h", "What Wix costs now"),
   "The free plan puts Wix ads on your site and Wix in your address, and can’t take payments. Paid yearly, Light is $17 a month, Core is $29 and Business is $39. That’s $204, $348 or $468 for the year. Paid monthly they’re $24, $36 and $46. Taking payments starts at Core.",
   ("h", "The ten, side by side"),
   ("table", ["", "The cheapest paid plan", "Good for", "The catch"], [
     ["[Squarespace](go:squarespace)", "$19 a month, paid yearly", "A good-looking site without many decisions", "Prices went up in July 2026"],
     ["[Webflow](go:webflow)", "$15 a month, paid yearly", "Designers who want control", "It takes learning"],
     ["[WordPress.com](go:wordpress-com)", "$4 a month, paid yearly", "Writing, and plain sites", "A business site is $25 a month"],
     ["WordPress on your own hosting", "About $415 for the first year", "Owning every piece", "You run the updates"],
     ["[Hostinger](go:hostinger)", "$143.52 for four years", "The lowest price", "It renews at $10.99 a month"],
     ["[Framer](go:framer)", "$10 a month, paid yearly", "Portfolios and landing pages", "The free plan sits on a Framer address"],
     ["[Carrd](go:carrd)", "$19 a year", "One page with a few links", "One page is all it does"],
     ["[Shopify](go:shopify)", "$29 a month, paid yearly", "Selling products", "It’s a shop first"],
     ["[GoDaddy](go:godaddy)", "$9.99 a month, on a yearly plan", "Getting something up today", "That price is for paying a year ahead"],
     ["A freelancer", "$500 to $5,000, once", "When your evenings are worth more than the money", "Ask who writes the words"]]),
   ("h", "If you want it cheap"),
   "**Carrd** makes one page. It’s free on a carrd.co address for up to three sites, and $19 a year to use your own address.",
   "**Hostinger** advertises $2.99 a month. You get that by paying $143.52 today for 48 months, and after that it renews at $10.99 a month. It’s still the lowest price here for a full site. Its Business plan is $191.52 for four years.",
   "**WordPress.com** starts at $4 a month paid yearly, which is $48 a year, with hosting and a free address for the first year. Premium is $8 a month, Business is $25 and Commerce is $45.",
   "**GoDaddy** lets you start for free, and its Basic plan is $9.99 a month on a yearly plan, with an address included.",
   ("h", "If you want it to look sharp"),
   "**Squarespace** is the easy answer. Paid yearly, Basic is $19 a month, Core is $29, Plus is $49 and Advanced is $99. Paid monthly, Basic is $25. Three of those went up in July 2026. For the long version, read [Wix or Squarespace](/articles/how-much-does-a-website-cost/#wix-or-squarespace).",
   "**Framer** has a free plan on a Framer address. Basic is $10 a month and Pro is $30, on yearly billing, with your own address.",
   "**Webflow** gives you the most control and takes the most learning. Basic is $15 a month paid yearly and has no content system. Premium, which has one, is $25.",
   ("pic", "look-gym-a", "A sample design for a gym’s site. Whichever way you go, the first screen should say where you are and how to come in"),
   ("h", "If you’re selling things"),
   "**Shopify** is a shop first and a website second. Basic is $29 a month paid yearly, Grow is $79 and Advanced is $299. [What Shopify really costs](/articles/how-much-does-a-website-cost/#shopify).",
   ("h", "If you’d like to own it"),
   "**WordPress on your own hosting** is free software that you host yourself. DreamHost puts a typical business site at about $415 for the first year. You own all of it, and you run the updates. [Is WordPress free?](/articles/how-much-does-a-website-cost/#wordpress)",
   "**A freelancer** charges $500 to $5,000 and up for a small site. Ask who writes the words and who has the logins when it’s done.",
   "Not sure which is cheapest for you? [Add up three years of each](/website-cost-calculator/).",
   ("mine", "Full disclosure: this one’s mine", "I build the site for you. $490 if you send me everything, $990 if I interview you first, live in seven days on your own address, and every file is yours to keep.", "See how it works", "/websites/"),
  ],
  qa=[("What is the cheapest alternative to Wix?", f"For one page, Carrd at $19 a year. For a whole site, WordPress.com at $48 a year or Hostinger at $143.52 for four years. Prices read on {CHECKED}."),
      ("Is there a free alternative to Wix?", "Yes. Carrd is free for up to three one-page sites on a carrd.co address, Framer has a free plan on a Framer address, and WordPress.com and GoDaddy let you start for free. Free means their name in your address."),
      ("How much does Framer cost?", f"Framer’s free plan puts your site on a Framer address. On {CHECKED} Basic was $10 a month and Pro was $30 a month on yearly billing, each with your own address."),
      ("How much does Webflow cost for one website?", f"On {CHECKED} Webflow’s Basic site plan was $15 a month and Premium was $25 a month, both billed yearly. Basic has no content system.")],
  src=[WIXP, WIXF, WIXX, SQ, SQJ, WF, WPC, WPD, HOST, FRAM, CARD, CARDB, SHOP, GOD, WEBFX],
  rel=["how-much-does-a-website-cost", "website-builder-vs-custom-website", "does-a-fighter-need-a-website"]),
]
