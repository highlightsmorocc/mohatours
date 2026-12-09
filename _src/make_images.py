"""Genera imágenes provisionales (paisajes de dunas estilizados) en WebP.
El usuario las reemplaza por sus fotos reales con el MISMO nombre de archivo."""
import math, random, sys, os
from PIL import Image, ImageDraw, ImageFont, ImageFilter

OUT = sys.argv[1]
os.makedirs(OUT, exist_ok=True)

PALETTES = {
    "dusk":   [(38, 24, 40), (196, 112, 70), (240, 190, 120), (150, 78, 40), (110, 52, 28), (70, 32, 18)],
    "gold":   [(90, 130, 170), (230, 190, 130), (250, 225, 170), (214, 150, 80), (180, 110, 55), (130, 72, 36)],
    "night":  [(10, 12, 30), (40, 40, 80), (120, 90, 120), (70, 50, 60), (45, 30, 38), (25, 16, 20)],
    "atlas":  [(120, 165, 200), (200, 220, 230), (235, 240, 240), (120, 120, 110), (90, 100, 80), (60, 70, 55)],
    "ocean":  [(90, 150, 200), (170, 210, 230), (230, 240, 245), (40, 110, 150), (30, 80, 120), (210, 190, 150)],
    "green":  [(110, 170, 210), (190, 220, 235), (230, 240, 240), (80, 130, 70), (55, 100, 50), (40, 70, 40)],
    "red":    [(120, 160, 200), (220, 180, 150), (245, 215, 180), (170, 80, 50), (140, 60, 38), (100, 40, 26)],
}

try:
    FONT = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 18)
except Exception:
    FONT = ImageFont.load_default()


def lerp(a, b, t):
    return tuple(int(a[i] + (b[i] - a[i]) * t) for i in range(3))


def scene(name, w, h, pal, seed, sun=True, stars=False):
    random.seed(seed)
    p = PALETTES[pal]
    im = Image.new("RGB", (w, h))
    d = ImageDraw.Draw(im)
    horizon = int(h * 0.55)
    for y in range(horizon + 40):
        t = y / (horizon + 40)
        c = lerp(p[0], p[1], min(1, t * 1.2)) if t < 0.7 else lerp(p[1], p[2], (t - 0.7) / 0.3)
        d.line([(0, y), (w, y)], fill=c)
    if stars:
        for _ in range(int(w * h / 4000)):
            x, y = random.randint(0, w), random.randint(0, horizon)
            r = random.choice([1, 1, 1, 2])
            d.ellipse([x, y, x + r, y + r], fill=(255, 250, 230))
    if sun:
        sx, sy, sr = int(w * random.uniform(0.55, 0.8)), int(horizon * 0.62), int(min(w, h) * 0.07)
        glow = Image.new("RGBA", (w, h), (0, 0, 0, 0))
        gd = ImageDraw.Draw(glow)
        for i in range(8, 0, -1):
            rr = sr * (1 + i * 0.6)
            gd.ellipse([sx - rr, sy - rr, sx + rr, sy + rr], fill=(255, 230, 170, 14))
        gd.ellipse([sx - sr, sy - sr, sx + sr, sy + sr], fill=(255, 240, 200, 255))
        im.paste(glow, (0, 0), glow)
    # dune layers
    for li, col in enumerate(p[3:]):
        base = horizon + li * int(h * 0.12)
        amp = h * (0.06 + li * 0.02)
        f1, f2 = random.uniform(1.2, 2.4), random.uniform(3, 5)
        ph = random.uniform(0, 6.28)
        pts = [(0, h)]
        for x in range(0, w + 8, 8):
            y = base - amp * math.sin(x / w * math.pi * f1 + ph) - amp * 0.3 * math.sin(x / w * math.pi * f2 + ph * 2)
            pts.append((x, y))
        pts.append((w, h))
        d.polygon(pts, fill=col)
    im = im.filter(ImageFilter.GaussianBlur(0.6))
    d = ImageDraw.Draw(im)
    label = f"Mohatours · reemplazar: {name}"
    d.rounded_rectangle([16, h - 46, 30 + int(d.textlength(label, font=FONT)), h - 14], 8, fill=(0, 0, 0))
    d.text((23, h - 41), label, fill=(255, 255, 255), font=FONT)
    im.save(os.path.join(OUT, name), "WEBP", quality=78)


IMAGES = [
    ("hero.webp", 1920, 1080, "dusk", 1, True, False),
    ("og-image.webp", 1200, 630, "dusk", 1, True, False),
    ("merzouga.webp", 900, 1100, "gold", 2, True, False),
    ("zagora.webp", 900, 1100, "dusk", 3, True, False),
    ("fes-desert.webp", 900, 1100, "red", 4, True, False),
    ("ourika.webp", 900, 1100, "green", 5, True, False),
    ("essaouira.webp", 900, 1100, "ocean", 6, True, False),
    ("ouzoud.webp", 900, 1100, "atlas", 7, True, False),
    ("camp-night.webp", 1600, 900, "night", 8, False, True),
    ("experience.webp", 1200, 900, "gold", 9, True, False),
    ("about.webp", 1200, 900, "red", 10, True, False),
    ("cta.webp", 1920, 900, "dusk", 11, True, False),
]

for args in IMAGES:
    scene(*args)
print("ok", len(IMAGES))
