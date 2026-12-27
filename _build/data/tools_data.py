"""The free tools (Zac, December 27, 2026: "a tool that is related to my business … also do it for websites"): the fight poster maker and the website cost calculator. tools.py builds the pages.

SPONSOR: who presents each tool. None means the spot is open, and the page then offers it at prices.TOOL_SPOT. To put a sponsor in: dict(name="…", url="https://…", line="one short sentence about them"), then build.
  One sponsor per tool. Their link is marked rel="sponsored", like every paid link on the site. Don't put a name here before they have paid.
COST: what the calculator adds up. Every number has its source beside it and was read on CHECKED. They go stale: recheck them all together every three months, with the lists in articles/alts.py, and move the date.
  first is what the first year costs, year what each later year costs, both for the cheapest plan that puts the site on your own address, paid for the year. Zac's own row comes from prices.py (SITES and CARE).
  The address itself is left out of every row, because it costs about the same whichever way you go.
QA: the questions under each tool. They also appear on /faq/, so each one has to make sense alone.
"""
SINCE = "2026-12-27"      # the day the tools went live: the counts start here
CHECKED = "December 27, 2026"
SPONSOR = {"poster": None, "cost": None}

WIXP = ("Wix Premium plans (Wix, December 2026)", "https://www.wix.com/blog/wix-premium-plans")
SQ = ("Squarespace pricing", "https://www.squarespace.com/pricing")
WF = ("Webflow plans and pricing", "https://webflow.com/pricing")
WPC = ("WordPress.com plans", "https://wordpress.com/website-builder/")
WPD = ("How much does WordPress cost? DreamHost", "https://www.dreamhost.com/blog/wordpress-site-cost/")
FIV = ("Website design costs, Fiverr", "https://www.fiverr.com/resources/guides/graphic-design/website-design-costs")
WEBFX = ("How much does a website cost? WebFX", "https://www.webfx.com/web-design/pricing/website-costs/")
GDD = ("How much does a domain name cost? GoDaddy", "https://www.godaddy.com/resources/skills/how-much-domain-name-cost")
ELT = ("How long does it take to build a website? Elementor", "https://elementor.com/blog/how-long-does-it-take-to-build-a-website/")
SRC = [WPC, WF, WIXP, SQ, WPD, FIV, WEBFX, GDD, ELT]

# key (a key in partners.py where there is one), name, the plan in words, first year, each later year. You do the building on all five.
COST = [
    dict(key="wordpress-com", name="WordPress.com", what="Personal: $4 a month, paid for the year", first=48, year=48),
    dict(key="webflow", name="Webflow", what="Basic: $15 a month, paid for the year", first=180, year=180),
    dict(key="wix", name="Wix", what="Light: $17 a month, paid for the year", first=204, year=204),
    dict(key="squarespace", name="Squarespace", what="Basic: $19 a month, paid for the year", first=228, year=228),
    dict(key="", name="WordPress on your own hosting", what="About $415 the first year, then about $240 a year for hosting", first=415, year=240),
]
FREELANCER = (500, 5000)   # once, for a small site. Hosting and upkeep are on top, and differ too much to add
YEARS = [1, 2, 3, 5]; RATES = [0, 10, 25, 50, 100]; HOURS = [8, 20, 40, 80]

QA = {
 "poster": [
  ("Is the fight poster maker on zaccrush.com free?", "Yes. There’s no account and nothing to pay. Every poster has one small line at the bottom that says zaccrush.com/poster."),
  ("Does the fight poster maker upload my photos?", "No. The poster is drawn on your own phone or computer, and your photos never leave it. What you typed is remembered on your own device, so it’s there when you come back. The one thing the page sends is a count: one more poster was saved."),
  ("What size are the posters from the fight poster maker?", "Two shapes: 1080 by 1920 for a story and 1080 by 1350 for a post in the feed. Both save as a JPG."),
  ("Can I make a fight poster for Muay Thai, boxing, MMA or grappling?", "Yes. A poster here is two names, a date and a place, so it works for any fight, a superfight card or a sparring day at your gym."),
  ("Can I put a sponsor on a poster from the fight poster maker?", "Yes. The last box, One more line, is for that: a sponsor, where to get tickets or where the stream is."),
 ],
 "cost": [
  ("Is a website builder cheaper than hiring somebody?", "In money, usually yes. A builder’s cheapest plan with your own address is about $50 to $230 a year, and you do the work. Count your own hours and it can turn around: 40 hours at $25 an hour is $1,000."),
  ("What does the website cost calculator leave out?", "Your address, which is about $10 to $20 a year whichever way you go. Paid templates, plug-ins and card fees. And plans that take payments, which cost more: on Wix they start at $29 a month."),
  ("Where do the prices in the website cost calculator come from?", f"From each company’s own price page where it could be read, on {CHECKED}. Every source is listed under the calculator, and the prices are checked again every three months."),
 ],
}
