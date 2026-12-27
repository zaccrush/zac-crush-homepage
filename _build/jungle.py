"""The saved list of newest videos on /the-jungle-grind/ (between <!--latest--> and <!--/latest-->), from data/jungle.json.

The page swaps it for the live list from /api/jungle-grind (netlify/functions/jungle-grind.mjs), so this is what search engines
and anyone without the live list see. Refresh data/jungle.json now and then.
"""
import datetime, json, re
from shell import DATA, PLAY, ROOT, e_

def local(d):
    x = datetime.datetime.fromisoformat(d).astimezone(datetime.timezone(datetime.timedelta(hours=7))); return x.date().isoformat(), f"{x:%b} {x.day}"
def item(v):
    iso, short = local(v["date"]); w = v.get("wide"); t = e_(v["title"])
    img = f"https://i.ytimg.com/vi/{v['id']}/{'maxresdefault' if w else 'oar2'}.jpg"
    return (f'''            <li><button type="button" data-id="{v['id']}"{' data-wide' if w else ' data-tall'}><span class="pic"><img src="{img}" alt="" width="{1280 if w else 1080}" height="{720 if w else 1920}" loading="lazy" decoding="async">{PLAY}</span>'''
            f'''<b>{t}</b><time datetime="{iso}">{short}</time></button></li>''')
p = ROOT / "the-jungle-grind/index.html"; s = p.read_text()
items = "\n".join(item(v) for v in json.loads((DATA / "jungle.json").read_text()))
new = re.sub(r"<!--latest-->.*?<!--/latest-->", lambda m: "<!--latest-->\n" + items + "\n            <!--/latest-->", s, count=1, flags=re.S)
if new != s: p.write_text(new)
print("jungle grind: saved list of newest videos built")
