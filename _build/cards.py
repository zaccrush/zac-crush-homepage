#!/usr/bin/env python3
"""Draws the 1200x630 share cards. Only needed when a page is added or renamed. Needs Playwright and Chrome:

    python3 _build/cards.py superfights      (or beyond, podcast, all)
"""
import asyncio, html, sys
sys.dont_write_bytecode = True
from playwright.async_api import async_playwright
from shell import ROOT
from beyond import EPS, names
from podcast import FULL
from superfights import EVENTS, NUMBERED, og

CSS = '''*{box-sizing:border-box}body{margin:0;width:1200px;height:630px;background:radial-gradient(60% 70% at 95% 10%,rgba(229,184,75,.28),transparent 70%),radial-gradient(50% 60% at 0% 100%,rgba(238,43,43,.2),transparent 70%),#050505;color:#F5F0E6;font-family:Inter,"Helvetica Neue",Arial,sans-serif;position:relative;overflow:hidden}
.c{position:absolute;width:48px;height:48px;border:0 solid #E5B84B}.a{top:28px;left:28px;border-width:5px 0 0 5px}.b{top:28px;right:28px;border-width:5px 5px 0 0}.d{bottom:28px;left:28px;border-width:0 0 5px 5px}.e{bottom:28px;right:28px;border-width:0 5px 5px 0}
.m{font-family:"DejaVu Sans Mono",monospace;font-weight:700;letter-spacing:.18em;text-transform:uppercase;font-size:21px}
.w{position:absolute;inset:84px 84px 80px;display:flex;flex-direction:column;justify-content:space-between}
h1{margin:0;font-weight:900;text-transform:uppercase;letter-spacing:-.025em;line-height:.98;text-wrap:balance}.g{color:#E5B84B}
p{margin:22px 0 0;font-size:31px;line-height:1.3;font-weight:600;color:rgba(245,240,230,.82);max-width:960px}
.f{display:flex;justify-content:space-between;border-top:2px solid rgba(245,240,230,.2);padding-top:22px}
.no{position:absolute;right:84px;top:92px;font-weight:900;font-size:280px;line-height:.8;letter-spacing:-.02em;color:transparent;-webkit-text-stroke:3px rgba(229,184,75,.9)}'''
VGP_SUB = {17:"What people want from a coach",18:"How grappling grew in Hanoi",19:"From rugby to the mats",20:"Teaching kids’ jiu-jitsu in Saigon",21:"A black belt with opinions",22:"From New York to Saigon’s mats",24:"Muay Thai, jiu-jitsu and stray dogs",25:"Tech work, Bali and heel hooks",27:"Building a community with a backpack",28:"More women on the mats",40:"A first night at GMA, and a wrestling Halloween",43:"The podcast, the events and the academy",46:"How Saigon’s gyms learned to share",47:"Grappling in Kuching, Malaysia",50:"Saigon grappling in 2024 and 2025"}
BTF_SUB = {1: "The first episode", 2: "How grappling grew up in Vietnam", 3: "From bank accountant to the cage", 4: "An MMA debut at 42", 5: "120 gyms, 35 countries", 6: "What it takes to build fighters in Vietnam", 7: "Taking Kun Khmer global", 8: "From Apple to Muay Thai", 9: "Taking Lethwei to the world", 10: "From the UFC to building fighters", 11: "The Monkey King’s road to Vietnam", 12: "How to put on a show people remember", 13: "Win with your gas tank"}
SSF_SUB = {"i": "Built in three weeks", "ii": "Three champions, seven superfights", "iii": "Submission only, in the ring", "iv": "Omoplata or nothing", "v": "Grappling meets kickboxing", "thursday-night": "Midweek matches in the ring", "vietnam-grappling-invitational": "Six matches in a bamboo ring"}

def card(top, h, size, sub, left, right, big=""):
    return (f'<!doctype html><meta charset=utf-8><style>{CSS}</style><i class="c a"></i><i class="c b"></i><i class="c d"></i><i class="c e"></i>' + (f'<span class="no">{big}</span>' if big else "") +
            f'<div class="w"><div class="m g">{top}</div><div><h1 style="font-size:{size}px">{h}</h1><p>{sub}</p></div><div class="f m"><span>{left}</span><span class="g">{right}</span></div></div>')
def fit(t): return 112 if len(t) < 14 else 96 if len(t) < 20 else 74 if len(t) < 34 else 62

def jobs(which):
    e = html.escape
    if which in ("beyond", "all"):
        yield "beyond-the-fight", card("Zac Crush hosts", 'GMA Beyond<br><span class="g">The Fight</span>', 128, "Fighters, coaches and promoters from across Southeast Asia", "13 episodes", "zaccrush.com")
        for x in EPS: yield f"beyond-the-fight-{x['n']:02d}", card(f"GMA Beyond The Fight · Ep. {x['n']}", e(names(x)).replace(" and ", ' <span class="g">&amp;</span> '), fit(names(x)), BTF_SUB[x["n"]], "Hosted by Zac Crush", "zaccrush.com")
    if which in ("podcast", "all"):
        yield "vietnam-grappling-podcast", card("Founded and hosted by Zac Crush", 'Vietnam<br>Grappling <span class="g">Podcast</span>', 108, "Conversations from the mats of Vietnam and Southeast Asia", "54 episodes", "zaccrush.com")
        for x in FULL: yield f"vietnam-grappling-podcast-{x['n']:02d}", card(f"Vietnam Grappling Podcast · Ep. {x['n']}", e(x["short"]), fit(x["short"]), VGP_SUB[x["n"]], "Hosted by Zac Crush", "zaccrush.com")
    if which in ("superfights", "all"):
        yield "saigon-superfights", card("Ho Chi Minh City", 'Saigon<br><span class="g">Superfights</span>', 132, "Grassroots grappling events, created by Zac Crush", f"{len(NUMBERED)} events", "zaccrush.com")
        for x in EVENTS:
            side = x.get("side"); own = x.get("path")
            head = 'Vietnam Grappling<br><span class="g">Invitational</span>' if own else 'Thursday Night<br><span class="g">Superfights</span>' if side else 'Saigon<br><span class="g">Superfights</span>'
            yield og(x).split("/")[-1][:-4], card(e(x["when"]) if own or not side else "Early 2025", head, 92 if own else 98, SSF_SUB[x["key"]], e(x["venue"]["name"]), "zaccrush.com", "" if side else x["num"])

async def main(which):
    async with async_playwright() as p:
        b = await p.chromium.launch(channel="chrome", args=["--no-sandbox"]); pg = await b.new_page(viewport={"width": 1200, "height": 630}); n = 0
        for name, h in jobs(which):
            await pg.set_content(h); await pg.screenshot(path=str(ROOT / f"assets/og/{name}.jpg"), type="jpeg", quality=88); n += 1
        await b.close(); print("drew", n, "cards")
asyncio.run(main(sys.argv[1] if len(sys.argv) > 1 else "all"))
