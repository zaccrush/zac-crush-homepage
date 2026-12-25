"""Builds /websites/: Zac builds a website that tells your story, with this site as the example (he asked for it on Dec 26, 2026).

What he decided that day: he and Claude build each one; it's for fighters and coaches, gyms and promotions, small businesses and anyone with a story; three ways in (you send it, he interviews you, he films you);
a one-time price plus monthly care; five new websites a month; seven days; English only; half to start. Prices: data/prices.py (SITES, EXTRAS, CARE). He asked for them to be "set from research", so they're Claude's until he changes them.
The form saves a request for his private page (/website-desk, netlify/functions/story-*.mjs, netlify/lib/story.mjs) and, once he has connected a bot there, tells his Telegram. Then it offers WhatsApp, Telegram and LinkedIn with the message written.
THEM is what other ways cost. Every number has its source in SRC and was read on CHECKED. Recheck them together and move the date; don't change one row alone.
Rules: no "best", no invented clients, quotes or results. The proof is this site, and the numbers about it are counted from the files. Say plainly that Claude writes the code.
"""
import json, re
from offers import WA, P, nl, usd
from shell import CTA, ROOT, SITE, W, Z, crumbs, e_, faq, person, pic, press, render, website
from nav import site_pages

U = f"{SITE}/websites/"
TITLE = "A Website That Tells Your Story, Built in 7 Days | Zac Crush"
low = P.SITES[0][2]
DESC = f"I interview people for a living. Tell me your story and I’ll build the website that tells it: from {usd(low)}, live in {P.SITE_DAYS} days, on your own address, and yours to keep."
UP = "2026-12-26"; CHECKED = "December 26, 2026"; OG = f"{SITE}/assets/og/zac-crush-websites.jpg"
TG = "https://t.me/zaccrush"; LI = "https://www.linkedin.com/in/zac-crush/"
page_, story, film = P.SITES

pages = len({*site_pages(), "websites/index.html"}) // 10 * 10
asked = len(re.findall(r'<details class="qa"', (ROOT / "faq/index.html").read_text())) // 100 * 100
FACTS = [(f"{pages}+ pages", "Every one written for this site. There’s no template under it."),
         (f"{asked}+ questions answered", "On one page you can search, each with a link of its own."),
         ("5 colours, 1 typeface", "Picked once, used everywhere. Yours will be your own."),
         ("2 languages", "Vietnamese and English, where the readers need both.")]
SHOTS = [("site-home", "The front page", "/"), ("site-travels", "Travels, from the drone", "/travels/"), ("site-dalat", "A sign-up form with one button", "/da-lat-superfights/#join")]

def pack(p):
    k, name, price, who, gets = p
    return f'''          <article class="svc pack {'t-deep' if k == 'story' else 't-mist'}" id="{k}">
            <div><h3>{e_(name)}</h3><p class="price"><b>{usd(price)}</b> <span>{e_(who)}</span></p></div>
            <ul class="plain">
{nl.join(f"              <li>{e_(g)}</li>" for g in gets)}
            </ul>
            <a class="btn{' primary' if k == 'story' else ''}" href="#start" data-tier="{k}">Start with this one</a>
          </article>'''

STEPS = ["You fill in the form. It takes two minutes.", "We talk, or you send me your photos, videos and answers.", "Day three: you get a link to the first draft.",
         "You tell me what to change. Two rounds are included.", f"Day {P.SITE_DAYS}: it’s live on your own address."]
FREE = ["Your colours and your typeface", "Which pages you want, and what they’re called", "Your own address, in your name", "Your photos and videos, where you want them", "A form that sends you a WhatsApp message"]

# What the other ways cost. (who, what you pay, who does the work, how long)
THEM = [
    ("Wix", "$204 to $432 for the first year on the Light, Core and Business plans, paid up front", "You", "Your own evenings"),
    ("Squarespace", "$19 to $99 a month, billed yearly", "You", "Your own evenings"),
    ("Webflow", "$15 or $25 a month for one site, billed yearly", "You, and it takes learning", "Your own evenings"),
    ("WordPress", "About $415 for the first year of a typical business site", "You, plus updates", "Your own evenings"),
    ("A freelancer", "$500 to $5,000 and up for the project", "They build. Ask who writes", "1 to 2 weeks for a simple site, 4 to 8 for a small business"),
    ("An agency", "$3,000 to $30,000 and up", "A team", "Around six weeks"),
]
SRC = [("Wix plan prices for the first year, Gizmodo", "https://gizmodo.com/best-website-builder/wix/pricing"),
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
WHO = [("Fighters and coaches", "Your record, your fights and why you do it, in one place a sponsor can read in two minutes.", [("My highlights", "/highlights/"), ("My story", "/story/")]),
       ("Gyms and promotions", "Who teaches, what a class looks like, the next event and a sign-up that works on a phone.", [("A gym page", "/gyms/vietnam/ocean-club/"), ("An event with sign-ups", "/da-lat-superfights/")]),
       ("Small businesses", "What you do, what it costs and how to book you. Prices on the page, so people stop asking.", [("A page with prices", "/sponsor/"), ("A booking page", "/book/")]),
       ("Anyone with a story", "A parent’s life, a trip, a career, a team. If there are photos and somebody to ask, there’s a website in it.", [("A week on Highway 1", "/travels/"), ("Family tapes from 2003", "/high-school/")])]
QA = [("How much does a website from Zac Crush cost?", f"{usd(page_[2])} if you send the photos and words, {usd(story[2])} if Zac interviews you first, and {usd(film[2])} plus travel if he comes and films you. Those are one-time prices in US dollars."),
      ("How long does Zac Crush take to build a website?", f"Seven days. The first draft comes on day three. The clock starts when he has your photos and answers, or the day after your call."),
      ("Do I own the website Zac Crush builds for me?", "Yes. The address is registered in your name and every file is yours. If you stop paying for care, you take the files and host them anywhere."),
      ("What does the monthly website care from Zac Crush cover?", f"{usd(P.CARE)} a month covers hosting, security, connecting your address and one round of small changes a month. It’s optional. The address itself is yours and costs about $10 to $20 a year at a registrar."),
      ("What do I need to send Zac Crush for a website?", "Your photos and videos, links to your pages, and answers to a short list of questions. With The story, the call replaces the questions."),
      ("How do I pay Zac Crush for a website?", "Half to start and half when it goes live. Zac sends a payment link, Wise or bank details, or an invoice after you’ve talked."),
      ("Who builds the websites Zac Crush sells?", "Zac asks the questions, shapes the story and decides what goes on the page. The code is written with Claude, an AI made by Anthropic. This site was built the same way."),
      ("What kind of website does Zac Crush not build?", "Online stores with hundreds of products, apps and anything people log in to. For a store, a service like Shopify fits better.")]

SUM = {k: (n, c) for k, n, c, *_ in P.SITES}
main = f'''    <section class="page-hero hero-pic t-blue" aria-labelledby="h-ws">
      <div class="wrap">
        <div>
          <nav class="crumbs" aria-label="Breadcrumb"><a href="/work/">Work</a><span aria-hidden="true">/</span><span aria-current="page">Websites</span></nav>
          <h1 id="h-ws">I’ll build the website that tells your story.</h1>
          <p class="lede">I ask people questions for a living. You talk, I listen, and {P.SITE_DAYS} days later your story is online, on your own address. From {usd(low)}.</p>
          <div class="btns"><a class="btn primary" href="#start">Start yours</a><a class="btn" href="#prices">See the prices</a></div>
        </div>
        {pic("on-set", "(max-width: 960px) 100vw, 50vw", "", "eager")}
      </div>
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
      <div class="hs-shots ws-shots">
        <ul>
{nl.join(f'          <li><figure><a href="{u}">{pic(n, "(max-width: 800px) 100vw, 33vw")}</a><figcaption>{e_(c)}</figcaption></figure></li>' for n, c, u in SHOTS)}
        </ul>
      </div>
    </section>

    <section id="prices" aria-labelledby="h-prices">
      <div class="wrap">
        <div class="head-row"><h2 id="h-prices">Three ways in</h2><p>One price, once, in US dollars. I take {P.SITE_SLOTS} new websites a month, so I can still do my day job.</p></div>
        <div class="svcs">
{nl.join(pack(p) for p in P.SITES)}
        </div>
        <p class="note">Half to start, half when it goes live. You see the first draft before the second half is due.</p>
      </div>
    </section>

    <section class="half t-mist" id="care" aria-labelledby="h-care">
      {pic("rooftop", "(max-width: 800px) 100vw, 47vw", "up")}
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

    <section id="how" aria-labelledby="h-how">
      <div class="wrap two">
        <div class="prose">
          <h2 id="h-how">{P.SITE_DAYS} days, five steps</h2>
          <p>The clock starts when I have your photos and answers, or the day after our call.</p>
          <p>I’ll be straight about how it’s made. I ask the questions, shape the story and decide what goes on the page. The code is written with Claude, an AI made by Anthropic. That’s why it takes a week and not two months.</p>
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
        <div class="head-row"><h2 id="h-cmp">What the other ways cost</h2><p>List prices, read on {CHECKED}. With a builder you do the writing and the building yourself.</p></div>
        <div class="tbl" tabindex="0" role="region" aria-label="Table: ways to get a website, what each costs, who does the work and how long it takes"><table class="c4">
          <thead><tr><td></td><th scope="col">What you pay</th><th scope="col">Who does the work</th><th scope="col">How long</th></tr></thead>
          <tbody>
{nl.join(f'            <tr><th scope="row">{e_(a)}</th><td>{e_(b)}</td><td>{e_(c)}</td><td>{e_(d)}</td></tr>' for a, b, c, d in THEM)}
            <tr class="me"><th scope="row">With me</th><td>{usd(page_[2])}, {usd(story[2])} or {usd(film[2])}, once. Care is {usd(P.CARE)} a month if you want it</td><td>I ask, write and build. You talk</td><td>{P.SITE_DAYS} days</td></tr>
          </tbody></table></div>
        <p class="note">A builder suits you better if you like doing it yourself, want to change things every day, or need a big online store. A Wix site also has to stay on Wix: it can’t be moved to another host. Mine can.</p>
        <ul class="srcs">
{nl.join(f'          <li><a href="{u}" target="_blank" rel="noopener">{e_(t)}</a></li>' for t, u in SRC)}
        </ul>
      </div>
    </section>

    <section id="who" aria-labelledby="h-who">
      <div class="wrap">
        <h2 id="h-who">Who it’s for</h2>
        <div class="answers">
{nl.join(f'          <div><h3>{e_(a)}</h3><p>{e_(b)} ' + " ".join(f'<a class="lnk" href="{u}">{e_(t)}</a>' for t, u in links) + "</p></div>" for a, b, links in WHO)}
        </div>
        <p class="note">I don’t build online stores with hundreds of products, apps, or anything people log in to.</p>
      </div>
    </section>

    <section class="t-red" id="start" aria-labelledby="h-start">
      <div class="wrap split asking calm ws-ask">
        <div>
          <h2 id="h-start">Start yours.</h2>
          <p class="lede">{P.REPLY} Tell me who you are and I’ll tell you if I can do it justice.</p>
        </div>
        <div class="ws-or">
          <p>Or just message me</p>
          <div class="channels">
            <a class="btn" href="{WA}?text={e_("Hi%20Zac%2C%20I%E2%80%99d%20like%20a%20website%20that%20tells%20my%20story.")}" target="_blank" rel="noopener"><span>WhatsApp</span><span>+1 540 618 0904</span></a>
            <a class="btn" href="{TG}" target="_blank" rel="noopener"><span>Telegram</span><span>@zaccrush</span></a>
            <a class="btn" href="{LI}" target="_blank" rel="noopener"><span>LinkedIn</span><span>Zac Crush</span></a>
          </div>
        </div>
        <div class="ws-form">
          <form class="req story-form" action="/api/story/new" method="post" novalidate aria-labelledby="h-start">
            <fieldset class="wide"><legend>Which one</legend>
{nl.join(f'              <label><input type="radio" name="tier" value="{k}"{" checked" if k == "story" else ""}><span>{e_(n)}, {usd(c)}</span></label>' for k, n, c, *_ in P.SITES)}
              <label><input type="radio" name="tier" value="unsure"><span>Not sure yet</span></label>
            </fieldset>
            <div><label for="ws-name">Your name</label><input id="ws-name" name="name" type="text" autocomplete="name" maxlength="60" enterkeyhint="next" required></div>
            <div><label for="ws-reach">WhatsApp, email or Telegram</label><input id="ws-reach" name="reach" type="text" maxlength="80" enterkeyhint="next" autocapitalize="none" aria-describedby="ws-reach-h" required><small id="ws-reach-h">Where I answer you</small></div>
            <div class="wide"><label for="ws-story">Whose story is it?</label><textarea id="ws-story" name="story" rows="3" maxlength="600" aria-describedby="ws-story-h"></textarea><small id="ws-story-h">A sentence is enough. Paste your Instagram or your old site if you have one.</small></div>
            <div class="trap" aria-hidden="true"><label for="ws-website">Leave this empty</label><input id="ws-website" name="website" type="text" tabindex="-1" autocomplete="off"></div>
            <div class="wide"><p class="sum" aria-live="polite"></p><button class="btn primary" type="submit">Send it to me</button><p class="told" role="status"></p><small>Only I read this. No list, no newsletter.</small></div>
          </form>
          <div class="sent" tabindex="-1" hidden>
            <h3>Got it.</h3>
            <p>{P.REPLY} Want it faster? Send the same words where I’ll see them first.</p>
            <blockquote></blockquote>
            <div class="btns"><a class="btn primary" data-go="wa" target="_blank" rel="noopener">Send on WhatsApp</a><a class="btn" data-go="tg" target="_blank" rel="noopener">Send on Telegram</a><button class="btn" type="button" data-go="li">Copy it for LinkedIn</button></div>
            <p class="told" role="status"></p>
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

JS = '''    // Websites: the form saves a request for Zac, then offers the same words on WhatsApp, Telegram or LinkedIn.
    (function () {
      var f = document.querySelector('.story-form'); if (!f) return;
      var T = __T__, X = __X__, CARE = __CARE__, picked = [], sum = f.querySelector('.sum'), told = f.querySelector('.told'), b = f.querySelector('button[type=submit]'), sent = document.querySelector('.sent');
      function usd(n) { return '$' + n.toLocaleString('en-US'); }
      function tier() { return f.elements.tier.value; }
      function build() {
        var t = T[tier()], parts = t ? [t[0] + ' ' + usd(t[1])] : [], n = t ? t[1] : 0;
        picked.forEach(function (k) { parts.push(X[k][0] + ' ' + usd(X[k][1])); n += X[k][1]; });
        if (!t) return picked.length ? 'Not sure which one yet, with ' + parts.join(' and ').toLowerCase() + '.' : 'Not sure yet? Send it anyway and I’ll help you pick.';
        return parts.join(' + ') + (parts.length > 1 ? ' = ' + usd(n) : '') + (tier() === 'film' ? ', plus travel.' : '.') + ' Care is ' + usd(CARE) + ' a month, if you want it.';
      }
      function draw() { sum.textContent = build(); }
      function words() {
        var e = f.elements, out = ['Hi Zac, I’d like a website that tells my story.', 'My name: ' + e.name.value.trim(), 'I’d like: ' + (T[tier()] ? T[tier()][0] : 'not sure yet') + picked.map(function (k) { return ', ' + X[k][0].toLowerCase(); }).join('')];
        if (e.story.value.trim()) out.push('The story: ' + e.story.value.trim());
        return out.join('\\n');
      }
      document.querySelectorAll('[data-add]').forEach(function (x) {
        x.addEventListener('click', function () {
          var k = x.dataset.add, on = x.getAttribute('aria-pressed') !== 'true', i = picked.indexOf(k);
          x.setAttribute('aria-pressed', on); x.firstElementChild.textContent = on ? 'Added' : 'Add';
          if (on && i < 0) picked.push(k); if (!on && i >= 0) picked.splice(i, 1); draw();
        });
      });
      document.querySelectorAll('[data-tier]').forEach(function (a) { a.addEventListener('click', function () { var r = f.querySelector('[name=tier][value="' + a.dataset.tier + '"]'); if (r) { r.checked = true; draw(); } }); });
      f.addEventListener('change', draw); f.addEventListener('input', function (ev) { ev.target.removeAttribute('aria-invalid'); });
      f.addEventListener('submit', function (ev) {
        ev.preventDefault(); var e = f.elements, bad = null;
        [e.name, e.reach].forEach(function (x) { var no = x.value.trim().length < (x === e.name ? 2 : 5); x.toggleAttribute('aria-invalid', no); if (no && !bad) bad = x; });
        if (bad) { told.textContent = bad === e.name ? 'Tell me your name.' : 'Give me a WhatsApp number, an email or a Telegram name, so I can answer.'; bad.focus(); return; }
        b.disabled = true; told.textContent = 'Sending';
        fetch('/api/story/new', { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify({ tier: tier(), extras: picked, name: e.name.value, reach: e.reach.value, story: e.story.value, website: e.website.value }) })
          .then(function (r) { return r.json().then(function (d) { if (!r.ok) { var x = new Error(d.error); x.field = d.field; throw x; } return d; }); })
          .then(function (d) {
            var w = words(), q = encodeURIComponent(w);
            sent.querySelector('h3').textContent = (d.test ? 'Test copy: this works. ' : '') + 'Got it, ' + e.name.value.trim().split(' ')[0] + '.';
            sent.querySelector('blockquote').textContent = w;
            sent.querySelector('[data-go=wa]').href = '__WA__?text=' + q; sent.querySelector('[data-go=tg]').href = '__TG__?text=' + q;
            sent.querySelector('[data-go=li]').onclick = function () {
              var t = sent.querySelector('.told');
              function open() { window.open('__LI__', '_blank', 'noopener'); }
              if (!navigator.clipboard) { t.textContent = 'Your browser won’t let me copy. Select the words above and copy them.'; return; }
              navigator.clipboard.writeText(w).then(function () { t.textContent = 'Copied. Paste it into a message to me on LinkedIn.'; open(); }, function () { t.textContent = 'Your browser won’t let me copy. Select the words above and copy them.'; });
            };
            f.hidden = true; sent.hidden = false; sent.focus({ preventScroll: true }); sent.scrollIntoView({ block: 'start' });
          })
          .catch(function (x) { b.disabled = false; told.textContent = x.message && x.message !== 'Failed to fetch' ? x.message : 'That didn’t send. Your words are still here, so try again, or message me.'; if (x.field && e[x.field]) { e[x.field].setAttribute('aria-invalid', ''); e[x.field].focus(); } });
      });
      draw();
    })();'''.replace("__T__", json.dumps(SUM, ensure_ascii=False)).replace("__X__", json.dumps({k: (n, c) for k, n, c, _ in P.EXTRAS}, ensure_ascii=False)).replace("__CARE__", str(P.CARE)).replace("__WA__", WA).replace("__TG__", TG).replace("__LI__", LI)

offers = [{"@type": "Offer", "@id": f"{U}#{k}-offer", "name": f"{n}: a website that tells your story", "description": ". ".join(g) + ".", "price": c, "priceCurrency": "USD", "url": f"{U}#{k}", "availability": "https://schema.org/LimitedAvailability"} for k, n, c, _, g in P.SITES]
service = {"@type": "Service", "@id": U + "#service", "name": "Websites that tell your story, by Zac Crush", "serviceType": "Website design and storytelling", "provider": Z, "url": U, "description": DESC, "offers": [{"@id": o["@id"]} for o in offers]}
page = {"@type": "WebPage", "@id": U + "#page", "url": U, "name": TITLE, "headline": "I’ll build the website that tells your story", "description": DESC, "inLanguage": "en", "isPartOf": {"@id": website["@id"]}, "about": {"@id": service["@id"]}, "mainEntity": {"@id": service["@id"]}, "author": Z,
        "breadcrumb": {"@id": U + "#breadcrumb"}, "datePublished": UP, "dateModified": UP, "hasPart": {"@id": U + "#answers"}, "primaryImageOfPage": OG}
render("websites/index.html", U, TITLE, DESC, "website", OG, "A website that tells your story, built by Zac Crush: Zac on the set of his interview show", [person, website, page, service, *offers, faq(U, QA), *press, crumbs([("Zac Crush", SITE + "/"), ("Work", W), ("Websites", U)])], main, JS, "a-blue")
print("built the websites page")
