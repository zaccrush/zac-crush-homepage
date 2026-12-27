"""Builds the free tools (Zac, December 27, 2026: "a stupid easy way to make money, low maintenance … a tool that is related to my business … also do it for websites"):
/tools/ (the hub, with the five lists), /fight-poster-maker/ and /website-cost-calculator/. Sits under the Work tab; one footer link, "Free tools".

How they earn: they send people to his own offers, each has one sponsor spot ("Presented by …", data/prices.py TOOL_SPOT), and the product names go through data/partners.py, so a link pays once a program has accepted him.
Everything on them is in data/tools_data.py: the sponsors, the calculator's prices with their sources, the questions. The scripts are templates/poster-maker.js and templates/cost.js.
The poster is drawn in the visitor's own browser: photos never leave their phone, and the page says so. Keep that true. Nothing a visitor types is sent anywhere except by their own tap on WhatsApp.
The only thing stored is two counts (netlify/functions/tools-made.mjs and tools-count.mjs): posters saved and sums done, so a sponsor can be shown a real number. A count appears on the page once it reaches FROM.
The calculator never puts its thumb on the scale: the builders are on their cheapest plan, Zac's own row is marked as his, and no hours are counted unless the visitor sets a price on them.
The three example posters and the picture of the calculator on the hub are drawn from the real pages by toolpics.py, run by hand: draw them again when the looks or the prices change.
Rules: no "best" or "top". Nothing here says how Zac's own sites are made. No ads yet (Zac: later, when the pages have visitors).
"""
import hashlib, json, sys
from urllib.parse import quote
from offers import WA, P, nl, usd, vnd
from shell import CTA, DATA, IMAGES, ROOT, SITE, Z, crumbs, day, e_, faq, person, pic, render, website
sys.path.insert(0, str(DATA / "articles"))
import alts, partners, tools_data as T

HUB = f"{SITE}/tools/"; PM = f"{SITE}/fight-poster-maker/"; CC = f"{SITE}/website-cost-calculator/"
FROM = 10                      # a count shows once it has reached this
page_ = P.SITES[0]             # The page: the website the calculator prices for Zac
spot_usd, spot_vnd = P.TOOL_SPOT
def stamp(p):
    f = ROOT / p[1:]; return p + ("?v=" + hashlib.sha256(f.read_bytes()).hexdigest()[:8] if f.exists() else "")
PICS = json.loads(f.read_text()) if (f := DATA / "tool_pics.json").exists() else {}
def still(name, alt):
    """A picture drawn by toolpics.py. The page is built without it until it has been drawn."""
    src = f"/assets/img/tools/{name}.webp"
    return f'<img src="{stamp(src)}" width="{PICS[name][0]}" height="{PICS[name][1]}" alt="{e_(alt)}" loading="lazy" decoding="async">' if name in PICS and (ROOT / src[1:]).exists() else ""
def presented(tool):
    s = T.SPONSOR[tool]
    return f'\n          <p class="by">Presented by <a href="{e_(s["url"])}" target="_blank" rel="sponsored noopener">{e_(s["name"])}</a>. {e_(s["line"])}</p>' if s else ""
def spot(tool, name, watch, unit):
    """The sponsor spot while it's open. Sold, it's the line under the headline and this block goes."""
    if T.SPONSOR[tool]: return ""
    ask = WA + "?text=" + quote(f"Hi Zac, I’d like to put my name on the {name}.\nBusiness: \nWebsite: ")
    return f'''    <section class="t-mist tl-spot" id="sponsor" aria-labelledby="h-spot">
      <div class="wrap">
        <h2 id="h-spot">Put your name on it.</h2>
        <p class="lede">This tool has no sponsor yet. The spot is one line under the headline, on every visit: “Presented by” and your name, with a link to you.</p>
        <ul class="plain">
          <li>{usd(spot_usd)} ({vnd(spot_vnd)}) a month</li>
          <li>{("One", "Two", "Three", "Four", "Five", "Six")[P.MIN_MONTHS - 1]} months to start</li>
          <li>One sponsor, not a row of logos</li>
          <li>You see the same count I do: {watch}</li>
        </ul>
        <p class="made" data-made="{tool}" data-from="{FROM}" hidden><b></b> {unit} since {day(T.SINCE)}.</p>
        <div class="btns"><a class="btn primary" href="{e_(ask)}" target="_blank" rel="noopener">Ask me about it</a><a class="btn" href="/sponsor/">Or sponsor a fight</a></div>
      </div>
    </section>

'''
def answers(qa, head="Quick answers"):
    return f'''    <section id="answers" aria-labelledby="h-qa">
      <div class="wrap">
        <h2 id="h-qa">{head}</h2>
        <div class="answers">
{nl.join(f'          <div><h3>{e_(q)}</h3><p>{e_(a)}</p></div>' for q, a in qa)}
        </div>
      </div>
    </section>'''
def card(a):
    return f'''          <li><a href="/articles/{a['slug']}/">{pic(a['pic'], "(max-width: 680px) 100vw, (max-width: 1100px) 50vw, 33vw", alt="")}<h3>{e_(a['q'])}</h3></a></li>'''
from articles import BY           # every article, so a tool can point at the ones that go with it
def reads(slugs, head, line):
    return f'''    <section id="lists" aria-labelledby="h-lists">
      <div class="wrap">
        <div class="head-row"><h2 id="h-lists">{head}</h2><p>{line}</p></div>
        <ul class="reads">
{nl.join(card(BY[s]) for s in slugs)}
        </ul>
      </div>
    </section>'''
def app(u, name, desc, kind):
    return {"@type": "WebApplication", "@id": u + "#tool", "name": name, "url": u, "description": desc, "applicationCategory": kind, "operatingSystem": "Any", "browserRequirements": "A current web browser", "isAccessibleForFree": True,
            "offers": {"@type": "Offer", "price": 0, "priceCurrency": "USD"}, "author": Z, "publisher": Z, "inLanguage": "en"}
def webpage(u, title, desc, og, w=1200, h=630):
    return {"@type": "WebPage", "@id": u + "#page", "url": u, "name": title, "description": desc, "inLanguage": "en", "isPartOf": {"@id": website["@id"]}, "about": {"@id": u + "#tool"}, "author": Z, "breadcrumb": {"@id": u + "#breadcrumb"},
            "datePublished": T.SINCE, "dateModified": T.SINCE, "hasPart": {"@id": u + "#answers"}, "primaryImageOfPage": {"@type": "ImageObject", "url": og, "width": w, "height": h}}

# ---------------------------------------------------------------- the fight poster maker
PM_TITLE = "Fight Poster Maker: Free, No Sign-Up | Zac Crush"
PM_DESC = "Make a fight poster in a minute: two names, a date, a place and your photos. Free, no account, sized for stories and posts, and your photos never leave your phone."
PM_OG = f"{SITE}/assets/og/zac-crush-fight-poster-maker.jpg"
def photo(k, corner):
    return f'''            <div class="pm-photo">
              <span class="pm-lab">Photo, {corner} corner</span>
              <label class="pm-pick"><input id="pm-p{k}" type="file" accept="image/*" class="sr-only" aria-label="Photo for the {corner} corner"><span class="add">Add a photo</span><span class="swap">Change the photo</span></label>
              <small class="err" role="alert"></small>
              <div class="tune">
                <label for="pm-{k}x">Left and right</label><input id="pm-{k}x" name="{k}x" type="range" min="0" max="100" value="50">
                <label for="pm-{k}y">Up and down</label><input id="pm-{k}y" name="{k}y" type="range" min="0" max="100" value="22">
                <label for="pm-{k}z">Closer</label><input id="pm-{k}z" name="{k}z" type="range" min="0" max="150" value="0">
                <button class="plain-btn" type="button" data-drop>Take the photo out</button>
              </div>
            </div>'''
LOOKS = [("corners", "Red v blue"), ("night", "Fight night"), ("paper", "Brush")]
SHAPES = [("story", "Story, 9:16"), ("post", "Post, 4:5")]
shots = "".join(still(f"poster-{k}", f"An example poster in the look called {n}: Fight Night, Your Name versus Their Name") for k, n in LOOKS)
pm_main = f'''    <section class="page-hero hero-pic" aria-labelledby="h-pm">
      <div class="wrap">
        <div>
          <nav class="crumbs" aria-label="Breadcrumb"><a href="/tools/">Free tools</a></nav>
          <h1 id="h-pm">Fight poster maker</h1>
          <p class="lede">Two names, a date and a place. Add photos if you have them. You get a poster for your story and one for your feed, and your photos never leave your phone.</p>{presented("poster")}
          <div class="btns"><a class="btn primary" href="#make">Make one</a></div>
        </div>
        {pic("gma-stage", "(max-width: 960px) 100vw, 50vw", "", "eager")}
      </div>
    </section>

    <section class="t-deep tl-make" id="make" aria-labelledby="h-make">
      <div class="wrap pm-grid">
        <div class="pm-side">
          <h2 id="h-make">Make yours.</h2>
          <form class="req pm-form" id="pm-form" novalidate>
            <div class="wide"><label for="pm-title">The event</label><input id="pm-title" name="title" type="text" maxlength="40" placeholder="Fight Night" autocomplete="off" enterkeyhint="next"></div>
            <div><label for="pm-a">Red corner</label><input id="pm-a" name="a" type="text" maxlength="32" placeholder="Your name" autocomplete="off" enterkeyhint="next"></div>
            <div><label for="pm-an">Gym or record</label><input id="pm-an" name="an" type="text" maxlength="40" placeholder="Your gym" autocomplete="off" enterkeyhint="next"></div>
            <div><label for="pm-b">Blue corner</label><input id="pm-b" name="b" type="text" maxlength="32" placeholder="Their name" autocomplete="off" enterkeyhint="next"></div>
            <div><label for="pm-bn">Gym or record</label><input id="pm-bn" name="bn" type="text" maxlength="40" placeholder="Their gym" autocomplete="off" enterkeyhint="next"></div>
            <div><label for="pm-when">When</label><input id="pm-when" name="when" type="text" maxlength="36" placeholder="Sat 20 Feb, 7 pm" autocomplete="off" enterkeyhint="next"></div>
            <div><label for="pm-where">Where</label><input id="pm-where" name="where" type="text" maxlength="48" placeholder="Your gym, your city" autocomplete="off" enterkeyhint="next"></div>
            <div class="wide"><label for="pm-more">One more line</label><input id="pm-more" name="more" type="text" maxlength="56" placeholder="Free entry" autocomplete="off" enterkeyhint="done" aria-describedby="pm-more-h"><small id="pm-more-h">Tickets, the stream or a sponsor.</small></div>
{photo("a", "red")}
{photo("b", "blue")}
            <fieldset class="wide"><legend>The look</legend>
{nl.join(f'              <label><input type="radio" name="look" value="{k}"{" checked" if n == 0 else ""}><span>{e_(v)}</span></label>' for n, (k, v) in enumerate(LOOKS))}
            </fieldset>
            <fieldset class="wide"><legend>The shape</legend>
{nl.join(f'              <label><input type="radio" name="shape" value="{k}"{" checked" if n == 0 else ""}><span>{e_(v)}</span></label>' for n, (k, v) in enumerate(SHAPES))}
            </fieldset>
          </form>
        </div>
        <div class="pm-view">
          <canvas id="pm-canvas" width="1080" height="1920" role="img" aria-label="Your poster"></canvas>
          <div class="pm-do">
            <div class="btns"><button class="btn primary" id="pm-save" type="button">Save the poster</button><button class="btn" id="pm-share" type="button" hidden>Share it</button></div>
            <p class="pm-say" id="pm-say" role="status"></p>
            <p class="note">Your photos stay on your phone. Nothing is uploaded.</p>
          </div>
        </div>
      </div>
    </section>

    <section id="how" aria-labelledby="h-how">
      <div class="wrap">
        <h2 id="h-how">How it works</h2>
        <ol class="steps">
          <li><span><b>Type the fight.</b> The poster fills in as you go. Leave a box empty and it stays off the poster.</span></li>
          <li><span><b>Add a photo for each corner.</b> Or one, or none. Slide them until the faces sit right.</span></li>
          <li><span><b>Pick a look and a shape, then save.</b> Story for stories, post for the feed. Make both.</span></li>
        </ol>
        <p class="note">No account, and no mark across the picture. One small line at the bottom says where it was made.</p>{f"""
        <div class="pm-looks">{shots}</div>""" if shots else ""}
      </div>
    </section>

    <section class="half flip t-blue" id="rest" aria-labelledby="h-rest">
      <div>
        <h2 id="h-rest">Got the poster. Need the rest?</h2>
        <p class="lede">This part’s mine. I put fights together, I host them and I build the page your tickets link to.</p>
        <ul class="plain">
          <li><a class="lnk" href="/book/#commentary">A voice on the mic</a>, from {usd(P.DAY)} a day</li>
          <li><a class="lnk" href="/book/#events">An opponent</a>, when the card is one fight short</li>
          <li><a class="lnk" href="/websites/?for=event">A page for your event</a>, from {usd(page_[2])}</li>
        </ul>
      </div>
      <div class="pic">{pic("ropes", "(max-width: 800px) 100vw, 47vw")}</div>
    </section>

{spot("poster", "fight poster maker", "how many posters have been saved here", "posters saved here")}{answers(T.QA["poster"])}

{reads(["streamyard-alternatives-fight-night", "smoothcomp-alternatives", "riverside-alternatives"], "Running a show?", f'Three lists before you pay for software. Or <a class="lnk" href="/tools/">see every tool</a>.')}

{CTA}'''
JS = lambda name: (ROOT / f"_build/templates/{name}.js").read_text().rstrip()
render("fight-poster-maker/index.html", PM, PM_TITLE, PM_DESC, "website", PM_OG, "Fight poster maker, by Zac Crush",
       [person, website, webpage(PM, PM_TITLE, PM_DESC, PM_OG), app(PM, "Fight poster maker", PM_DESC, "DesignApplication"), faq(PM, T.QA["poster"]), crumbs([("Zac Crush", SITE + "/"), ("Free tools", HUB), ("Fight poster maker", PM)])],
       pm_main, JS("poster-maker"), "a-blue")

# ---------------------------------------------------------------- the website cost calculator
CC_TITLE = "Website Cost Calculator: 3 Years, Side by Side | Zac Crush"
CC_DESC = "Add up what a website costs over one to five years on Wix, Squarespace, Webflow or WordPress, with a freelancer, or built by Zac Crush. Count your own hours too."
CC_OG = f"{SITE}/assets/og/zac-crush-website-cost-calculator.jpg"
N = 3                          # the years the page opens on
def total(r, years=N): return r["first"] + r["year"] * (years - 1)
mine = page_[2] + P.CARE * 12 * N
top = max([total(r) for r in T.COST] + [mine, T.FREELANCER[0]])
low = min(T.COST, key=total)
keys = [r["key"] for r in T.COST if r["key"]]
def row(r):
    name = partners.link(r["key"]) if r["key"] else e_(r["name"])
    how = f"{N} years of the plan" if r["first"] == r["year"] else f"{usd(r['first'])}, then {usd(r['year'])} a year"
    return f'''            <li data-first="{r['first']}" data-year="{r['year']}" data-name="{e_(r['name'])}">
              <div><b>{name}</b><span>{e_(r['what'])}</span></div>
              <div class="cc-sum"><b data-total>{usd(total(r))}</b><span data-how>{how}</span></div>
              <i class="cc-bar" style="--w:{total(r) / top * 100:.1f}%"></i>
            </li>'''
lo, hi = T.FREELANCER
def radios(name, values, picked, say):
    return nl.join(f'              <label><input type="radio" name="{name}" value="{v}"{" checked" if v == picked else ""}><span>{say(v)}</span></label>' for v in values)
cc_qa = [(f"What does a website cost over {N} years?", f"On a builder’s cheapest plan with your own address, about {', '.join(f'{usd(total(r))} on {r["name"]}' for r in T.COST[:3])} and {usd(total(T.COST[3]))} on {T.COST[3]['name']}, going by their prices on {T.CHECKED}. A freelancer charges {usd(lo)} to {usd(hi)} once. Zac Crush charges {usd(page_[2])} once, plus {usd(P.CARE)} a month if you want care."), *T.QA["cost"]]
cc_main = f'''    <section class="page-hero hero-pic" aria-labelledby="h-cc">
      <div class="wrap">
        <div>
          <nav class="crumbs" aria-label="Breadcrumb"><a href="/tools/">Free tools</a></nav>
          <h1 id="h-cc">Website cost calculator</h1>
          <p class="lede">What a website costs over three years: four builders, WordPress, a freelancer or me, side by side. Then put a price on your own evenings and watch it change.</p>{presented("cost")}
          <div class="btns"><a class="btn primary" href="#sum">Run the numbers</a></div>
        </div>
        {pic("host", "(max-width: 960px) 100vw, 50vw", "", "eager")}
      </div>
    </section>

    <section class="t-deep tl-sum" id="sum" aria-labelledby="h-sum">
      <div class="wrap cc-grid">
        <div>
          <h2 id="h-sum">Your numbers.</h2>
          <form class="req cc-form" id="cc-form" novalidate>
            <fieldset class="wide"><legend>How many years?</legend>
{radios("years", T.YEARS, N, lambda v: f"{v} year{'s' if v > 1 else ''}")}
            </fieldset>
            <fieldset class="wide"><legend>What’s an hour of your time worth?</legend>
{radios("rate", T.RATES, 0, lambda v: usd(v) if v else "Don’t count it")}
            </fieldset>
            <fieldset class="wide" id="cc-hours" disabled><legend>How many hours would building it take you?</legend>
{radios("hours", T.HOURS, 20, lambda v: f"{v} hours")}
              <small>Elementor puts a simple site at one to three days of work and a small business site at one to two weeks.</small>
            </fieldset>
            <fieldset class="wide"><legend>If I build it</legend>
              <label><input type="radio" name="care" value="1" checked><span>With care, {usd(P.CARE)} a month</span></label>
              <label><input type="radio" name="care" value="0"><span>No care, I’ll host it</span></label>
            </fieldset>
          </form>
        </div>
        <div class="cc-out">
          <ol class="cc-rows" id="cc-rows" data-once="{page_[2]}" data-month="{P.CARE}" data-lo="{lo}" data-hi="{hi}">
{nl.join(row(r) for r in T.COST)}
            <li data-row="freelancer">
              <div><b>A freelancer</b><span>For a small site, once. Hosting and upkeep are on top</span></div>
              <div class="cc-sum"><b data-total>{usd(lo)} to {usd(hi)}</b><span data-how>Whatever the years</span></div>
              <i class="cc-bar range" style="--w:100%;--lo:{lo / top * 100:.1f}%"></i>
            </li>
            <li class="me" data-row="zac">
              <div><b>I build it</b><span>This one’s mine. {e_(page_[1])}: up to five pages, {usd(page_[2])} once</span></div>
              <div class="cc-sum"><b data-total>{usd(mine)}</b><span data-how>{usd(page_[2])} and {N * 12} months of care</span></div>
              <i class="cc-bar" style="--w:{mine / top * 100:.1f}%"></i>
            </li>
          </ol>
          <p class="cc-say" id="cc-say" role="status">On money alone, {e_(low["name"])} is the lowest: {usd(total(low))} over {N} years. You build it yourself.</p>
          <div class="btns"><a class="btn primary" id="cc-send" href="{e_(WA + "?text=" + quote("Hi Zac, I ran your website cost calculator and I’d like to talk about a website."))}" target="_blank" rel="noopener">Send me these numbers</a><button class="btn" id="cc-copy" type="button">Copy them</button></div>
          <p class="note">Sending opens WhatsApp with the numbers written out for you. This page keeps none of them.</p>
        </div>
      </div>
    </section>

    <section id="whats-in" aria-labelledby="h-in">
      <div class="wrap">
        <h2 id="h-in">What’s in the numbers</h2>
        <ul class="plain cc-notes">
          <li>Each builder is on its cheapest plan that puts the site on your own address, paid a year at a time. Paying month by month costs more.</li>
          <li>Your address isn’t in any row. It’s about $10 to $20 a year whichever way you go, and some plans include the first year.</li>
          <li>Taking payments needs a bigger plan. On Wix that starts at $29 a month.</li>
          <li>A freelancer’s price is for the build. Hosting and upkeep come on top, and they vary too much to add up here.</li>
          <li>Mine is {e_(page_[1])}: up to five pages, {usd(page_[2])} once. Care is {usd(P.CARE)} a month for hosting, security and one round of small changes. Without it, you take the files and host them where you like.</li>
          <li>No hours are counted for a freelancer or for me. You’ll still spend a few choosing photos and answering questions.</li>
        </ul>
        <p class="note">{e_(partners.money(keys))}</p>
        <p class="note">Prices read on {T.CHECKED}, from:</p>
        <ul class="srcs">
{nl.join(f'          <li><a href="{u}" target="_blank" rel="noopener">{e_(t)}</a></li>' for t, u in T.SRC)}
        </ul>
      </div>
    </section>

    <section class="half t-blue" id="rest" aria-labelledby="h-rest">
      <div class="pic">{pic("on-set", "(max-width: 800px) 100vw, 47vw")}</div>
      <div>
        <h2 id="h-rest">Rather hand it over?</h2>
        <p class="lede">This part’s mine. I interview people for a living. Tell me your story and I’ll build the website that tells it, live in {P.SITE_DAYS} days, on your own address.</p>
        <div class="btns"><a class="btn primary" href="/websites/">See how I build one</a><a class="btn" href="/websites/#prices">The prices</a></div>
      </div>
    </section>

{spot("cost", "website cost calculator", "how many times the sums have been done here", "sums done here")}{answers(cc_qa)}

{reads(["wix-alternatives", "how-much-does-a-website-cost", "website-builder-vs-custom-website"], "Still choosing?", f'Three to read first. Or <a class="lnk" href="/articles/#web">see all the website articles</a>.')}

{CTA}'''
render("website-cost-calculator/index.html", CC, CC_TITLE, CC_DESC, "website", CC_OG, "Website cost calculator, by Zac Crush",
       [person, website, webpage(CC, CC_TITLE, CC_DESC, CC_OG), app(CC, "Website cost calculator", CC_DESC, "FinanceApplication"), faq(CC, cc_qa), crumbs([("Zac Crush", SITE + "/"), ("Free tools", HUB), ("Website cost calculator", CC)])],
       cc_main, JS("cost"), "a-blue")

# ---------------------------------------------------------------- the hub
HUB_TITLE = "Free Tools for Fight Nights and Websites | Zac Crush"
HUB_DESC = "A free fight poster maker, a website cost calculator, and five lists of what to use instead of Riverside, StreamYard, Smoothcomp, Tiger Muay Thai and Wix."
HUB_OG = f"{SITE}/assets/og/zac-crush-tools.jpg"
cost_pic = still("cost", f"The website cost calculator: {N} years on {', '.join(r['name'] for r in T.COST[:4])}, each with its total")
hub_main = f'''    <section class="page-hero hero-pic t-blue" aria-labelledby="h-hub">
      <div class="wrap">
        <div>
          <h1 id="h-hub">Free tools.</h1>
          <p class="lede">A poster for your next fight, and what a website really costs. No account, nothing to install. Then five lists for when you’re about to pay for software.</p>
          <nav class="toc" aria-label="On this page"><a href="#poster">Fight poster maker</a><a href="#cost">Website cost calculator</a><a href="#lists">The lists</a></nav>
        </div>
        {pic("suit-smile", "(max-width: 960px) 100vw, 50vw", "", "eager")}
      </div>
    </section>

    <section class="tl-two" id="poster" aria-labelledby="h-poster">
      <div class="wrap">
        <div>
          <h2 id="h-poster">Fight poster maker</h2>
          <p class="lede">Two names, a date, a place and your photos. Three looks, sized for a story and for the feed. Your photos never leave your phone.</p>
          <div class="btns"><a class="btn primary" href="/fight-poster-maker/">Make a poster</a></div>
        </div>
        <a class="tl-shots" href="/fight-poster-maker/" tabindex="-1" aria-hidden="true">{shots}</a>
      </div>
    </section>

    <section class="tl-two t-mist" id="cost" aria-labelledby="h-cost">
      <div class="wrap">
        <div>
          <h2 id="h-cost">Website cost calculator</h2>
          <p class="lede">{N} years on Wix, Squarespace, Webflow or WordPress, with a freelancer, or built by me. Put a price on your own evenings and see which one is really cheapest.</p>
          <div class="btns"><a class="btn primary" href="/website-cost-calculator/">Run the numbers</a></div>
        </div>
        <a class="tl-shots one" href="/website-cost-calculator/" tabindex="-1" aria-hidden="true">{cost_pic}</a>
      </div>
    </section>

{reads([a["slug"] for a in alts.ARTICLES], "Before you pay for software", "Ten other options each time, with what they charge and the catch.")}

{CTA}'''
items = [("Fight poster maker", PM), ("Website cost calculator", CC)] + [(a["q"], f"{SITE}/articles/{a['slug']}/") for a in alts.ARTICLES]
lst = {"@type": "ItemList", "@id": HUB + "#list", "name": "Free tools and lists by Zac Crush", "numberOfItems": len(items), "itemListElement": [{"@type": "ListItem", "position": k, "name": n, "url": u} for k, (n, u) in enumerate(items, 1)]}
page = {"@type": "CollectionPage", "@id": HUB + "#page", "url": HUB, "name": HUB_TITLE, "headline": "Free tools.", "description": HUB_DESC, "inLanguage": "en", "isPartOf": {"@id": website["@id"]}, "author": Z, "breadcrumb": {"@id": HUB + "#breadcrumb"},
        "datePublished": T.SINCE, "dateModified": T.SINCE, "mainEntity": {"@id": HUB + "#list"}}
render("tools/index.html", HUB, HUB_TITLE, HUB_DESC, "website", HUB_OG, "Free tools by Zac Crush", [person, website, page, lst, crumbs([("Zac Crush", SITE + "/"), ("Free tools", HUB)])], hub_main, "", "a-blue")
print(f"built the tools: the poster maker, the cost calculator and the hub with {len(alts.ARTICLES)} lists")
