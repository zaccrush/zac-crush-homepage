"""Draws the codes on /pay/ from the links in data/pay_ways.py, in the site's ink. Run by hand after a link changes: python3 _build/paycodes.py (needs `pip install segno`)."""
import pathlib, sys
import segno
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent / "data"))
from pay_ways import LIVE
OUT = pathlib.Path(__file__).resolve().parent.parent / "assets/img"
for m in LIVE:
    if m["link"]:
        segno.make(m["link"], error="m").save(str(OUT / f"pay-{m['key']}.svg"), border=2, dark="#0a1f3a", light="#fff", xmldecl=False, svgns=True, nl=False)
        print("drew", f"pay-{m['key']}.svg")
