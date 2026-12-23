"""Builds /shop/: Zac's rashguards and t-shirts.

Pictures: _build/merch.py draws each design on a shirt (assets/shop/<key>.webp). Change a design there, prices here.
Everything is made to order by print on demand, so there's no stock. STORE is the shop's address once Zac opens it (Fourthwall is the plan):
while it's empty, each Order button writes a WhatsApp message with the design and size, and nothing is stored on this site.
DRAFT, Dec 23, 2026: designs and prices wait for Zac's yes. Base costs: Fourthwall's catalog (rash guard from $34.63, Bella+Canvas tee from $11.75), read Dec 23, 2026.
"""
from shell import CTA, SITE, Z, crumbs, e_, faq, person, render, website

U = f"{SITE}/shop/"
STORE = ""                                  # e.g. "https://shop.zaccrush.com/" once the store is open; product links go to STORE + slug
WA = "https://wa.me/15406180904"
TITLE = "Zac Crush Shop | Rashguards and T-Shirts"
DESC = "Rashguards and t-shirts from Zac Crush: his helmet, his signature and the stamps from every place a story took him. Made to order and shipped worldwide."
UP = "2026-12-23"
SIZES = ["S", "M", "L", "XL", "2XL"]
PRODUCTS = [
    dict(key="passport-rashguard", name="Passport rashguard", kind="Long-sleeve rashguard", price=59,
         line="Every stamp in my passport on your back. Ink body, blue sleeves, red cuffs.", made="Recycled polyester and spandex, printed all over"),
    dict(key="fight-tape-rashguard", name="Fight tape rashguard", kind="Short-sleeve rashguard", price=59,
         line="My name on fight tape across the chest, the helmet and the mic on the back.", made="Recycled polyester and spandex, printed all over"),
    dict(key="purpose-of-visit-tee", name="Purpose of visit tee", kind="T-shirt", price=32,
         line="Southeast Asia. Purpose of visit: stories. Nine places on the back.", made="Soft cotton, printed front and back"),
    dict(key="helmet-tee", name="Helmet tee", kind="T-shirt", price=32,
         line="The Hà Giang helmet. Every fighter has a story.", made="Soft cotton, printed front and back"),
    dict(key="fight-tape-tee", name="Fight tape tee", kind="T-shirt", price=32,
         line="My name on fight tape. Tell me your story on the back.", made="Soft cotton, printed front and back"),
]
QA = [("How long does an order take?", "Each piece is printed when you order it. Most orders are made in two to seven days, then shipping time depends on where you are.", ""),
      ("Do you ship to Vietnam and Cambodia?", "Yes, and to most countries. You see the shipping cost at checkout before you pay.", ""),
      ("What size should I get?", "Rashguards are cut close to the body. If you’re between sizes, go up one. T-shirts fit true to size.", ""),
      ("Can my gym or team get its own?", "Yes. Send me your logo and how many you need, and I’ll put a team set together.", f'<a class="lnk" href="{WA}?text={"Hi%20Zac%2C%20I%27d%20like%20team%20rashguards."}" target="_blank" rel="noopener">Ask on WhatsApp</a>'),
      ("Can I return it?", "Each piece is made for you, so returns are for faulty or wrong items. Tell me within 30 days and I’ll make it right.", "")]

def buy(p):
    if STORE: return f'<a class="btn primary" href="{STORE}{p["key"]}" target="_blank" rel="noopener">Buy, ${p["price"]}</a>'
    return f'<button class="btn primary" type="submit">Order on WhatsApp</button>'

def card(p):
    sizes = "".join(f'<label><input type="radio" name="size" value="{s}"{" checked" if s == "M" else ""}><span>{s}</span></label>' for s in SIZES)
    return f'''        <li class="item" id="{p["key"]}">
          <figure><img src="/assets/shop/{p["key"]}-800.webp" srcset="/assets/shop/{p["key"]}-800.webp 800w, /assets/shop/{p["key"]}.webp 1600w" sizes="(max-width: 900px) 100vw, 50vw" width="1600" height="1000" alt="The {e_(p["name"])}, front and back" loading="lazy" decoding="async"></figure>
          <div class="item-txt">
            <h3>{e_(p["name"])}</h3>
            <p class="kind">{e_(p["kind"])}<b>${p["price"]}</b></p>
            <p>{e_(p["line"])}</p>
            <form class="order" action="{WA}" method="get" target="_blank" rel="noopener" data-name="{e_(p["name"])}" data-price="{p["price"]}">
              <input type="hidden" name="text" value="">
              <fieldset><legend>Size</legend>{sizes}</fieldset>
              {buy(p)}
            </form>
            <small>{e_(p["made"])}. Made to order.</small>
          </div>
        </li>'''

nl = "\n"
main = f'''    <section class="page-hero t-blue shop-hero" aria-labelledby="h-shop">
      <div class="wrap">
        <div>
          <nav class="crumbs" aria-label="Breadcrumb"><a href="/">Zac Crush</a><span aria-hidden="true">/</span><span aria-current="page">Shop</span></nav>
          <h1 id="h-shop">Wear the road.</h1>
          <p class="lede">Rashguards and t-shirts with my helmet, my name on fight tape and the stamps from every place a story took me. Each one is made when you order it.</p>
          <div class="btns"><a class="btn primary" href="#rashguards">Rashguards</a><a class="btn" href="#tees">T-shirts</a></div>
        </div>
        <img class="shop-lead" src="/assets/shop/passport-rashguard.webp" width="1600" height="1000" alt="The Passport rashguard, front and back" fetchpriority="high">
      </div>
    </section>

    <section id="rashguards" aria-labelledby="h-rash">
      <div class="wrap">
        <h2 id="h-rash">Rashguards</h2>
        <ul class="items">
{nl.join(card(p) for p in PRODUCTS if "rashguard" in p["key"])}
        </ul>
      </div>
    </section>

    <section id="tees" aria-labelledby="h-tees">
      <div class="wrap">
        <h2 id="h-tees">T-shirts</h2>
        <ul class="items">
{nl.join(card(p) for p in PRODUCTS if "tee" in p["key"])}
        </ul>
      </div>
    </section>

    <section class="t-mist" id="answers" aria-labelledby="h-qa">
      <div class="wrap">
        <h2 id="h-qa">Before you order</h2>
        <div class="answers">
{nl.join(f'          <div><h3>{e_(q)}</h3><p>{e_(a)}{" " + more if more else ""}</p></div>' for q, a, more in QA)}
        </div>
      </div>
    </section>

{CTA}'''

brand = {"@type": "Brand", "@id": SITE + "/#brand", "name": "Zac Crush"}
products = [{"@type": "Product", "@id": f"{U}#{p['key']}", "name": f"Zac Crush {p['name']}", "description": p["line"], "category": p["kind"],
             "image": f"{SITE}/assets/shop/{p['key']}.jpg", "url": f"{U}#{p['key']}", "brand": {"@id": brand["@id"]},
             "offers": {"@type": "Offer", "price": f"{p['price']}.00", "priceCurrency": "USD", "url": f"{U}#{p['key']}",
                        "availability": "https://schema.org/InStock" if STORE else "https://schema.org/PreOrder", "seller": Z}} for p in PRODUCTS]
lst = {"@type": "ItemList", "@id": U + "#products", "name": "Zac Crush rashguards and t-shirts", "itemListElement": [{"@type": "ListItem", "position": i, "item": {"@id": n["@id"]}} for i, n in enumerate(products, 1)]}
page = {"@type": "CollectionPage", "@id": U + "#page", "url": U, "name": TITLE, "description": DESC, "inLanguage": "en", "isPartOf": {"@id": website["@id"]},
        "about": Z, "mainEntity": {"@id": lst["@id"]}, "breadcrumb": {"@id": U + "#breadcrumb"}, "datePublished": UP, "dateModified": UP, "hasPart": {"@id": U + "#answers"},
        "primaryImageOfPage": f"{SITE}/assets/shop/passport-rashguard.jpg"}
nodes = [person, website, page, brand, lst, *products, faq(U, QA), crumbs([("Zac Crush", SITE + "/"), ("Shop", U)])]
SCRIPT = '''    // Until the store opens, Order writes one WhatsApp message with the design and size. Nothing is saved on this site.
    (function () {
      document.querySelectorAll('.order').forEach(function (f) {
        function write() {
          var s = f.querySelector('input[name=size]:checked');
          f.elements.text.value = 'Hi Zac, I’d like the ' + f.dataset.name + ' ($' + f.dataset.price + '), size ' + (s ? s.value : 'M') + '.';
        }
        f.addEventListener('change', write); f.addEventListener('submit', write);
        f.addEventListener('formdata', function (e) { Array.from(e.formData.keys()).forEach(function (k) { if (k !== 'text') e.formData.delete(k); }); });
        write();
      });
    })();'''
render("shop/index.html", U, TITLE, DESC, "website", f"{SITE}/assets/shop/passport-rashguard.jpg", "The Zac Crush Passport rashguard, front and back", nodes, main, SCRIPT, "a-blue")
print("built the shop")
