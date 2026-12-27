"""Zac's four marks. He picked them himself (Dec 2026), and each has one job:

  helmet     the icon: him in the Hà Giang helmet, raised off the page, never on a tile
  signature  his name: header, video end cards
  stamp      places: "Zac Crush, purpose of visit: stories" in the footer, and one stamp per place he has lived or fought
  tape       people: names written in marker on fight tape

python3 _build/logo.py   rewrites the favicon, the app icons, assets/brand/*.svg|webp and the downloads in assets/logo.
Needs Pillow, Playwright and Chrome. The place stamps (assets/brand/stamp-*.webp) were traced once and aren't redrawn here.
The outlines live in data/brand.json. Signature: Rock Salt; tape: Permanent Marker (both Apache 2.0).
"""
import json, pathlib, re
D = json.loads((pathlib.Path(__file__).resolve().parent / "data/brand.json").read_text())
INK = "#0a1f3a"
I, B, S, W, P = '#0a1f3a','#1249c6','#8fb4ee','#ffffff','#d2142c'; SK, SK2, SK3, LN = '#f0b88d','#dba077','#c9835a','#8b5638'
def face(mic=True,small=False,strap=None):
    o=[]
    o.append(f'<path d="M58 170C60 204 88 226.500 120 226.500C152 226.500 180 204 182 170" fill="none" stroke="{strap or I}" stroke-width="8"/>')               # chin strap
    o.append(f'<path d="M54 104H186V172H54Z" fill="{LN}"/>')                                                                                    # lining
    o.append(f'<path d="M68 106H172V152C172 191 149 218 120 218C91 218 68 191 68 152Z" fill="{SK}"/>')                                           # face
    o.append(f'<path d="M68 152C68 191 91 218 120 218C149 218 172 191 172 152C169 168 162 176 152 172C141 167 131 170 120 170C109 170 99 167 88 172C78 176 71 168 68 152Z" fill="{SK2}"/>')   # stubble
    o.append(f'<path d="M30 140C23 62 64 18 120 18C176 18 217 62 210 140L204 180C201 194 183 193 181 179L178 122C160 104 80 104 62 122L59 179C57 193 39 194 36 180Z" fill="{B}"/>')           # shell
    o.append(f'<path d="M103 28C114 26.500 126 26.500 137 28L143 107C128 104.500 112 104.500 97 107Z" fill="{W}"/>')                      # stripe
    if not small: o.append(f'<path d="M52 92C57 66 70 49 86 41" fill="none" stroke="{S}" stroke-width="8" stroke-linecap="round"/>')
    o.append(f'<path d="M46 126C66 100 174 100 194 126" fill="none" stroke="{I}" stroke-width="13" stroke-linecap="round"/>')                      # rim
    o.append(f'<path d="M61 127H179V138H61Z" fill="{I}"/><path d="M69 126C84 122 104 123 115 127C118 129 118 133 117 138C115 153 107 161 93 161C79 161 72 152 70 139Z M171 126C156 122 136 123 125 127C122 129 122 133 123 138C125 153 133 161 147 161C161 161 168 152 170 139Z" fill="{I}"/>')
    o.append(f'<path d="M80 130H95L83 152C79 148 77 141 77 134Z M134 130H149L137 152C133 148 131 141 131 134Z" fill="{S}" opacity=".62"/>')
    if not small: o.append(f'<path d="M121 156C117 165 115 170 119 172.500C121 173.500 124 173.500 126 172.500" fill="none" stroke="{SK3}" stroke-width="4.500" stroke-linecap="round"/>')
    o.append(f'<path d="M90 181C107 188 135 188 153 178C152 199 139 209 122 209C104 209 93 199 90 181Z" fill="{I}"/><path d="M95 184.500C110 189.500 132 189 148 182.500L146 190.500C131 196 111 196 97 191.500Z" fill="{W}"/>')
    if not small: o.append('<path d="M107 204C113 199 130 199 136 203.500C131 207.500 127 209 122 209C116 209 111 207.500 107 204Z" fill="#e88592"/>')
    if mic: o.append(f'<g transform="translate(186 196) rotate(-32)"><path d="M-9 20H9L6 74H-6Z" fill="{I}"/><rect x="-13" y="14" width="26" height="12" rx="3" fill="{P}"/><circle r="21" fill="{I}"/><path d="M-19 -7H19M-19 7H19M-7 -19V19M7 -19V19" stroke="{S}" stroke-width="2.600" opacity=".7"/></g>')
    return ''.join(o)

# The raised helmet (Zac, Dec 27, 2026: "fix the white background behind the helmet everywhere", "elevated off the page"). Lit from the top left, a thin light edge all the way round so it
# stands off blue, red, ink and photos, and a soft shadow under it. It never gets a tile, square or circle behind it. The flat face() above stays for one-ink uses.
SHELL = "M30 140C23 62 64 18 120 18C176 18 217 62 210 140L204 180C201 194 183 193 181 179L178 122C160 104 80 104 62 122L59 179C57 193 39 194 36 180Z"
JAW = "M68 106H172V152C172 191 149 218 120 218C91 218 68 191 68 152Z"
STRAP = "M58 170C60 204 88 226.500 120 226.500C152 226.500 180 204 182 170"
def defs(shadow=True):
    g = lambda i, a, *st: f'<linearGradient id="{i}" {a}>' + "".join(f'<stop offset="{o}" stop-color="{c}"/>' for o, c in st) + "</linearGradient>"
    o = '<radialGradient id="sh" cx="80" cy="44" r="176" gradientUnits="userSpaceOnUse"><stop offset="0" stop-color="#7ba6ff"/><stop offset=".26" stop-color="#2f6bf0"/><stop offset=".58" stop-color="#1249c6"/><stop offset="1" stop-color="#08236f"/></radialGradient>'
    o += g("st", 'x1="0" y1="0" x2="0" y2="1"', (0, "#fff"), (.55, "#f3f7ff"), (1, "#b4c5e4")) + g("sk", 'x1="0" y1="0" x2="1" y2="1"', (0, "#ffd0a6"), (.5, "#f0b88d"), (1, "#c98660"))
    o += g("sb", 'x1="0" y1="0" x2="0" y2="1"', (0, "#d99f76"), (1, "#a96c48")) + g("gl", 'x1="0" y1="0" x2="0" y2="1"', (0, "#1d3f6d"), (.5, "#0a1f3a"), (1, "#050f1e")) + g("rf", 'x1="0" y1="0" x2="1" y2="1"', (0, "#d6e6ff"), (1, "#5b8fe8"))
    o += g("hi", 'x1="0" y1="0" x2="1" y2="1"', (0, "#fff"), (1, "#8fb4ee"))
    if shadow: o += '<filter id="up" x="-20%" y="-15%" width="140%" height="145%"><feDropShadow dx="0" dy="7" stdDeviation="6.500" flood-color="#04102a" flood-opacity=".42"/></filter>'
    return f"<defs>{o}</defs>"
def raised(small=False, shadow=True, edge="#eaf1ff"):
    e = 9 if small else 6.5                                                                                                                     # twice the edge you see
    o = [f'<g fill="{edge}" stroke="{edge}" stroke-width="{e}" stroke-linejoin="round"{' filter="url(#up)"' if shadow else ""}><path d="{SHELL}"/><path d="{JAW}"/><path d="{STRAP}" fill="none" stroke-width="{8 + e}" stroke-linecap="round"/></g>']
    o.append(f'<path d="{STRAP}Z" fill="#4a2a18"/><path d="{STRAP}" fill="none" stroke="#16386a" stroke-width="9"/><path d="M56 104H184V172H56Z" fill="#5f3822"/><path d="{JAW}" fill="url(#sk)"/>')
    o.append('<path d="M68 152C68 191 91 218 120 218C149 218 172 191 172 152C169 168 162 176 152 172C141 167 131 170 120 170C109 170 99 167 88 172C78 176 71 168 68 152Z" fill="url(#sb)"/>')
    o.append('<path d="M68 112H172V134C150 121 90 121 68 134Z" fill="#3a1f10" opacity=".34"/>')                                                 # the shade the helmet throws on the brow
    o.append(f'<path d="{SHELL}" fill="url(#sh)"/>')
    o.append('<path d="M210 140L204 180C201 194 183 193 181 179L178 122C184 128 190 132 197 133C203 112 199 78 184 54C204 74 213 104 210 140Z" fill="#041650" opacity=".38"/>')   # the side away from the light
    o.append('<path d="M103 28C114 26.500 126 26.500 137 28L143 107C128 104.500 112 104.500 97 107Z" fill="url(#st)"/>')
    if not small: o.append('<path d="M46 98C49 68 66 46 90 36C78 52 70 70 67 92C60 91 52 93 46 98Z" fill="url(#hi)" opacity=".72"/><path d="M152 34C166 40 178 50 186 62" fill="none" stroke="#a9c6ff" stroke-width="5" stroke-linecap="round" opacity=".6"/>')
    o.append('<path d="M46 126C66 100 174 100 194 126" fill="none" stroke="#0a1f3a" stroke-width="13" stroke-linecap="round"/>')
    if not small: o.append('<path d="M50 121C70 98 168 97 189 120" fill="none" stroke="#6f97dd" stroke-width="2.600" stroke-linecap="round" opacity=".75"/>')
    o.append('<path d="M61 127H179V138H61Z" fill="url(#gl)"/><path d="M69 126C84 122 104 123 115 127C118 129 118 133 117 138C115 153 107 161 93 161C79 161 72 152 70 139Z M171 126C156 122 136 123 125 127C122 129 122 133 123 138C125 153 133 161 147 161C161 161 168 152 170 139Z" fill="url(#gl)"/>')
    o.append('<path d="M80 130H95L83 152C79 148 77 141 77 134Z M134 130H149L137 152C133 148 131 141 131 134Z" fill="url(#rf)" opacity=".85"/>')
    if not small: o.append(f'<path d="M121 156C117 165 115 170 119 172.500C121 173.500 124 173.500 126 172.500" fill="none" stroke="{SK3}" stroke-width="4.500" stroke-linecap="round"/>')
    o.append(f'<path d="M90 181C107 188 135 188 153 178C152 199 139 209 122 209C104 209 93 199 90 181Z" fill="#3b0d14"/><path d="M95 184.500C110 189.500 132 189 148 182.500L146 190.500C131 196 111 196 97 191.500Z" fill="{W}"/>')
    if not small: o.append('<path d="M107 204C113 199 130 199 136 203.500C131 207.500 127 209 122 209C116 209 111 207.500 107 204Z" fill="#e88592"/>')
    return defs(shadow) + "".join(o)

def doc(w, h, body, title="Zac Crush", x=0, y=0): return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{x} {y} {w} {h}"><title>{title}</title>{body}</svg>'
def signature(ink=B):
    w, h, d = D["signature"]; return doc(w, h, f'<path d="{d}" fill="{ink}" stroke="{ink}" stroke-width="2.4" stroke-linejoin="round"/>')
def stamp(ink=B):
    w, h, d = D["stamp"]; return doc(w, h, f'<path d="{d}" fill="{ink}"/>')
def tape():
    d, x = D["tape"]; e = lambda a, y0, y1, s: " ".join(f"L{a + s * (4 if i % 2 else -4):.0f} {y0 + (y1 - y0) * i / 12:.1f}" for i in range(13))
    ribs = "".join(f"M30 {y}H{x + 46:.0f}" for y in range(70, 190, 8))
    return doc(round(x + 76), 186, f'<g transform="rotate(-4 330 130)"><path d="M30 62 {e(x + 48, 62, 190, 1)} {e(30, 190, 62, -1)}Z" fill="#fff"/><path d="{ribs}" stroke="#dbe3ea" stroke-width="1.6"/><path d="{d}" fill="{I}"/></g>', x=0, y=34)
def icon(small=False, ground=False, k=.94):
    """The icon, square and see-through. ground=True only where a phone insists on a filled square (iPhone and Android home screens): ink, edge to edge, never white."""
    g = f'<radialGradient id="gd" cx=".5" cy=".38" r=".8"><stop offset="0" stop-color="#1d4a86"/><stop offset="1" stop-color="{INK}"/></radialGradient><rect width="240" height="240" fill="url(#gd)"/>' if ground else ""
    return doc(240, 240, f'{g}<g transform="translate(120 {117 if not small else 120}) scale({k}) translate(-120 -122)">{raised(small, not small)}</g>')
def lockup(ink=B):
    w, h, d = D["signature"]; k = 1.55
    return doc(round(238 + w * k), 252, f'{raised()}<g transform="translate(236 {120 - h * k / 2:.0f}) scale({k})"><path d="{d}" fill="{ink}" stroke="{ink}" stroke-width="2.4" stroke-linejoin="round"/></g>')

if __name__ == "__main__":
    import io
    from PIL import Image
    from playwright.sync_api import sync_playwright          # Chrome draws the shadow; cairosvg can't
    root = pathlib.Path(__file__).resolve().parent.parent; brand, logo = root / "assets/brand", root / "assets/logo"; brand.mkdir(exist_ok=True); logo.mkdir(exist_ok=True)
    with sync_playwright() as p:
        b = p.chromium.launch(channel="chrome", args=["--no-sandbox"])
        def png(svg, w, h=None):
            h = h or w; g = b.new_page(viewport={"width": w, "height": h}); g.set_content(f'<style>*{{margin:0}}svg{{display:block;width:{w}px;height:{h}px}}</style>{svg}')
            x = Image.open(io.BytesIO(g.screenshot(omit_background=True))).convert("RGBA"); g.close(); return x
        # Tab and search icons: see-through. Pages link to the zac-crush-raised-* files (nav.py); every older name gets the same picture, for links already out there.
        for n in ("zac-crush-raised.svg", "zac-crush-helmet.svg", "favicon.svg"): (root / n).write_text(icon(small=True, k=1.03) + "\n")
        for n in (192, 512):
            for x in ("zac-crush-raised", "zac-crush-helmet", "icon"): png(icon(), n).save(root / f"{x}-{n}.png", optimize=True)
        png(icon(ground=True, k=.66), 512).convert("RGB").save(root / "zac-crush-raised-maskable-512.png", optimize=True)        # Android cuts this one to its own shape
        for x in ("zac-crush-raised-180", "zac-crush-helmet-180", "apple-touch-icon"): png(icon(ground=True, k=.8), 180).convert("RGB").save(root / f"{x}.png", optimize=True)   # iPhones paint a see-through icon black
        png(icon(True, k=1.03), 48).save(root / "favicon.ico", sizes=[(48, 48), (32, 32), (16, 16)], append_images=[png(icon(True, k=1.03), 32), png(icon(True, k=1.03), 16)])
        [(brand / n).write_text(doc(208, 240, raised(), x=16, y=8) + "\n") for n in ("helmet-raised.svg", "helmet.svg")]; (brand / "signature.svg").write_text(re.sub(r"(\d+)\.(\d)(?=[ A-Z\"])", lambda m: str(round(float(m[0]))), signature()) + "\n")
        files = {"zac-crush-logo": lockup(), "zac-crush-logo-white": lockup(W), "zac-crush-helmet": doc(224, 256, raised(), x=8, y=4), "zac-crush-icon": icon(), "zac-crush-signature": signature(), "zac-crush-signature-white": signature(W), "zac-crush-stamp": stamp(), "zac-crush-stamp-white": stamp(W), "zac-crush-tape": tape()}
        for n, x in files.items():
            _, _, w, h = map(float, re.search(r'viewBox="([^"]+)"', x)[1].split()); (logo / f"{n}.svg").write_text(x + "\n"); png(x, 1200, round(1200 * h / w)).save(logo / f"{n}.png", optimize=True)
        b.close()
    print("logo files written")
