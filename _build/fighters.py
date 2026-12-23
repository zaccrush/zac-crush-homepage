"""Builds /fighters/: the fighter showcase. Fighters whose stories are on this site, then how to get on the wall.

FIGHTERS: one line each in Zac's voice, a photo from data/images.json and the page that tells their story. Only fighters with a story here, and only what that page already says.
Paid profiles go in FIGHTERS too, once the fighter has paid and Zac has said yes to the words. Nobody under 18, ever.
Prices come from data/packages.py (the "fighters" group). The form writes a WhatsApp message; nothing is stored on this site.
DRAFT, Dec 23, 2026: waits for Zac's yes.
"""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent / "data"))
from packages import PACKAGES, PAY, price
from shell import CTA, SITE, W, Z, crumbs, e_, faq, person, pic, render, website

U = f"{SITE}/fighters/"
WA = "https://wa.me/15406180904"; FIRST = "Hi Zac, I’d like to be on your fighter wall."
TITLE = "Fighter Wall | Southeast Asian Fighters by Zac Crush"
DESC = "Lethwei, MMA, Muay Thai and grappling fighters whose stories Zac Crush has told. Get your own fighter profile, interview or fight-week coverage, from $99."
UP = "2026-12-23"
FIGHTERS = [
    dict(name="Bam Bam", pic="bam-team", url="/the-jungle-grind/", art="MMA", where="Ratanakiri, Cambodia",
         line="A coconut farmer from Ratanakiri. He turns pro at Road to Vortex on December 28."),
    dict(name="Khun Sa", pic="g-khunsa", url="/beyond-the-fight/khun-sa/", art="Lethwei", where="Myanmar",
         line="More than 40 Lethwei fights. Retired at 20."),
    dict(name="Johnathan Lytle", pic="rq-raise", url="/fights-by-request/", art="MMA", where="Las Vegas, USA",
         line="Landed in Vietnam. Four days later, at 42, he had his first MMA fight, and won it."),
    dict(name="Zahir Eaton", pic="g-eaton", url="/beyond-the-fight/zahir-eaton/", art="Muay Thai", where="Saigon, Vietnam",
         line="Sold everything, ran out of money, talked his way into a gym. Two days later he fought in a stadium."),
    dict(name="Arnaud Lepont", pic="g-lepont", url="/beyond-the-fight/arnaud-lepont/", art="MMA", where="France",
         line="Two master’s degrees, a job in a bank, then a cage."),
    dict(name="Adam Kayoom", pic="g-kayoom", url="/beyond-the-fight/adam-kayoom/", art="MMA", where="Malaysia",
         line="Started judo at five. Became one of Malaysian MMA’s first big names."),
    dict(name="Tommy Hayden", pic="g-hayden", url="/beyond-the-fight/tommy-hayden/", art="MMA", where="Bangkok, Thailand",
         line="Fought in the UFC. Now he builds fighters in Thailand."),
    dict(name="Robson Oliveira", pic="g-oliveira", url="/beyond-the-fight/robson-oliveira/", art="Jiu-jitsu", where="Saigon, Vietnam",
         line="From a free kids’ class in Fortaleza to Vietnam’s Monkey King."),
    dict(name="Bar Belfer", pic="g-belfer", url="/beyond-the-fight/bar-belfer/", art="Jiu-jitsu", where="Israel",
         line="Left the army, then trained in 120 gyms across 35 countries."),
    dict(name="Pato", pic="iv-pato", url="/interviews/pato/", art="Grappling", where="Saigon, Vietnam",
         line="A black belt from Chile and head coach of Arkain. Give him your leg and you won’t get it back."),
    dict(name="Liam Resnekov", pic="g-resnekov", url="/beyond-the-fight/liam-resnekov/", art="Jiu-jitsu and MMA", where="Vietnam",
         line="Has cornered fighters in the UFC. Can tell you why most promotions fold."),
]
ARTS = ["MMA", "Muay Thai", "Kun Khmer", "Lethwei", "Jiu-jitsu or grappling", "Wrestling", "Boxing or kickboxing"]
MINE = [p for p in PACKAGES if p["who"] == "fighters"]
QA = [("Who can be on the wall?", "Any fighter, 18 or older, amateur or pro, from anywhere in Southeast Asia or training here. Coaches and gyms too.", ""),
      ("What do I send you?", "A good photo of you, your gym, your record as you’d tell it, and links to your best fights. I’ll ask the rest in the interview.", ""),
      ("Can a sponsor pay for my profile?", "Yes. Many fighters here can’t spend $299 on media. If a gym or a brand pays for your story, I’ll put their name on your page.", ""),
      ("Will you say I’m the best?", "No. I tell your story as it happened, wins and losses. That’s what people watch.", ""),
      ("How fast is it?", "A fighter profile goes up within a week of getting your photo and details. Interviews depend on where we both are.", ""),
      ("How do I pay?", PAY, "")]

def tile(f):
    return (f'        <li><a class="who" href="{f["url"]}"><span class="pic">{pic(f["pic"], "(max-width: 680px) 50vw, (max-width: 1100px) 33vw, 17vw")}</span>'
            f'<h3 class="nametape">{e_(f["name"])}</h3><p><b class="art">{e_(f["art"])}, {e_(f["where"])}</b>{e_(f["line"])}</p></a></li>')

def pack(p):
    return f'''          <article class="pack{' best' if p.get('best') else ''}" id="{p['key']}">
            <h3>{e_(p['name'])}</h3>
            <p class="cost"><b>{price(p)}</b><span>{e_(p['unit'])}</span></p>
            <ul>{''.join(f'<li>{e_(g)}</li>' for g in p['gets'])}</ul>
            {f'<p class="note">{e_(p["note"])}</p>' if p.get('note') else ''}<a class="btn{' primary' if p.get('best') else ''}" href="#apply" data-pack="{e_(p['name'])}">Choose {e_(p['name'])}</a>
          </article>'''

nl = "\n"
main = f'''    <section class="page-hero hero-pic t-deep" aria-labelledby="h-ft">
      <div class="wrap">
        <div>
          <nav class="crumbs" aria-label="Breadcrumb"><a href="/work/">Work</a><span aria-hidden="true">/</span><span aria-current="page">Fighters</span></nav>
          <h1 id="h-ft">The fighter wall.</h1>
          <p class="lede">Lethwei, Muay Thai, MMA and the mat. These are fighters whose stories I’ve told, from a coconut farm in Ratanakiri to the UFC. Tap one to hear it.</p>
          <div class="btns"><a class="btn primary" href="#get-on-the-wall">Get on the wall</a><a class="btn" href="#wall">See the fighters</a></div>
        </div>
        {pic("bam-river", "(max-width: 960px) 100vw, 50vw", "", "eager")}
      </div>
    </section>

    <section class="people" id="wall" aria-labelledby="h-wall">
      <div class="wrap">
        <h2 id="h-wall" class="sr-only">Fighters</h2>
        <ul class="wall">
{nl.join(tile(f) for f in FIGHTERS)}
        <li><a class="who you" href="#get-on-the-wall"><span class="pic"><b>You?</b></span><h3 class="nametape">Your name here</h3><p>Amateur or pro. Your first fight or your fiftieth.</p></a></li>
        </ul>
      </div>
    </section>

    <section class="t-mist" id="get-on-the-wall" aria-labelledby="h-get">
      <div class="wrap">
        <h2 id="h-get">Get on the wall.</h2>
        <p class="lede">Promoters look at who will watch you fight. A good story gets you watched. I film it raw, the way it happened, and it stays yours to use.</p>
        <div class="packs">
{nl.join(pack(p) for p in MINE)}
        </div>
        <p class="note pay">{e_(PAY)} Training and the Document Your Journey package ($1,000) are booked through <a class="lnk" href="https://thejunglegrind.com/mma#prices" target="_blank" rel="noopener">The Jungle Grind</a>.</p>
      </div>
    </section>

    <section class="t-red" id="apply" aria-labelledby="h-apply">
      <div class="wrap split asking">
        <div>
          <h2 id="h-apply">Tell me who you are.</h2>
          <p class="lede">This writes the message for you. You send it from your own WhatsApp.</p>
          <p class="bubble" aria-hidden="true">{e_(FIRST)}</p>
        </div>
        <form class="req" action="{WA}" method="get" target="_blank" rel="noopener" aria-labelledby="h-apply" autocomplete="on">
          <input type="hidden" name="text" value="{e_(FIRST)}">
          <div><label for="fw-name">Your name</label><input id="fw-name" name="name" type="text" autocomplete="name" maxlength="80" enterkeyhint="next" required></div>
          <div><label for="fw-gym">Your gym</label><input id="fw-gym" name="gym" type="text" maxlength="80" enterkeyhint="next"></div>
          <div><label for="fw-from">Where you’re from</label><input id="fw-from" name="from" type="text" maxlength="80" enterkeyhint="next"></div>
          <div><label for="fw-record">Your record</label><input id="fw-record" name="record" type="text" maxlength="60" enterkeyhint="next" aria-describedby="fw-record-h"><small id="fw-record-h">Like 5-2, or “first fight soon”</small></div>
          <div class="wide"><label for="fw-art">What you fight</label><select id="fw-art" name="art">{"".join(f'<option>{e_(a)}</option>' for a in ARTS)}</select></div>
          <fieldset class="wide"><legend>What you’d like</legend>
{nl.join(f'            <label><input type="radio" name="pack" value="{e_(p["name"])}"{" checked" if p.get("best") else ""}><span>{e_(p["name"])}, {price(p)}</span></label>' for p in MINE)}
          </fieldset>
          <div class="wide"><label for="fw-links">Links to your fights or socials</label><textarea id="fw-links" name="links" rows="3" maxlength="600"></textarea></div>
          <div class="wide over"><label><input type="checkbox" name="adult" value="yes" required><span>I’m 18 or older</span></label></div>
          <div class="wide"><button class="btn primary" type="submit">Write my WhatsApp message</button><small>Nothing you type is saved on this site.</small></div>
        </form>
      </div>
    </section>

    <section id="answers" aria-labelledby="h-qa">
      <div class="wrap">
        <h2 id="h-qa">Quick answers</h2>
        <div class="answers">
{nl.join(f'          <div><h3>{e_(q)}</h3><p>{e_(a)}{" " + more if more else ""}</p></div>' for q, a, more in QA)}
        </div>
      </div>
    </section>

{CTA}'''

offers = [{"@type": "Offer", "@id": f"{U}#{p['key']}", "name": p["name"], "description": "; ".join(p["gets"]), "price": f"{p['price']}.00", "priceCurrency": "USD", "url": f"{U}#{p['key']}", "seller": Z} for p in MINE]
service = {"@type": "Service", "@id": U + "#service", "name": "Fighter showcase", "serviceType": "Fighter media and profiles", "provider": Z, "url": U,
           "areaServed": {"@type": "Place", "name": "Southeast Asia"}, "description": DESC,
           "hasOfferCatalog": {"@type": "OfferCatalog", "name": "Fighter packages", "itemListElement": offers}}
lst = {"@type": "ItemList", "@id": U + "#wall", "name": "Fighters whose stories Zac Crush has told", "itemListElement":
       [{"@type": "ListItem", "position": i, "item": {"@type": "Person", "name": f["name"], "url": SITE + f["url"], "description": f["line"]}} for i, f in enumerate(FIGHTERS, 1)]}
page = {"@type": "CollectionPage", "@id": U + "#page", "url": U, "name": TITLE, "description": DESC, "inLanguage": "en", "isPartOf": {"@id": website["@id"]},
        "about": {"@id": service["@id"]}, "mainEntity": {"@id": lst["@id"]}, "author": Z, "breadcrumb": {"@id": U + "#breadcrumb"}, "datePublished": UP, "dateModified": UP, "hasPart": {"@id": U + "#answers"}}
nodes = [person, website, page, service, lst, faq(U, QA), crumbs([("Zac Crush", SITE + "/"), ("Work", W), ("Fighters", U)])]
SCRIPT = '''    // Choosing a package ticks it in the form. The form writes one WhatsApp message; only that message goes in the link.
    (function () {
      var f = document.querySelector('.req'), bubble = document.querySelector('.bubble'), start = f.elements.text.value;
      document.querySelectorAll('[data-pack]').forEach(function (a) {
        a.addEventListener('click', function () { var r = f.querySelector('input[name=pack][value="' + a.dataset.pack + '"]'); if (r) { r.checked = true; write(); } });
      });
      function write() {
        var e = f.elements, on = function (n) { return (e[n].value || '').trim(); }, out = [start];
        [['Name', on('name')], ['Gym', on('gym')], ['From', on('from')], ['Record', on('record')], ['I fight', on('art')], ['Package', on('pack')], ['Links', on('links')]].forEach(function (x) { if (x[1]) out.push(x[0] + ': ' + x[1]); });
        if (e.adult.checked) out.push('I’m 18 or older.');
        e.text.value = bubble.textContent = out.join('\\n');
      }
      f.addEventListener('input', write); f.addEventListener('change', write); f.addEventListener('submit', write);
      f.addEventListener('formdata', function (e) { Array.from(e.formData.keys()).forEach(function (k) { if (k !== 'text') e.formData.delete(k); }); });
      write();
    })();'''
render("fighters/index.html", U, TITLE, DESC, "website", f"{SITE}/assets/og/zac-crush-work.jpg", "Zac Crush with fighters he has interviewed", nodes, main, SCRIPT, "a-blue")
print("built the fighter wall")
