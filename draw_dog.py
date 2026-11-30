"""Draw 'Biscuit', a golden-retriever puppy portrait, 1024x1024 PNG.

Pure PIL vector-style drawing: warm cream studio background with soft
bokeh, one big charming puppy face at the centre, floppy golden ears,
big glossy eyes, a gentle smile and a red polka-dot bandana.
Deterministic (fixed random seed) so re-running gives the same image.
"""
import math
import random

from PIL import Image, ImageDraw, ImageFilter

W = H = 1024
random.seed(42)

img = Image.new("RGB", (W, H), (255, 244, 224))
d = ImageDraw.Draw(img, "RGBA")

# ---- Background: soft radial warm gradient (built small, upscaled) ----
grad = Image.new("RGB", (64, 64), (255, 246, 226))
gd = ImageDraw.Draw(grad)
for r in range(32, 0, -1):
    t = r / 32.0
    col = (
        int(255 - 18 * (1 - t)),
        int(246 - 26 * (1 - t)),
        int(226 - 34 * (1 - t)),
    )
    gd.ellipse([32 - r, 32 - r, 32 + r, 32 + r], fill=col)
img = grad.resize((W, H), Image.BICUBIC)
d = ImageDraw.Draw(img, "RGBA")

# ---- Soft bokeh dots on their own layer, then blurred ----
bok = Image.new("RGBA", (W, H), (0, 0, 0, 0))
bd = ImageDraw.Draw(bok)
bokeh_cols = [(255, 214, 150), (255, 190, 170), (200, 225, 255), (255, 235, 190)]
for _ in range(26):
    x = random.randint(30, W - 30)
    y = random.randint(30, H - 30)
    r = random.randint(14, 46)
    c = random.choice(bokeh_cols)
    bd.ellipse([x - r, y - r, x + r, y + r], fill=c + (46,))
bok = bok.filter(ImageFilter.GaussianBlur(9))
img.paste(bok, (0, 0), bok)
d = ImageDraw.Draw(img, "RGBA")

# ---- Gentle vignette ----
vig = Image.new("L", (W, H), 0)
vd = ImageDraw.Draw(vig)
vd.ellipse([-220, -220, W + 220, H + 220], fill=255)
vig = vig.filter(ImageFilter.GaussianBlur(160))
warm = Image.new("RGB", (W, H), (232, 196, 150))
img = Image.composite(img, warm, vig)
d = ImageDraw.Draw(img, "RGBA")

# ---- Fur helpers -------------------------------------------------------
GOLD = (219, 164, 84)
GOLD_D = (196, 138, 62)
GOLD_L = (240, 196, 120)
CREAM = (248, 224, 178)
CREAM_L = (255, 238, 205)


def fur_edge(cx, cy, rx, ry, n, col_a, col_b, length=26, width=7):
    """Short tapered strokes around an ellipse edge (furry outline)."""
    for i in range(n):
        a = 2 * math.pi * i / n + random.uniform(-0.06, 0.06)
        ex = cx + rx * math.cos(a)
        ey = cy + ry * math.sin(a)
        ang = a + math.pi / 2
        ln = length * random.uniform(0.7, 1.3)
        x2 = ex + ln * math.cos(ang)
        y2 = ey + ln * math.sin(ang)
        col = col_a if i % 2 == 0 else col_b
        d.line([ex, ey, x2, y2], fill=col, width=width)


def ellipse(cx, cy, rx, ry, fill, outline=None, width=1):
    d.ellipse([cx - rx, cy - ry, cx + rx, cy + ry], fill=fill,
              outline=outline, width=width)


# ---- Ears (behind head, wide and floppy so they show at the sides) -----
d.polygon([(190, 300), (360, 280), (390, 560), (330, 760), (230, 700), (180, 480)],
          fill=GOLD_D)
d.polygon([(834, 300), (664, 280), (634, 560), (694, 760), (794, 700), (844, 480)],
          fill=GOLD_D)
# Round the flat tops of the ears so they read as floppy, not rectangular.
ellipse(285, 295, 98, 42, GOLD_D)
ellipse(739, 295, 98, 42, GOLD_D)
# Ear inner shading + fur strokes (visible band outside the head)
for _ in range(110):
    x = random.randint(190, 300)
    y = random.randint(320, 720)
    d.line([x, y, x + random.randint(-8, 8), y + random.randint(14, 30)],
           fill=(176, 118, 48), width=3)
for _ in range(110):
    x = random.randint(724, 834)
    y = random.randint(320, 720)
    d.line([x, y, x + random.randint(-8, 8), y + random.randint(14, 30)],
           fill=(176, 118, 48), width=3)
fur_edge(285, 530, 100, 225, 26, GOLD_D, (176, 118, 48))
fur_edge(739, 530, 100, 225, 26, GOLD_D, (176, 118, 48))

# ---- Head --------------------------------------------------------------
ellipse(512, 470, 235, 245, GOLD)
# Forehead highlight
ellipse(512, 380, 150, 95, GOLD_L)
# Fur tuft on top of the head: short strokes angled outward
for dx, ln, tilt in [(-60, 34, -14), (-30, 42, -7), (0, 46, 0), (30, 42, 7), (60, 34, 14)]:
    d.line([512 + dx, 232, 512 + dx + tilt, 232 - ln],
           fill=GOLD_L, width=11)
fur_edge(512, 470, 235, 245, 60, GOLD, GOLD_D, length=20, width=6)

# ---- Muzzle (lighter cream patch) --------------------------------------
ellipse(512, 580, 175, 130, CREAM)
ellipse(512, 600, 130, 95, CREAM_L)

# ---- Nose ---------------------------------------------------------------
d.polygon([(462, 528), (562, 528), (540, 566), (484, 566)], fill=(58, 36, 26))
ellipse(512, 545, 52, 22, (58, 36, 26))
ellipse(498, 538, 14, 8, (255, 255, 255))  # glossy highlight
# Nose bridge up to forehead
d.line([512, 528, 512, 470], fill=(196, 138, 62), width=10)

# ---- Mouth: gentle open smile with tongue ------------------------------
d.arc([452, 560, 572, 660], start=15, end=165, fill=(120, 70, 45), width=9)
# Tongue peeking out
d.rounded_rectangle([488, 610, 536, 672], radius=22, fill=(244, 130, 140))
d.rounded_rectangle([488, 610, 536, 640], radius=18, fill=(248, 155, 162))
d.line([512, 622, 512, 660], fill=(214, 96, 104), width=4)

# ---- Eyes: big, glossy, slightly upward happy curve --------------------
for ex in (408, 616):
    # Eye whites barely visible; big dark iris
    ellipse(ex, 420, 56, 62, (255, 255, 255))
    ellipse(ex, 422, 46, 52, (46, 28, 20))
    ellipse(ex, 424, 30, 34, (26, 16, 12))
    ellipse(ex - 16, 402, 13, 15, (255, 255, 255))   # main sparkle
    ellipse(ex + 14, 440, 7, 8, (255, 255, 255))     # secondary sparkle
    # Upper lid line (happy arc)
    d.arc([ex - 60, 350, ex + 60, 450], start=195, end=345,
          fill=(150, 96, 40), width=8)
    # Lashes
    for k, la in enumerate((-0.5, -0.15, 0.2)):
        lx = ex + 52 * math.sin(la)
        ly = 372 + 10 * k
        d.line([ex + 46 * math.sin(la), 372, lx, ly - 14],
               fill=(90, 58, 26), width=5)

# ---- Eyebrows: two soft golden dots above the eyes ----------------------
ellipse(408, 340, 26, 12, GOLD_L)
ellipse(616, 340, 26, 12, GOLD_L)

# ---- Cheek blush ---------------------------------------------------------
ellipse(360, 540, 42, 26, (244, 170, 150, 150))
ellipse(664, 540, 42, 26, (244, 170, 150, 150))

# ---- Chest fur + red polka-dot bandana ----------------------------------
# Chest sits lower so the muzzle, mouth and tongue stay fully visible.
ellipse(512, 880, 300, 165, GOLD)
fur_edge(512, 880, 300, 165, 70, GOLD, GOLD_L, length=24, width=7)
# Bandana knot + flaps around the neck
d.polygon([(380, 700), (644, 700), (600, 780), (424, 780)], fill=(214, 60, 60))
for bx, by in [(420, 726), (470, 712), (520, 730), (570, 714), (610, 732),
               (445, 758), (500, 748), (555, 760), (600, 750)]:
    ellipse(bx, by, 11, 11, (255, 255, 255))
d.polygon([(512, 742), (452, 836), (512, 806), (572, 836)], fill=(196, 48, 48))
d.polygon([(452, 836), (512, 806), (486, 872)], fill=(214, 60, 60))
d.polygon([(572, 836), (512, 806), (538, 872)], fill=(214, 60, 60))
ellipse(512, 762, 18, 16, (170, 38, 38))

# ---- Soft floor shadow under the chest -----------------------------------
sh = Image.new("RGBA", (W, H), (0, 0, 0, 0))
sd = ImageDraw.Draw(sh)
sd.ellipse([320, 985, 704, 1024], fill=(120, 80, 40, 50))
sh = sh.filter(ImageFilter.GaussianBlur(18))
img.paste(sh, (0, 0), sh)

img.save("dog.png", "PNG")
print("saved dog.png", img.size, len(open("dog.png", "rb").read()), "bytes")
