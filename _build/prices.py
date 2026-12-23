"""Writes the priced packages into /book/ (a page edited by hand) from data/packages.py (this file is prices.py, so its name never clashes with that one).

The build replaces what's between <!--packages--> and <!--/packages--> in book/index.html, and the OfferCatalog in its structured data.
Edit prices and what's included in data/packages.py, never in the page.
"""
import json, re, sys, pathlib
from urllib.parse import quote
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent / "data"))
from packages import GROUPS, PACKAGES, PAY, price
from shell import ROOT, SITE, Z, e_

U = SITE + "/book/"
P = ROOT / "book/index.html"
WA = "https://wa.me/15406180904?text="
# which of the page's Service nodes each package belongs to
SERVICE = {"commentary": "commentary", "fight-night": "hosting", "matchmaking": "events", "seminar": "seminars", "sponsor-episode": "partnerships", "series": "partnerships",
           "profile": "fighters", "story": "fighters", "fight-week": "fighters", "gym": "fighters", "call": "call"}

def ask(p): return WA + quote(f"Hi Zac, I’d like to book: {p['name']} ({price(p)}).")

def card(p):
    return f'''          <article class="pack{' best' if p.get('best') else ''}" id="{p['key']}">
            <h3>{e_(p['name'])}</h3>
            <p class="cost"><b>{price(p)}</b><span>{e_(p['unit'])}</span></p>
            <ul>{''.join(f'<li>{e_(g)}</li>' for g in p['gets'])}</ul>
            {f'<p class="note">{e_(p["note"])}</p>' if p.get('note') else ''}<a class="btn{' primary' if p.get('best') else ''}" href="{ask(p)}" target="_blank" rel="noopener">Book {e_(p['name'])}</a>
          </article>'''

GID = {"brands": "partnerships", "you": "training"}          # old anchors other pages still link to
def gid(k): return GID.get(k, f"for-{k}")
def group(key, title):
    ps = [p for p in PACKAGES if p["who"] == key]
    more = {"fighters": '<p class="note">Want to see who’s already up? <a class="lnk" href="/fighters/">The fighter wall</a>.</p>',
            "you": '<p class="note">Training in Banlung is booked separately: $15 a day, $90 a week or $280 a month, on <a class="lnk" href="https://thejunglegrind.com/mma#prices" target="_blank" rel="noopener">The Jungle Grind</a>.</p>'}.get(key, "")
    return f'''        <div class="pack-group" id="{gid(key)}">
          <h3 class="pack-head">{e_(title)}</h3>
          <div class="packs">
{chr(10).join(card(p) for p in ps)}
          </div>
          {more}
        </div>'''

section = f'''<!--packages-->
    <section id="services" aria-labelledby="h-svcs">
      <div class="wrap">
        <h2 id="h-svcs">Packages and prices</h2>
        <p class="lede">Pick one, or tell me what you need and I’ll put it together. Prices are in US dollars.</p>
        <nav class="pack-nav" aria-label="Packages">{"".join(f'<a href="#{gid(k)}">{e_(t)}</a>' for k, t in GROUPS)}</nav>
{chr(10).join(group(k, t) for k, t in GROUPS)}
        <p class="note pay">{e_(PAY)}</p>
      </div>
    </section>
    <!--/packages-->'''

h = P.read_text()
if "<!--packages-->" in h: h = re.sub(r"<!--packages-->.*?<!--/packages-->", lambda m: section, h, flags=re.S)
else: h = re.sub(r'<section id="services".*?</section>', lambda m: section, h, count=1, flags=re.S)

def ld(m):
    data = json.loads(m[1]); g = data["@graph"]
    g[:] = [n for n in g if n.get("@id") != U + "#packages"]
    offer = lambda p: {"@type": "Offer", "@id": f"{U}#{p['key']}", "name": p["name"], "description": "; ".join(p["gets"]), "url": f"{U}#{p['key']}", "priceCurrency": "USD", "seller": Z,
                       **({"priceSpecification": {"@type": "PriceSpecification", "minPrice": p["price"], "priceCurrency": "USD"}} if p.get("start") else {"price": f"{p['price']}.00"})}
    for n in g:
        if n.get("@type") == "Service" and n["@id"].startswith(U + "#"):
            mine = [offer(p) for p in PACKAGES if SERVICE[p["key"]] == n["@id"].split("#")[1]]
            if mine: n["offers"] = mine
            else: n.pop("offers", None)
    g.append({"@type": "OfferCatalog", "@id": U + "#packages", "name": "Zac Crush packages and prices", "url": U + "#services",
              "itemListElement": [{"@type": "OfferCatalog", "name": t, "itemListElement": [offer(p) for p in PACKAGES if p["who"] == k]} for k, t in GROUPS]})
    for n in g:
        if n.get("@id") == U + "#page": n["mainEntity"] = {"@id": U + "#packages"}
    return '<script type="application/ld+json">\n' + json.dumps(data, indent=2, ensure_ascii=False) + "\n  </script>"
h = re.sub(r'<script type="application/ld\+json">\s*(\{.*?\})\s*</script>', ld, h, count=1, flags=re.S)
P.write_text(h)
print("wrote the packages into /book/")
