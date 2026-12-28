"""Builds /websites/: Zac builds a website that tells your story, with this site as the example (he asked for it on Dec 26, 2026).

What he decided that day: he and Claude build each one; it's for fighters and coaches, gyms and promotions, small businesses and anyone with a story; three ways in (you send it, he interviews you, he films you);
a one-time price plus monthly care; five new websites a month; seven days; English only; half to start. Prices: data/prices.py (SITES, EXTRAS, CARE). He asked for them to be "set from research", so they're Claude's until he changes them.
The form saves a request for his private page (/website-desk, netlify/functions/story-*.mjs, netlify/lib/story.mjs) and, once he has connected a bot there, tells his Telegram. Then it offers WhatsApp, Telegram and LinkedIn with the message written.
THEM is what other ways cost. Every number has its source in SRC and was read on CHECKED. Recheck them together and move the date; don't change one row alone.
KINDS is what makes the page fit whoever is reading (Zac, Dec 26, 2026: "needs to be more tailored, such as the sign up"): the pages, questions, examples and form for each kind of client. Their names and goals live in netlify/lib/story-kinds.mjs, because the form's function needs them too.
/websites/?for=gym (fighter, gym, event, business, story) opens it already set, for links in messages.
Rules: no line about what he doesn't build (Zac, Dec 26, 2026: remove it "everywhere"). No "best", no invented clients, quotes or results. The proof is this site, and the numbers about it are counted from the files. Nothing on the site says how the code is made (Zac, Dec 26, 2026).
"""
import hashlib, json, re
from urllib.parse import quote
from offers import WA, P, nl, usd
from shell import CTA, ROOT, SITE, W, Z, crumbs, e_, faq, person, pic, press, render, website
from nav import site_pages

U = f"{SITE}/websites/"
TITLE = "A Website That Tells Your Story, Built in 7 Days | Zac Crush"
low = P.SITES[0][2]
DESC = f"I interview people for a living. Tell me your story and I’ll build the website that tells it: from {usd(low)}, live in {P.SITE_DAYS} days, on your own address, and yours to keep."
UP = "2026-12-26"; CHECKED = "December 27, 2026"; OG = f"{SITE}/assets/og/zac-crush-websites.jpg"
TG = "https://t.me/zaccrush"; LI = "https://www.linkedin.com/in/zac-crush/"
page_, story, film = P.SITES

pages = len({*site_pages(), "websites/index.html"}) // 10 * 10
asked = len(re.findall(r'<details class="qa"', (ROOT / "faq/index.html").read_text())) // 100 * 100
FACTS = [(f"{pages}+ pages", "Every one written for this site. There’s no template under it."),
         (f"{asked}+ questions answered", "On one page you can search, each with a link of its own."),
         ("5 colours, 1 typeface", "Picked once, used everywhere. Yours will be your own."),
         ("2 languages", "Vietnamese and English, where the readers need both.")]
# The sample designs, drawn by samples.py (Zac, Dec 26, 2026: the pictures here "should look like what a client would want"). kind -> (picture, what it is)
LOOKS = {"fighter": ("look-fighter-a", "Your name, big enough for a sponsor to remember."), "gym": ("look-gym-a", "The place, the prices and a button that says come in."), "event": ("look-event-a", "The winner’s hand up, and the sign-up one tap away."),
         "business": ("look-business-a", "What you sell, what it costs, book."), "story": ("look-story-a", "An album the whole family can open.")}

def pack(p):
    k, name, price, who, gets = p
    return f'''          <article class="svc pack {'t-deep' if k == 'story' else 't-mist'}" id="{k}">
            <div><h3>{e_(name)}</h3><p class="price"><b>{usd(price)}</b> <span>{e_(who)}</span></p></div>
            <ul class="plain">
{nl.join(f"              <li>{e_(g)}</li>" for g in gets)}
            </ul>
            <a class="btn{' primary' if k == 'story' else ''}" href="#start" data-tier="{k}">Start with this one</a>
          </article>'''

STEPS = ["You tap who it’s for and fill in the form. It takes two minutes.", "We talk, or you send me your photos, videos and answers.", "Day three: you get a link to the first draft.",
         "You tell me what to change. Two rounds are included.", f"Day {P.SITE_DAYS}: it’s live on your own address."]
FREE = ["Your colours and your typeface", "Which pages you want, and what they’re called", "Your own address, in your name", "Your photos and videos, where you want them", "A form that sends you a WhatsApp message"]

# What the other ways cost. (who, what you pay, who does the work, how long)
THEM = [
    ("Wix", "$204 to $468 for the first year on the Light, Core and Business plans, paid up front", "You", "Your own evenings"),
    ("Squarespace", "$19 to $99 a month, billed yearly", "You", "Your own evenings"),
    ("Webflow", "$15 or $25 a month for one site, billed yearly", "You, and it takes learning", "Your own evenings"),
    ("WordPress", "About $415 for the first year of a typical business site", "You, plus updates", "Your own evenings"),
    ("A freelancer", "$500 to $5,000 and up for the project", "They build. Ask who writes", "1 to 2 weeks for a simple site, 4 to 8 for a small business"),
    ("An agency", "$3,000 to $30,000 and up", "A team", "Around six weeks"),
]
SRC = [("Wix Premium plans, Wix, December 2026", "https://www.wix.com/blog/wix-premium-plans"),
       ("Wix: why a Wix site can’t be hosted anywhere else", "https://support.wix.com/en/article/exporting-or-embedding-your-wix-site-elsewhere"),
       ("Squarespace pricing, Website Builder Expert, updated August 28, 2026", "https://www.websitebuilderexpert.com/website-builders/squarespace/squarespace-pricing/"),
       ("Webflow plan prices, Carly", "https://www.usecarly.com/blog/webflow-pricing/"),
       ("What a WordPress site costs, DreamHost", "https://dreamhost.com/blog/wordpress-site-cost/"),
       ("Freelancer and agency prices, WebFX", "https://www.webfx.com/blog/web-design/website-costs/"),
       ("Freelancer prices by project, Fiverr", "https://www.fiverr.com/resources/guides/graphic-design/website-design-costs"),
       ("How long a website takes, Elementor", "https://elementor.com/blog/how-long-does-it-take-to-build-a-website/"),
       ("How long an agency takes, Website Builder Expert", "https://www.websitebuilderexpert.com/?p=59138"),
       ("What maintenance costs, GoDaddy", "https://www.godaddy.com/resources/skills/website-maintenance-cost"),
       ("What an address costs, GoDaddy", "https://www.godaddy.com/resources/skills/how-much-domain-name-cost")]
# Behind the rescue block, read on December 26, 2026
RSRC = [("What it costs to bring back an expired domain, Koadi", "https://koaditech.com/guides/domain-expired-website-email-down"),
        ("About lost domain names, ICANN", "https://www.icann.org/resources/pages/lost-domain-names"),
        ("GitHub’s account recovery policy", "https://docs.github.com/en/site-policy/other-site-policies/github-account-recovery-policy"),
        ("Moving a domain between Cloudflare accounts, Cloudflare", "https://developers.cloudflare.com/fundamentals/manage-domains/move-domain/"),
        ("What a domain case costs, WIPO", "https://www.wipo.int/en/web/amc/domain-name-disputes/fees")]
NAMES = json.loads(re.search(r"^export default (\{.*\});\s*$", (ROOT / "netlify/lib/story-kinds.mjs").read_text(), re.S | re.M)[1])
# head, line: the block under "Who is it for?". pages: five, because The page has up to five. ask: what he would ask them. see: this site's own pages. add: extras worth offering.
# start: the form's headline. h1: the page's headline when somebody arrives with ?for=. hi: the first line of the message. q, hint: the text box. link, link_hint: the link box. goals: the question over the buttons.
KINDS = {
    "fighter": dict(head="Everything a sponsor needs, in two minutes.", line="Your record, your fights and why you do it, in one place. When a promoter asks who you are, you send one link.",
        pages=[("Front page", "Your name, your weight and your next fight"), ("Fights", "Your record, with the video beside it"), ("My story", "How you started, in your words"), ("Sponsors", "Who backs you, and what they get"), ("Book me", "Fights, seminars and private lessons")],
        ask=["Which fight should people watch first?", "Who was there when nobody else was?", "What would you do with a real sponsor?"],
        see=[("My highlights", "/highlights/"), ("My high school tapes", "/high-school/"), ("My story", "/story/")], add=["form", "lang"],
        start="Start your fighter site.", h1="I’ll build the website that tells your fight story.", hi="I’d like a website for me as a fighter or coach.", goals="What should it do for you?",
        q="Who are you on the mat or in the ring?", hint="Your sport, your record and your gym. One line is enough.", link="Your Instagram, Tapology or Sherdog"),
    "gym": dict(head="People see the room before they walk in.", line="Who teaches, what a class looks like and when to come. It opens fast on a phone, because that’s where they’ll be standing when they look you up.",
        pages=[("Front page", "The room, the town and the next class"), ("Classes", "What you teach, when, and what it costs"), ("Coaches", "A face and a story for each one"), ("First visit", "What to bring, where to park, who to ask for"), ("Contact", "A map and a WhatsApp button")],
        ask=["What happens in somebody’s first class?", "Who walked in scared and stayed?", "Why does the gym have that name?"],
        see=[("Ocean Club, in two languages", "/gyms/vietnam/ocean-club/"), ("The Kick Center", "/gyms/cambodia/kick-center/"), ("Kiri Jiu-Jitsu", "/gyms/cambodia/kiri-jiu-jitsu/")], add=["form", "lang"],
        start="Start your gym’s site.", h1="I’ll build the website that tells your gym’s story.", hi="I’d like a website for my gym.", goals="What should it do for the gym?",
        q="Your gym, in a sentence", hint="Its name, the town and what you teach.", link="The gym’s Instagram, Facebook or map link"),
    "event": dict(head="One link for the card, the date and the sign-up.", line="Fighters sign up on their phones, sponsors see what they get, and the results stay up after the mats are rolled away.",
        pages=[("Front page", "The date, the place and the poster"), ("Sign up", "One phone screen for the fighters"), ("The card", "Who’s fighting, and why it matters"), ("Sponsors", "What a sponsor gets, with prices"), ("Results", "Every winner, photo and video")],
        ask=["Why does this event exist?", "Which match do you want people talking about?", "What does somebody get for buying a ticket?"],
        see=[("Da Lat Superfights, with sign-ups", "/da-lat-superfights/"), ("Saigon Superfights, five cards", "/saigon-superfights/"), ("The sponsor page", "/sponsor/")], add=["form", "lang"],
        start="Start your event’s site.", h1="I’ll build the website that tells your event’s story.", hi="I’d like a website for my event.", goals="What should it do for the event?",
        q="Your event, in a sentence", hint="Its name, the next date and the town.", link="The event’s page, or last year’s"),
    "business": dict(head="What you do, what it costs, how to book.", line="Prices on the page, so people stop asking. And the reason you started it, so they remember which one you were.",
        pages=[("Front page", "What you do, in one line"), ("Prices", "What it costs and what’s included"), ("Our story", "How it started, and who’s behind the counter"), ("Questions", "The ones you answer every day"), ("Book", "A form that writes you a WhatsApp message")],
        ask=["What do people ask you every single day?", "What were you doing before this?", "Which customer do you still talk about?"],
        see=[("A page with prices", "/sponsor/"), ("A booking page", "/book/"), ("Questions, with a search box", "/faq/")], add=["form", "answers"],
        start="Start your business site.", h1="I’ll build the website that tells your business’s story.", hi="I’d like a website for my business.", goals="What should it do for the business?",
        q="What do you do, and where?", hint="Say it the way you’d say it to a customer.", link="Your Instagram, map listing or old site"),
    "story": dict(head="If there are photos and somebody to ask, there’s a website in it.", line="A parent’s life, a trip, a career, a team. I ask the questions, so nobody has to sit down and write a book.",
        pages=[("Front page", "One photo and one line"), ("The story", "In chapters, in their words"), ("The photos", "In order, with who’s who"), ("The voice", "The recordings and the old tapes"), ("The people", "Everybody who was there")],
        ask=["What’s the story they always tell?", "Which photo would you save first?", "Who should see this in twenty years?"],
        see=[("Highway 1, and Mom and Dad’s visit", "/travels/"), ("Family tapes from 2003", "/high-school/"), ("My story, in chapters", "/story/")], add=["lang"],
        start="Start their story.", h1="I’ll build the website that tells the whole story.", hi="I’d like a website that tells a story.", goals="What is it?",
        q="Whose story is it?", hint="A name and one thing about them is enough.", link="A link to photos or a page, if there is one"),
}
XN = {k: (n, c) for k, n, c, _ in P.EXTRAS}
FIX = dict(start="Take back control.", hi="I’ve lost control of my website and I need it back.", q="What happened?", hint="Who had the account, and when you last got in. Never send me a password here.", link="The website’s address")   # the sixth choice on the form: not a new website, so no panel under "Who is it for?"
assert {*KINDS, "rescue"} == set(NAMES) and all(len(k["pages"]) == 5 for k in KINDS.values())

# The form (Zac, Dec 28, 2026: “upgrade the graphics”): a browser window beside it draws the visitor's site while they fill the form in. DEMO: the photo, the headline until they write one,
# and for each goal the word in the menu and the words on the button. The looks are .mk[data-look] in site.css. Client colours are allowed inside the window only, like in the five samples.
PICKPIC = {"fighter": ("hl-colombia", "50% 16%"), "gym": ("jg-team", "50% 22%"), "event": ("ssf2-hand", "50% 30%"), "business": ("helmet", "50% 34%"), "story": ("family", "60% 40%")}
WAYPIC = {"page": ("look-business-a", "50% 40%"), "story": ("iv-mirko", "50% 12%"), "film": ("sunfield", "50% 60%")}
DEMO = {
    "": dict(pic="turbines-sky", head="Your story goes here.", go={"a": ["Story", "Start here"], "b": ["Photos", "Look"], "c": ["Contact", "Write to me"]}),
    "fighter": dict(pic="zac", head="Your name. Your fights.", go={"sponsors": ["Sponsors", "Back me"], "fights": ["Fights", "Book me to fight"], "teach": ["Seminars", "Book a seminar"], "story": ["Story", "Read my story"]}),
    "gym": dict(pic="bam-river", head="Come and train with us.", go={"members": ["Join", "Try a class"], "coaches": ["Coaches", "Meet the coaches"], "kids": ["Kids", "See kids’ classes"], "visitors": ["Visitors", "Train while you’re here"]}),
    "event": dict(pic="ssf2-banners", head="The night, the card, the sign-up.", go={"signups": ["Sign up", "Sign up to fight"], "seats": ["Tickets", "Get a seat"], "sponsors": ["Sponsors", "Sponsor it"], "results": ["Results", "See the results"]}),
    "business": dict(pic="headland", head="What you do, in one line.", go={"bookings": ["Book", "Book now"], "prices": ["Prices", "See prices"], "explain": ["What we do", "How it works"], "start": ["Our story", "How it started"]}),
    "story": dict(pic="parents", head="The story they always tell.", go={"gift": ["For you", "Open it"], "life": ["The life", "Start at the beginning"], "trip": ["The trip", "See the photos"], "team": ["The team", "Meet everybody"]}),
}
assert all(set(DEMO[k]["go"]) == set(NAMES[k]["goals"]) for k in KINDS)
def shot(name, pos, sizes): return re.sub(r' style="[^"]*"', "", pic(name, sizes, "", "", "")).replace("<img ", f'<img style="object-position:{pos}" ')
MOCK = f'''<figure class="mk" data-look="">
            <div class="mk-win" aria-hidden="true">
              <div class="mk-bar"><i></i><i></i><i></i><span>yourname.com</span></div>
              <div class="mk-site">
                <div class="mk-pics">{"".join(f'<span data-pic="{k}">{shot(d["pic"], {"fighter": "50% 100%", "gym": "50% 74%", "event": "50% 20%", "business": "50% 40%", "story": "50% 20%"}.get(k, "50% 60%"), "(max-width: 960px) 92vw, 600px")}</span>' for k, d in DEMO.items())}</div>
                <div class="mk-top"><b data-m="name">Your name</b><span data-m="nav"></span></div>
                <div class="mk-say"><p data-m="head"></p><span class="mk-go" data-m="go"></span></div>
                <div class="mk-play" hidden><svg viewBox="0 0 24 24"><path d="M7 3L20 12L7 21Z"/></svg><span data-m="play"></span></div>
                <ul class="mk-keys"><li data-key="domain">Domain</li><li data-key="cloudflare">Cloudflare</li><li data-key="github">GitHub</li></ul>
              </div>
            </div>
            <figcaption>A rough idea, drawn from your answers. Yours gets designed for you, from scratch.</figcaption>
          </figure>'''

def who(k, first):
    d = KINDS[k]
    return f'''        <div class="ws-for" id="for-{k}" data-for="{k}"{"" if first else " hidden"}>
          <div>
            <h3 class="ws-h3">{e_(d["head"])}</h3>
            <p class="lede">{e_(d["line"])}</p>
            <p class="ws-cap">What I’d ask you</p>
            <ul class="ws-qs">
{nl.join(f"              <li>{e_(q)}</li>" for q in d["ask"])}
            </ul>
            <p class="ws-cap">See one I’ve made here</p>
            <p class="ws-see">{" ".join(f'<a class="lnk" href="{u}">{e_(x)}</a>' for x, u in d["see"])}</p>
          </div>
          <div>
            <p class="ws-cap">Five pages I’d start with</p>
            <ol class="steps">
{nl.join(f"              <li><span><b>{e_(a)}</b> {e_(b)}</span></li>" for a, b in d["pages"])}
            </ol>
            <a class="btn primary" href="#start" data-pick="{k}">{e_(d["start"].rstrip("."))}</a>
          </div>
        </div>'''

def goals(k):
    return f'''            <fieldset class="wide" data-only="{k}" hidden disabled><legend>{e_(KINDS[k]["goals"])} <span>Tap all that fit</span></legend>
{nl.join(f'              <label class="tap"><input type="checkbox" name="goal" value="{g}"><span>{e_(w)}</span></label>' for g, w in NAMES[k]["goals"].items())}
            </fieldset>'''
def adds(k):
    return f'''            <fieldset class="wide" data-only="{k}" hidden disabled><legend>Worth adding <span>Only if you want it</span></legend>
{nl.join(f'              <label class="tap"><input type="checkbox" name="extra" value="{x}"><span>{e_(XN[x][0])}, {usd(XN[x][1])}</span></label>' for x in KINDS[k]["add"])}
            </fieldset>'''
QA = [("How much does a website from Zac Crush cost?", f"{usd(page_[2])} if you send the photos and words, {usd(story[2])} if Zac interviews you first, and {usd(film[2])} plus travel if he comes and films you. Those are one-time prices in US dollars."),
      ("How long does Zac Crush take to build a website?", f"Seven days. The first draft comes on day three. The clock starts when he has your photos and answers, or the day after your call."),
      ("Do I own the website Zac Crush builds for me?", "Yes. The address is registered in your name and every file is yours. If you stop paying for care, you take the files and host them anywhere."),
      ("What does the monthly website care from Zac Crush cover?", f"{usd(P.CARE)} a month covers hosting, security, connecting your address and one round of small changes a month. It’s optional. The address itself is yours and costs about $10 to $20 a year at a registrar."),
      ("What do I need to send Zac Crush for a website?", "Your photos and videos, links to your pages, and answers to a short list of questions. With The story, the call replaces the questions."),
      ("How do I pay Zac Crush for a website?", "Half to start and half when it goes live. Zac sends a payment link, Wise or bank details, or an invoice after you’ve talked."),
      ("Can Zac Crush get my domain back?", f"Often, if it’s yours and it hasn’t been sold to somebody else. He starts with a {usd(P.LOOK)} look at who controls it and tells you what can be done. A domain rescue is {usd(P.RESCUE[0][2])}, and the look comes off that price. Registrar fees are extra."),
      ("What does Zac Crush charge to move Cloudflare or GitHub into my name?", f"{usd(P.RESCUE[1][2])} for Cloudflare and {usd(P.RESCUE[2][2])} for GitHub, or {usd(P.RESCUE[3][2])} for the domain, Cloudflare, the code and the hosting together. Anything else is {usd(P.HOUR)} an hour, {P.HOURS_MIN} hours or more. You have to show that you’re the owner.")]

QA += [("What does a one-time price mean for a website from Zac Crush?", f"You pay for the build once: {usd(page_[2])}, {usd(story[2])} or {usd(film[2])}. You never pay that again. Two things do come back: your domain’s yearly fee, which you pay to your registrar, and care at {usd(P.CARE)} a month, which is optional."),
       ("Is the domain included in the price of a website from Zac Crush?", "No. You register the domain yourself, in your own name and on your own card, and Zac connects it. A normal .com is about $10 to $20 a year. That way nobody but you can ever hold it."),
       ("Which domain registrar does Zac Crush recommend?", "One that charges the same price every year. In a registrar guide dated December 2, 2026, a .com at Cloudflare Registrar was $10.46 a year and at Porkbun $11.08, both the same on renewal. Check the renewal price before you buy, not the first-year offer."),
       ("What if I want an expensive domain for my website?", "That’s your choice and your bill. Names sold as premium, and endings like .ai or .io, cost more every year. Zac’s price for the website doesn’t change, because the domain is never part of it."),
       ("Does Zac Crush buy or hold domains for clients?", "No. He doesn’t resell domains or take a commission on them. The domain stays in your account, you keep the login, and he only gets access to its settings to connect the site."),
       ("Is there a contract for a website from Zac Crush?", "Yes. Before work starts you get a short agreement in plain language: what’s built, the price, the dates, who owns what, and a one-page sheet about your domain. Care has its own, and you can stop it any time.")]
QA = QA[:6]      # bare bones, Dec 28, 2026: six answers
# The four rules about a client's domain (Zac, Dec 26, 2026). The same four are in the client agreement's domain sheet: change both.
RULES = [("You buy it, in your own name.", "On your own card, in your own account. I’m never the owner."),
         ("It isn’t in my price.", "A normal .com is about $10 to $20 a year. A premium name or an ending like .ai costs more, and that’s your call."),
         ("Pick a registrar with one price every year.", "Look at the renewal price, not the first-year offer. I make nothing on it, so I’ll tell you straight."),
         ("You keep the login. I get the settings.", "I only need the domain’s settings to connect it. Never send anybody your password.")]
DSRC = [("Registrar prices compared, Instant Domain Search, December 2, 2026", "https://instantdomainsearch.com/learn/guides/best-domain-registrars-2026"),
        ("Why a domain can’t be bought forever, NameSilo", "https://www.namesilo.com/blog/en/domain-name-search/can-you-buy-a-domain-name-forever-maximum-registration-limits-explained"),
        ("Cloudflare Registrar", "https://www.cloudflare.com/products/registrar/")]

# The painted top (Zac, Dec 28, 2026: “much more captivating … brushstroke, try different colors”). Four looks, one photo each. bg, fg and story are the wall, the words and the last word; css is what the text and buttons turn into.
# pos: where the face is (0 to 1); pos2: the same on a phone. The drawing is assets/js/paint.js; the paint comes from _build/paint/make.py.
def look(name, src, big, small, pos, bg, fg, story, dark=False, pos2=None):
    ink = "#0a1f3a"; t = ink if dark else "#ffffff"
    return {"name": name, "src": "/assets/img/z/" + src, "big": big, "small": small, "pos": pos, "pos2": pos2 or pos, "bg": bg, "fg": fg, "story": story,
            "css": {"bg": bg, "fg": t, "sub": t, "accent": t, "rule": t, "btn": t, "btn-fg": "#ffffff" if dark else ink}}
PAINT = [look("Blue", "on-set", 1280, 800, [.54, .24], "#1249c6", "#ffffff", "#ffe14a"),
         look("Red", "hl-colombia", 1080, 720, [.5, .22], "#d2142c", "#fff1e0", "#8fe0ff"),
         look("Green", "pp-laugh", 1280, 800, [.6, .3], "#0b5f45", "#ffffff", "#ff9fc0"),
         look("Yellow", "mm-punch", 720, 720, [.62, .2], "#ffe14a", "#0a1f3a", "#d2142c", dark=True)]
PV = hashlib.sha1(b"".join(p.read_bytes() for p in sorted((ROOT / "assets/img/paint").glob("*.webp")))).hexdigest()[:8]
SUM = {k: (n, c) for k, n, c, *_ in P.SITES}
main = f'''    <section class="page-hero hero-pic t-blue ptop" id="paint" aria-labelledby="h-ws" data-v="{PV}" data-last="{e_((ROOT / "_build/paint/last.json").read_text())}" data-looks="{e_(json.dumps(PAINT))}">
      <script>document.currentScript.parentNode.classList.add('wait')</script>
      <canvas aria-hidden="true"></canvas>
      <div class="wrap">
        <div>
          <nav class="crumbs" aria-label="Breadcrumb"><a href="/work/">Work</a><span aria-hidden="true">/</span><span aria-current="page">Websites</span></nav>
          <h1><span class="sr-only" id="h-ws">I’ll build the website that tells your story.</span><span class="ptop-words" aria-hidden="true"></span></h1>
          <p class="lede">I ask people questions for a living. You talk, I listen, and {P.SITE_DAYS} days later your story is online, on your own address. From {usd(low)}.</p>
          <div class="btns"><a class="btn primary" href="#start">Start yours</a><a class="btn" href="#prices">See the prices</a></div>
          <div class="dabs" role="group" aria-label="Paint the wall another colour"><span aria-hidden="true">Repaint it</span>{"".join(f'<button class="dab" type="button" aria-label="{e_(q["name"])}" aria-pressed="{str(i == 0).lower()}" style="--c:{q["bg"]}"></button>' for i, q in enumerate(PAINT))}</div>
        </div>
        {pic("on-set", "(max-width: 960px) 100vw, 50vw", "", "eager")}
      </div>
      <button class="hold" type="button" aria-label="Pause the painting"><svg viewBox="0 0 24 24" aria-hidden="true"><path class="pa" d="M6 4H10V20H6ZM14 4H18V20H14Z"/><path class="pl" d="M7 3L20 12L7 21Z"/></svg></button>
      <script defer src="/assets/js/paint.js?v={hashlib.sha1((ROOT / "assets/js/paint.js").read_bytes()).hexdigest()[:8]}"></script>
    </section>

    <section class="t-mist" id="who" aria-labelledby="h-who">
      <div class="wrap">
        <div class="head-row"><h2 id="h-who">Who is it for?</h2><p>Tap one. The pages, the questions and the form change to fit.</p></div>
        <div class="chips" role="group" aria-labelledby="h-who">
{nl.join(f'          <button class="chip" type="button" data-kind="{k}" aria-pressed="{str(i == 0).lower()}" aria-controls="for-{k}">{e_(v["name"])}</button>' for i, (k, v) in enumerate((k, NAMES[k]) for k in KINDS))}
        </div>
{nl.join(who(k, i == 0) for i, k in enumerate(KINDS))}
        <p class="note">Already have a website, but somebody else holds the keys? <a href="#rescue">I fix that too</a>.</p>
        <noscript><style>.ws-for[hidden] {{ display: grid; }} #who .chips {{ display: none; }}</style></noscript>
      </div>
    </section>

    <section id="looks" aria-labelledby="h-looks">
      <div class="wrap">
        <div class="head-row"><h2 id="h-looks">What yours could look like</h2><p>Five sample designs, on a computer and a phone. Every site gets its own colours, its own type and its own words.</p></div>
      </div>
      <ul class="ws-looks">
{nl.join(f'        <li><a href="#start" data-pick="{k}">{pic(n, "(max-width: 800px) 100vw, " + ("50vw" if i < 2 else "33vw"))}<span class="say"><b>{e_(NAMES[k]["name"])}</b> <span>{e_(line)}</span> <span class="go">{e_(KINDS[k]["start"].rstrip("."))}</span></span></a></li>' for i, (k, (n, line)) in enumerate(LOOKS.items()))}
      </ul>
      <div class="wrap"><p class="note">These are samples, not clients’ sites. Four are drawn with my own things: me, my gym, my events and my parents’ visit. The motorbike tour is made up.</p></div>
    </section>

    <section id="example" aria-labelledby="h-ex">
      <div class="wrap two">
        <div class="prose">
          <h2 id="h-ex">You’re looking at the example.</h2>
          <p>This site is mine, and it was built the way yours will be: I said what I wanted, sent my photos and videos, and looked at every page before it went up. Have a look around. Start with <a class="lnk" href="/story/">My story</a>, <a class="lnk" href="/travels/">Travels</a> or <a class="lnk" href="/highlights/">Highlights</a>.</p>
        </div>
        <dl class="facts big">
{nl.join(f"          <div><dt>{e_(a)}</dt><dd>{e_(b)}</dd></div>" for a, b in FACTS)}
        </dl>
      </div>
    </section>

    <section id="prices" aria-labelledby="h-prices">
      <div class="wrap">
        <div class="head-row"><h2 id="h-prices">Three ways in</h2><p>One price, once, in US dollars. I take {P.SITE_SLOTS} new websites a month, so I can still do my day job.</p></div>
        <div class="svcs">
{nl.join(pack(p) for p in P.SITES)}
        </div>
        <p class="note">Half to start, half when it goes live. You see the first draft before the second half is due. <a class="lnk" href="/pay/">Ways to pay</a></p>
      </div>
    </section>

    <section class="half t-mist" id="care" aria-labelledby="h-care">
      {pic("suit-smile", "(max-width: 800px) 100vw, 47vw")}
      <div>
        <h2 id="h-care">Then I look after it. Or you take it and go.</h2>
        <p class="lede">Most builders rent you a website. Stop paying and it’s gone. Yours is a set of files in your name.</p>
        <p class="price"><b>{usd(P.CARE)}</b> <span>A month, if you want care</span></p>
        <ul class="plain">
          <li>Hosting and security</li>
          <li>One round of small changes a month</li>
          <li>Stop whenever you like and keep every file</li>
        </ul>
        <p class="note">For comparison, GoDaddy puts the upkeep of a small business site at $50 to $500 a month. Your address is separate and stays in your name: a .com is about $10 to $20 a year.</p>
      </div>
    </section>

    <section id="address" aria-labelledby="h-addr">
      <div class="wrap two">
        <div class="prose">
          <h2 id="h-addr">Your address stays yours</h2>
          <p>The price above is paid once. Your address, the domain, is the one thing you pay for every year, and you pay the registrar, not me.</p>
          <p>Nobody can buy a domain forever. It’s registered for up to ten years at a time and renewed for as long as you want it. So turn on auto-renew, and it’s yours for good.</p>
          <ul class="srcs">
{nl.join(f'            <li><a href="{u}" target="_blank" rel="noopener">{e_(t)}</a></li>' for t, u in DSRC)}
          </ul>
        </div>
        <ol class="steps">
{nl.join(f"          <li><span><b>{e_(a)}</b> {e_(b)}</span></li>" for a, b in RULES)}
        </ol>
      </div>
    </section>

    <section id="how" aria-labelledby="h-how">
      <div class="wrap two">
        <div class="prose">
          <h2 id="h-how">{P.SITE_DAYS} days, five steps</h2>
          <p>The clock starts when I have your photos and answers, or the day after our call.</p>
          <p>I ask the questions, shape the story and decide what goes on the page. You see it before anybody else does.</p>
        </div>
        <ol class="steps">
{nl.join(f"          <li>{e_(s)}</li>" for s in STEPS)}
        </ol>
      </div>
    </section>

    <section id="yours" aria-labelledby="h-yours">
      <div class="wrap two">
        <div>
          <h2 id="h-yours">Make it yours</h2>
          <p class="lede">It won’t look like mine. These come with every website.</p>
          <ul class="plain">
{nl.join(f"            <li>{e_(x)}</li>" for x in FREE)}
          </ul>
        </div>
        <div>
          <h3 class="ws-h3">Add what you need</h3>
          <ul class="adds">
{nl.join(f'            <li><div><b>{e_(n)}</b><span>{e_(line)}</span></div><button class="btn" type="button" data-add="{k}" aria-pressed="false"><span>Add</span> {usd(c)}</button></li>' for k, n, c, line in P.EXTRAS)}
          </ul>
          <p class="note">Tap what you want. It’s added to your request below, and nothing is charged here.</p>
        </div>
      </div>
    </section>

    <section class="t-mist" id="compare" aria-labelledby="h-cmp">
      <div class="wrap">
        <div class="head-row"><h2 id="h-cmp">What the other ways cost</h2><p>List prices, read on {CHECKED}. With a builder you do the writing and the building yourself. <a class="lnk" href="/website-cost-calculator/">Add up three years of each</a>.</p></div>
        <div class="tbl" tabindex="0" role="region" aria-label="Table: ways to get a website, what each costs, who does the work and how long it takes"><table class="c4">
          <thead><tr><td></td><th scope="col">What you pay</th><th scope="col">Who does the work</th><th scope="col">How long</th></tr></thead>
          <tbody>
{nl.join(f'            <tr><th scope="row">{e_(a)}</th><td>{e_(b)}</td><td>{e_(c)}</td><td>{e_(d)}</td></tr>' for a, b, c, d in THEM)}
            <tr class="me"><th scope="row">With me</th><td>{usd(page_[2])}, {usd(story[2])} or {usd(film[2])}, once. Care is {usd(P.CARE)} a month if you want it</td><td>You talk. I take care of the rest</td><td>{P.SITE_DAYS} days</td></tr>
          </tbody></table></div>
        <p class="note">A builder suits you better if you like doing it yourself or want to change things every day. A Wix site also has to stay on Wix: it can’t be moved to another host. Mine can.</p>
        <ul class="srcs">
{nl.join(f'          <li><a href="{u}" target="_blank" rel="noopener">{e_(t)}</a></li>' for t, u in SRC)}
        </ul>
      </div>
    </section>

    <section class="t-deep" id="rescue" aria-labelledby="h-rescue">
      <div class="wrap two">
        <div>
          <h2 id="h-rescue">Locked out of your own website?</h2>
          <p class="lede">The developer vanished. The domain expired. The account is under an email nobody can open. I work out who holds what, and what it takes to put it back in your name.</p>
          <p class="price"><b>{usd(P.LOOK)}</b> <span>The first look</span></p>
          <p class="ws-say">Every rescue starts here. I find out who controls each part, and you get a written answer: what can come back, how, and what it takes. Go ahead and it comes off the price. If it can’t be done, I tell you, and that’s all you pay.</p>
          <div class="btns"><a class="btn primary" href="#start" data-pick="rescue">Tell me what happened</a></div>
        </div>
        <div>
          <ul class="adds ws-fees">
{nl.join(f'            <li><div><b>{e_(n)}</b><span>{e_(line)}</span></div><b class="fee">{usd(c)}</b></li>' for k, n, c, line in P.RESCUE)}
            <li><div><b>Something else</b><span>Hosting, email, a site that went down. The minimum is {P.HOURS_MIN} hours.</span></div><b class="fee">{usd(P.HOUR)} <small>an hour</small></b></li>
            <li><div><b>Put me first</b><span>Your job goes ahead of my other work.</span></div><b class="fee">+{P.RUSH}%</b></li>
          </ul>
          <p class="note">Half to start, half when the keys are in your hands. Fees from other companies are extra: registrars often charge $80 to $200 to bring back an expired domain.</p>
        </div>
      </div>
      <div class="wrap ws-rules">
        <h3 class="ws-h3">Before you pay me</h3>
        <ul class="ws-three">
          <li><b>Renew it yourself first.</b> If the domain only just expired and you can still log in, renewing is usually a normal payment. You don’t need me for that.</li>
          <li><b>I work for the owner.</b> I’ll ask for proof that it’s yours: an invoice, the registration, the company papers. I ask the companies involved. I don’t break into accounts.</li>
          <li><b>Some things don’t come back.</b> GitHub won’t reopen an account that has lost its two-factor codes and its recovery options. If a stranger now owns your domain, that can take a formal case. A single-judge case at WIPO costs $1,500 to file, and you’d want a lawyer.</li>
        </ul>
        <ul class="srcs">
{nl.join(f'          <li><a href="{u}" target="_blank" rel="noopener">{e_(t)}</a></li>' for t, u in RSRC)}
        </ul>
      </div>
    </section>

    <section class="t-red" id="start" aria-labelledby="h-start">
      <div class="wrap split asking calm wz">
        <div class="wz-head">
          <h2 id="h-start">Start yours.</h2>
          <p class="lede">Fill it in and watch your site take shape. {P.REPLY}</p>
        </div>
        <div class="wz-mock">
          {MOCK}
        </div>
        <div class="wz-form">
          <form class="req story-form" action="/api/story/new" method="post" novalidate aria-labelledby="h-start">
            <fieldset class="wide picks" id="ws-kind"><legend>Who is it for?</legend>
{nl.join(f'              <label class="wz-pk"><input type="radio" name="kind" value="{k}"><span class="wz-pk-pic">{shot(*PICKPIC[k], "(max-width: 560px) 46vw, 260px") if k in PICKPIC else ""}</span><span class="wz-pk-say">{e_(v["name"])}</span></label>' for k, v in NAMES.items())}
            </fieldset>
{nl.join(goals(k) for k in KINDS)}
            <fieldset class="wide" data-only="rescue" hidden disabled><legend>What have you lost? <span>Tap all that fit</span></legend>
{nl.join(f'              <label class="tap"><input type="checkbox" name="goal" value="{g}"><span>{e_(w)}</span></label>' for g, w in NAMES["rescue"]["goals"].items())}
            </fieldset>
            <div class="wide"><label for="ws-story">Whose story is it?</label><textarea id="ws-story" name="story" rows="2" maxlength="600" aria-describedby="ws-story-h"></textarea><small id="ws-story-h">A sentence is enough.</small></div>
            <div class="wide"><label for="ws-link">Your Instagram or old site</label><input id="ws-link" name="link" type="text" inputmode="url" maxlength="160" enterkeyhint="next" autocapitalize="none" autocorrect="off" spellcheck="false" aria-describedby="ws-link-h"><small id="ws-link-h">If you have one, so I can look before I answer.</small></div>
            <fieldset class="wide picks ways3" id="ws-tier"><legend>Which way in?</legend>
{nl.join(f'              <label class="wz-pk"><input type="radio" name="tier" value="{k}"{" checked" if k == "story" else ""}><span class="wz-pk-pic">{shot(*WAYPIC[k], "(max-width: 560px) 40vw, 260px")}</span><span class="wz-pk-say"><b>{e_(n)}</b><strong>{usd(c)}</strong><small>{e_(w)}</small></span></label>' for k, n, c, w, *_ in P.SITES)}
              <label class="tap"><input type="radio" name="tier" value="unsure"><span>Not sure yet, help me pick</span></label>
            </fieldset>
{nl.join(adds(k) for k in KINDS)}
            <fieldset class="wide" data-only="rescue" hidden disabled><legend>In a hurry?</legend>
              <label class="tap"><input type="checkbox" name="extra" value="rush"><span>Put me first, {P.RUSH}% more</span></label>
            </fieldset>
            <div><label for="ws-name">Your name</label><input id="ws-name" name="name" type="text" autocomplete="name" maxlength="60" enterkeyhint="next" required></div>
            <div><label for="ws-reach">WhatsApp, email or Telegram</label><input id="ws-reach" name="reach" type="text" maxlength="80" enterkeyhint="send" autocapitalize="none" autocorrect="off" spellcheck="false" aria-describedby="ws-reach-h" required><small id="ws-reach-h">Where I answer you</small></div>
            <div class="trap" aria-hidden="true"><label for="ws-website">Leave this empty</label><input id="ws-website" name="website" type="text" tabindex="-1" autocomplete="off"></div>
            <div class="wide wz-send"><p class="sum" aria-live="polite"></p><button class="btn primary" type="submit">Send it to me</button><p class="told" role="status"></p></div>
            <small class="wide wz-note">All I need is who it’s for, your name and one way to reach you. Only I read it. No list, no newsletter.</small>
          </form>
          <div class="sent" tabindex="-1" hidden>
            <h3>Got it.</h3>
            <p>{P.REPLY} Want it faster? Send the same words where I’ll see them first.</p>
            <blockquote></blockquote>
            <div class="btns"><a class="btn primary" data-go="wa" target="_blank" rel="noopener">Send on WhatsApp</a><a class="btn" data-go="tg" target="_blank" rel="noopener">Send on Telegram</a><button class="btn" type="button" data-go="li">Copy it for LinkedIn</button></div>
            <p class="told" role="status"></p>
          </div>
        </div>
        <div class="wz-or">
          <p>Or just message me</p>
          <div class="wz-chat">
            <a data-wa href="{WA}?text={quote("Hi Zac, I’d like a website that tells my story.")}" target="_blank" rel="noopener"><img src="/assets/brand/whatsapp.svg" alt="" width="34" height="34" loading="lazy"><b>WhatsApp</b><span>+1 540 618 0904</span></a>
            <a href="{TG}" target="_blank" rel="noopener"><img src="/assets/brand/telegram.svg" alt="" width="34" height="34" loading="lazy"><b>Telegram</b><span>@zaccrush</span></a>
            <a href="{LI}" target="_blank" rel="noopener"><img src="/assets/brand/linkedin.svg" alt="" width="34" height="34" loading="lazy"><b>LinkedIn</b><span>Zac Crush</span></a>
          </div>
        </div>
      </div>
    </section>

    <section id="answers" aria-labelledby="h-qa">
      <div class="wrap">
        <div class="head-row"><h2 id="h-qa">Quick answers</h2><p><a class="lnk" href="/articles/#web">Longer answers about building a website</a></p></div>
        <div class="answers">
{nl.join(f'          <div><h3>{e_(q)}</h3><p>{e_(a)}</p></div>' for q, a in QA)}
        </div>
      </div>
    </section>

{CTA}'''

for cut in ("example", "yours", "compare"):      # bare bones, Dec 28, 2026
    main, n = re.subn(rf'    <section[^>]*id="{cut}".*?</section>\n\n', "", main, count=1, flags=re.S); assert n == 1, cut
JS = (ROOT / "_build/templates/websites.js").read_text().rstrip()
for k, v in {"__T__": SUM, "__X__": XN, "__CARE__": P.CARE, "__R__": {"jobs": {k: c for k, _, c, _ in P.RESCUE}, "look": P.LOOK, "hour": P.HOUR, "min": P.HOURS_MIN, "rush": P.RUSH}, "__K__": {k: {**{x: d[x] for x in ("start", "h1", "hi", "q", "hint", "link")}, **NAMES[k]} for k, d in KINDS.items()} | {"rescue": {**FIX, **NAMES["rescue"]}}, "__M__": {k: {"head": d["head"], "go": d["go"]} for k, d in DEMO.items()}}.items(): JS = JS.replace(k, json.dumps(v, ensure_ascii=False))
JS = JS.replace("__WA__", WA).replace("__TG__", TG).replace("__LI__", LI)

offers = [{"@type": "Offer", "@id": f"{U}#{k}-offer", "name": f"{n}: a website that tells your story", "description": ". ".join(g) + ".", "price": c, "priceCurrency": "USD", "url": f"{U}#{k}", "availability": "https://schema.org/LimitedAvailability"} for k, n, c, _, g in P.SITES]
service = {"@type": "Service", "@id": U + "#service", "name": "Websites that tell your story, by Zac Crush", "serviceType": "Website design and storytelling", "provider": Z, "url": U, "description": DESC, "offers": [{"@id": o["@id"]} for o in offers]}
fixes = [{"@type": "Offer", "@id": f"{U}#fix-{k}", "name": f"Getting control back: {n}", "description": line, "price": c, "priceCurrency": "USD", "url": U + "#rescue"} for k, n, c, line in [("look", "The first look", P.LOOK, "Who controls each part of your website, and what it takes to get it back, in writing. Taken off the price of the job."), *P.RESCUE]]
rescue = {"@type": "Service", "@id": U + "#rescue-service", "name": "Domain, Cloudflare and GitHub recovery, by Zac Crush", "serviceType": "Website and domain recovery", "provider": Z, "url": U + "#rescue", "description": "Getting a domain, a Cloudflare account’s settings or a GitHub repository back into its owner’s name.", "offers": [{"@id": o["@id"]} for o in fixes]}
page = {"@type": "WebPage", "@id": U + "#page", "url": U, "name": TITLE, "headline": "I’ll build the website that tells your story", "description": DESC, "inLanguage": "en", "isPartOf": {"@id": website["@id"]}, "about": {"@id": service["@id"]}, "mainEntity": {"@id": service["@id"]}, "author": Z,
        "breadcrumb": {"@id": U + "#breadcrumb"}, "datePublished": UP, "dateModified": UP, "hasPart": {"@id": U + "#answers"}, "primaryImageOfPage": OG}
render("websites/index.html", U, TITLE, DESC, "website", OG, "A website that tells your story, built by Zac Crush: Zac on the set of his interview show", [person, website, page, service, *offers, rescue, *fixes, faq(U, QA), *press, crumbs([("Zac Crush", SITE + "/"), ("Work", W), ("Websites", U)])], main, JS, "a-blue")
print("built the websites page")
