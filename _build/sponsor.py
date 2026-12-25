"""Builds the sponsor page twice: /sponsor/ in English and /sponsor/vi/ in Vietnamese (Zac asked for both languages and both currencies, Dec 26, 2026).

Who it's for: a local business near an event, a Saigon business, a brand, a crypto project, and an investor. So it leads with who sees a sponsor's name, then what there is to buy, then how to ask.
Words: data/sponsor_text.py, once per language. Prices: data/prices.py, in US dollars and Vietnamese dong. Change both languages and both currencies together.
Four things to sponsor: Da Lat Superfights (three packages), The Jungle Grind, a show, and Zac all year. After Feb 20, 2027, swap the packages for the next event.

The numbers. Only say what has happened: Da Lat Superfights is new, so there's no crowd figure for it until it's over.
- Zac's own (Dec 25, 2026): 250 million+ VND in sponsorship for Saigon Superfights, and over 1 million views on The Jungle Grind across platforms since late October 2026. Don't bring “150 million” back.
- YT below: YouTube Studio for The Jungle Grind With Zac, read on YT["read"] with Zac's OK. Views are for the channel's whole life; the audience figures are YouTube's last 28 days. When you read them again, change all of them and the dates together.
- The crowd, the stream and BAM's views come from the Saigon Superfights pages and /the-jungle-grind/bam/, so change them there first.
Euclid Protocol sponsored Saigon Superfights III, IV and V and was the main sponsor of V (Zac, Dec 25, 2026). BAM Media may be named as a backer (Zac, Dec 26, 2026).
Photos: ssf2-banners, ssf2-wall, ssf2-hand and ssf2-shade are from the photographer's set of Saigon Superfights II, September 21, 2024.

#packages and #fighters are the old page’s addresses for the packages and for backing a fighter, so they still work.
Type a business name at the top and it appears in the headline and in the lines Zac would say (every [data-you]); it also fills the form. Nothing is stored.
Which language: like Da Lat Superfights, a phone set to Vietnamese goes to the Vietnamese page by itself until somebody taps “English”, and the two pages share that choice (dl-lang).
Investors (#investors, /invest): Zac wants them to ask for a call. The page states no valuation, terms or return, and says it is not an offer.
"""
import re, sys
from offers import P, SAYS, choices, do, dong, evolve, field, nl, usd, vnd, writes, writes_js
from shell import CTA, DATA, SITE, W, Z, crumbs, day, e_, faq, person, pic, press, render, website, ROOT
import bam
from nav import PRESS
from fightbook import STORIES
sys.path.insert(0, str(DATA))
from sponsor_text import EN, VI
from dalat_text import BAND

PATH = "/sponsor/"; U = SITE + PATH; UV = U + "vi/"; DL = f"{SITE}/da-lat-superfights/"
BORN = dict(en="2026-12-25", vi="2026-12-26")      # the day each page first went up; the build keeps "dateModified" itself (finish.py)
# YouTube Studio, The Jungle Grind With Zac. Views: the channel's whole life, first day to last. Ages, places, men, women and phone: YouTube's last 28 days of that.
YT = dict(views=143000, views28=54700, first="2026-10-29", to="2026-12-24", read="2026-12-26", ages=[8.6, 8.2, 45.0, 26.6, 11.6], places=[19.0, 17.9, 12.0, 4.0, 3.9], men=56, women=44, phone=85)
assert abs(sum(YT["ages"]) - 100) < .05 and YT["men"] + YT["women"] == 100
PHOTOS = dict(gym="ssf2-wall", match="ssf2-hand", title="ssf2-shade")
# Each backer's own website and accounts (Zac, Dec 26, 2026: "Add links to websites and socials to all sponsors"). Only addresses read from the backer's own site on that day, or printed by the backer:
# never guess a handle. A backer with no confirmed address has no entry and shows as words. "site" is written out per language; the rest are names.
LINKS = {
    "BAM Media": [("site", "https://www.bamcambodia.com/"), ("TikTok", "https://www.tiktok.com/@bamkhmer01"), ("Facebook", "https://www.facebook.com/profile.php?id=61575654457813")],
    "Combat Matrix": [("site", "https://combatmatrix.com/")],
    "Evolve": [("Facebook", "https://www.facebook.com/Phongkhamevolve/"), ("TikTok", "https://www.tiktok.com/@phongkhamevolve")],
    "Shade Protocol": [("site", "https://shadeprotocol.io/"), ("X", "https://twitter.com/Shade_Protocol"), ("YouTube", "https://www.youtube.com/@ShadeProtocol"), ("Telegram", "https://t.me/ShadeProtocol")],
    "Euclid Protocol": [("site", "https://www.euclidprotocol.io/"), ("X", "https://x.com/EuclidProtocol"), ("YouTube", "https://www.youtube.com/@euclidprotocol"), ("Medium", "https://euclidprotocol.medium.com/")],
    "RAM Muay Thai": [("site", "https://rammuaythai.com/"), ("Instagram", "https://www.instagram.com/ram.muaythai/"), ("Facebook", "https://www.facebook.com/RamSaiGon")],
    "Eddie’s Diner": [("Facebook", "https://www.facebook.com/EddiesSaigon")],
}
WAYS = [("jungle", "kayak", "t-mist"), ("show", "iv-hillebrand", "t-blue flip"), ("year", "medal", "t-mist")]
# In the head of the English page, so nobody sees it flash by. #en is the switch's own link: it always stays in English.
SWITCH = "<script>(function(){var l='';try{l=localStorage.getItem('dl-lang')}catch(e){}if(location.hash!=='#en'&&l!=='en'&&(l==='vi'||/^vi\\b/i.test(navigator.language||'')))location.replace('" + PATH + "vi/'+location.hash)})()</script>"
JS = '''    // The language somebody picks is remembered, here and on Da Lat Superfights.
    (function () {
      function keep(v) { try { localStorage.setItem('dl-lang', v); } catch (e) {} }
      document.querySelectorAll('.langs a').forEach(function (a) { a.addEventListener('click', function () { keep(a.lang); }); });
      if (location.hash === '#en') keep('en');
    })();
    // Type a business name and it goes wherever the page says “your name”, and into the form. Nothing is sent or saved.
    (function () {
      var box = document.getElementById('you'); if (!box) return;
      var spots = document.querySelectorAll('[data-you]'), biz = document.getElementById('sp-biz');
      // The headline is above the box. It changes when they've finished typing, so the box doesn't jump while they type.
      function fill(all) {
        var v = box.value.replace(/\\s+/g, ' ').trim();
        spots.forEach(function (s) { if (all || !s.closest('h1')) s.textContent = v || s.dataset.you; });
        if (all) document.getElementById('h-sp').classList.toggle('long', v.length > 14);      // a long name gets smaller letters, so the headline stays a headline
        if (biz && !biz.dataset.own) { biz.value = v; biz.dispatchEvent(new Event('input', { bubbles: true })); }
      }
      if (biz) biz.addEventListener('input', function (e) { if (e.isTrusted) biz.dataset.own = biz.value ? '1' : ''; });
      box.addEventListener('input', function () { fill(false); });
      box.addEventListener('change', function () { fill(true); });
      box.addEventListener('keydown', function (e) { if (e.key === 'Enter' && !e.isComposing && e.keyCode !== 229) box.blur(); });      // not while a Vietnamese keyboard is still putting a letter together
      if (box.value) fill(true);
    })();'''

def rich(t): return re.sub(r"\[([^\]]+)\]\(([^)]+)\)", lambda m: f'<a class="lnk" href="{m[2]}">{m[1]}</a>', e_(t))
def words(lang):
    """How this language writes a number, a percentage and a date, and the counted facts written that way."""
    vi = lang == "vi"
    num = (lambda n: f"{n:,}".replace(",", ".")) if vi else (lambda n: f"{n:,}")
    pct = (lambda x: f"{x:.1f}".replace(".", ",") + "%") if vi else (lambda x: f"{x:.1f}%")
    when = (lambda d: f"{int(d[8:])}/{int(d[5:7])}/{d[:4]}") if vi else day
    cash = do if vi else usd; lo, hi = (round(YT["views28"] / 1000 * 24 * x / 50) * 50 for x in (.3, .5))      # the page's own sum: $24 a thousand, and a third to a half of it for short videos
    return num, pct, when, dict(v28=num(YT["views28"]), lo=cash(lo), hi=cash(hi), views=num(YT["views"]), to=when(YT["to"]), read=when(YT["read"]), men=YT["men"], women=YT["women"], phone=YT["phone"], bam=num(bam.total // 100000 * 100000), bam_day=when(bam.COUNTED))

def build(lang, T, out, url, og):
    vi = lang == "vi"; num, pct, when, facts = words(lang)
    big = (lambda p: dong(p[-1]).rsplit(" ", 1)) if vi else (lambda p: [usd(p[-2]), ""])       # the big figure, and the word after it
    other = (lambda p: do(p[-2])) if vi else (lambda p: vnd(p[-1]))                            # the same price in the other currency
    def say(t): return t.format(**facts)
    def you(t, plain=False):
        """{you} and {name}: the spots where the visitor's business name appears once they type it."""
        a, b = T["you"], T["h1"][1]
        return t.replace("{you}", a).replace("{name}", b) if plain else e_(t).replace("{you}", f'<span data-you="{e_(a)}">{e_(a)}</span>').replace("{name}", f'<span data-you="{e_(b)}">{e_(b)}</span>')
    def photo(name, sizes, cls="", eager=""): return pic(name, sizes, cls, eager, alt=T["pics"][name] if vi else None)       # the photo's description, in the page's language
    def price(p, before="", after=""):
        """The price in the page's own currency, big, and the other currency on a line of its own under it."""
        b, word = big(p); unit = " ".join(x for x in (word, after) if x)
        return (f'<p class="price sp-price">{f"<span>{e_(before)}</span> " if before else ""}<b>{e_(b)}</b>{f" <span>{e_(unit)}</span>" if unit else ""} '
                f'<span class="sp-alt">{T["orr"]} {e_(other(p))}</span></p>')
    def pack(p):
        k = p[0]; name, who, gets = T["packs"][k]
        return f'''          <article class="svc pack sp-card {'t-deep' if k == 'title' else 't-mist'}" id="{k}">
            {pic(PHOTOS[k], "(max-width: 960px) 100vw, 33vw", alt=T["alts"][k])}
            <header><h3>{e_(name)}</h3>{price(p)}<p class="sp-for">{e_(who)}</p></header>
            <ul class="plain">
{nl.join(f"              <li>{you(x)}</li>" for x in gets)}
            </ul>
            <footer><a class="btn{' primary' if k == 'title' else ''}" href="#ask" data-pick="{k}">{T["pick"]}</a></footer>
          </article>'''
    def way(k, img, tone):
        w = T[k]; side = photo(img, "(max-width: 800px) 100vw, 47vw"); flip = "flip" in tone
        text = f'''      <div>
        <h2 id="h-{k}">{e_(w["h"])}</h2>
        <p class="lede">{e_(w["lede"])}</p>
{f"""        <ul class="plain">
{nl.join(f"          <li>{you(x)}</li>" for x in w["gets"])}
        </ul>""" if w["gets"] else ""}{f"""
        <p class="note" id="fighters">{e_(w["extra"])}</p>""" if w["extra"] else ""}
        {price(P.FROM[k], T["frm"], w["per"]) if P.FROM[k] else f'<p class="sp-pending"><b>{e_(T["pending"])}</b></p>'}
        <div class="btns"><a class="btn primary" href="#ask" data-pick="{k}">{T["ask"]}</a><a class="btn" href="{w["more"][1]}">{e_(w["more"][0])}</a></div>
      </div>'''
        return f'''    <section class="half {tone} sp-way" id="{k}" aria-labelledby="h-{k}">
{text if flip else "      " + side}
{"      " + side if flip else text}
    </section>'''
    def rate(k, p, link):
        """One line of the price table: what, the price in both currencies, how many there are."""
        name, before, after, many = T["card"][k]
        if not p: return f'            <tr><th scope="row"><a class="lnk" href="#{link}">{e_(name)}</a></th><td><span>{e_(T["pending_short"])}</span></td><td data-label="{e_(T["card_cols"][2])}">{e_(many)}</td></tr>'
        b, word = big(p); unit = " ".join(x for x in (word, after) if x)
        return (f'            <tr><th scope="row"><a class="lnk" href="#{link}">{e_(name)}</a></th><td><b>{e_((before + " ") if before else "")}{e_(b)}{e_(" " + unit) if unit else ""}</b> <span>{T["orr"]} {e_(other(p))}</span></td><td data-label="{e_(T["card_cols"][2])}">{e_(many)}</td></tr>')
    def level(p):
        k = p[0]; name, who, gets = T["tiers"][k]; y = (p[1] * P.YEAR_PAYS, p[2] * P.YEAR_PAYS); whole = f"{dong(y[1])} ({do(y[0])})" if vi else f"{usd(y[0])} ({vnd(y[1])})"
        return f'''          <article class="svc pack sp-card {'t-deep' if k == 'presenting' else 't-mist'}" id="{k}">
            <header><h3>{e_(name)}</h3>{price(p, "", T["year"]["per"])}<p class="sp-year">{e_(T["tier_year"].format(y=whole))}</p><p class="sp-for">{e_(who)}</p></header>
            <ul class="plain">
{nl.join(f"              <li>{you(x)}</li>" for x in gets)}
            </ul>
            <footer><a class="btn{' primary' if k == 'presenting' else ''}" href="#ask" data-pick="year">{T["ask"]}</a></footer>
          </article>'''
    def links(name, paid=False):
        """The backer's own website and accounts, as a short row under its line. Evolve pays Zac, so its links are marked sponsored."""
        rel = "sponsored noopener" if paid else "noopener"
        return "".join(f'<a class="lnk" href="{u}" target="_blank" rel="{rel}" aria-label="{e_(name)}: {e_(T["site"] if k == "site" else k)}">{e_(T["site"] if k == "site" else k)}</a>' for k, u in LINKS.get(name, []))
    def backer(name, html, text, paid=False):
        row = links(name, paid)
        return f'          <li><b>{html}</b><span>{e_(text)}</span>{f"""<span class="sp-links">{row}</span>""" if row else ""}</li>'
    def bars(labels, values):
        top = max(YT["ages"] + YT["places"])      # one scale for both lists, so any two bars can be compared
        return nl.join(f'              <li><span>{e_(a)}</span><i style="--v:{v / top * 100:.1f}" aria-hidden="true"></i><b>{pct(v)}</b></li>' for a, v in zip(labels, values))
    f, says = T["fields"], T["says"] or SAYS
    rows = [choices("pack", T["legend"][0], T["picks"], T["legend"][1]),
            field("sp-name", f["name"][0], auto="name", says=f["name"][1]), field("sp-biz", f["biz"][0], auto="organization", says=f["biz"][1], more=' autocorrect="off" spellcheck="false"'),
            field("sp-link", f["link"][0], says=f["link"][1], more=' autocapitalize="none" autocorrect="off" spellcheck="false"'), field("sp-where", f["where"][0], says=f["where"][1]),
            field("sp-more", f["more"][0], wide=True, area=True, hint=T["hint"], says=f["more"][1])]
    band = CTA
    if vi:
        for a, b in BAND: assert a in band, a; band = band.replace(a, b)
    here, there = ' aria-current="true"', ""; a, b, c = T["h1"]
    main = f'''    <section class="page-hero hero-pic t-blue sp-hero" id="{lang}" aria-labelledby="h-sp">
      <div class="wrap">
        <div>
          <nav class="crumbs" aria-label="Breadcrumb"><a href="/work/">{T["work"]}</a><span aria-hidden="true">/</span><span aria-current="page">{T["here"]}</span></nav>
          <nav class="langs" aria-label="{T["langs"]}"><a href="{PATH}vi/" lang="vi" hreflang="vi"{here if vi else there}>Tiếng Việt</a><a href="{PATH}#en" lang="en" hreflang="en"{there if vi else here}>English</a></nav>
          <h1 id="h-sp">{e_(a)}<span data-you="{e_(b)}">{e_(b)}</span>{e_(c)}</h1>
          <p class="lede">{e_(T["lede"])}</p>
          <div class="sp-try">
            <label for="you">{e_(T["try_label"])}</label>
            <input id="you" name="you" type="text" maxlength="32" autocomplete="organization" autocapitalize="words" autocorrect="off" spellcheck="false" enterkeyhint="done" placeholder="{e_(T["try_ph"])}" aria-describedby="you-line">
            <p class="sp-mic" id="you-line">{e_(T["try_line"][0])}<span data-you="{e_(b)}">{e_(b)}</span>{e_(T["try_line"][1])}</p>
          </div>
          <div class="btns"><a class="btn primary" href="#packages">{T["see"]}</a><a class="btn" href="#ask">{T["talk"]}</a></div>
          <p class="note"><a class="lnk" href="#investors">{T["inv_link"]}</a></p>
        </div>
        {photo("mcring", "(max-width: 960px) 100vw, 50vw", "", "eager")}
      </div>
    </section>

    <section id="audience" aria-labelledby="h-aud">
      <div class="wrap">
        <div class="head-row"><h2 id="h-aud">{T["aud_h"]}</h2><p>{rich(T["aud_p"])}</p></div>
        <ul class="sp-kpis">
{nl.join(f"          <li><b>{e_(say(x))}</b><span>{e_(say(y))}</span></li>" for x, y in T["kpis"])}
        </ul>
        <div class="sp-yt t-mist">
          <h3>{T["yt_h"]}</h3>
          <p>{e_(say(T["yt_p"]))}</p>
          <div class="sp-cols">
            <div><h4 id="h-age">{T["age_h"]}</h4><ul class="sp-bars" aria-labelledby="h-age">
{bars(T["ages"], YT["ages"])}
            </ul></div>
            <div><h4 id="h-where">{T["where_h"]}</h4><ul class="sp-bars" aria-labelledby="h-where">
{bars(T["places"], YT["places"])}
            </ul></div>
          </div>
          <p class="sp-both">{" ".join(e_(say(x)) for x in T["also"])}</p>
          <p class="note">{e_(say(T["source"]))}</p>
        </div>
      </div>
    </section>

    <section class="air" aria-label="{e_(T["band_label"])}">
      <figure class="team whole">{photo("ssf2-banners", "100vw")}<figcaption>{e_(T["band"])}</figcaption></figure>
    </section>

    <section id="backed" aria-labelledby="h-backed">
      <div class="wrap">
        <h2 id="h-backed">{T["backed_h"]}</h2>
        <ul class="crew">
{backer("BAM Media", '<a class="lnk" href="/the-jungle-grind/bam/">BAM Media</a>', T["bam"])}
{backer("Combat Matrix", '<a class="lnk" href="/combat-matrix/">Combat Matrix</a>', T["matrix"])}
{backer("Evolve", evolve("sponsor"), T["evolve"], True)}
{nl.join(backer(x, e_(x), y) for x, y in T["backed"])}
        </ul>
        <p class="note">{e_(T["paid"])}</p>
      </div>
    </section>

    <section class="t-mist" id="press" aria-labelledby="h-press">
      <div class="wrap">
        <div class="head-row"><h2 id="h-press">{T["press_h"]}</h2><p>{e_(T["press_p"])}</p></div>
        <ul class="crew sp-press">
{nl.join(f"""          <li><b><a class="lnk" href="{p["url"]}" target="_blank" rel="noopener">{e_(p.get("headline") or p["name"])}</a></b><span>{e_((p.get("publisher") or p.get("partOfSeries"))["name"])}{T["press_en"]}</span></li>""" for p in reversed(PRESS))}
          <li><b><a class="lnk" href="/fightbook-mma/">{e_(T["press_fb"].format(n=len(STORIES)))}</a></b><span>FightBook MMA{T["press_en"]}</span></li>
          <li><b><a class="lnk" href="/work/#press">{e_(T["press_all"])}</a></b><span>{e_(T["press_all_p"])}</span></li>
        </ul>
      </div>
    </section>

    <section id="prices" aria-labelledby="h-card">
      <div class="wrap">
        <div class="head-row"><h2 id="h-card">{T["card_h"]}</h2><p>{e_(T["card_p"])}</p></div>
        <table class="sp-rates" aria-labelledby="h-card">
          <thead><tr>{"".join(f'<th scope="col">{e_(x)}</th>' for x in T["card_cols"])}</tr></thead>
          <tbody>
{nl.join([*(rate(p[0], p, p[0]) for p in P.PACKAGES), rate("jungle", P.FROM["jungle"], "jungle"), rate("show", P.FROM["show"], "show"), *(rate(p[0], p, p[0]) for p in P.YEAR)])}
          </tbody>
        </table>
      </div>
    </section>

    <section id="packages" aria-labelledby="h-packs">
      <div class="wrap">
        <div class="head-row"><h2 id="h-packs">{T["ev_h"]}</h2><p>{e_(T["ev_p"])}</p></div>
        <div class="svcs">
{nl.join(pack(p) for p in P.PACKAGES)}
        </div>
        <p class="note">{e_(T["ev_note"])}</p>
        <div class="btns"><a class="btn" href="{T["ev_href"]}">{T["ev_about"]}</a></div>
      </div>
    </section>

{nl.join(way(*w) for w in WAYS)}

    <section id="levels" aria-labelledby="h-levels">
      <div class="wrap">
        <div class="head-row"><h2 id="h-levels">{T["tiers_h"]}</h2><p>{e_(T["tiers_p"])}</p></div>
        <div class="svcs sp-pair">
{nl.join(level(p) for p in P.YEAR)}
        </div>
        <h3 class="sp-sub" id="h-math">{T["math_h"]}</h3>
        <dl class="facts" aria-labelledby="h-math">
{nl.join(f"          <div><dt>{e_(x)}</dt><dd>{rich(say(y))}</dd></div>" for x, y in T["math"])}
        </dl>
        <p class="note">{e_(T["math_note"])}</p>
      </div>
    </section>

    <section id="how" aria-labelledby="h-how">
      <div class="wrap two">
        <div class="prose">
          <h2 id="h-how">{T["how_h"]}</h2>
          <p>{e_(T["how_p"])}</p>
          <h3 class="sp-sub" id="h-rules">{T["rules_h"]}</h3>
          <ul class="plain" aria-labelledby="h-rules">
{nl.join(f"            <li>{e_(x)}</li>" for x in T["rules"])}
          </ul>
        </div>
        <ol class="steps">
{nl.join(f"          <li>{e_(x)}</li>" for x in T["steps"])}
        </ol>
      </div>
    </section>

    <section class="half flip t-deep sp-invest" id="investors" aria-labelledby="h-inv">
      <div>
        <h2 id="h-inv">{T["inv_h"]}</h2>
        <p class="lede">{e_(T["inv_p"])}</p>
        <div class="sp-two">
{nl.join(f"          <div><h3>{e_(x)}</h3><p>{e_(y)}</p></div>" for x, y in T["inv_ways"])}
        </div>
        <dl class="facts">
{nl.join(f"          <div><dt>{e_(x)}</dt><dd>{rich(y)}</dd></div>" for x, y in T["inv_facts"])}
        </dl>
        <div class="btns"><a class="btn primary" href="#ask" data-pick="invest">{T["inv_call"]}</a><a class="btn" href="{T["inv_work"][1]}">{e_(T["inv_work"][0])}</a></div>
        <p class="note">{e_(T["inv_small"])}</p>
      </div>
      {photo("suit-hand", "(max-width: 800px) 100vw, 47vw")}
    </section>

    <section class="t-red" id="ask" aria-labelledby="h-ask">
      <div class="wrap split asking calm">
{writes(T["first"], T["ask_h"], e_(T["ask_p"]), rows, "h-ask", says)}
      </div>
    </section>

    <section id="answers" aria-labelledby="h-qa">
      <div class="wrap">
        <h2 id="h-qa">{T["qa_h"]}</h2>
        <div class="answers">
{nl.join(f'          <div><h3>{e_(q)}</h3><p>{e_(say(x))}</p></div>' for q, x in T["qa"])}
        </div>
      </div>
    </section>

{band}'''

    share = f"{SITE}/assets/og/{og}.jpg"; qa = [(q, say(x)) for q, x in T["qa"]]
    def both(p, **more): return [{"@type": "UnitPriceSpecification", "priceCurrency": c, **({"minPrice": v} if more else {"price": v}), **more} for c, v in (("USD", p[-2]), ("VND", p[-1]))]
    offers = [{"@type": "Offer", "@id": f"{U}#{p[0]}-offer", "name": f"{T['packs'][p[0]][0]}, Da Lat Superfights", "description": ". ".join(you(x, True) for x in T["packs"][p[0]][2]) + ".", "url": f"{url}#{p[0]}",
               "price": p[1], "priceCurrency": "USD", "priceSpecification": both(p), "availability": "https://schema.org/InStock", "availabilityEnds": "2027-02-20", "offeredBy": Z} for p in P.PACKAGES]
    offers += [{"@type": "Offer", "@id": f"{U}#{k}-offer", "name": T[k]["h"], "description": T[k]["lede"], "url": f"{url}#{k}", "priceSpecification": both(P.FROM[k], unitText={"show": "episode"}.get(k, "month")), "offeredBy": Z} for k, *_ in WAYS if k != "year" and P.FROM[k]]
    offers += [{"@type": "Offer", "@id": f"{U}#{p[0]}-offer", "name": f"{T['year']['h']}: {T['tiers'][p[0]][0]}", "description": ". ".join(you(x, True) for x in T["tiers"][p[0]][2]) + ".", "url": f"{url}#{p[0]}",
                "priceSpecification": [{"@type": "UnitPriceSpecification", "priceCurrency": c, "price": v, "unitText": "month"} for c, v in (("USD", p[1]), ("VND", p[2]))], "offeredBy": Z} for p in P.YEAR]
    service = {"@type": "Service", "@id": U + "#service", "name": "Sponsorship with Zac Crush", "serviceType": "Event, athlete and media sponsorship", "provider": Z, "url": url, "inLanguage": lang,
               "areaServed": [{"@type": "Country", "name": "Vietnam"}, {"@type": "Country", "name": "Cambodia"}], "audience": {"@type": "BusinessAudience", "name": "Businesses and brands that want to reach combat sports fans in Southeast Asia"},
               "description": T["about"], "offers": [{"@id": o["@id"]} for o in offers]}
    page = {"@type": "WebPage", "@id": url + "#page", "url": url, "name": T["title"], "headline": T["headline"], "description": T["desc"], "inLanguage": lang, "isPartOf": {"@id": website["@id"]}, "about": {"@id": service["@id"]}, "mainEntity": {"@id": service["@id"]},
            "mentions": {"@id": DL + "#event"}, "author": Z, "breadcrumb": {"@id": url + "#breadcrumb"}, "datePublished": BORN[lang], "dateModified": BORN["vi"],
            **({"translationOfWork": {"@id": U + "#page"}} if vi else {"workTranslation": {"@id": UV + "#page"}}), "hasPart": {"@id": url + "#answers"}, "primaryImageOfPage": share}
    trail = [("Zac Crush", SITE + "/"), (T["work"], W), (T["here"], U)] + ([("Tiếng Việt", UV)] if vi else [])
    render(out, url, T["title"], T["desc"], "website", share, T["ogalt"], [person, website, page, service, *offers, {**faq(url, qa), "inLanguage": lang}, *press, crumbs(trail)], main, writes_js(says) + "\n" + JS, "a-blue")
    f = ROOT / out; s = f.read_text(); canon = f'<link rel="canonical" href="{url}">'; assert s.count(canon) == 1
    s = s.replace(canon, canon + "".join(f'\n  <link rel="alternate" hreflang="{h}" href="{x}">' for h, x in (("en", U), ("vi", UV), ("x-default", U))))
    if vi: s = s.replace('<html lang="en">', '<html lang="vi">', 1).replace('<meta property="og:locale" content="en_US">', '<meta property="og:locale" content="vi_VN">\n  <meta property="og:locale:alternate" content="en_US">', 1)
    else: s = s.replace('<meta charset="utf-8">', '<meta charset="utf-8">\n  ' + SWITCH, 1).replace('<meta property="og:locale" content="en_US">', '<meta property="og:locale" content="en_US">\n  <meta property="og:locale:alternate" content="vi_VN">', 1)
    f.write_text(s)

def texts():
    """The same facts for AI assistants: a section in llms-full.txt and a line in llms.txt. Both are rewritten on every build, so a price or a count can't drift from the page."""
    T = EN; num, pct, when, facts = words("en"); both = lambda p: f"{usd(p[-2])} ({vnd(p[-1])})"; head = "Sponsor Zac Crush"
    say = lambda t: t.format(**facts).replace("about me,", "about Zac,").replace("Sponsor me ", "Sponsor Zac ")      # these lines are read without the page around them, so they name him
    full = f"""## {head} ({U})
{T["about"]} In Vietnamese: {UV}
- Da Lat Superfights, February 20, 2027: {", ".join(f"{T['packs'][p[0]][0]} {both(p)}" for p in P.PACKAGES)}. Logos by {P.LOGO_BY}.
- {T["jungle"]["h"]}: pending, no price yet. {T["show"]["h"]}: from {both(P.FROM["show"])} an episode. {say(T["year"]["h"])}: {", ".join(f"{T['tiers'][p[0]][0].lower()} {both(p)} a month" for p in P.YEAR)}; monthly deals run {P.MIN_MONTHS} months or more, and a year paid ahead costs {P.YEAR_PAYS} months.
{nl.join(f"- {say(a)} {say(b)}" for a, b in T["kpis"])}
- The Jungle Grind on YouTube, from YouTube Studio, read {facts["read"]}: {facts["views"]} views from {day(YT["first"])} to {facts["to"]}. Views by age in the 28 days to {facts["to"]}: {", ".join(f"{a} {pct(v)}" for a, v in zip(T["ages"], YT["ages"]))}. Top five countries: {", ".join(f"{a} {pct(v)}" for a, v in zip(T["places"], YT["places"]))}. {" ".join(say(x) for x in T["also"])}
- Past sponsors: {", ".join(x for x, _ in T["backed"])}. BAM Media has put money behind Zac’s work, and Phòng Khám Evolve sponsors him.
- Investors ({U}#investors): {T["inv_ways"][0][0]}, or {T["inv_ways"][1][0][0].lower() + T["inv_ways"][1][0][1:]}. {T["inv_small"]}
{nl.join(f"- Q: {q} A: {say(a)}" for q, a in T["qa"])}
"""
    line = (f"- [Sponsor]({U}): sponsor a grappling event, a fighter or a show in Vietnam and Cambodia. Da Lat Superfights packages from {both(P.PACKAGES[0])}, "
            f"shows and year-round deals, audience numbers, past sponsors and a section for investors. In Vietnamese: {UV}")
    f = ROOT / "llms-full.txt"; t = old = f.read_text(); m = re.search(rf"^## {re.escape(head)}.*?(?=^## )", t, re.S | re.M); i = t.index("## Bookings")
    t = t[:m.start()] + full + "\n" + t[m.end():] if m else t[:i] + full + "\n" + t[i:]
    if t != old: f.write_text(t)
    f = ROOT / "llms.txt"; old = f.read_text(); t, n = re.subn(rf"^- \[Sponsor\]\({re.escape(U)}\):.*$", lambda _: line, old, flags=re.M); assert n == 1, "llms.txt has lost its Sponsor line"
    if t != old: f.write_text(t)

build("en", EN, "sponsor/index.html", U, "zac-crush-sponsor")
build("vi", VI, "sponsor/vi/index.html", UV, "zac-crush-sponsor-vi")
texts()
print("built the sponsor page in English and Vietnamese")
