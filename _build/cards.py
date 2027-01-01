#!/usr/bin/env python3
"""Draws the 1200x630 share cards. Only needed when a page is added, renamed or gets a new photo. Needs Playwright and Chrome:

    python3 _build/cards.py pages      (or beyond, podcast, superfights, articles, all)
    python3 _build/cards.py pages sponsor      only the cards with "sponsor" in their name, so the others keep their files and their ?v=
"""
import asyncio, html, mimetypes, sys
sys.dont_write_bytecode = True
from playwright.async_api import async_playwright
from photos import IMAGES
from shell import ROOT
from beyond import EPS, names
from podcast import FULL
from superfights import EVENTS, NUMBERED, og
from articles import ALL as ARTICLES

CSS = """@font-face{font-family:A;src:url(/assets/fonts/archivo.woff2);font-weight:100 900;font-stretch:62% 125%;unicode-range:U+0-2FF,U+2000-20FF,U+2190-22FF}@font-face{font-family:A;src:url(/assets/fonts/archivo-vi.woff2);font-weight:100 900;font-stretch:62% 125%;unicode-range:U+0102-0103,U+0110-0111,U+0128-0129,U+0168-0169,U+01A0-01A1,U+01AF-01B0,U+0300-0301,U+0303-0304,U+0308-0309,U+0323,U+0329,U+1EA0-1EF9,U+20AB}
*{box-sizing:border-box;margin:0}body{width:1200px;height:630px;overflow:hidden;font-family:A,sans-serif;position:relative;background:var(--b);color:var(--f)}
img{position:absolute;object-fit:cover}.side{right:0;top:0;width:var(--w,500px);height:630px;object-position:var(--p,50% 30%)}.full{inset:0;width:1200px;height:630px;object-position:var(--p,50% 50%)}.cut{bottom:0;right:var(--r,20px);height:600px}
.t{position:absolute;left:56px;top:52px;bottom:48px;width:calc(1200px - var(--w,500px) - 100px);display:flex;flex-direction:column;justify-content:space-between}
h1{font-weight:900;font-stretch:92%;letter-spacing:-.03em;word-spacing:.04em;line-height:var(--lh,.9);text-wrap:balance}p{margin-top:22px;font-size:29px;line-height:1.25;font-weight:600;text-wrap:balance}.u{display:flex;align-items:center;gap:14px;font-weight:800;font-size:26px}.u img{position:static;width:66px;height:75px;margin:-10px -2px -12px -6px}.wall{position:absolute;right:0;top:0;width:690px;height:630px;display:grid;grid-template-columns:repeat(3,1fr);grid-template-rows:repeat(2,1fr);gap:6px;background:#fff;border-left:6px solid #fff}.wall img{position:static;width:100%;height:100%;object-position:50% 18%}
.no{position:absolute;left:0;bottom:0}"""
I = "#0a1f3a"
COL = {"viet": ("#d2142c", "#fff000"), "red": ("#d2142c", "#fff"), "blue": ("#1249c6", "#fff"), "deep": (I, "#fff"), "mist": ("#f1f4f8", I)}
GUEST = {3: "lepont", 4: "lytle", 5: "belfer", 6: "resnekov", 7: "sovmen", 8: "eaton", 9: "khunsa", 10: "hayden", 11: "oliveira", 12: "wass", 13: "kayoom"}
VGP_SUB = {17:"What people want from a coach",18:"How grappling grew in Hanoi",19:"From rugby to the mats",20:"Teaching kids’ jiu-jitsu in Saigon",21:"A black belt with opinions",22:"From New York to Saigon’s mats",24:"Muay Thai, jiu-jitsu and stray dogs",25:"Tech work, Bali and heel hooks",27:"Building a community with a backpack",28:"More women on the mats",40:"A first night at GMA, and a wrestling Halloween",43:"The podcast, the events and the academy",46:"How Saigon’s gyms learned to share",47:"Grappling in Kuching, Malaysia",50:"Saigon grappling in 2024 and 2025"}
BTF_SUB = {1: "The first episode", 2: "How grappling grew up in Vietnam", 3: "From bank accountant to the cage", 4: "An MMA debut at 42", 5: "120 gyms, 35 countries", 6: "What it takes to build fighters in Vietnam", 7: "Taking Kun Khmer global", 8: "From Apple to Muay Thai", 9: "Taking Lethwei to the world", 10: "From the UFC to building fighters", 11: "The Monkey King’s road to Vietnam", 12: "How to put on a show people remember", 13: "Win with your gas tank"}
SSF_SUB = {"i": "Built in three weeks", "ii": "Three champions, seven superfights", "iii": "Submission only, in the ring", "iv": "Omoplata or nothing", "v": "Grappling meets kickboxing", "thursday-night": "Midweek matches in the ring", "vietnam-grappling-invitational": "Six matches in a bamboo ring"}


URL = '<img src="/assets/logo/zac-crush-helmet.svg">zaccrush.com'
def src(name): return f"/assets/img/z/{name}-{IMAGES[name]['widths'][-1]}.webp"
def card(colour, title, sub, photo, size=None, style=""):
    b, f = COL[colour]; size = size or fit(title)
    return (f'<!doctype html><meta charset=utf-8><style>{CSS}</style><body style="--b:{b};--f:{f};{style}"><img class="side" src="{src(photo)}"><div class="t"><div><h1 style="font-size:{size}px">{title}</h1><p>{sub}</p></div><div class="u">{URL}</div></div>')
def scene(photo, title, sub, size, ink="#fff", extra="", style=""):
    return f'<!doctype html><meta charset=utf-8><style>{CSS}</style><body style="--b:#0a1f3a;--f:{ink};--w:200px;{style}"><img class="full" src="{src(photo)}">{extra}<div class="t"><div><h1 style="font-size:{size}px">{title}</h1><p>{sub}</p></div><div class="u">{URL}</div></div>'
def fit(t):
    long = max(len(w) for w in html.unescape(t).replace("<br>", " ").split()); n = len(html.unescape(t))
    return min(112 if n < 14 else 96 if n < 24 else 78 if n < 34 else 66, int(1120 / long))
def wall(title, sub, size, faces, colour="red"):
    b, f = COL[colour]; pics = "".join(f'<img src="{src(n)}" style="object-position:{pos}">' for n, pos in faces)
    return f'<!doctype html><meta charset=utf-8><style>{CSS}</style><body style="--b:{b};--f:{f};--w:660px"><div class="wall">{pics}</div><div class="t"><div><h1 style="font-size:{size}px">{title}</h1><p>{sub}</p></div><div class="u">{URL}</div></div>'
SHADE = '<i style="position:absolute;inset:0;background:linear-gradient(90deg,rgba(10,31,58,.62),rgba(10,31,58,.18) 62%,transparent)"></i>'

def jobs(which):
    e = html.escape
    if which in ("pages", "all"):
        yield "zac-crush", wall("Zac Crush", "Combat sports broadcaster and host in Southeast Asia", 128, [("g-lytle", "50% 0"), ("on-set", "54% 20%"), ("g-khunsa", "50% 0"), ("g-resnekov", "50% 0"), ("g-eaton", "50% 0"), ("g-lepont", "50% 0")])
        yield "zac-crush-travels", scene("bay", "Zac Crush’s<br>travels", "Motorbikes, drones and fights<br>in Southeast Asia", 124, extra=SHADE)
        yield "zac-crush-work", card("mist", "Everything Zac Crush has built", "Shows, events, broadcasts and a free gym", "ropes", 88, "--p:36% 50%")
        yield "zac-crush-about", card("mist", "About<br>Zac Crush", "Broadcaster, promoter, grappler and coach", "hl-colombia", 108, "--p:50% 12%")
        yield "zac-crush-story", card("blue", "From the mat to the mic", "Zac Crush tells his own story", "helmet", 104)
        yield "zac-crush-book", card("red", "Book<br>Zac Crush", "Commentary, hosting, matchmaking, seminars and partnerships", "host", 112, "--p:78% 50%")
        yield "zac-crush-websites", card("blue", "Your story, online", "I ask the questions, then I build the website. Live in seven days", "on-set", 96, "--p:50% 30%")
        yield "zac-crush-tools", card("blue", "Free tools", "A fight poster maker, a website cost calculator and five lists of what to use instead", "suit-smile", 118, "--p:44% 40%")
        yield "zac-crush-fight-poster-maker", card("deep", "Fight poster maker", "Two names, a date and your photos. Free, and nothing is uploaded", "gma-stage", 100, "--p:66% 50%")
        yield "zac-crush-website-cost-calculator", card("mist", "Website cost calculator", "Three years of every way to get a website, added up", "host", 88, "--p:76% 40%")
        yield "play", card("deep", "Play Bam Bam’s story", "A coconut farmer, a river and a cage door. Free in your browser", "play-bam", 104, "--p:50% 12%")
        yield "crush-news-now", f'''<!doctype html><meta charset=utf-8><style>{CSS} body{{background:repeating-conic-gradient(from 4deg at 50% 118%,#1249c6 0 7deg,#0f3da8 7deg 14deg)!important}} .n{{left:180px;top:62px;width:840px;height:auto}}</style><body><img class="n" src="/assets/img/paper/news-strip-1520.webp"><img class="n" src="/assets/img/paper/news-slab-1520.webp">'''
        yield "zac-crush-pay", card("blue", "Pay<br>Zac Crush", "Wise in most countries. Cash App from the United States", "on-set-smile", 112, "--p:50% 30%")
        yield "zac-crush-sponsor", card("blue", "Sponsor a fight. See what you get back.", "Da Lat Superfights, February 20, 2027. From $150 (4 million VND)", "suit-smile", 84, "--p:44% 40%")
        yield "zac-crush-sponsor-vi", card("blue", "Tài trợ một trận đấu. Biết rõ mình nhận lại gì.", "Da Lat Superfights, 20/2/2027. Từ 4 triệu đồng (150 USD)", "suit-smile", 72, "--p:44% 40%;--lh:1.12")   # Vietnamese marks need more room between the lines
        yield "zac-crush-crush-combat", card("red", "We open doors for fighters", "Crush Combat: fights, film and sponsors in Southeast Asia", "cc-hand", 96, "--p:50% 30%")
        yield "zac-crush-faq", card("blue", "Questions, answered", f"{(ROOT / 'faq/index.html').read_text().count('class=\"qa\"') // 50 * 50}+ answers on Zac Crush, KF Arena, The Jungle Grind and training in Southeast Asia", "on-set-smile", 92, "--p:50% 30%")
        yield "zac-crush-cambodia", card("blue", "Zac Crush in Cambodia", "Kun Khmer, KF Arena and a free gym in Ratanakiri", "swim", 100)
        yield "zac-crush-vietnam", card("blue", "Zac Crush in Vietnam", "Superfights, a podcast and a lot of motorbikes", "helmet", 100)
        yield "zac-crush-thailand", card("blue", "Zac Crush in Thailand", "Two golds, UFC Fight Pass and Ninja Team Bangkok", "th-patrick", 100, "--p:52% 22%")
        yield "zac-crush-myanmar", card("blue", "Zac Crush in Myanmar", "Ringside in Yangon for Lethwei", "mm-yangon", 100, "--p:44% 40%")
        yield "zac-crush-indonesia", card("blue", "Zac Crush in Indonesia", "Gold in Bali, and a week at Bali MMA", "id-podium", 100, "--p:50% 20%")
        yield "pato", card("blue", "Pato", "Head coach of Arkain Grappling, Saigon. An interview by Zac Crush", "iv-pato", 150, "--p:62% 30%")
        yield "gyms", card("blue", "Where to train", "Gyms in Vietnam, Cambodia, Malaysia and Indonesia, picked by Zac Crush", "champion", 108, "--p:50% 40%")
        yield "gyms-vietnam", card("blue", "Where to train in Vietnam", "Saigon, Hội An, Đà Nẵng, Hanoi and the highlands", "corner", 92, "--p:100% 50%")
        yield "where-is-zac", card("mist", "Where is Zac today?", "One video from wherever he is, and every one before it", "dl-tour", 104, "--p:86% 60%")
        yield "highlights", card("deep", "The<br>wrestler", "Zac Crush’s competition highlights: takedowns, submissions and medals", "hl-reel", 118, "--p:76% 30%;--w:560px")
        yield "techniques", card("deep", "Techniques", "Wrestling for jiu-jitsu and no-gi, taught by Zac Crush", "tq-headlock", 84, "--p:46% 60%;--w:620px")
        yield "front-headlock-seminar", card("deep", "He shot.<br>We took<br>his head.", "Front headlock seminar with Hiep Nguyen, Saigon", "dg-finish", 74, "--p:50% 60%;--w:600px")
        yield "leg-locks", card("deep", "Leg locks<br>with Pato", "The whole seminar, 46 minutes, at Dragon MMA, Saigon", "pl-butterfly", 96, "--p:8% 40%;--w:600px")
        yield "high-school", card("deep", "High<br>school", "Zac Crush at Alleghany, 2002 to 2003: the family’s tapes and the results", "hs-hand", 132, "--p:34% 40%;--w:560px")
        yield "films", card("deep", "Films", "True stories by Zac Crush, cut from the real tapes", "film-5000-years", 150, "--p:42% 40%;--w:640px")
        yield "bloopers", card("blue", "Bloopers", "I talk to strangers on camera for a living. Sometimes it goes well.", "bl-hero", 128, "--p:45% 30%")
        yield "ocean-club", card("deep", "Ocean<br>Club", "Boxing, grappling and Coach Biển in Tân Hà, Lâm Đồng", "oc-hero", 150, "--p:50% 40%;--w:560px")
        yield "kick-center", card("blue", "The Kick<br>Center", "Chris Kennedy’s grappling class in Phnom Penh, in Khmer and English", "kc-hero", 132, "--p:50% 24%;--w:560px")
        yield "cambodian-top-team", card("deep", "Cambodian<br>Top Team", "Hun Chanreach’s fight team in Phnom Penh, in Khmer and English", "ctt-cage", 104, "--p:45% 30%;--w:560px")
        yield "arkain-grappling", card("deep", "Arkain<br>Grappling", "Pato, Hiep Nguyen and their team in Saigon", "vn-arkain-beach", 115, "--w:560px")
        yield "team-shark-saigon", card("blue", "Team Shark<br>Saigon", "Alex Jung’s jiu-jitsu gym, and a lot of kids", "vn-shark-tape", 104, "--w:560px")
        yield "ram-muay-thai", card("red", "RAM<br>Muay Thai", "The ring Saigon Superfights lives in", "cc-ring", 115, "--w:560px")
        yield "gisdio", card("blue", "Gisdio", "Everybody wears the gi here", "vn-gisdio", 150, "--w:560px")
        yield "dragon-mma", card("deep", "Dragon<br>MMA", "Where Saigon Superfights was born", "vn-dragon-class", 150, "--w:560px")
        yield "soi-jiu-jitsu", card("blue", "Sói<br>Jiu-Jitsu", "Vũ Đình Tiến’s wolf pack in Saigon", "vn-soi-hero", 115, "--w:560px")
        yield "thao-dien-jiu-jitsu", card("blue", "Thao Dien<br>Jiu Jitsu", "Don’t build a brand. Build a room.", "vn-tie-66", 115, "--w:560px")
        yield "10th-planet-saigon", card("deep", "10th Planet<br>Saigon", "How no-gi landed in the city", "vn-10p-seminar", 94, "--w:560px")
        yield "bjj-hoi-an", card("deep", "BJJ<br>Hoi An", "A bamboo ring, a tiger and a cat", "vn-hoian-ring", 150, "--w:560px")
        yield "renzo-gracie-da-nang", card("blue", "Renzo Gracie<br>Da Nang", "Half of the Vietnam Grappling Invitational", "vn-hoian-team", 86, "--w:560px")
        yield "ronin-bjj", card("red", "Ronin BJJ", "From bank accountant to ONE Championship", "g-lepont", 115, "--w:560px")
        yield "vietnam-top-team", card("red", "Vietnam<br>Top Team", "They won the main event", "vn-vtt-hand", 130, "--w:560px")
        yield "jiboia-martial-arts", card("blue", "Jiboia", "Once C88. It never hurries, it squeezes.", "vn-c88", 150, "--w:560px")
        yield "saigon-sports-club", card("blue", "Saigon<br>Sports Club", "Everything under one big roof", "vn-dragon-zac", 94, "--w:560px")
        yield "kiri-jiu-jitsu-gym", card("blue", "Kiri<br>Jiu Jitsu", "Jasper Paas’s gym in Phnom Penh, in Khmer and English", "kiri-rooftop", 132, "--p:40% 40%;--w:560px")
        yield "mekong-grappling-club", card("blue", "Mekong<br>Grappling Club", "No-gi jiu-jitsu in Phnom Penh, in Khmer and English", "mekong-hero", 100, "--p:50% 30%;--w:560px")
        yield "kong-mma", card("deep", "Kong<br>MMA", "Dave Leduc’s gym on Koh Rong island, in Khmer and English", "kong-hero", 176, "--p:50% 40%;--w:560px")
        # no photo of our own yet: Khmer lettering instead
        for key, name, sub_, big, bg in (("kingdom-fight-gym", "Kingdom<br>Fight Gym", "Kun Khmer in Siem Reap and Phnom Penh", "គុន<br>ខ្មែរ", "#d2142c"), ("kun-khmer-club", "Kun Khmer<br>Club", "Eight weapons, no equipment. Siem Reap", "៨", "#1249c6")):
            yield key, f'''<!doctype html><meta charset=utf-8><style>{CSS} @font-face{{font-family:M;src:url(/assets/fonts/moul-khmer.woff2)}} body{{background:{bg}!important;color:#fff!important}} .k{{position:absolute;right:0;top:0;width:500px;height:630px;background:#0a1f3a;display:grid;place-items:center;text-align:center;font:400 {150 if len(big) > 3 else 420}px/1.5 M}}</style><body><div class="k">{big}</div><div class="t"><div><h1 style="font-size:104px">{name}</h1><p>{sub_}</p></div><div class="u">{URL}</div></div></body>'''
        # Coach Jackson: his own poster, with his eagle
        yield "coach-jackson", f'''<!doctype html><meta charset=utf-8><style>{CSS} @font-face{{font-family:S;src:url(/assets/fonts/schola-bold.woff2)}}@font-face{{font-family:S;font-style:italic;src:url(/assets/fonts/schola-bolditalic.woff2)}} body{{background:radial-gradient(900px 700px at 30% 20%,#4a4b4e,#1c1d1f)!important}} .seal{{left:64px;top:46px;width:184px;height:184px;border-radius:50%;border:4px solid #eba516;outline:9px solid #000;outline-offset:0;box-shadow:0 0 0 12px #eba516}} h1.s{{font-family:S;font-stretch:100%;text-transform:uppercase;letter-spacing:-.01em;-webkit-text-stroke:.11em #0b0b45;paint-order:stroke fill;margin-top:200px;line-height:.94}} p.g{{margin-top:16px;font:italic 700 31px/1.25 S;color:#f6b52b}}</style><body style="--b:#2b2c2e;--f:#fff;--w:470px"><img class="side" src="{src("cj-coach")}" style="width:470px;object-position:62% 40%"><img class="seal" src="/assets/img/coach-jackson-eagle.webp"><div class="t"><div><h1 class="s" style="font-size:92px">Coach<br>Jackson</h1><p class="g">Boxing, MMA and grappling in Phnom Penh</p></div><div class="u">{URL}</div></div>'''
        yield "lien-phong", card("blue", "A month at Liên Phong", "12 interviews and the training, by Zac Crush in Saigon", "lp-hero", 104, "--p:66% 60%;--w:560px")
        yield "gyms-cambodia", card("deep", "Where to train in Cambodia", "Banlung, Phnom Penh, Siem Reap and Koh Rong", "jg-team", 88, "--p:50% 20%")
        yield "gyms-malaysia", card("blue", "Where to train in Malaysia", "Kuching in Borneo, and Kuala Lumpur", "my-coach", 92, "--p:50% 30%")
        yield "gyms-indonesia", card("deep", "Where to train in Indonesia", "Bali MMA, more of Canggu, and Jakarta", "float", 88)
        yield "zac-crush-malaysia", card("blue", "Zac Crush in Malaysia", "A seminar in Borneo and matches in Kuala Lumpur", "my-hero", 100, "--p:32% 30%")
        yield "bam-bam", card("deep", "Bam<br>Bam", "Real fights, the full fight and the film", "cc-island", 170, "--p:50% 40%")
        # Road to Vortex, in the promotion's own black, red and gold (Zac, Dec 27, 2026)
        yield "road-to-vortex", f'''<!doctype html><meta charset=utf-8><style>{CSS} body{{background:radial-gradient(700px 520px at 70% 45%,#b31710,#5e0b09 40%,#0b0304 100%)!important;color:#fff!important}} .p{{position:absolute;right:0;top:0;width:500px;height:630px;object-fit:cover;object-position:50% 70%;clip-path:polygon(16% 0,100% 0,100% 100%,0 100%)}} h1.v{{font-style:italic;font-stretch:112%;text-transform:uppercase;line-height:.84}} h1.v span{{display:block;padding:.05em .2em .06em 0;background:linear-gradient(176deg,#fff3c4 8%,#ecc56a 38%,#a86f22 62%,#f6dc93 92%);-webkit-background-clip:text;color:transparent}}</style><body style="--b:#0b0304;--f:#fff;--w:470px"><img class="p" src="{src("vx-portrait")}"><div class="t"><div><h1 class="v"><span style="font-size:64px">Road to</span><span style="font-size:124px">Vortex</span></h1><p>Nine fights. The weigh-in videos.<br>Bam Bam’s first night as a pro.</p></div><div class="u">{URL}</div></div>'''
        yield "vortex-pro", f'''<!doctype html><meta charset=utf-8><style>{CSS} body{{background:radial-gradient(700px 520px at 70% 45%,#b31710,#5e0b09 40%,#0b0304 100%)!important;color:#fff!important}} .p{{position:absolute;right:0;top:0;width:500px;height:630px;object-fit:cover;object-position:50% 70%;clip-path:polygon(16% 0,100% 0,100% 100%,0 100%)}} h1.v{{font-style:italic;font-stretch:112%;text-transform:uppercase;line-height:.84}} h1.v span{{display:block;padding:.05em .2em .06em 0;background:linear-gradient(176deg,#fff3c4 8%,#ecc56a 38%,#a86f22 62%,#f6dc93 92%);-webkit-background-clip:text;color:transparent}}</style><body style="--b:#0b0304;--f:#fff;--w:470px"><img style="position:absolute;right:250px;bottom:0;width:480px;filter:brightness(.6)" src="/assets/img/z/vp-h-iboyaima.webp"><img style="position:absolute;right:-20px;bottom:0;width:540px" src="/assets/img/z/vp-h-saroth.webp"><div class="t"><div><h1 class="v"><span style="font-size:116px">Vortex</span><span style="font-size:52px">Pro MMA League</span></h1><p>Every fighter from the first card,<br>and where to follow them.</p></div><div class="u">{URL}</div></div>'''
        yield "grappling-events", card("blue", "Find your next match", "Grappling events in Vietnam, Cambodia, Thailand and Malaysia", "champion", 104, "--p:50% 40%")
        yield "grappling-vietnam", card("blue", "Grappling in Vietnam", "Who runs the events, and the 2027 dates", "vn-hoian-ring", 104, "--p:28% 60%")
        yield "grappling-cambodia", card("blue", "Grappling in Cambodia", "Nationals, Kiri Super Fights and the 2027 dates", "kiri-rooftop", 104, "--p:40% 40%")
        yield "grappling-thailand", card("deep", "Grappling in Thailand", "ADCC, Bangkok, Phuket and the 2027 dates", "th-corner", 104, "--p:44% 40%")
        yield "grappling-malaysia", card("blue", "Grappling in Malaysia", "ADCC, ASJJF and the 2027 dates in Kuala Lumpur", "my-podium", 104, "--p:50% 22%")
        yield "street-jiu-jitsu", f'<!doctype html><meta charset=utf-8><style>{CSS}</style><body style="--b:#0a1f3a;--f:#fff;--w:590px"><img src="/assets/img/street-jiu-jitsu-graffiti.webp" style="right:44px;top:150px;width:572px;height:323px"><div class="t"><div><h1 style="font-size:92px">Saigon, February 27, 2027</h1><p>Street Jiu Jitsu, hosted by Alex Jung and Team Shark</p></div><div class="u">{URL}</div></div>'
        yield "afc-ho-tram", card("blue", "AFC in<br>Ho Tram", "Walt Power on the Korean fight show at The Grand Ho Tram", "afc-walt-whole", 118, "--p:50% 24%")
        yield "zac-crush-schedule", card("blue", "Come and find me", "Zac Crush’s competition schedule in Cambodia and Vietnam", "medal", 112, "--p:46% 20%")
        yield "da-lat-superfights", card("viet", "Da Lat<br>Superfights", "February 20, 2027<br>Jiu-Jitsu Ocean Club, Lâm Đồng", "dl-coach", 100, "--p:44% 30%")
        yield "da-lat-superfights-vi", card("viet", "Da Lat<br>Superfights", "Thứ Bảy, 20/2/2027<br>Đăng ký: zaccrush.com/dang-ky", "dl-coach", 100, "--p:44% 30%")
        yield "fights-by-request", card("blue", "Fights by<br>Request", "You ask. Zac Crush finds the opponent, the ring and the referee.", "rq-hero", 108, "--p:61% 40%")
        yield "bam-media", card("blue", "BAM ×<br>The Jungle Grind", "Our media partner in Phnom Penh", "bam-zip", 104)
        yield "fightbook-mma", card("blue", "FightBook ×<br>Zac Crush", "Our media partner in the United States", "gma-stage", 104, "--p:74% 40%")
        yield "jason-cavness", card("blue", "Jason Cavness ×<br>Zac Crush", "The Jason Cavness Experience, our podcast partner in Seattle", "on-set-listen", 100)
        yield "vietnam-pro-wrestling", card("blue", "Vietnam Pro Wrestling ×<br>Zac Crush", "Carey Wass, the X-Pat, on the call at Saigon Superfights", "vpw-desk", 84, "--p:44% 40%;--w:600px")
        yield "combat-matrix", card("deep", "Money in fighters’ pockets", "Combat Matrix, a partner of Zac Crush", "e-10", 100, "--p:44% 30%")
        yield "face-to-face", card("blue", "Face<br>to Face", "Interviews by Zac Crush in Vietnam and Cambodia", "jtn-final", 124, "--p:50% 34%")
        yield "mirko-horn", card("blue", "Mirko<br>Horn", "Face to Face with Zac Crush on Christmas Day at Ocean Club", "iv-mirko", 124, "--p:50% 26%")
        yield "michael-hillebrand", card("blue", "Michael Hillebrand", "Face to Face with Zac Crush in Saigon", "iv-hillebrand", 96, "--p:50% 20%")
        yield "jasper-paas", card("blue", "Jasper<br>Paas", "Face to Face with Zac Crush on a rooftop in Phnom Penh", "sch-jasper", 124, "--p:66% 30%;--w:620px")
        yield "chris-kennedy", card("blue", "Chris<br>Kennedy", "Face to Face with Zac Crush in Phnom Penh", "chris", 112, "--p:50% 30%")
        yield "johnny-tri-nguyen", card("blue", "Johnny Tri Nguyen", "Two interviews with the man behind Gods of Martial Arts, by Zac Crush", "jtn", 104, "--p:50% 34%")
        yield "the-jungle-grind", card("red", "The Jungle Grind", "A free gym at the end of the road, filmed in one take", "bl-flip-flop-2", 118, "--p:52% 30%")
        yield "the-jungle-grind-story", card("red", "The story so far", "The Jungle Grind: a free gym in Ratanakiri, Cambodia", "jg-team", 112, "--p:50% 40%")
    if which in ("articles", "all"):
        yield "articles", card("blue", "You asked Google", "Zac Crush answers the questions people keep asking about fighting in Southeast Asia", "suit-smile", 108, "--p:44% 40%")
        for a in ARTICLES: yield f"article-{a['slug']}", card(a["tone"][2:], e(a["q"]), "Answered by Zac Crush", a["pic"], None, f"--p:{a.get('card') or IMAGES[a['pic']].get('pos', '50% 30%')}")
    if which in ("news", "all"):
        from news import NEWS
        from news_stories import STORIES
        for n in NEWS:
            if any(x["key"] == n["key"] for x in STORIES): yield f"news-{n['key']}", card("red", e(n["head"]), "Crush News Now", n["pic"], None, f"--p:{n.get('pos') or '50% 30%'}")
    if which in ("beyond", "all"):
        yield "beyond-the-fight", card("blue", "GMA Beyond The Fight", "13 episodes, hosted by Zac Crush", "on-set", 108, "--p:54% 40%")
        for x in EPS: yield f"beyond-the-fight-{x['n']:02d}", card("blue", e(names(x)), f"{BTF_SUB[x['n']]}<br>GMA Beyond The Fight, Ep. {x['n']}", "g-" + GUEST[x["n"]] if x["n"] in GUEST else {1: "e-01", 2: "host"}[x["n"]], None, "--p:50% 0" if x["n"] in GUEST else "--p:54% 50%" if x["n"] == 1 else "--p:78% 50%")
    if which in ("podcast", "all"):
        yield "vietnam-grappling-podcast", card("red", "Vietnam Grappling Podcast", "54 episodes, hosted by Zac Crush", "mic", 96, "--p:30% 50%")
        for k, x in enumerate(FULL): yield f"vietnam-grappling-podcast-{x['n']:02d}", card("red", e(x["short"]), f"{VGP_SUB[x['n']]}<br>Vietnam Grappling Podcast, Ep. {x['n']}", ("mic", "ringside")[k % 2], None, "--p:30% 50%" if k % 2 == 0 else "--p:50% 50%")
    if which in ("superfights", "all"):
        yield "saigon-superfights", card("viet", "Saigon<br>Superfights", f"{len(NUMBERED)} grappling events, created by Zac Crush", "mcring", 100, "--p:60% 50%")
        pics = {"i": ("saigon", "50% 20%"), "ii": ("mic", "30% 50%"), "iii": ("ringside", "50% 50%"), "iv": ("mcring", "60% 50%"), "v": ("ropes", "36% 50%"), "thursday-night": ("corner", "100% 50%"), "vietnam-grappling-invitational": ("hoian", "40% 50%")}
        for x in EVENTS:
            own = x.get("path"); pic, pos = pics[x["key"]]
            head = "Vietnam Grappling Invitational" if own else "Thursday Night Superfights" if x.get("side") else f"Saigon<br>Superfights<br>{x['num']}"
            yield og(x).split("/")[-1][:-4], card("mist" if own else "viet", head, f"{SSF_SUB[x['key']]}<br>{e(x['when']) if own or not x.get('side') else 'Early 2025'}", pic, 88 if own else 98, f"--p:{pos}")

async def main(which, only=""):
    page = ""
    async def serve(route):
        path = route.request.url.split("card.test", 1)[1]
        if path == "/": return await route.fulfill(body=page, content_type="text/html; charset=utf-8")
        f = ROOT / path.lstrip("/"); await route.fulfill(body=f.read_bytes(), content_type=mimetypes.guess_type(f.name)[0] or "font/woff2")
    async with async_playwright() as p:
        b = await p.chromium.launch(channel="chrome", args=["--no-sandbox"]); pg = await b.new_page(viewport={"width": 1200, "height": 630}); n = 0
        await pg.route("http://card.test/**", serve)
        for name, page in jobs(which):
            if only not in name: continue
            await pg.goto("http://card.test/"); await pg.evaluate("document.fonts.ready")
            over = await pg.evaluate("(() => { const t = document.querySelector('.t'), h = t.querySelector('h1'); return h.scrollWidth > t.clientWidth + 2 || t.scrollHeight > t.clientHeight + 2 })()")
            if over: print("too much text:", name)
            await pg.screenshot(path=str(ROOT / f"assets/og/{name}.jpg"), type="jpeg", quality=84); n += 1
        await b.close(); print("drew", n, "cards")
asyncio.run(main(sys.argv[1] if len(sys.argv) > 1 else "all", sys.argv[2] if len(sys.argv) > 2 else ""))
