#!/usr/bin/env python3
"""Draws the one-page sponsor PDF in English and Vietnamese: assets/pdf/zac-crush-sponsor.pdf and zac-crush-tai-tro.pdf. Run by hand when a price, a package or a count changes; needs Playwright and Chrome:

    python3 _build/onepage.py

It's for a manager who has to show somebody else (Zac asked for the sponsor page to be fixed, Dec 26, 2026). One A4 page each, and it stops if the words don't fit.
Every word and price comes from data/sponsor_text.py and data/prices.py, except the few lines in MORE below.
"""
import pathlib, sys
sys.dont_write_bytecode = True
from playwright.sync_api import sync_playwright
from shell import DATA, HERE, IMAGES, ROOT, e_
sys.path.insert(0, str(DATA))
from offers import P, do, dong, usd, vnd
from sponsor_text import EN, VI

MORE = dict(
    en=dict(h="Put your name on the fights.", who="Zac Crush is a combat sports broadcaster and host in Southeast Asia. He started Saigon Superfights, and he runs Da Lat Superfights.",
            ev="Da Lat Superfights", when=f"Saturday, February 20, 2027, Jiu-Jitsu Ocean Club, Tân Hà Lâm Hà, Lâm Đồng. Logos by {P.LOGO_BY}.", year="All year, or one show", first="If a spot is already sold when you sign, that deal runs to its end first.", mo="a month", show="A show", cat="The only brand of your kind. Your name on every video on Zac’s own channels, your logo at every event, a video made with you every month, and a monthly report.", pre="Everything a category partner gets, plus “Zac Crush, presented by your brand”, the whole-event spot at every event he runs, a sponsored episode every month and a day of hosting.", ep="An interview, a podcast episode or a short film with one sponsor: said at the start, shown on screen, linked under the video.",
            per="an episode", talk="Talk to Zac", rep=f"A report within {P.REPORT_DAYS} days of every event.", at="zaccrush.com/sponsor", scan="Scan with Zalo", made="Prices as of December 26, 2026"),
    vi=dict(h="Đưa tên bạn lên sàn đấu.", who="Zac Crush là bình luận viên và người dẫn chương trình võ thuật ở Đông Nam Á. Zac sáng lập Saigon Superfights và tổ chức Da Lat Superfights.",
            ev="Da Lat Superfights", when="Thứ Bảy, 20/2/2027, Jiu-Jitsu Ocean Club, Tân Hà Lâm Hà, Lâm Đồng. Gửi logo trước ngày 25/1/2027.", year="Cả năm, hoặc một tập", first="Nếu một vị trí đã có người mua khi bạn ký, hợp đồng đó sẽ chạy hết hạn trước.", mo="một tháng", show="Một chương trình", cat="Thương hiệu duy nhất trong ngành của bạn. Tên bạn trong mọi video trên các kênh riêng của Zac, logo tại mọi sự kiện, mỗi tháng một video làm cùng bạn và một báo cáo.", pre="Mọi quyền lợi của đối tác ngành hàng, thêm “Zac Crush, đồng hành cùng bạn”, vị trí nhà tài trợ chính tại mọi sự kiện, mỗi tháng một tập chương trình và một ngày Zac dẫn chương trình.", ep="Một buổi phỏng vấn, tập podcast hoặc phim ngắn với một nhà tài trợ: đọc ở đầu tập, hiện trên màn hình, đường link dưới video.",
            per="một tập", talk="Liên hệ Zac", rep=f"Báo cáo trong vòng {P.REPORT_DAYS} ngày sau mỗi sự kiện.", at="zaccrush.com/tai-tro", scan="Quét bằng Zalo", made="Giá tính đến ngày 26/12/2026"))
CSS = """@page{size:A4;margin:0}@font-face{font-family:A;src:url(FONTS/archivo.woff2);font-weight:100 900;font-stretch:62% 125%;unicode-range:U+0-2FF,U+2000-20FF}@font-face{font-family:A;src:url(FONTS/archivo-vi.woff2);font-weight:100 900;font-stretch:62% 125%;unicode-range:U+102-103,U+110-111,U+128-129,U+168-169,U+1A0-1A1,U+1AF-1B0,U+300-301,U+303-304,U+308-309,U+323,U+329,U+1EA0-1EF9,U+20AB}
*{box-sizing:border-box;margin:0;padding:0}html{-webkit-print-color-adjust:exact;print-color-adjust:exact}body{width:210mm;height:297mm;display:flex;flex-direction:column;font:400 10.2pt/1.32 A,sans-serif;color:#0a1f3a;background:#fff}
header{display:grid;grid-template-columns:104mm 1fr;height:58mm;background:#1249c6;color:#fff}header>div{align-self:center;padding:0 6mm 0 12mm}header img{width:100%;height:58mm;object-fit:cover;object-position:50% 14%}h1{font-weight:900;font-stretch:92%;font-size:HHpt;line-height:HL;letter-spacing:-.03em;text-wrap:balance}header p{margin-top:3mm;font-size:10.5pt;font-weight:500}
main{flex:1;padding:4.5mm 12mm 0;display:flex;flex-direction:column;justify-content:space-between}ul{list-style:none}
.k{display:grid;grid-template-columns:repeat(4,1fr);gap:5mm}.k b{display:block;font-weight:900;font-size:17pt;line-height:1.05;letter-spacing:-.03em}.k li{border-top:1.6pt solid;padding-top:2mm}.k span{font-size:10pt}
.b{font-size:10pt}.b b{font-weight:800}
h2{font-weight:900;font-size:17pt;line-height:1.05;letter-spacing:-.025em}h2+p{margin-top:1mm}
.p{display:grid;gap:4mm;margin-top:2.4mm}.p3{grid-template-columns:4fr 4.2fr 6fr}.p2{grid-template-columns:repeat(3,1fr)}.p2 p:last-child{font-size:10pt;line-height:1.27}
.p>li{background:#f1f4f8;padding:3mm 3.6mm}.p>li.on{background:#0a1f3a;color:#fff}h3{font-weight:900;font-size:12.5pt;line-height:1.1}.p2 h3{font-size:12pt;letter-spacing:-.02em;white-space:nowrap}.c{margin:1mm 0 1.6mm;font-weight:700;font-size:10pt;line-height:1.2}.c b{display:block;font-weight:900;font-size:17pt;line-height:1.1;letter-spacing:-.03em}.p li li{padding:.45mm 0 .45mm 3.4mm;position:relative;font-size:10pt;line-height:1.25}.p li li:before{content:"";position:absolute;left:0;top:1.8mm;width:1.5mm;height:1.5mm;background:#d2142c}
footer{margin-top:4mm;height:29mm;background:#d2142c;color:#fff;padding:0 12mm;display:flex;align-items:center;justify-content:space-between;gap:8mm}footer h2{font-size:21pt}footer dl{display:grid;grid-template-columns:auto auto;gap:.6mm 4mm;font-size:11pt}dt{font-weight:500}dd{font-weight:800;white-space:nowrap}footer figure{display:flex;align-items:center;gap:3mm;font-weight:700}footer img{width:25mm;height:25mm;display:block}footer figcaption{width:16mm}.m{font-size:10pt;margin-top:1.5mm;white-space:nowrap}"""
def photo(n, name):
    from PIL import Image
    im = Image.open(ROOT / f"assets/img/z/{n}-{IMAGES[n]['widths'][-1]}.webp").convert("RGB"); im.thumbnail((1500, 1500)); f = pathlib.Path(f"/tmp/onepage-{name}.jpg"); im.save(f, quality=84); return f.as_uri()      # a small photo, so the PDF is easy to send
def page(lang, T):
    M = MORE[lang]; vi = lang == "vi"; you = "doanh nghiệp của bạn" if vi else "your brand"; name = T["h1"][1]
    big = (lambda p: dong(p[-1])) if vi else (lambda p: usd(p[-2])); other = (lambda p: do(p[-2])) if vi else (lambda p: vnd(p[-1]))
    def line(x):
        for a, b in () if vi else (("I say", "Zac says"), ("from me", "from Zac"), ("with me", "with Zac"), ("when I", "when he"), ("my own", "his own")): x = x.replace(a, b)      # a boss reads this without the page around it, so it names him
        return e_(x.replace("{you}", you).replace("{name}", name))
    def cost(p, per=""): return f'<p class="c"><b>{big(p)}</b> {T["orr"]} {other(p)}{" " + per if per else ""}</p>'
    def item(h, p, gets, on="", per=""): return f'<li class="{on}"><h3>{e_(h)}</h3>{cost(p, per)}' + (f"<p>{e_(gets)}</p>" if isinstance(gets, str) else f'<ul>{"".join(f"<li>{line(x)}</li>" for x in gets)}</ul>') + "</li>"
    packs = "".join(item(T["packs"][p[0]][0], p, T["packs"][p[0]][2], "on" if p[0] == "title" else "") for p in P.PACKAGES)
    year = "".join(item(T["tiers"][p[0]][0], p, M["pre" if p[0] == "presenting" else "cat"], "on" if p[0] == "presenting" else "", M["mo"]) for p in P.YEAR) + item(M["show"], P.FROM["show"], M["ep"], "", M["per"])
    css = CSS.replace("FONTS", (ROOT / "assets/fonts").as_uri()).replace("58mm", "45mm" if vi else "58mm").replace("HH", "26" if vi else "33").replace("HL", "1.1" if vi else ".95")
    return f'''<!doctype html><html lang="{lang}"><meta charset="utf-8"><title>{e_(T["title"])}</title><style>{css}</style><body>
<header><div><h1>{M["h"]}</h1><p>{M["who"]}</p></div><img src="{photo("ssf2-banners", name="band")}" alt="{e_(T["band"])}"></header>
<main><ul class="k">{"".join(f"<li><b>{a}</b><span>{b}</span></li>" for a, b in T["kpis"])}</ul>
<div class="b"><h2>{T["proof_h"]}</h2>{"".join(f"<p><b>{a}.</b> {b}</p>" for a, b in T["proof"])}</div>
<div><h2>{M["ev"]}</h2><p>{M["when"]}</p><ul class="p p3">{packs}</ul></div>
<div><h2>{M["year"]}</h2><p>{M["first"]}</p><ul class="p p2">{year}</ul></div></main>
<footer><div><h2>{M["talk"]}</h2><p class="m">{M["rep"]}<br>{M["made"]}</p></div><dl><dt>Web</dt><dd>{M["at"]}</dd><dt>WhatsApp</dt><dd>+1 540 618 0904</dd><dt>Zalo</dt><dd>+84 938 964 170</dd></dl><figure><img src="{(ROOT / "assets/img/zalo-zac.svg").as_uri()}" alt=""><figcaption>{M["scan"]}</figcaption></figure></footer></body></html>'''

if __name__ == "__main__":
    out = ROOT / "assets/pdf"; out.mkdir(exist_ok=True)
    with sync_playwright() as p:
        b = p.chromium.launch(channel="chrome"); g = b.new_page(viewport=dict(width=794, height=1123))
        for lang, T, name in (("en", EN, "zac-crush-sponsor"), ("vi", VI, "zac-crush-tai-tro")):
            f = pathlib.Path(f"/tmp/{name}.html"); f.write_text(page(lang, T)); g.goto(f.as_uri()); g.evaluate("document.fonts.ready")
            over = g.evaluate("document.body.scrollHeight - document.body.clientHeight + Math.max(0, document.querySelector('main').scrollHeight - document.querySelector('main').clientHeight)")
            print(name, "over by", over); g.pdf(path=str(out / f"{name}.pdf"), prefer_css_page_size=True, print_background=True, tagged=True)
            assert over <= 1, f"{name}: the words don't fit on one page"
        b.close()
