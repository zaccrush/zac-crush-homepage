"""Every product the lists and tools link to, and the programs that can pay Zac when somebody signs up through his link (Zac, December 27, 2026: money from affiliate links, his own offers, a sponsor spot, and ads later).

One entry per product: name, url (the plain address), mine (Zac's own tracking link, EMPTY until the program has accepted him), pays (what the program says it pays), join (where he applies), read (where the terms were read).
To switch a link on: paste his link into `mine` and build. Every link to that product then carries rel="sponsored" and the words "paid link", and each page that has one says so near the top.
Rules: a link is only marked paid when it pays. The order of a list never depends on who pays. Never invent a link or a rate: `pays` is quoted from the program's own page, read on READ. Recheck every three months, with the prices in the lists.
In an article, write [StreamYard](go:streamyard). In a builder, call link("streamyard").
"""
from shell import e_

READ = "2026-12-27"
def p(name, url, pays="", join="", read="", mine=""): return dict(name=name, url=url, mine=mine, pays=pays, join=join, read=read)

PARTNERS = {
    # recording and streaming
    "riverside": p("Riverside", "https://riverside.com/", "Up to 20% of each sale", "https://riverside.com/affiliate-program", "https://riverside.com/affiliate-program"),
    "streamyard": p("StreamYard", "https://streamyard.com/", "25% of every payment in the first year, then 10% in years two and three", "https://partners.streamyard.com/", "https://support.streamyard.com/hc/en-us/articles/360043298772-Is-there-a-Referral-or-Affiliate-program"),
    "descript": p("Descript", "https://www.descript.com/", "15% of each payment for the first year", "https://www.descript.com/affiliate-terms", "https://www.descript.com/affiliate-terms"),
    "async": p("Async", "https://async.com/", "25% of every eligible subscription", "https://async.com/affiliate", "https://async.com/affiliate"),
    "zencastr": p("Zencastr", "https://zencastr.com/", "20% for the first year of a paid plan (its pricing page shows no paid plan to buy right now)", "https://affiliate.zencastr.com/", "https://affiliate.zencastr.com/"),
    "ecamm": p("Ecamm Live", "https://www.ecamm.com/", "30% of new subscriptions: up to 12 months on monthly plans, once on yearly ones. You must be a paying Ecamm customer", "https://affiliates.ecamm.com/", "https://support.ecamm.com/en/articles/3217764-ecamm-affiliate-program"),
    "restream": p("Restream", "https://restream.io/"),
    "boomcaster": p("Boomcaster", "https://www.boomcaster.com/"),
    "iris": p("Iris", "https://iris.fm/"),
    "waveroom": p("Waveroom", "https://www.waveroom.com/"),
    "zoom": p("Zoom", "https://www.zoom.com/"),
    "obs": p("OBS Studio", "https://obsproject.com/"),
    "switcher": p("Switcher Studio", "https://www.switcherstudio.com/"),
    "talkstudio": p("Streamlabs Talk Studio", "https://streamlabs.com/talk-studio/plans"),
    "prism": p("PRISM Live Studio", "https://prismlive.com/en_us/plus.html"),
    "vmix": p("vMix", "https://www.vmix.com/"),
    "wirecast": p("Wirecast", "https://telestream.net/wirecast/pricing.htm"),
    "youtube-live": p("the YouTube app", "https://support.google.com/youtube/answer/9228390"),
    # tournament software
    "smoothcomp": p("Smoothcomp", "https://smoothcomp.com/en"),
    "martialmatch": p("MartialMatch", "https://martialmatch.com/en/"),
    "challonge": p("Challonge", "https://challonge.com/"),
    "tourneymaker": p("TourneyMaker", "https://tourneymaker.app/sports/martial-arts"),
    "ninjapanel": p("NinjaPanel", "https://www.ninjapanel.com/"),
    "kihapp": p("Kihapp", "https://www.kihapp.com/"),
    "sportdata": p("Sportdata", "https://download.sportdata.org/sportdata-fees.pdf"),
    "uventex": p("Uventex", "https://uventex.com/"),
    "tournamenttiger": p("TournamentTiger", "http://tournamenttiger.com/"),
    "matmaven": p("MatMaven", "https://apps.apple.com/ca/app/matmaven/id6446363073"),
    # website builders
    "wix": p("Wix", "https://www.wix.com/"),
    "squarespace": p("Squarespace", "https://www.squarespace.com/"),
    "webflow": p("Webflow", "https://webflow.com/pricing", "50% of a new customer’s first subscription, for up to 12 months", "https://webflow.com/solutions/affiliates", "https://help.webflow.com/hc/en-us/articles/33961372613011"),
    "framer": p("Framer", "https://www.framer.com/pricing", "50% of subscription payments for the first 12 months", "https://www.framer.com/legal/affiliates", "https://www.framer.com/legal/affiliates"),
    "hostinger": p("Hostinger", "https://www.hostinger.com/website-builder", "40% of a sale", "https://www.hostinger.com/tutorials/affiliate-marketing-programs", "https://www.hostinger.com/tutorials/affiliate-marketing-programs"),
    "wordpress-com": p("WordPress.com", "https://wordpress.com/website-builder/"),
    "shopify": p("Shopify", "https://www.shopify.com/"),
    "carrd": p("Carrd", "https://carrd.co/"),
    "godaddy": p("GoDaddy", "https://www.godaddy.com/websites/website-builder"),
}

def paid(key): return bool(PARTNERS[key]["mine"])
def link(key, text=None, cls=""):
    """A link to a product: Zac's own link, marked, once a program pays him; the plain address until then."""
    x = PARTNERS[key]; c = f' class="{cls}"' if cls else ""
    if x["mine"]: return f'<a{c} href="{e_(x["mine"])}" target="_blank" rel="sponsored noopener">{e_(text or x["name"])}</a> <span class="paid">paid link</span>'
    return f'<a{c} href="{e_(x["url"])}" target="_blank" rel="noopener">{e_(text or x["name"])}</a>'
# The line every page with product links carries, in Zac's voice. It tells the truth either way.
def money(keys):
    if any(paid(k) for k in keys): return "How this page makes money: links marked “paid link” pay me a commission if you sign up. That never decides the order."
    return "How this page makes money: it doesn’t yet. No link on it pays me. If one ever does, it will say “paid link” beside it, and it won’t move anything up the list."
