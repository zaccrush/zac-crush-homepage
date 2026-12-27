"""Builds /pay/: the ways to pay Zac (he asked on Dec 27, 2026: "add all my payment links"). One link he can send after a yes.

The list is data/pay_ways.py; a method shows only once he has sent its link or handle. The codes are drawn by paycodes.py, run by hand.
No amounts here: prices live on the pages that sell things. No bank or routing numbers, ever. Not in the footer: he sends this page himself.
The "Before you send" points are there so nobody pays a stranger who copied the page: keep them.
"""
import hashlib
from offers import WA, nl
from shell import CTA, ROOT, SITE, Z, crumbs, e_, person, render, website
from pay_ways import LIVE

U = f"{SITE}/pay/"
TITLE = "Pay Zac Crush | " + ", ".join(m["name"] for m in LIVE)
DESC = "How to pay Zac Crush for a website, a booking or a sponsorship: " + ", ".join(m["name"] for m in LIVE) + ". Tap a button on your phone or scan a code."
def stamp(p):
    f = ROOT / p[1:]; return p + ("?v=" + hashlib.sha256(f.read_bytes()).hexdigest()[:8] if f.exists() else "")
def way(m):
    code = f'<img src="{stamp(f"/assets/img/pay-{m["key"]}.svg")}" alt="Code to scan: pay Zac Crush with {e_(m["name"])}" width="170" height="170" loading="lazy">' if m["link"] else ""
    btn = f'<a class="btn primary" href="{e_(m["link"])}" target="_blank" rel="noopener">{e_(m["say"])}</a>' if m["link"] else ""
    return f'''          <li id="{m["key"]}">
            <div><h2>{e_(m["name"])}</h2><p class="where">{e_(m["where"])}</p><p class="tag">{e_(m["handle"])}</p>{btn}</div>
            {code}
          </li>'''
CHECK = [("Agree the price with me first", f'This page has no amounts on it. If we haven’t talked yet, <a class="lnk" href="{WA}" target="_blank" rel="noopener">message me</a> before you send anything.'),
         ("Check the name", "It should match exactly: " + " and ".join(f'{e_(m["handle"])} on {e_(m["name"])}' for m in LIVE) + ". If it doesn’t, stop and ask me."),
         ("Say what it’s for", "Put your name and what you’re paying for in the note, so I can match it to you the same day.")]
main = f'''    <section class="pay-top" aria-labelledby="h-pay">
      <div class="wrap">
        <h1 id="h-pay">Pay Zac Crush.</h1>
        <p class="lede">Pick the one that’s easiest for you. On a phone, tap the button. On a computer, scan the code with your phone.</p>
        <ul class="pay">
{nl.join(way(m) for m in LIVE)}
        </ul>
      </div>
    </section>

    <section class="t-mist" id="before" aria-labelledby="h-before">
      <div class="wrap">
        <h2 id="h-before">Before you send</h2>
        <ol class="steps">
{nl.join(f"          <li><span><b>{e_(a)}.</b> {b}</span></li>" for a, b in CHECK)}
        </ol>
      </div>
    </section>

{CTA}'''
page = {"@type": "WebPage", "@id": U + "#page", "url": U, "name": TITLE, "description": DESC, "inLanguage": "en", "isPartOf": {"@id": website["@id"]}, "about": Z, "breadcrumb": {"@id": U + "#breadcrumb"}}
render("pay/index.html", U, TITLE, DESC, "website", f"{SITE}/assets/og/zac-crush-pay.jpg", "Pay Zac Crush", [person, website, page, crumbs([("Zac Crush", SITE + "/"), ("Pay", U)])], main, "", "a-blue")
print("built the Pay page")
