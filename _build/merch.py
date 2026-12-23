"""Draws the shop's product pictures: each design on a shirt, front and back, in Zac's five colours.

    python3 _build/merch.py            # writes assets/shop/<key>.webp (1600 wide) and <key>-800.webp
    python3 _build/merch.py print DIR  # also writes print files (front/back artwork, 4500 px) to DIR, outside the repo

Needs Pillow, cairosvg and the brand fonts installed on the machine (Archivo, Permanent Marker), like cards.py.
The designs themselves (which mark goes where) are in DESIGNS below; the page text and prices are in shop.py.
Marks: helmet = icon, signature = his name, stamp = places, fight tape = people's names (here, his own). No black, gold or orange.
"""
import base64, io, json, pathlib, sys
sys.dont_write_bytecode = True
from logo import face, D

ROOT = pathlib.Path(__file__).resolve().parents[1]
OUT = ROOT / "assets/shop"
WHITE, MIST, INK, BLUE, RED = "#ffffff", "#f1f4f8", "#0a1f3a", "#1249c6", "#d2142c"
SEAM = "#c7d1de"

def stamp(name, ink):
    """A place stamp from assets/brand, tinted to one colour, as a data address cairosvg can read."""
    from PIL import Image
    im = Image.open(ROOT / f"assets/brand/stamp-{name}.webp").convert("RGBA")
    r, g, b = (int(ink[i:i + 2], 16) for i in (1, 3, 5))
    solid = Image.new("RGBA", im.size, (r, g, b, 255)); solid.putalpha(im.getchannel("A"))
    buf = io.BytesIO(); solid.save(buf, "PNG")
    return "data:image/png;base64," + base64.b64encode(buf.getvalue()).decode(), im.size

def img(name, ink, x, y, w, rot=0):
    href, (iw, ih) = stamp(name, ink); h = w * ih / iw
    return f'<image href="{href}" x="{x - w / 2:.1f}" y="{y - h / 2:.1f}" width="{w:.1f}" height="{h:.1f}" transform="rotate({rot} {x} {y})"/>'

def sig(ink, cx, cy, w):
    sw, sh, d = D["signature"]; k = w / sw
    return f'<g transform="translate({cx - w / 2:.1f} {cy - sh * k / 2:.1f}) scale({k:.4f})"><path d="{d}" fill="{ink}" stroke="{ink}" stroke-width="2.4" stroke-linejoin="round"/></g>'

def tape(cx, cy, w, rot=-4, ground=WHITE, ink=INK):
    """Fight tape with ZAC CRUSH in marker. White tape with ink words, or blue tape with white words."""
    d, x = D["tape"]; k = w / (x + 76)
    e = lambda a, y0, y1, s: " ".join(f"L{a + s * (4 if i % 2 else -4):.0f} {y0 + (y1 - y0) * i / 12:.1f}" for i in range(13))
    rib = "#dbe3ea" if ground == WHITE else "#2a5fd6"
    ribs = "".join(f"M30 {y}H{x + 46:.0f}" for y in range(70, 190, 8))
    body = f'<path d="M30 62 {e(x + 48, 62, 190, 1)} {e(30, 190, 62, -1)}Z" fill="{ground}"/><path d="{ribs}" stroke="{rib}" stroke-width="1.6"/><path d="{d}" fill="{ink}"/>'
    return f'<g transform="translate({cx:.1f} {cy:.1f}) rotate({rot}) scale({k:.4f}) translate({-(x + 76) / 2:.1f} -126)">{body}</g>'

def helmet(cx, cy, w, mic=False):
    k = w / 196
    return f'<g transform="translate({cx - w / 2:.1f} {cy - 224 * k / 2:.1f}) scale({k:.4f}) translate(-22 -12)">{face(mic, not mic)}</g>'

def text(s, x, y, size, fill, family="ArchivoBlackCond", anchor="middle", ls=0):
    return f'<text x="{x}" y="{y}" font-family="{family}" font-size="{size}" fill="{fill}" text-anchor="{anchor}" letter-spacing="{ls}">{s}</text>'

# Garment outlines in a 700 x 800 box. Front necklines dip lower than the back.
def tee(front):
    n = 128 if front else 86
    return f"M252 58 C292 {n} 408 {n} 448 58 L566 96 L684 236 L604 300 L560 254 L560 770 L140 770 L140 254 L96 300 L16 236 L134 96 Z"
def rash(front, long=True):
    n = 92 if front else 80
    arm = "L548 102 L652 574 L590 596 L514 270" if long else "L548 102 L622 300 L552 324 L514 262"
    arm2 = "L186 270 L110 596 L48 574 L152 102" if long else "L186 262 L148 324 L78 300 L152 102"
    return f"M272 64 C306 {n} 394 {n} 428 64 {arm} L520 770 L180 770 {arm2} Z"
def collar(kind, front, fill):
    if kind == "tee":
        n = 128 if front else 86
        return f'<path d="M252 58 C292 {n} 408 {n} 448 58 L436 54 C400 {n - 14} 300 {n - 14} 264 54 Z" fill="{fill}"/>'
    n = 92 if front else 80
    return f'<path d="M272 64 C306 {n} 394 {n} 428 64 L420 46 C392 {n - 30} 308 {n - 30} 280 46 Z" fill="{fill}"/>'

def garment(kind, front, body, sleeves, trim, art, long=True):
    path = tee(front) if kind == "tee" else rash(front, long)
    cid = f"c{kind}{int(front)}{int(long)}"
    if kind == "tee":
        sl = "M134 96 L16 236 L96 300 L150 246 L172 120 Z M566 96 L684 236 L604 300 L550 246 L528 120 Z"
        seams = "M150 248 L140 128 M550 248 L560 128"
    else:
        sl = ("M152 102 L48 574 L110 596 L196 262 L196 150 Z M548 102 L652 574 L590 596 L504 262 L504 150 Z" if long else
              "M152 102 L78 300 L148 324 L196 252 L196 150 Z M548 102 L622 300 L552 324 L504 252 L504 150 Z")
        seams = "M196 262 L196 150 M504 262 L504 150 M190 300 L186 760 M510 300 L514 760"
    cuffs = ""
    if trim and kind != "tee":
        cuffs = (f'<path d="M48 574 L110 596 L104 620 L42 598 Z M652 574 L590 596 L596 620 L658 598 Z" fill="{trim}"/>' if long else
                 f'<path d="M78 300 L148 324 L140 344 L70 320 Z M622 300 L552 324 L560 344 L630 320 Z" fill="{trim}"/>')
        cuffs = cuffs.replace("<path", f'<path clip-path="none"')
    shade = '<linearGradient id="sh" x1="0" x2="1"><stop offset="0" stop-color="#000" stop-opacity=".10"/><stop offset=".18" stop-color="#000" stop-opacity="0"/><stop offset=".82" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity=".10"/></linearGradient>'
    return (f'<defs>{shade}<clipPath id="{cid}"><path d="{path}"/></clipPath></defs>'
            f'<path d="{path}" fill="{body}"/>'
            f'<g clip-path="url(#{cid})"><path d="{sl}" fill="{sleeves}"/>{art}<path d="{seams}" stroke="#000" stroke-opacity=".10" stroke-width="2" fill="none"/><rect width="700" height="800" fill="url(#sh)"/></g>'
            f'{cuffs}{collar(kind, front, trim or sleeves)}'
            f'<path d="{path}" fill="none" stroke="{INK}" stroke-opacity=".18" stroke-width="2"/>')

# Each design: shirt kind, colours, what goes on the front and back.
PLACES = ["saigon", "phnom-penh", "banlung", "ha-giang", "hoi-an", "malaysia", "thailand", "myanmar", "indonesia"]
def passport(ink, x0=350, y0=360, w=420, cols=3):
    cw = w / cols; out = []
    for i, p in enumerate(PLACES):
        r, c = divmod(i, cols)
        out.append(img(p, ink, x0 - w / 2 + cw * (c + .5), y0 + r * cw * .78, cw * .82, (-7, 5, -3, 8, -5, 3, 6, -8, 4)[i]))
    return "".join(out)

DESIGNS = {
    "passport-rashguard": dict(kind="rash", long=True, body=INK, sleeves=BLUE, trim=RED,
        front=helmet(258, 196, 70) + img("stories", WHITE, 350, 360, 280, -5) + img("saigon", WHITE, 138, 360, 66, -14) + img("banlung", WHITE, 562, 360, 66, 12),
        back=sig(WHITE, 350, 160, 250) + passport(WHITE, 350, 300, 300)
),
    "fight-tape-rashguard": dict(kind="rash", long=False, body=WHITE, sleeves=BLUE, trim=RED,
        front=helmet(262, 190, 64) + tape(350, 320, 340, -4, BLUE, WHITE),
        back=helmet(350, 300, 190, mic=True) + sig(BLUE, 350, 520, 300)),
    "purpose-of-visit-tee": dict(kind="tee", body=WHITE, sleeves=WHITE, trim=None,
        front=img("stories", BLUE, 350, 290, 300, -5),
        back=text("WHERE THE STORIES CAME FROM", 350, 200, 26, INK, ls=1) + passport(BLUE, 350, 300, 420)),
    "helmet-tee": dict(kind="tee", body=INK, sleeves=INK, trim=None,
        front=helmet(268, 230, 62),
        back=helmet(350, 330, 220) + sig(WHITE, 350, 560, 330) + text("EVERY FIGHTER HAS A STORY", 350, 650, 30, "#b9c6d8", ls=1)),
    "fight-tape-tee": dict(kind="tee", body=BLUE, sleeves=BLUE, trim=None,
        front=tape(350, 250, 360, -4),
        back=text("TELL ME YOUR STORY", 350, 180, 40, WHITE, ls=1) + img("stories", WHITE, 350, 330, 260, 5)),
}

def mockup(key):
    d = DESIGNS[key]; long = d.get("long", True)
    f = garment(d["kind"], True, d["body"], d["sleeves"], d["trim"], d["front"], long)
    b = garment(d["kind"], False, d["body"], d["sleeves"], d["trim"], d["back"], long)
    f = f.replace('id="sh"', 'id="shf"').replace("url(#sh)", "url(#shf)"); b = b.replace('id="sh"', 'id="shb"').replace("url(#sh)", "url(#shb)")
    lbl = lambda s, x: text(s, x, 970, 30, "#4d5d73", "ArchivoBold")
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1600 1000"><rect width="1600" height="1000" fill="{MIST}"/>'
            f'<g transform="translate(60 120)">{f}</g><g transform="translate(840 120)">{b}</g>{lbl("Front", 410)}{lbl("Back", 1190)}</svg>')

def artwork(key, side):
    """Print file: the artwork alone on a transparent ground, the size of the print area (12 x 16 in at 300 dpi for tees)."""
    d = DESIGNS[key]
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="100 100 500 660">{d[side]}</svg>'

if __name__ == "__main__":
    import cairosvg
    from PIL import Image
    OUT.mkdir(parents=True, exist_ok=True)
    for key in DESIGNS:
        png = cairosvg.svg2png(mockup(key).encode(), output_width=1600, output_height=1000)
        im = Image.open(io.BytesIO(png)).convert("RGB")
        im.save(OUT / f"{key}.webp", "WEBP", quality=86, method=6)
        im.resize((800, 500), Image.LANCZOS).save(OUT / f"{key}-800.webp", "WEBP", quality=84, method=6)
        im.save(OUT / f"{key}.jpg", "JPEG", quality=86, optimize=True, progressive=True)
    if len(sys.argv) > 2 and sys.argv[1] == "print":
        out = pathlib.Path(sys.argv[2]); out.mkdir(parents=True, exist_ok=True)
        for key in DESIGNS:
            for side in ("front", "back"):
                cairosvg.svg2png(artwork(key, side).encode(), write_to=str(out / f"{key}-{side}.png"), output_width=3600)
    print("shop pictures written")
