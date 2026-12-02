"""Gera img/og/og-<slug>.jpg (1200x630) a partir das capas dos cases. Uso: python3 gen/og.py"""
import os
from PIL import Image, ImageDraw
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
COVERS = {"vissimo": "vissimo", "saude-id": "saude", "sp4ce": "sp4ce", "ticket": "ticket", "duosystem": "duo", "compra-certa": "compra"}
W, H = 1200, 630

def make(src, out):
    bg = Image.new("RGB", (W, H), (246, 243, 255))
    d = ImageDraw.Draw(bg)
    for x in range(12, W, 24):
        for y in range(12, H, 24):
            d.ellipse((x - 2, y - 2, x + 2, y + 2), fill=(230, 225, 250))
    im = Image.open(src).convert("RGBA")
    im = im.crop(im.getbbox())
    s = min(1040 / im.width, 560 / im.height)
    im = im.resize((round(im.width * s), round(im.height * s)), Image.LANCZOS)
    bg.paste(im, ((W - im.width) // 2, (H - im.height) // 2), im)
    bg.save(out, quality=88)

if __name__ == "__main__":
    os.makedirs(os.path.join(ROOT, "img", "og"), exist_ok=True)
    for slug, c in COVERS.items():
        make(os.path.join(ROOT, "img", "cases", f"cover-{c}.webp"), os.path.join(ROOT, "img", "og", f"og-{slug}.jpg"))
    print("ok")
