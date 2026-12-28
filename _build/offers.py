"""The pieces that sell something, shared by several pages: the $1,000 package, the weekly email, the Evolve link and the forms that write a message.

Prices and packages: data/prices.py. The sponsor page: sponsor.py. This file also fills the markers in the two pages edited by hand, /book/ and /the-jungle-grind/:
<!--offer NAME--><!--/offer--> takes what's in FILL below.
"""
import re, sys
from urllib.parse import quote
from shell import DATA, ROOT, e_, pic
sys.path.insert(0, str(DATA))
import prices as P

nl = "\n"
WA = "https://wa.me/15406180904"
usd = lambda n: f"${n:,}"
def mil(n): return f"{n / 1_000_000:g}"                      # 6,500,000 is "6.5"
def vnd(n): return f"{mil(n)} million VND"                   # English
def dong(n): return f"{mil(n).replace('.', ',')} triệu đồng"  # Vietnamese
def do(n): return f"{n:,}".replace(",", ".") + " USD"        # dollars, the way Vietnamese writes them
APPLY = WA + "?text=" + quote("Hi Zac, I'd like to apply for the Document Your Journey package.\nExperience: \nFitness: \nGoals: \nDates: ")
low = min(p[1] for p in P.PACKAGES); low_vnd = min(p[2] for p in P.PACKAGES)

# Phòng Khám Evolve sponsors Zac and pays him a commission. Every link to them says so in plain sight and carries rel="sponsored".
# utm_content names the page, so Evolve can see where a visitor came from. /evolve is the short one, for captions and bios (_redirects).
def evolve(where, cls="lnk"): return f'<a class="{cls}" href="https://phongkhamevolve.com/booking?utm_source=zaccrush.com&amp;utm_medium=referral&amp;utm_campaign=zac-crush&amp;utm_content={where}" target="_blank" rel="sponsored noopener">Phòng Khám Evolve</a>'
PAID = "Paid partnership: Evolve sponsors me, and I earn a commission if you book through my link."

def journey(tone="t-mist", home=False):
    """The $1,000 package. The homepage shows the offer without a price (Zac, Dec 26, 2026) and sends people to The Jungle Grind page, where the prices are."""
    sell = '''        <p class="lede">I only take a few people.</p>
        <div class="btns"><a class="btn primary" href="/the-jungle-grind/#your-story">See what’s included</a></div>''' if home else f'''        <p class="price"><b>{usd(P.JOURNEY)}</b> <span>Training and your room are separate</span></p>
        <div class="btns"><a class="btn primary" href="{e_(APPLY)}" target="_blank" rel="noopener">Apply on WhatsApp</a><a class="btn" href="https://thejunglegrind.com/mma#prices" target="_blank" rel="noopener">What’s included</a></div>
        <p class="note">You apply, then we talk. I only take a few people. If you just want to train, it’s {usd(P.TRAINING[0][1])} a day, {usd(P.TRAINING[1][1])} a week or {usd(P.TRAINING[2][1])} a month.</p>'''
    return f'''    <section class="half flip {tone}" id="your-story" aria-labelledby="h-journey">
      <div>
        <h2 id="h-journey">Come and be the story.</h2>
        <p class="lede">Train with us in the Cambodian jungle and I’ll film the whole thing: the first day, the setbacks and the fight.</p>
        <ul class="plain">
          <li>You’re on our YouTube, TikTok, Instagram and Facebook</li>
          <li>You fight: on an island, on a real card, or both</li>
          <li>You get a full podcast episode</li>
          <li>The videos are yours for life</li>
        </ul>
{sell}
      </div>
      {pic("bam-river", "(max-width: 800px) 100vw, 53vw", "up")}
    </section>'''

# The camp's three packages, on The Jungle Grind page (Zac, Dec 28, 2026). Clear and simple, then a message: Brett's advice. The section goes away by itself the day after the camp.
CAMP_PAGE = "https://thejunglegrind.com/competition-camp"
CAMP_ASK = "Start date: \nName: \nExperience: \nInjuries I should know about: \nHow many of us: \nWhere I'd like to stay (with you, a hotel, not sure): \nFood (vegan, allergies): "
def camps():
    def one(c):
        k, name, days, price, start, gets = c
        ask = WA + "?text=" + quote(f"Hi Zac, I'm interested in the {name} ({days}).\n{CAMP_ASK}")
        return f'''          <article class="svc pack sp-card {'t-deep' if k == 'week' else 't-mist'}">
            <div><h3>{name}</h3><p class="price"><b>{usd(price)}</b> <span>{days}</span></p><p class="note">{start}</p></div>
            <ul class="plain">{"".join(f"<li>{g}</li>" for g in gets)}</ul>
            <footer><a class="btn primary" href="{e_(ask)}" target="_blank" rel="noopener">Ask for this one</a></footer>
          </article>'''
    return f'''    <section id="camp" data-ends="{P.CAMP_WHEN[1]}" aria-labelledby="h-camps">
      <div class="wrap">
        <div class="head-row"><h2 id="h-camps">Train with me in January.</h2><p>{P.CAMP_WHEN[0]}, in Banlung, Cambodia. Wrestling, jiu-jitsu and no-gi, for your next tournament or your first one. All levels.</p></div>
        <div class="svcs">
{nl.join(one(c) for c in P.CAMPS)}
        </div>
        <div class="split" id="customize" style="margin-top:56px">
          <h2>Customize your camp.</h2>
          <div><p class="lede">Talk to me and we’ll design it together. There’s a variety of places to stay, starting from about $10 a night: our own accommodation, and hotels in town. Tell me your dates, how many you are, what you like and what you eat.</p>
          <div class="btns"><a class="btn primary" href="{e_(WA + "?text=" + quote("Hi Zac, I'd like to customize a camp." + chr(10) + CAMP_ASK))}" target="_blank" rel="noopener">Talk to Zac</a><a class="btn" href="{CAMP_PAGE}" target="_blank" rel="noopener">Everything about the camp</a></div></div>
        </div>
      </div>
    </section>
    <script>(function () {{ var s = document.getElementById('camp'); if (Date.now() > Date.parse(s.dataset.ends + 'T23:59:59+07:00')) s.hidden = true; }})();</script>'''

# The weekly email goes on the same list as thejunglegrind.com's (netlify/functions/newsletter.mjs).
NEWS = '''    <section class="t-blue" id="weekly" aria-labelledby="h-weekly">
      <div class="wrap split asking calm">
        <div>
          <h2 id="h-weekly">One email a week from the jungle.</h2>
          <p class="lede">The week’s best video, what’s new at the gym and how the fighters are doing. Sign up and you get two free guides: how to train in Cambodia, and 33 ideas from 11 fighters and coaches I’ve interviewed.</p>
        </div>
        <form class="req news" action="/api/newsletter" method="post" novalidate aria-labelledby="h-weekly">
          <div><label for="nw-name">First name</label><input id="nw-name" name="name" type="text" autocomplete="given-name" maxlength="80" enterkeyhint="next"></div>
          <div><label for="nw-email">Email</label><input id="nw-email" name="email" type="email" autocomplete="email" maxlength="160" enterkeyhint="send" aria-describedby="nw-msg" required></div>
          <div class="trap" aria-hidden="true"><label for="nw-website">Leave this empty</label><input id="nw-website" name="website" type="text" tabindex="-1" autocomplete="off"></div>
          <div class="wide"><button class="btn primary" type="submit">Sign me up</button><p class="told" id="nw-msg" role="status"></p><small>Your email goes on The Jungle Grind’s newsletter list, nowhere else. Leave whenever you like.</small></div>
        </form>
      </div>
    </section>'''
NEWS_JS = '''    // The weekly email. Netlify passes it on to The Jungle Grind's list.
    (function () {
      var f = document.querySelector('.news'); if (!f) return;
      var msg = f.querySelector('.told'), b = f.querySelector('button');
      f.addEventListener('submit', function (e) {
        e.preventDefault(); var mail = f.elements.email, ok = /^[^\\s@]+@[^\\s@]+\\.[^\\s@]+$/.test(mail.value.trim());
        mail.toggleAttribute('aria-invalid', !ok);
        if (!ok) { msg.textContent = 'That email doesn’t look right. Check it and try again.'; mail.focus(); return; }
        b.disabled = true; msg.textContent = 'Signing you up';
        fetch('/api/newsletter', { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify({ name: f.elements.name.value, email: mail.value, website: f.elements.website.value, page: location.pathname }) })
          .then(function (r) { return r.json().then(function (d) { if (!r.ok) throw new Error(); return d; }); })
          .then(function (d) {
            var a = document.createElement('a'); a.href = d.guide; a.target = '_blank'; a.rel = 'noopener'; a.className = 'lnk'; a.textContent = 'Training in Cambodia';
            var i = a.cloneNode(); i.href = '/assets/pdf/zac-crush-33-ideas.pdf'; i.textContent = '33 ideas from 11 conversations';
            msg.textContent = d.test ? 'Test copy: this works, and nothing was saved. ' : 'You’re on the list. Your two guides: '; msg.append(a, ' and ', i); b.hidden = true;
          })
          .catch(function () { b.disabled = false; msg.textContent = 'That didn’t go through. Try again in a minute.'; });
      });
    })();'''

# A form that writes one message. It opens WhatsApp, or copies the words for Instagram or LinkedIn. Nothing is stored.
MINE = [("Your ", "My "), ("What you need", "What I need"), ("What you want", "What I want"), ("What you have", "What I have"), ("Where you are", "Where I am"), ("What you’d like", "I’d like")]
def mine(t):
    """The label as the sender would write it: “Your name” on the form is “My name” in the message."""
    return next((b + t[len(a):] for a, b in MINE if t.startswith(a)), t)
def field(i, label, *, wide=False, hint="", area=False, need=False, auto="", says=None, more=""):
    """says: the label as the sender writes it, for a language where mine() can't work it out. more: extra attributes, such as the ones that stop a phone correcting a web address."""
    x = f' aria-describedby="{i}-h"' if hint else ""; r = " required" if need else ""; w = ' class="wide"' if wide else ""; me = e_(mine(label) if says is None else says)
    box = f'<textarea id="{i}" name="{i}" rows="3" maxlength="600" data-says="{me}"{x}{r}></textarea>' if area else f'<input id="{i}" name="{i}" type="text" maxlength="100" enterkeyhint="next" data-says="{me}"{f" autocomplete={chr(34)}{auto}{chr(34)}" if auto else ""}{more}{x}{r}>'
    return f'          <div{w}><label for="{i}">{e_(label)}</label>{box}{f"<small id={chr(34)}{i}-h{chr(34)}>{e_(hint)}</small>" if hint else ""}</div>'
def choices(name, legend, items, says=None): return f'''          <fieldset class="wide"><legend>{e_(legend)}</legend>
{nl.join(f'            <label><input type="radio" name="{name}" value="{e_(v)}" data-says="{e_(mine(legend) if says is None else says)}" data-key="{k}"><span>{e_(v)}</span></label>' for k, v in items)}
          </fieldset>'''
# The words on the form's buttons and under them. Another language passes its own (data/sponsor_text.py).
SAYS = dict(send="Send it on WhatsApp", copy="Copy it instead",
            small='WhatsApp opens with your message written. No WhatsApp? Copy it and send it on <a class="lnk" href="https://www.linkedin.com/in/zac-crush/" target="_blank" rel="noopener">LinkedIn</a> or <a class="lnk" href="https://ig.me/m/zaccrush_" target="_blank" rel="noopener">Instagram</a>. Nothing you type is saved on this site.',
            copied="Copied. Paste it into a message to me.", nocopy="Your browser won’t let me copy. Send it on WhatsApp, or write to me on LinkedIn.")
def writes(first, head, lede, rows, by, w=SAYS): return f'''        <div>
          <h2 id="{by}">{head}</h2>
          <p class="lede">{lede}</p>
          <p class="bubble" aria-hidden="true">{e_(first)}</p>
        </div>
        <form class="req writes" action="{WA}" method="get" target="_blank" rel="noopener" aria-labelledby="{by}">
          <input type="hidden" name="text" value="{e_(first)}">
{nl.join(rows)}
          <div class="wide"><div class="btns"><button class="btn primary" type="submit">{w["send"]}</button><button class="btn" type="button" data-copy>{w["copy"]}</button></div><p class="told" role="status"></p><small>{w["small"]}</small></div>
        </form>'''
def writes_js(w=SAYS): return '''    // The form writes one message. Only that message goes in the WhatsApp link.
    (function () {
      var f = document.querySelector('.writes'); if (!f) return;
      var text = f.elements.text, bubble = document.querySelector('.bubble'), told = f.querySelector('.told'), start = text.value;
      function write() {
        var out = [start];
        f.querySelectorAll('[data-says]').forEach(function (x) { var v = x.type === 'radio' ? (x.checked ? x.value : '') : x.value.trim(); if (v) out.push(x.dataset.says + ': ' + v); });
        text.value = bubble.textContent = out.join('\\n');
      }
      function pick(k) { var r = f.querySelector('[data-key="' + k + '"]'); if (r) { r.checked = true; write(); } }
      f.addEventListener('input', write); f.addEventListener('submit', write);
      f.addEventListener('formdata', function (e) { Array.from(e.formData.keys()).forEach(function (k) { if (k !== 'text') e.formData.delete(k); }); });
      f.querySelector('[data-copy]').addEventListener('click', function () {
        write(); if (!f.reportValidity()) return;
        function no() { told.textContent = '__NOCOPY__'; }
        if (!navigator.clipboard) return no();
        navigator.clipboard.writeText(text.value).then(function () { told.textContent = '__COPIED__'; }, no);
      });
      document.querySelectorAll('[data-pick]').forEach(function (a) { a.addEventListener('click', function () { pick(a.dataset.pick); }); });
      write();
    })();'''.replace('__NOCOPY__', w['nocopy']).replace('__COPIED__', w['copied'])
WRITES_JS = writes_js()

def quotes():
    if not P.QUOTES: return ""
    return f'''    <section aria-labelledby="h-said"><div class="wrap"><h2 id="h-said">What it was like</h2><div class="answers">
{nl.join(f'      <figure class="kind"><blockquote>“{e_(q["words"])}”</blockquote><figcaption><b>{e_(q["name"])}</b> {e_(q["role"])}, {e_(q["when"])}</figcaption></figure>' for q in P.QUOTES)}
    </div></div></section>'''

BOOK = [choices("need", "What you need", [("commentary", "Commentary"), ("hosting", "Hosting"), ("seminar", "A seminar"), ("events", "Matchmaking"), ("other", "Something else")]),
        field("bk-name", "Your name", auto="name", need=True), field("bk-when", "Dates", need=True), field("bk-where", "City and venue", hint="Or “online”"), field("bk-seen", "How people will see it", hint="A crowd, a stream, TV, a podcast"),
        field("bk-more", "What you have in mind", wide=True, area=True)]
FILL = {
    "journey": journey(), "camps": camps(),
    "book-form": f'''    <section class="t-red" id="ask" aria-labelledby="h-how">
      <div class="wrap split asking calm">
{writes("Hi Zac, I’d like to book you.", "Tell me the plan.", f"{P.REPLY} If I’m free and it fits, I’ll send you a price.", BOOK, "h-how")}
      </div>
    </section>''',
    "quotes": quotes(),
    "from-day": f"From {usd(P.DAY)} a day, plus travel", "from-seminar": f"From {usd(P.SEMINAR)}, plus travel", "from-sponsor": f'From {usd(low)}, or {vnd(low_vnd)}. <a class="lnk" href="/sponsor/">See the packages</a>',
    "from-site": f'From {usd(P.SITES[0][2])}, live in {P.SITE_DAYS} days. <a class="lnk" href="/websites/">See how it works</a>',
    "from-training": f'{usd(P.TRAINING[0][1])} a day, {usd(P.TRAINING[1][1])} a week, {usd(P.TRAINING[2][1])} a month. <a class="lnk" href="/the-jungle-grind/#camp">January camps from {usd(P.CAMPS[0][3])}</a>. <a class="lnk" href="/the-jungle-grind/#your-story">We film your story: {usd(P.JOURNEY)}</a>',
}
for rel, js in (("book/index.html", WRITES_JS), ("the-jungle-grind/index.html", "")):
    p = ROOT / rel; old = p.read_text()
    s = re.sub(r"<!--offer ([\w-]+)-->.*?<!--/offer-->", lambda m: f"<!--offer {m[1]}-->{FILL[m[1]] if not FILL[m[1]].startswith('    ') else nl + FILL[m[1]] + nl + '    '}<!--/offer-->", old, flags=re.S)
    if js: s = re.sub(r"[ \t]*// offer script.*?// end of offer script", lambda m: "    // offer script, written by _build/offers.py\n" + js + "\n    // end of offer script", s, flags=re.S)
    if s != old: p.write_text(s)
print("offers in step")
