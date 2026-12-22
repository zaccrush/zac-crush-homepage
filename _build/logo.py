"""The site icon: a plain Z while Zac picks a logo (Dec 2026). The header shows his name in Archivo.

python3 _build/logo.py   rewrites favicon.svg, favicon.ico and the PNG icons (needs Pillow and cairosvg).
"""
INK, PADDY = "#07294d", "#a4e02a"
Z = "M20.3 78V72.2L48.9 35.6H22.5V22H79V27.8L50.3 64.4H79.7V78Z"      # Archivo Black Z, as an outline, on a 100 x 100 grid
def svg(scale=1.0):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100"><rect width="100" height="100" fill="{PADDY}"/>'
            f'<path transform="translate(50 50) scale({scale:g}) translate(-50 -50)" d="{Z}" fill="{INK}"/></svg>')

if __name__ == "__main__":
    import io, pathlib, cairosvg
    from PIL import Image
    root = pathlib.Path(__file__).resolve().parent.parent
    (root / "favicon.svg").write_text(svg(1.2) + "\n")
    png = lambda n, k: Image.open(io.BytesIO(cairosvg.svg2png(svg(k).encode(), output_width=n, output_height=n))).convert("RGB")
    png(180, 1).save(root / "apple-touch-icon.png"); png(192, 1).save(root / "icon-192.png"); png(512, 1).save(root / "icon-512.png")
    png(48, 1.25).save(root / "favicon.ico", sizes=[(48, 48), (32, 32), (16, 16)], append_images=[png(32, 1.25), png(16, 1.3)])
    print("icons written")
