"""Builds the sponsor page and the investors page, each in English and Vietnamese: /sponsor/, /sponsor/vi/, /sponsor/investors/ and /sponsor/vi/investors/ (Zac asked for both languages and both currencies, Dec 26, 2026).

Rebuilt the same day, when Zac asked how to make the site better for sponsors and said “fix all”. The order: proof first (they came back), then Da Lat Superfights, then the year, then one show, where the name goes, how it works, the form.
It used to be 18 screens long and led with The Jungle Grind's views, which a sponsor can't buy. Keep it short, and keep those views folded away under “Where your name goes”.
Words: data/sponsor_text.py, once per language. Prices: data/prices.py, in US dollars and Vietnamese dong. Change both languages and both currencies together. The one-page PDF (onepage.py, run by hand) has the same prices: draw it again when they change.
After Feb 20, 2027, swap the packages for the next event.

The numbers. Only say what has happened: Da Lat Superfights is new, so there's no crowd figure for it until it's over.
- Zac's own (Dec 25, 2026): 250 million+ VND in sponsorship for Saigon Superfights, and over 1 million views on The Jungle Grind across platforms since late October 2026. Don't bring “150 million” back.
- YT below: YouTube Studio for The Jungle Grind With Zac, read on YT["read"] with Zac's OK. Views are for the channel's whole life; the audience figures are YouTube's last 28 days. When you read them again, change all of them and the dates together.
- Instagram's followers were counted on the public profile on Dec 26, 2026 (2,140). Say the count and its date, never a rounder, bigger one.
- The crowd, the stream and BAM's views come from the Saigon Superfights pages and /the-jungle-grind/bam/, so change them there first.
Shade Protocol: main sponsor of Saigon Superfights II (Sep 21, 2024), back for III (Mar 16, 2025). Euclid Protocol: III, IV and V, main sponsor of V (Zac, Dec 25, 2026). BAM Media may be named as a backer (Zac, Dec 26, 2026).
The top of the page (Zac, Dec 26, 2026: “find a way sponsors get excited because they finally found how they get value and return”): tap an amount, see what comes back, and type a name into the line he says on the mic. It promises only what the packages below promise, and never money back.
Photos: suit-smile (the top; his own pick of podcast photos, on his Mac), ssf2-banners, ssf2-wall, ssf2-hand and ssf2-shade are from the photographer's set of Saigon Superfights II.

One rule keeps the exclusives from clashing: an event has one presenting sponsor; the year's presenting partner gets that spot at every event unless it's already sold; whatever is sold first runs to its end.
#packages, #prices, #jungle, #fighters, #year and #investors are older addresses, so they still land somewhere sensible.
Type a business name on the photo at the top and it appears in the lines Zac would say (every [data-you]); it also fills the form.
The form (templates/sponsor.js) saves to the same private list as the website requests (netlify/lib/story.mjs), which Zac reads on /website-desk, and then offers the same words on WhatsApp and Zalo. His Zalo number and code are public at his request (Dec 26, 2026).
Which language: like Da Lat Superfights, a phone set to Vietnamese goes to the Vietnamese page by itself until somebody taps “English”, and the pages share that choice (dl-lang).
Investors: Zac wants them to ask for a call. The page states no valuation, terms or return, and says it is not an offer.
"""
import json, re, sys
from urllib.parse import quote
from offers import P, WA, do, dong, evolve, nl, usd, vnd
from shell import CTA, DATA, HERE, SITE, W, Z, crumbs, day, e_, faq, person, pic, press, render, website, ROOT
import bam
from nav import PRESS
from fightbook import STORIES
sys.path.insert(0, str(DATA))
from sponsor_text import EN, VI
from dalat_text import BAND

PATH = "/sponsor/"; U = SITE + PATH; UV = U + "vi/"; INV = {"en": "/sponsor/investors/", "vi": "/sponsor/vi/investors/"}; DL = f"{SITE}/da-lat-superfights/"
BORN = dict(en="2026-12-25", vi="2026-12-26")      # the day each page first went up; the build keeps "dateModified" itself (finish.py)
# YouTube Studio, The Jungle Grind With Zac. Views: the channel's whole life, first day to last. Ages, places, men, women and phone: YouTube's last 28 days of that.
YT = dict(views=143000, views28=54700, first="2026-10-29", to="2026-12-24", read="2026-12-26", ages=[8.6, 8.2, 45.0, 26.6, 11.6], places=[19.0, 17.9, 12.0, 4.0, 3.9], men=56, women=44, phone=85)
assert abs(sum(YT["ages"]) - 100) < .05 and YT["men"] + YT["women"] == 100
ZALO = "https://zalo.me/84938964170"; ZALO_SHOWN = "+84 938 964 170"            # the code beside the form is assets/img/zalo-zac.svg, drawn from the one Zac sent
PDF = {"en": "/assets/pdf/zac-crush-sponsor.pdf", "vi": "/assets/pdf/zac-crush-tai-tro.pdf"}
PHOTOS = dict(gym="ssf2-wall", match="ssf2-hand", title="ssf2-shade")
# Each backer's own website and accounts (Zac, Dec 26, 2026: "Add links to websites and socials to all sponsors", then "Find the links and socials for all missing").
# Every address was opened that day and shows the backer's own name or logo. Never guess a handle: several of these names belong to other companies too. "site" is written out per language; the rest are names.
LINKS = {
    "BAM Media": [("site", "https://www.bamcambodia.com/"), ("TikTok", "https://www.tiktok.com/@bamkhmer01"), ("Facebook", "https://www.facebook.com/profile.php?id=61575654457813")],
    "Combat Matrix": [("site", "https://combatmatrix.com/"), ("Instagram", "https://www.instagram.com/combatmatrix/"), ("Facebook", "https://www.facebook.com/CombatMatrix"), ("YouTube", "https://www.youtube.com/@combatmatrix1")],
    "Evolve": [("Facebook", "https://www.facebook.com/Phongkhamevolve/"), ("TikTok", "https://www.tiktok.com/@phongkhamevolve")],
    "Shade Protocol": [("site", "https://shadeprotocol.io/"), ("X", "https://twitter.com/Shade_Protocol"), ("YouTube", "https://www.youtube.com/@ShadeProtocol"), ("Telegram", "https://t.me/ShadeProtocol")],
    "Euclid Protocol": [("site", "https://www.euclidprotocol.io/"), ("X", "https://x.com/EuclidProtocol"), ("YouTube", "https://www.youtube.com/@euclidprotocol"), ("Medium", "https://euclidprotocol.medium.com/")],
    "RAM Muay Thai": [("site", "https://rammuaythai.com/"), ("Instagram", "https://www.instagram.com/ram.muaythai/"), ("Facebook", "https://www.facebook.com/RamSaiGon")],
    "Pure Bowls": [("site", "https://purebowls.com/"), ("Instagram", "https://www.instagram.com/purebowlsvn/"), ("Facebook", "https://www.facebook.com/purebowlsvn/")],          # their own site links to an Instagram that's gone (purebowls.vn)
    "Eddie’s Diner": [("site", "https://eddiesdiner.vn/"), ("Instagram", "https://www.instagram.com/eddies.vn/"), ("Facebook", "https://www.facebook.com/EddiesD1ner/"), ("TikTok", "https://www.tiktok.com/@eddiesvn")],
    "Recover Thao Dien": [("Instagram", "https://www.instagram.com/recover.vietnam/"), ("Facebook", "https://www.facebook.com/recovervietnam")],          # their website only says that Recover Thao Dien has closed, so it isn't linked
    "Acai Bliss": [("site", "https://acaiblissvn.com/"), ("Instagram", "https://www.instagram.com/acaiblissvn/"), ("Facebook", "https://www.facebook.com/acaiblissd3"), ("TikTok", "https://www.tiktok.com/@acaiblissvn")],
    "PowerBitez": [("Instagram", "https://www.instagram.com/powerbitez/")],          # Brian from podcast Ep. 27; our own podcast account tags it
    "Develhope": [("Instagram", "https://www.instagram.com/develhopeofficial/"), ("Facebook", "https://www.facebook.com/Develhope")],          # the Vietnamese maker of hair products and Stella soap, not the Italian coding school (develhope.co)
    "Miocen": [("site", "https://miocen.com/"), ("Instagram", "https://www.instagram.com/miocenwater/"), ("Facebook", "https://www.facebook.com/miocenofficial"), ("TikTok", "https://www.tiktok.com/@miocenwater")],
}
# In the head of the English page, so nobody sees it flash by. #en is the switch's own link: it always stays in English.
def switch(there): return "<script>(function(){var l='';try{l=localStorage.getItem('dl-lang')}catch(e){}if(location.hash!=='#en'&&l!=='en'&&(l==='vi'||/^vi\\b/i.test(navigator.language||'')))location.replace('" + there + "'+location.hash)})()</script>"
JS = '''    // The language somebody picks is remembered, here and on Da Lat Superfights.
    (function () {
      function keep(v) { try { localStorage.setItem('dl-lang', v); } catch (e) {} }
      document.querySelectorAll('.langs a').forEach(function (a) { a.addEventListener('click', function () { keep(a.lang); }); });
      if (location.hash === '#en') keep('en');
    })();
    // Type a business name into the line Zac says and it goes wherever the page says “your name”, and into the form. Nothing is sent or saved.
    (function () {
      var box = document.getElementById('you'); if (!box) return;
      // A link Zac sends can carry the name: /sponsor/?you=Pure+Bowls. Letters, numbers and plain punctuation, 40 at most, and it is only ever put on the page as text.
      try { var sent = new URLSearchParams(location.search).get('you'); if (sent) box.value = sent.replace(new RegExp("[^\\\\p{L}\\\\p{N} .,&'’\\\\-]", "gu"), '').replace(/\\s+/g, ' ').trim().slice(0, 40); } catch (e) {}
      var spots = document.querySelectorAll('[data-you]'), biz = document.getElementById('sp-biz');
      function fill() {
        var v = box.value.replace(/\\s+/g, ' ').trim();
        spots.forEach(function (s) { s.textContent = v || s.dataset.you; });
        box.style.setProperty('--n', Math.max(v.length, box.placeholder.length));
        if (biz && !biz.dataset.own) { biz.value = v; biz.dispatchEvent(new Event('input', { bubbles: true })); }
      }
      if (biz) biz.addEventListener('input', function (e) { if (e.isTrusted) biz.dataset.own = biz.value ? '1' : ''; });
      box.addEventListener('input', fill);
      box.addEventListener('keydown', function (e) { if (e.key === 'Enter' && !e.isComposing && e.keyCode !== 229) box.blur(); });      // not while a Vietnamese keyboard is still putting a letter together
      fill();
    })();'''

def rich(t): return re.sub(r"\[([^\]]+)\]\(([^)]+)\)", lambda m: f'<a class="lnk" href="{m[2]}">{m[1]}</a>', e_(t))
def stamp(p):
    """An address that changes when the file does, because files under /assets/ are kept for a day."""
    import hashlib
    f = ROOT / p[1:]; return p + ("?v=" + hashlib.sha256(f.read_bytes()).hexdigest()[:8] if f.exists() else "")
def words(lang):
    """How this language writes a number, a percentage and a date, and the counted facts written that way."""
    vi = lang == "vi"
    num = (lambda n: f"{n:,}".replace(",", ".")) if vi else (lambda n: f"{n:,}")
    pct = (lambda x: f"{x:.1f}".replace(".", ",") + "%") if vi else (lambda x: f"{x:.1f}%")
    when = (lambda d: f"{int(d[8:])}/{int(d[5:7])}/{d[:4]}") if vi else day
    return num, pct, when, dict(views=num(YT["views"]), to=when(YT["to"]), read=when(YT["read"]), men=YT["men"], women=YT["women"], phone=YT["phone"], bam=num(bam.total // 100000 * 100000), bam_day=when(bam.COUNTED))

def form(T, lang, picks, first, head, lede):
    """The words, the form that's saved, and the ways to skip it. One form for sponsors and one for investors."""
    F = T["form"]; vi = lang == "vi"; text = quote(first)
    ways = [f'            <a class="btn" href="{WA}?text={text}" target="_blank" rel="noopener"><span>WhatsApp</span><span>+1 540 618 0904</span></a>', f'            <a class="btn" href="{ZALO}" target="_blank" rel="noopener"><span>Zalo</span><span>{ZALO_SHOWN}</span></a>']
    after = [f'<a class="btn" data-go="wa" href="{WA}" target="_blank" rel="noopener">{e_(F["wa"])}</a>', f'<a class="btn" data-go="zalo" href="{ZALO}" target="_blank" rel="noopener">{e_(F["zalo"])}</a>']
    if vi: ways.reverse(); after.reverse()                               # in Vietnam people reach for Zalo first
    def box(k, auto="", wide=False, hint="", more=""):
        w = ' class="wide"' if wide else ""; h = f'<small id="sp-{k}-h">{e_(hint)}</small>' if hint else ""; d = f' aria-describedby="sp-{k}-h"' if hint else ""
        el = f'<textarea id="sp-{k}" name="{k}" rows="3" maxlength="600"{d}></textarea>' if k == "more" else f'<input id="sp-{k}" name="{k}" type="text" maxlength="{160 if k == "link" else 80 if k == "reach" else 60}"{f""" autocomplete="{auto}\"""" if auto else ""}{more}{d}>'
        return f'            <div{w}><label for="sp-{k}">{e_(F[k])}</label>{el}{h}</div>'
    return f'''        <div>
          <h2 id="h-ask">{e_(head)}</h2>
          <p class="lede">{e_(lede)}</p>
        </div>
        <div class="ws-or">
          <p>{e_(T["direct"])}</p>
          <div class="channels">
{nl.join(ways)}
          </div>
          <figure class="sp-zalo"><img src="{stamp("/assets/img/zalo-zac.svg")}" alt="{e_(T["zalo_scan"])}: Zac Crush" width="150" height="150" loading="lazy"><figcaption>{e_(T["zalo_scan"])}</figcaption></figure>
        </div>
        <div class="ws-form">
          <form class="req sp-form" action="/api/story/new" method="post" novalidate aria-labelledby="h-ask">
            <fieldset class="wide"><legend>{e_(F["want"])}</legend>
{nl.join(f'              <label><input type="checkbox" name="want" value="{k}">{e_(v)}</label>' for k, v in picks)}
            </fieldset>
{box("name", "name", more=" required")}
{box("biz", "organization", more=' autocorrect="off" spellcheck="false"')}
{box("reach", "", hint=F["reach_h"], more=' required autocapitalize="none" autocorrect="off" spellcheck="false"')}
{box("link", "url", more=' autocapitalize="none" autocorrect="off" spellcheck="false"')}
{box("more", wide=True, hint=F["more_h"])}
            <div class="sr-only" aria-hidden="true"><label>{e_(F["trap"])}<input name="website" type="text" tabindex="-1" autocomplete="off"></label></div>
            <div class="wide"><div class="btns"><button class="btn primary" type="submit">{e_(F["send"])}</button></div><p class="told" role="status"></p><small>{e_(F["small"])}</small></div>
          </form>
          <div class="sent" tabindex="-1" hidden>
            <h3></h3>
            <p>{e_(F["after"])}</p>
            <blockquote></blockquote>
            <div class="btns">{"".join(after)}</div>
            <p class="told" role="status"></p>
          </div>
        </div>'''
def form_js(T, first):
    t = (HERE / "templates/sponsor.js").read_text().rstrip(); skip = ("name", "biz", "reach", "reach_h", "link", "more", "more_h", "want", "send", "small", "trap", "after", "wa", "zalo")
    js = lambda x: json.dumps(x, ensure_ascii=False).replace("</", "<\\/")
    return t.replace("__FORM__", js({k: v for k, v in T["form"].items() if k not in skip})).replace("__FIRST__", js(first)).replace("__WA__", WA)
def in_vietnamese(band):
    for a, b in BAND: assert a in band, a; band = band.replace(a, b)
    return band
def langs(T, vi, en_path, vi_path):
    on = ' aria-current="true"'
    return f'<nav class="langs" aria-label="{T["langs"]}"><a href="{vi_path}" lang="vi" hreflang="vi"{on if vi else ""}>Tiếng Việt</a><a href="{en_path}#en" lang="en" hreflang="en"{"" if vi else on}>English</a></nav>'
def both_languages(out, url, vi, en_url, vi_url):
    """What only a page in two languages needs in its head: the other language's address, and the switch on the English one."""
    f = ROOT / out; s = f.read_text(); canon = f'<link rel="canonical" href="{url}">'; assert s.count(canon) == 1
    s = s.replace(canon, canon + "".join(f'\n  <link rel="alternate" hreflang="{h}" href="{x}">' for h, x in (("en", en_url), ("vi", vi_url), ("x-default", en_url))))
    if vi: s = s.replace('<html lang="en">', '<html lang="vi">', 1).replace('<meta property="og:locale" content="en_US">', '<meta property="og:locale" content="vi_VN">\n  <meta property="og:locale:alternate" content="en_US">', 1)
    else: s = s.replace('<meta charset="utf-8">', '<meta charset="utf-8">\n  ' + switch(vi_url.replace(SITE, "")), 1).replace('<meta property="og:locale" content="en_US">', '<meta property="og:locale" content="en_US">\n  <meta property="og:locale:alternate" content="vi_VN">', 1)
    f.write_text(s)

def build(lang, T, out, url, og):
    T = {**T, "qa": T["qa"][:4]}      # bare bones: four answers
    vi = lang == "vi"; num, pct, when, facts = words(lang)
    big = (lambda p: dong(p[-1]).rsplit(" ", 1)) if vi else (lambda p: [usd(p[-2]), ""])       # the big figure, and the word after it
    other = (lambda p: do(p[-2])) if vi else (lambda p: vnd(p[-1]))                            # the same price in the other currency
    def say(t): return t.format(**facts)
    def you(t, plain=False):
        """{you} and {name}: the spots where the visitor's business name appears once they type it."""
        a, b = T["you"], T["name"]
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
    def got(k):
        """What comes back for one amount. The three lists share one spot, so choosing another amount doesn't move the page."""
        return f'''              <div data-get="{k}"><ul>
{nl.join(f"                <li>{you(x)}</li>" for x in T["get"][k])}
              </ul><a class="btn primary" href="#ask" data-pick="{k}">{T["get_pick"]}</a></div>'''
    def way(k, img, tone):
        w = T[k]; side = photo(img, "(max-width: 800px) 100vw, 47vw"); flip = "flip" in tone
        text = f'''      <div>
        <h2 id="h-{k}">{e_(w["h"])}</h2>
        <p class="lede">{e_(w["lede"])}</p>
        <ul class="plain">
{nl.join(f"          <li>{you(x)}</li>" for x in w["gets"])}
        </ul>
        {price(P.FROM[k], T["frm"], w["per"])}
        <div class="btns"><a class="btn primary" href="#ask" data-pick="{k}">{T["ask"]}</a><a class="btn" href="{w["more"][1]}">{e_(w["more"][0])}</a></div>
      </div>'''
        return f'''    <section class="half {tone} sp-way" id="{k}" aria-labelledby="h-{k}">
{text if flip else "      " + side}
{"      " + side if flip else text}
    </section>'''
    def level(p):
        k = p[0]; name, who, gets = T["tiers"][k]; y = (p[1] * P.YEAR_PAYS, p[2] * P.YEAR_PAYS); whole = f"{dong(y[1])} ({do(y[0])})" if vi else f"{usd(y[0])} ({vnd(y[1])})"
        return f'''          <article class="svc pack sp-card {'t-deep' if k == 'presenting' else 't-mist'}" id="{k}">
            <header><h3>{e_(name)}</h3>{price(p, "", T["year"]["per"])}<p class="sp-year">{e_(T["tier_year"].format(y=whole))}</p><p class="sp-for">{e_(who)}</p></header>
            <ul class="plain">
{nl.join(f"              <li>{you(x)}</li>" for x in gets)}
            </ul>
            <footer><a class="btn{' primary' if k == 'presenting' else ''}" href="#ask" data-pick="{k}">{T["ask"]}</a></footer>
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
    papers = ", ".join(f'<a class="lnk" href="{p["url"]}" target="_blank" rel="noopener">{e_((p.get("publisher") or p.get("partOfSeries"))["name"])}</a>' for p in reversed(PRESS) if "fightbook" not in p["url"])
    main = f'''    <section class="page-hero hero-pic t-blue sp-hero" id="{lang}" aria-labelledby="h-sp">
      <div class="wrap">
        <div class="sp-top">
          <nav class="crumbs" aria-label="Breadcrumb"><a href="/work/">{T["work"]}</a><span aria-hidden="true">/</span><span aria-current="page">{T["here"]}</span></nav>
          {langs(T, vi, PATH, PATH + "vi/")}
          <h1 id="h-sp">{" ".join(f"<span>{e_(x)}</span>" for x in re.findall(r"[^.]+[.]", T["h1"]))}</h1>
          <p class="lede">{e_(T["lede"])}</p>
        </div>
        <div class="pic sp-shot">
          {photo("suit-smile", "(max-width: 960px) 100vw, 60vw", "", "eager")}
          <p class="sp-say"><label class="sr-only" for="you">{e_(T["try_label"])}</label>{e_(T["try_line"][0])} <input id="you" name="you" type="text" maxlength="32" autocomplete="organization" autocapitalize="words" autocorrect="off" spellcheck="false" enterkeyhint="done" placeholder="{e_(T["try_ph"])}">{"" if T["try_line"][1].startswith("!") else " "}{e_(T["try_line"][1])}</p>
        </div>
        <div class="sp-low">
          <div class="sp-get" role="group" aria-labelledby="h-get">
            <p class="sp-when" id="h-get">{e_(T["get_when"])}</p>
            <fieldset><legend>{e_(T["put_in"])}</legend>
{nl.join(f'              <label><input type="radio" name="sp-put" value="{p[0]}"{" checked" if p[0] == "match" else ""}><b>{e_(" ".join(x for x in big(p) if x))}</b><span>{e_(other(p))}</span></label>' for p in P.PACKAGES)}
            </fieldset>
            <p class="sp-back-h">{e_(T["get_back"])}</p>
            <div class="sp-out" aria-live="polite">
{nl.join(got(p[0]) for p in P.PACKAGES)}
            </div>
          </div>
          <p class="note">{e_(T["get_proof"])} <a class="lnk" href="{stamp(PDF[lang])}" target="_blank">{T["pdf"]}</a></p>
        </div>
      </div>
    </section>

    <section id="backed" aria-labelledby="h-proof">
      <div class="wrap">
        <h2 id="h-proof">{T["proof_h"]}</h2>
        <div class="sp-two sp-back">
{nl.join(f"          <div><h3>{e_(x)}</h3><p>{e_(y)}</p></div>" for x, y in T["proof"])}
        </div>
        <ul class="sp-kpis">
{nl.join(f"          <li><b>{e_(say(x))}</b><span>{e_(say(y))}</span></li>" for x, y in T["kpis"])}
        </ul>
      </div>
    </section>

    <section class="air" aria-label="{e_(T["band_label"])}">
      <figure class="team whole">{photo("ssf2-banners", "100vw")}<figcaption>{e_(T["band"])}</figcaption></figure>
    </section>

    <section id="packages" aria-labelledby="h-packs">
      <div class="wrap">
        <div class="head-row"><h2 id="h-packs">{T["ev_h"]}</h2><p>{e_(T["ev_p"])}</p></div>
        <div class="svcs" id="prices">
{nl.join(pack(p) for p in P.PACKAGES)}
        </div>
        <p class="note">{e_(T["ev_note"])}</p>
        <div class="btns"><a class="btn" href="{T["ev_href"]}">{T["ev_about"]}</a></div>
      </div>
    </section>

    <section class="t-mist" id="levels" aria-labelledby="h-levels">
      <div class="wrap" id="year">
        <div class="head-row"><h2 id="h-levels">{T["tiers_h"]}</h2><p>{e_(T["tiers_p"])}</p></div>
        <div class="svcs sp-pair">
{nl.join(level(p) for p in P.YEAR)}
        </div>
        <p class="note">{e_(T["tiers_note"])}</p>
      </div>
    </section>

{way("show", "iv-hillebrand", "t-blue flip")}

    <section id="audience" aria-labelledby="h-aud">
      <div class="wrap">
        <h2 id="h-aud">{T["aud_h"]}</h2>
        <dl class="facts">
{nl.join(f"          <div><dt>{e_(x)}</dt><dd>{rich(y)}</dd></div>" for x, y in T["spots"])}
        </dl>
        <p class="sp-line" id="jungle"><span id="fighters">{rich(T["jungle_line"]).replace('href="#ask"', 'href="#ask" data-pick="other"')}</span></p>
        <details class="sp-more"><summary>{e_(T["grown"])}</summary>
          <p>{rich(say(T["grown_p"]))}</p>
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
        </details>
      </div>
    </section>

    <section aria-labelledby="h-backed">
      <div class="wrap">
        <h2 id="h-backed">{T["backed_h"]}</h2>
        <ul class="crew">
{backer("BAM Media", '<a class="lnk" href="/the-jungle-grind/bam/">BAM Media</a>', T["bam"])}
{backer("Combat Matrix", '<a class="lnk" href="/combat-matrix/">Combat Matrix</a>', T["matrix"])}
{backer("Evolve", evolve("sponsor"), T["evolve"], True)}
{nl.join(backer(x, e_(x), y) for x, y in T["backed"])}
        </ul>
        <p class="note">{e_(T["paid"])}</p>
        <p class="sp-line" id="press"><b>{e_(T["press_h"])}:</b> {papers}, <a class="lnk" href="/fightbook-mma/">{e_(T["press_fb"].format(n=len(STORIES)))}</a>. <a class="lnk" href="/work/#press">{e_(T["press_all"])}</a>.</p>
      </div>
    </section>

    <section id="how" aria-labelledby="h-how">
      <div class="wrap two">
        <div class="prose">
          <h2 id="h-how">{T["how_h"]}</h2>
          <p>{e_(T["how_p"])}</p>
        </div>
        <ol class="steps">
{nl.join(f"          <li>{e_(x)}</li>" for x in T["steps"])}
        </ol>
      </div>
    </section>

    <section class="t-red" id="ask" aria-labelledby="h-ask">
      <div class="wrap split asking calm ws-ask">
{form(T, lang, T["picks"], T["first"], T["ask_h"], T["ask_p"])}
      </div>
    </section>

    <section id="answers" aria-labelledby="h-qa">
      <div class="wrap">
        <h2 id="h-qa">{T["qa_h"]}</h2>
        <div class="answers">
{nl.join(f'          <div><h3>{e_(q)}</h3><p>{e_(say(x))}</p></div>' for q, x in T["qa"])}
        </div>
        <p class="sp-line" id="investors"><a class="lnk" href="{INV[lang]}">{e_(T["inv_line"])}</a></p>
      </div>
    </section>

{in_vietnamese(CTA) if vi else CTA}'''

    for cut in ("audience", "how"):      # bare bones, Dec 28, 2026
        gone = re.search(rf'    <section id="{cut}".*?</section>\n\n', main, flags=re.S)
        old = "".join(f'<span id="{i}"></span>' for i in re.findall(r' id="([^"]+)"', gone[0]) if i != cut and not i.startswith("h-"))      # old addresses land on the form
        main = main.replace(gone[0], "").replace('<div class="wrap split asking calm ws-ask">', '<div class="wrap split asking calm ws-ask">' + old, 1)
    share = f"{SITE}/assets/og/{og}.jpg"; qa = [(q, say(x)) for q, x in T["qa"]]
    def both(p, **more): return [{"@type": "UnitPriceSpecification", "priceCurrency": c, **({"minPrice": v} if more else {"price": v}), **more} for c, v in (("USD", p[-2]), ("VND", p[-1]))]
    offers = [{"@type": "Offer", "@id": f"{U}#{p[0]}-offer", "name": f"{T['packs'][p[0]][0]}, Da Lat Superfights", "description": ". ".join(you(x, True) for x in T["packs"][p[0]][2]) + ".", "url": f"{url}#{p[0]}",
               "price": p[1], "priceCurrency": "USD", "priceSpecification": both(p), "availability": "https://schema.org/InStock", "availabilityEnds": "2027-02-20", "offeredBy": Z} for p in P.PACKAGES]
    offers += [{"@type": "Offer", "@id": f"{U}#{k}-offer", "name": T[k]["h"], "description": T[k]["lede"], "url": f"{url}#{k}", "priceSpecification": both(P.FROM[k], unitText="episode"), "offeredBy": Z} for k in ("show",)]
    offers += [{"@type": "Offer", "@id": f"{U}#{p[0]}-offer", "name": f"{T['year']['h']}: {T['tiers'][p[0]][0]}", "description": ". ".join(you(x, True) for x in T["tiers"][p[0]][2]) + ".", "url": f"{url}#{p[0]}",
                "priceSpecification": [{"@type": "UnitPriceSpecification", "priceCurrency": c, "price": v, "unitText": "month"} for c, v in (("USD", p[1]), ("VND", p[2]))], "offeredBy": Z} for p in P.YEAR]
    service = {"@type": "Service", "@id": U + "#service", "name": "Sponsorship with Zac Crush", "serviceType": "Event, athlete and media sponsorship", "provider": Z, "url": url, "inLanguage": lang,
               "areaServed": [{"@type": "Country", "name": "Vietnam"}, {"@type": "Country", "name": "Cambodia"}], "audience": {"@type": "BusinessAudience", "name": "Businesses and brands that want to reach combat sports fans in Southeast Asia"},
               "description": T["about"], "offers": [{"@id": o["@id"]} for o in offers]}
    page = {"@type": "WebPage", "@id": url + "#page", "url": url, "name": T["title"], "headline": T["headline"], "description": T["desc"], "inLanguage": lang, "isPartOf": {"@id": website["@id"]}, "about": {"@id": service["@id"]}, "mainEntity": {"@id": service["@id"]},
            "mentions": {"@id": DL + "#event"}, "author": Z, "breadcrumb": {"@id": url + "#breadcrumb"}, "datePublished": BORN[lang], "dateModified": BORN["vi"],
            **({"translationOfWork": {"@id": U + "#page"}} if vi else {"workTranslation": {"@id": UV + "#page"}}), "hasPart": {"@id": url + "#answers"}, "primaryImageOfPage": share}
    trail = [("Zac Crush", SITE + "/"), (T["work"], W), (T["here"], U)] + ([("Tiếng Việt", UV)] if vi else [])
    render(out, url, T["title"], T["desc"], "website", share, T["ogalt"], [person, website, page, service, *offers, {**faq(url, qa), "inLanguage": lang}, *press, crumbs(trail)], main, form_js(T, T["first"]) + "\n" + JS, "a-blue")
    both_languages(out, url, vi, U, UV)

def investors(lang, T):
    vi = lang == "vi"; path = INV[lang]; url = SITE + path; out = path[1:] + "index.html"; back = PATH + ("vi/" if vi else "")
    main = f'''    <section class="half flip t-deep sp-invest" id="{lang}" aria-labelledby="h-inv">
      <div>
        <nav class="crumbs" aria-label="Breadcrumb"><a href="{back}">{T["here"]}</a><span aria-hidden="true">/</span><span aria-current="page">{T["inv_here"]}</span></nav>
        {langs(T, vi, INV["en"], INV["vi"])}
        <h1 id="h-inv">{T["inv_h"]}</h1>
        <p class="lede">{e_(T["inv_p"])}</p>
        <div class="sp-two">
{nl.join(f"          <div><h2>{e_(x)}</h2><p>{e_(y)}</p></div>" for x, y in T["inv_ways"])}
        </div>
        <div class="btns"><a class="btn primary" href="#ask">{T["inv_call"]}</a><a class="btn" href="{T["inv_work"][1]}">{e_(T["inv_work"][0])}</a></div>
        <p class="note">{e_(T["inv_small"])}</p>
      </div>
      {pic("suit-hand", "(max-width: 800px) 100vw, 47vw", "", "eager", alt=T["pics"]["suit-hand"] if vi else None)}
    </section>

    <section id="record" aria-labelledby="h-rec">
      <div class="wrap">
        <h2 id="h-rec">{e_(T["inv_rec"])}</h2>
        <dl class="facts">
{nl.join(f"          <div><dt>{e_(x)}</dt><dd>{rich(y)}</dd></div>" for x, y in T["inv_facts"])}
        </dl>
        <p class="sp-line"><a class="lnk" href="{back}">{e_(T["inv_back"])}</a></p>
      </div>
    </section>

    <section class="t-red" id="ask" aria-labelledby="h-ask">
      <div class="wrap split asking calm ws-ask">
{form(T, lang, T["inv_picks"], T["inv_first"], T["ask_h"], T["inv_ask"])}
      </div>
    </section>

{in_vietnamese(CTA) if vi else CTA}'''
    share = f"{SITE}/assets/og/zac-crush-sponsor{'-vi' if vi else ''}.jpg"
    page = {"@type": "WebPage", "@id": url + "#page", "url": url, "name": T["inv_title"], "description": T["inv_desc"], "inLanguage": lang, "isPartOf": {"@id": website["@id"]}, "about": Z, "author": Z, "breadcrumb": {"@id": url + "#breadcrumb"},
            "datePublished": BORN["vi"], "dateModified": BORN["vi"], **({"translationOfWork": {"@id": SITE + INV["en"] + "#page"}} if vi else {"workTranslation": {"@id": SITE + INV["vi"] + "#page"}}), "primaryImageOfPage": share}
    render(out, url, T["inv_title"], T["inv_desc"], "website", share, T["ogalt"], [person, website, page, crumbs([("Zac Crush", SITE + "/"), (T["here"], SITE + back), (T["inv_here"], url)])], main, form_js(T, T["inv_first"]) + "\n" + JS.split("    // Type a business name")[0].rstrip(), "a-blue")
    both_languages(out, url, vi, SITE + INV["en"], SITE + INV["vi"])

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
- Investors ({SITE}{INV["en"]}): {T["inv_ways"][0][0]}, or {T["inv_ways"][1][0][0].lower() + T["inv_ways"][1][0][1:]}. {T["inv_small"]}
{nl.join(f"- Q: {q} A: {say(a)}" for q, a in T["qa"])}
"""
    line = (f"- [Sponsor]({U}): sponsor a grappling event, a fighter or a show in Vietnam and Cambodia. Da Lat Superfights packages from {both(P.PACKAGES[0])}, "
            f"shows and year-round deals, and who has sponsored before. In Vietnamese: {UV}. One page to forward: {SITE}{PDF['en']}. For investors: {SITE}{INV['en']}")
    f = ROOT / "llms-full.txt"; t = old = f.read_text(); m = re.search(rf"^## {re.escape(head)}.*?(?=^## )", t, re.S | re.M); i = t.index("## Bookings")
    t = t[:m.start()] + full + "\n" + t[m.end():] if m else t[:i] + full + "\n" + t[i:]
    if t != old: f.write_text(t)
    f = ROOT / "llms.txt"; old = f.read_text(); t, n = re.subn(rf"^- \[Sponsor\]\({re.escape(U)}\):.*$", lambda _: line, old, flags=re.M); assert n == 1, "llms.txt has lost its Sponsor line"
    if t != old: f.write_text(t)

build("en", EN, "sponsor/index.html", U, "zac-crush-sponsor")
build("vi", VI, "sponsor/vi/index.html", UV, "zac-crush-sponsor-vi")
for l, T in (("en", EN), ("vi", VI)): investors(l, T)
texts()
print("built the sponsor and investors pages in English and Vietnamese")
