"""Zac's four marks. He picked them himself (Dec 2026), and each has one job:

  helmet     the icon: him in the Hà Giang helmet, with the mic when there's room
  signature  his name: header, video end cards
  stamp      places: "Zac Crush, purpose of visit: stories" in the footer, and one stamp per place he has lived or fought
  tape       people: names written in marker on fight tape

python3 _build/logo.py   rewrites the favicon, the app icons, assets/brand/*.svg|webp and the downloads in assets/logo.
Needs Pillow and cairosvg. The place stamps (assets/brand/stamp-*.webp) were traced once and aren't redrawn here.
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

def doc(w, h, body, title="Zac Crush", x=0, y=0): return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{x} {y} {w} {h}"><title>{title}</title>{body}</svg>'
def signature(ink=B):
    w, h, d = D["signature"]; return doc(w, h, f'<path d="{d}" fill="{ink}" stroke="{ink}" stroke-width="2.4" stroke-linejoin="round"/>')
def stamp(ink=B):
    w, h, d = D["stamp"]; return doc(w, h, f'<path d="{d}" fill="{ink}"/>')
def tape():
    d, x = D["tape"]; e = lambda a, y0, y1, s: " ".join(f"L{a + s * (4 if i % 2 else -4):.0f} {y0 + (y1 - y0) * i / 12:.1f}" for i in range(13))
    ribs = "".join(f"M30 {y}H{x + 46:.0f}" for y in range(70, 190, 8))
    return doc(round(x + 76), 186, f'<g transform="rotate(-4 330 130)"><path d="M30 62 {e(x + 48, 62, 190, 1)} {e(30, 190, 62, -1)}Z" fill="#fff"/><path d="{ribs}" stroke="#dbe3ea" stroke-width="1.6"/><path d="{d}" fill="{I}"/></g>', x=0, y=34)
def icon(bg="#f1f4f8", small=False): return doc(240, 240, f'<rect width="240" height="240" fill="{bg}"/><g transform="translate(120 124) scale(.96) translate(-120 -122)">{face(False, small)}</g>')
def lockup(ink=B):
    w, h, d = D["signature"]; k = 1.55
    return doc(round(238 + w * k), 240, f'{face(False, strap=W if ink == W else None)}<g transform="translate(236 {120 - h * k / 2:.0f}) scale({k})"><path d="{d}" fill="{ink}" stroke="{ink}" stroke-width="2.4" stroke-linejoin="round"/></g>')

if __name__ == "__main__":
    import io, cairosvg
    from PIL import Image
    root = pathlib.Path(__file__).resolve().parent.parent; brand, logo = root / "assets/brand", root / "assets/logo"; brand.mkdir(exist_ok=True); logo.mkdir(exist_ok=True)
    for n in ("favicon.svg", "zac-crush-helmet.svg"): (root / n).write_text(icon(small=True) + "\n")   # pages link to the zac-crush-* files (nav.py); the old names stay for old links
    png = lambda n, small=False: Image.open(io.BytesIO(cairosvg.svg2png(icon(small=small).encode(), output_width=n, output_height=n))).convert("RGB")
    for n, names in {180: ("apple-touch-icon", "zac-crush-helmet-180"), 192: ("icon-192", "zac-crush-helmet-192"), 512: ("icon-512", "zac-crush-helmet-512")}.items():
        for x in names: png(n).save(root / f"{x}.png")
    png(48, True).save(root / "favicon.ico", sizes=[(48, 48), (32, 32), (16, 16)], append_images=[png(32, True), png(16, True)])
    (brand / "helmet.svg").write_text(doc(196, 224, face(False, True), x=22, y=12) + "\n"); (brand / "signature.svg").write_text(re.sub(r"(\d+)\.(\d)(?=[ A-Z\"])", lambda m: str(round(float(m[0]))), signature()) + "\n")
    files = {"zac-crush-logo": lockup(), "zac-crush-logo-white": lockup(W), "zac-crush-helmet": doc(250, 276, face(), y=2), "zac-crush-icon": icon(), "zac-crush-signature": signature(), "zac-crush-signature-white": signature(W), "zac-crush-stamp": stamp(), "zac-crush-stamp-white": stamp(W), "zac-crush-tape": tape()}
    for n, x in files.items(): (logo / f"{n}.svg").write_text(x + "\n"); cairosvg.svg2png(x.encode(), write_to=str(logo / f"{n}.png"), output_width=1200)
    print("logo files written")
