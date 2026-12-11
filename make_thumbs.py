#!/usr/bin/env python3
"""Generate ORIGINAL procedural thumbnails for every Playpost game.

No copied logos/screenshots/artwork: each image is drawn from scratch with PIL
from the game's category/theme, seeded by slug. Output: assets/thumbs/<slug>.webp
(640x400). Run after adding a game to games.json, then run build.py.
"""
import json, math, os, random
from PIL import Image, ImageDraw, ImageFont

ROOT = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(ROOT, "assets", "thumbs")
S = 2                      # supersample factor
W, H = 640 * S, 400 * S
CREAM = (255, 253, 246)
PAPER = (247, 242, 231)
INK = (28, 26, 23)
RED = (179, 58, 43)

SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
MONO = "/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf"

def font(path, size):
    return ImageFont.truetype(path, int(size * S))

# (sky/top, deep, mid, accent) palettes per category, varied by seed
PALETTES = {
    "Rare answers": [((250,214,165),(143,43,31),(217,108,54),(46,94,78)),
                     ((190,225,235),(18,74,110),(52,140,170),(240,180,60)),
                     ((205,235,200),(38,90,52),(110,170,90),(220,90,60)),
                     ((215,240,248),(30,90,130),(150,200,225),(179,58,43))],
    "Word": [((225,240,225),(46,94,78),(120,180,140),(230,190,70)),
             ((245,238,215),(90,70,30),(200,170,90),(179,58,43)),
             ((230,232,245),(60,60,130),(140,150,210),(240,160,60))],
    "Logic": [((222,234,245),(49,89,127),(130,170,205),(240,180,60)),
              ((240,235,250),(80,60,140),(170,150,220),(90,190,170)),
              ((225,242,238),(25,100,95),(110,190,175),(230,120,70))],
    "Geography": [((250,240,205),(122,92,30),(205,170,90),(60,130,160)),
                  ((215,238,245),(30,100,130),(120,190,205),(220,110,60)),
                  ((230,245,220),(60,110,60),(150,200,120),(200,80,60))],
    "Movies and music": [((242,225,245),(107,58,110),(190,140,200),(240,190,80)),
                         ((250,232,215),(140,70,40),(220,150,90),(70,90,160)),
                         ((225,230,248),(50,60,130),(140,160,220),(230,90,110))],
    "Sports": [((215,242,240),(30,107,107),(110,195,185),(240,150,50)),
               ((250,238,210),(150,90,25),(225,175,90),(60,120,180))],
    "Trivia and guessing": [((250,235,210),(138,75,31),(220,160,90),(70,140,120)),
                            ((242,228,240),(120,60,110),(200,150,195),(240,190,70)),
                            ((225,242,230),(40,110,80),(130,195,150),(220,100,60))],
    "Fandom": [((228,230,250),(74,74,138),(150,155,220),(240,180,70)),
               ((250,230,235),(150,50,80),(225,140,165),(70,160,190)),
               ((230,245,240),(35,105,95),(130,200,180),(230,130,60))],
}

class Ctx:
    def __init__(self, g):
        self.g = g
        self.rng = random.Random(g["slug"])
        pals = PALETTES[g["category"]]
        self.sky, self.deep, self.mid, self.acc = pals[self.rng.randrange(len(pals))]
        self.img = Image.new("RGB", (W, H), self.sky)
        self.d = ImageDraw.Draw(self.img, "RGBA")

    # helpers (coords in final-image px, scaled internally)
    def xy(self, box):
        return [v * S for v in box]
    def rect(self, box, fill, outline=None, width=1):
        self.d.rectangle(self.xy(box), fill=fill, outline=outline, width=int(width * S))
    def rr(self, box, rad, fill, outline=None, width=1):
        self.d.rounded_rectangle(self.xy(box), radius=rad * S, fill=fill,
                                 outline=outline, width=int(width * S))
    def ell(self, box, fill, outline=None, width=1):
        self.d.ellipse(self.xy(box), fill=fill, outline=outline, width=int(width * S))
    def poly(self, pts, fill, outline=None):
        self.d.polygon([(x * S, y * S) for x, y in pts], fill=fill, outline=outline)
    def line(self, pts, fill, width=3, joint="curve"):
        self.d.line([(x * S, y * S) for x, y in pts], fill=fill,
                    width=int(width * S), joint=joint)
    def arc(self, box, a0, a1, fill, width=3):
        self.d.arc(self.xy(box), a0, a1, fill=fill, width=int(width * S))
    def text(self, xy, s, fnt, fill, anchor="mm"):
        self.d.text((xy[0] * S, xy[1] * S), s, font=fnt, fill=fill, anchor=anchor)

    def background(self):
        rng = self.rng
        # sun / moon disc
        cx, cy = rng.choice([(120, 95), (520, 90), (320, 80)])
        self.ell([cx - 62, cy - 62, cx + 62, cy + 62], self.acc + (70,))
        self.ell([cx - 44, cy - 44, cx + 44, cy + 44], self.acc + (110,))
        # halftone dots bottom-left / top-right
        for i in range(9):
            for j in range(5):
                x, y = 36 + i * 26, 300 + j * 22
                r = 3.5 - j * 0.4
                self.ell([x - r, y - r, x + r, y + r], self.deep + (55,))
        # distant hills
        base = 400
        pts = [(0, base)]
        for x in range(0, 641, 80):
            pts.append((x, 330 + rng.randint(-26, 10)))
        pts += [(640, base)]
        self.poly(pts, self.mid + (90,))

    def finish(self):
        d = self.d
        # stamp perforation frame: cream border with punched holes
        bw = 14
        d.rectangle([0, 0, W, bw * S], fill=CREAM)
        d.rectangle([0, H - bw * S, W, H], fill=CREAM)
        d.rectangle([0, 0, bw * S, H], fill=CREAM)
        d.rectangle([W - bw * S, 0, W, H], fill=CREAM)
        r = 5
        for x in range(14, 640, 28):
            for y in (0, 400):
                self.ell([x - r, y - r, x + r, y + r], PAPER)
        for y in range(14, 400, 28):
            for x in (0, 640):
                self.ell([x - r, y - r, x + r, y + r], PAPER)
        self.rect([bw, bw, 640 - bw, 400 - bw], None, outline=INK + (160,), width=1.6)
        # category pill bottom-left
        label = self.g["category"].upper()
        f = font(MONO, 15)
        tw = d.textlength(label, font=f) / S
        self.rr([26, 348, 26 + tw + 24, 378], 15, CREAM + (235,), outline=INK + (120,), width=1.2)
        self.text((26 + (tw + 24) / 2, 364), label, f, INK)
        # postmark initial bottom-right
        cx, cy, rr_ = 578, 330, 40
        self.ell([cx - rr_, cy - rr_, cx + rr_, cy + rr_], CREAM + (225,), outline=RED, width=3)
        self.ell([cx - rr_ + 7, cy - rr_ + 7, cx + rr_ - 7, cy + rr_ - 7], None, outline=RED + (170,), width=1.6)
        self.text((cx, cy + 2), self.g["name"][0].upper(), font(SERIF, 40), RED)
        out = self.img.resize((640, 400), Image.LANCZOS)
        path = os.path.join(OUT, self.g["slug"] + ".webp")
        out.save(path, "WEBP", quality=80, method=6)
        return path

# ---------- motifs ----------
def m_tiles(c, rows=4, cols=5):
    letters = [ch for ch in c.g["name"].upper() if ch.isalpha()] or ["A"]
    rng = c.rng
    tw, gap = 74, 12
    x0 = 320 - (cols * tw + (cols - 1) * gap) / 2
    y0 = 200 - (rows * tw + (rows - 1) * gap) / 2 + 6
    cols_pal = [c.deep, c.mid, c.acc, (150, 150, 145)]
    k = 0
    for r in range(rows):
        for col in range(cols):
            x, y = x0 + col * (tw + gap), y0 + r * (tw + gap)
            filled = rng.random() < 0.72
            fill = cols_pal[rng.randrange(3)] if filled else CREAM
            c.rr([x, y, x + tw, y + tw], 10, fill, outline=INK + (90,), width=1.5)
            if filled:
                c.text((x + tw / 2, y + tw / 2 + 2), letters[k % len(letters)],
                       font(SANS, 40), CREAM)
                k += 1

def m_groups(c):
    rng = c.rng
    words = [["BASS", "SOLE", "PIKE", "CARP"], ["MARS", "VENUS", "PLUTO", "EARTH"],
             ["JAZZ", "ROCK", "FOLK", "BLUES"], ["OAK", "PINE", "ELM", "ASH"]]
    pals = [c.deep, c.mid, c.acc, (120, 110, 160)]
    for r, row in enumerate(words):
        y = 78 + r * 66
        for i, w in enumerate(row):
            x = 92 + i * 118
            c.rr([x, y, x + 106, y + 52], 12, pals[r], outline=INK + (70,), width=1.2)
            c.text((x + 53, y + 27), w, font(SANS, 19), CREAM)

def m_path(c, letters=True):
    rng = c.rng
    pts = []
    for i in range(9):
        x = 90 + i * 58
        y = 200 + math.sin(i * 1.15 + rng.random()) * 95
        pts.append((x, y))
    c.line(pts, c.deep, width=10)
    word = [ch for ch in c.g["name"].upper() if ch.isalpha()] or ["A"]
    for i, (x, y) in enumerate(pts):
        c.ell([x - 27, y - 27, x + 27, y + 27], CREAM, outline=c.deep, width=3)
        c.text((x, y + 1), word[i % len(word)] if letters else str(i + 1),
               font(SANS, 26), c.deep)

def m_hex(c):
    cx, cy, R = 320, 200, 62
    def hexpts(x, y, r):
        return [(x + r * math.cos(math.radians(60 * i - 30)),
                 y + r * math.sin(math.radians(60 * i - 30))) for i in range(6)]
    letters = "ABCDEFG"
    pos = [(cx, cy)] + [(cx + 112 * math.cos(math.radians(60 * i)),
                         cy + 112 * math.sin(math.radians(60 * i))) for i in range(6)]
    for i, (x, y) in enumerate(pos):
        fill = c.acc if i == 0 else CREAM
        c.poly(hexpts(x, y, R), fill, outline=c.deep)
        c.text((x, y + 2), letters[i], font(SERIF, 44), INK if i == 0 else c.deep)

def m_box(c):
    c.rr([190, 70, 450, 330], 14, CREAM, outline=c.deep, width=5)
    word = [ch for ch in c.g["name"].upper() if ch.isalpha()]
    spots = [(245, 70), (320, 70), (395, 70), (450, 140), (450, 215), (450, 290),
             (395, 330), (320, 330), (245, 330), (190, 290), (190, 215), (190, 140)]
    pts = [spots[i] for i in (0, 4, 8, 3, 10, 6, 1, 5)]
    c.line(pts, c.acc, width=5)
    for i, (x, y) in enumerate(spots):
        c.ell([x - 19, y - 19, x + 19, y + 19], c.deep)
        c.text((x, y + 1), word[i % len(word)], font(SANS, 20), CREAM)

def m_crossword(c):
    rng = c.rng
    n, tw = 7, 42
    x0, y0 = 320 - n * tw / 2, 200 - n * tw / 2
    word = "PLAYPOSTDAILY"
    k = 0
    for r in range(n):
        for col in range(n):
            x, y = x0 + col * tw, y0 + r * tw
            if rng.random() < 0.18:
                c.rect([x, y, x + tw, y + tw], INK)
            else:
                c.rect([x, y, x + tw, y + tw], CREAM, outline=INK + (140,), width=1.2)
                if rng.random() < 0.75:
                    c.text((x + tw / 2, y + tw / 2 + 1), word[k % len(word)],
                           font(SANS, 24), INK)
                    k += 1

def m_ladder(c):
    words = ["CAT", "CART", "CARE", "CORE", "CORN"]
    for i, w in enumerate(words):
        x = 130 + i * 62
        y = 300 - i * 52
        c.rr([x, y, x + 150, y + 46], 10, [c.mid, c.deep][i % 2], outline=INK + (70,), width=1.2)
        c.text((x + 75, y + 24), w, font(SANS, 26), CREAM)

def m_rings(c):
    for i, r in enumerate((150, 112, 76, 42)):
        c.ell([320 - r, 200 - r * 0.78, 320 + r, 200 + r * 0.78],
              [c.mid, CREAM, c.acc, c.deep][i], outline=INK + (60,), width=1.2)
    c.text((320, 202), "?", font(SERIF, 52), CREAM)

def m_redacted(c):
    rng = c.rng
    c.rr([120, 60, 520, 340], 8, CREAM, outline=INK + (120,), width=1.5)
    c.rect([150, 88, 330, 112], INK)
    for r in range(7):
        y = 140 + r * 27
        x = 150
        while x < 460:
            w = rng.randint(34, 86)
            if rng.random() < 0.45:
                c.rect([x, y, min(x + w, 490), y + 15], INK)
            else:
                c.rect([x, y + 4, min(x + w, 490), y + 11], (170, 165, 150))
            x += w + 14

def m_crown_grid(c):
    n, tw = 6, 52
    x0, y0 = 320 - n * tw / 2, 205 - n * tw / 2
    rng = c.rng
    for r in range(n):
        for col in range(n):
            x, y = x0 + col * tw, y0 + r * tw
            fill = [CREAM, c.mid + (120,), c.acc + (110,)][(r // 2 + col // 3) % 3]
            c.rect([x, y, x + tw, y + tw], fill, outline=INK + (110,), width=1.2)
    for (r, col) in [(0, 2), (2, 5), (4, 0), (5, 3)]:
        x, y = x0 + col * tw + tw / 2, y0 + r * tw + tw / 2
        c.poly([(x - 16, y + 10), (x - 16, y - 8), (x - 6, y + 1), (x, y - 14),
                (x + 6, y + 1), (x + 16, y - 8), (x + 16, y + 10)], (240, 190, 60),
               outline=INK)

def m_sunmoon(c):
    n, tw = 6, 50
    x0, y0 = 320 - n * tw / 2, 200 - n * tw / 2
    rng = c.rng
    for r in range(n):
        for col in range(n):
            x, y = x0 + col * tw, y0 + r * tw
            c.rect([x, y, x + tw, y + tw], CREAM, outline=INK + (100,), width=1.2)
            cx, cy = x + tw / 2, y + tw / 2
            if rng.random() < 0.5:
                c.ell([cx - 13, cy - 13, cx + 13, cy + 13], (245, 180, 60))
            else:
                c.ell([cx - 13, cy - 13, cx + 13, cy + 13], c.deep)
                c.ell([cx - 4, cy - 15, cx + 16, cy + 11], CREAM)

def m_domino(c):
    rng = c.rng
    spots = [(170, 110, -12), (320, 95, 8), (465, 120, 16), (235, 245, 10),
             (395, 255, -8), (320, 180, 0)]
    for (cx, cy, ang) in spots:
        layer = Image.new("RGBA", (150 * S, 84 * S), (0, 0, 0, 0))
        ld = ImageDraw.Draw(layer)
        ld.rounded_rectangle([4 * S, 4 * S, 146 * S, 80 * S], radius=12 * S,
                             fill=CREAM + (255,), outline=INK + (160,), width=int(2 * S))
        ld.line([75 * S, 10 * S, 75 * S, 74 * S], fill=INK + (140,), width=int(2 * S))
        for side in (40, 110):
            for _ in range(rng.randint(1, 5)):
                px, py = side + rng.randint(-20, 20), 42 + rng.randint(-20, 20)
                ld.ellipse([(px - 7) * S, (py - 7) * S, (px + 7) * S, (py + 7) * S], fill=c.deep)
        layer = layer.rotate(ang, resample=Image.BICUBIC, expand=True)
        c.img.paste(layer, (int((cx - layer.width / S / 2) * S),
                            int((cy - layer.height / S / 2) * S)), layer)
        c.d = ImageDraw.Draw(c.img, "RGBA")

def m_sudoku(c):
    n, tw = 6, 50
    x0, y0 = 320 - n * tw / 2, 200 - n * tw / 2
    rng = c.rng
    for r in range(n):
        for col in range(n):
            x, y = x0 + col * tw, y0 + r * tw
            c.rect([x, y, x + tw, y + tw], CREAM, outline=INK + (90,), width=1)
            if rng.random() < 0.62:
                c.text((x + tw / 2, y + tw / 2 + 1), str((r * 2 + col) % 6 + 1),
                       font(SANS, 28), c.deep if rng.random() < 0.5 else INK)
    for i in range(0, n + 1, 3):
        c.line([(x0 + i * tw, y0), (x0 + i * tw, y0 + n * tw)], INK, width=3)
        c.line([(x0, y0 + i * tw), (x0 + n * tw, y0 + i * tw)], INK, width=3)

def m_equation(c):
    eq = c.rng.choice(["7+8=15", "9×6=54", "12-5=7", "8×7=56"])
    tw, gap = 72, 10
    x0 = 320 - (len(eq) * tw + (len(eq) - 1) * gap) / 2
    for i, ch in enumerate(eq):
        x = x0 + i * (tw + gap)
        fill = c.acc if ch in "+×-= " else c.deep
        c.rr([x, 150, x + tw, 240], 12, fill, outline=INK + (80,), width=1.5)
        c.text((x + tw / 2, 197), ch, font(SANS, 46), CREAM)
    c.text((320, 105), "DAILY MATHS", font(MONO, 22), c.deep)

def m_globe(c):
    cx, cy, R = 320, 198, 132
    c.ell([cx - R, cy - R, cx + R, cy + R], (140, 200, 225), outline=c.deep, width=4)
    for k in (-0.62, -0.3, 0, 0.3, 0.62):
        w = R * math.sqrt(max(0.05, 1 - k * k))
        c.arc([cx - w, cy + k * R - 26, cx + w, cy + k * R + 26], 0, 180, c.deep + (150,), width=2)
    for k in (-0.66, -0.33, 0, 0.33, 0.66):
        w = abs(k) * R
        c.ell([cx - w if k else cx - 1, cy - R, cx + w if k else cx + 1, cy + R],
              None, outline=c.deep + (150,), width=2)
    rng = c.rng
    for _ in range(6):
        x, y = cx + rng.randint(-95, 95), cy + rng.randint(-85, 85)
        if (x - cx) ** 2 + (y - cy) ** 2 < (R - 34) ** 2:
            c.ell([x - rng.randint(18, 40), y - rng.randint(12, 26),
                   x + rng.randint(18, 40), y + rng.randint(12, 26)], (110, 180, 110))
    pin(c, cx + 52, cy - 58)

def pin(c, x, y, scale=1.0, color=None):
    color = color or RED
    r = 26 * scale
    c.poly([(x - r * 0.72, y + r * 0.55), (x + r * 0.72, y + r * 0.55), (x, y + r * 1.9)], color)
    c.ell([x - r, y - r, x + r, y + r], color, outline=CREAM, width=3)
    c.ell([x - r * 0.42, y - r * 0.42, x + r * 0.42, y + r * 0.42], CREAM)

def m_silhouette(c):
    rng = c.rng
    pts = []
    for i in range(14):
        a = i / 14 * 2 * math.pi
        r = rng.randint(78, 138)
        pts.append((320 + r * math.cos(a) * 1.25, 198 + r * math.sin(a) * 0.82))
    c.poly(pts, c.deep)
    c.poly([(x + 6, y + 8) for x, y in pts], c.mid + (90,))
    c.text((320, 200), "?", font(SERIF, 84), CREAM)

def m_flag(c):
    c.line([(215, 70), (215, 345)], INK, width=7)
    c.ell([203, 56, 227, 80], c.acc)
    stripes = [c.deep, CREAM, c.acc, CREAM, c.mid]
    for i, col in enumerate(stripes):
        y = 82 + i * 34
        pts = [(215, y), (330, y - 12), (455, y + 4), (455, y + 38), (330, y + 22), (215, y + 34)]
        c.poly(pts, col)
    c.ell([300, 118, 362, 180], (245, 190, 60), outline=INK + (80,), width=1.5)
    c.text((331, 151), "★", font(SANS, 40), CREAM)

def m_route(c):
    rng = c.rng
    pts = [(90, 310), (200, 215), (300, 265), (405, 150), (540, 105)]
    for i in range(len(pts) - 1):
        x1, y1 = pts[i]; x2, y2 = pts[i + 1]
        for t in [j / 7 for j in range(7)]:
            x, y = x1 + (x2 - x1) * t, y1 + (y2 - y1) * t
            c.ell([x - 5, y - 5, x + 5, y + 5], c.deep)
    for (x, y) in pts[1:-1]:
        c.ell([x - 11, y - 11, x + 11, y + 11], CREAM, outline=c.deep, width=3)
    pin(c, 90, 272, 0.9, c.deep)
    pin(c, 540, 66, 1.05)

def m_compass(c):
    cx, cy, R = 320, 198, 128
    c.ell([cx - R, cy - R, cx + R, cy + R], CREAM, outline=c.deep, width=5)
    for i in range(24):
        a = i * 15 * math.pi / 180
        r1 = R - (18 if i % 6 == 0 else 10)
        c.line([(cx + r1 * math.cos(a), cy + r1 * math.sin(a)),
                (cx + (R - 4) * math.cos(a), cy + (R - 4) * math.sin(a))], c.deep, width=2.5)
    c.poly([(cx, cy - 92), (cx + 24, cy), (cx, cy + 92), (cx - 24, cy)], c.mid)
    c.poly([(cx, cy - 92), (cx + 24, cy), (cx, cy)], RED)
    c.ell([cx - 13, cy - 13, cx + 13, cy + 13], INK)
    c.text((cx, cy - R + 26), "N", font(SERIF, 30), RED)

def m_signpost(c):
    c.rect([306, 120, 334, 350], (120, 85, 55))
    for i, (y, flip, label) in enumerate([(128, 1, "NORTH"), (182, -1, "EAST →"),
                                          (236, 1, "DAILY")]):
        x0 = 320 if flip > 0 else 320 - 190
        c.rr([x0, y, x0 + 190, y + 44], 8, [c.deep, c.acc, c.mid][i], outline=INK + (70,), width=1.2)
        c.text((x0 + 95, y + 23), label, font(SANS, 24), CREAM)
    pin(c, 150, 250, 1.0)
    pin(c, 500, 300, 0.8, c.deep)

def m_film(c, single=False):
    if single:
        c.rr([185, 65, 455, 335], 12, INK)
        c.rr([205, 85, 435, 315], 8, c.mid)
        c.ell([370, 105, 425, 160], (245, 205, 90))
        c.poly([(205, 315), (300, 195), (375, 275), (435, 225), (435, 315)], c.deep)
        c.poly([(300, 168), (300, 232), (356, 200)], CREAM)
        return
    c.rr([110, 78, 530, 322], 10, INK)
    for i in range(8):
        x = 128 + i * 50
        c.rr([x, 92, x + 30, 114], 4, CREAM)
        c.rr([x, 286, x + 30, 308], 4, CREAM)
    scenes = [c.mid, c.acc, c.deep]
    for i in range(3):
        x = 132 + i * 132
        c.rr([x, 128, x + 118, 272], 6, scenes[i])
        c.ell([x + 72, 142, x + 104, 174], (245, 205, 90))
        c.poly([(x, 272), (x + 45, 195), (x + 80, 240), (x + 118, 205), (x + 118, 272)],
               INK + (110,))

def m_clapper(c):
    c.rr([175, 150, 465, 335], 10, INK)
    for i, t in enumerate(["SCENE", "DAILY", "TAKE 1"]):
        y = 185 + i * 48
        c.line([(205, y + 26), (435, y + 26)], CREAM + (140,), width=2)
        c.text((215, y), t, font(MONO, 24), CREAM, anchor="lm")
    layer = Image.new("RGBA", (300 * S, 58 * S), (0, 0, 0, 0))
    ld = ImageDraw.Draw(layer)
    ld.rounded_rectangle([2 * S, 2 * S, 298 * S, 56 * S], radius=8 * S, fill=INK + (255,))
    for i in range(6):
        x = 12 + i * 48
        ld.polygon([(x * S, 52 * S), ((x + 22) * S, 6 * S), ((x + 42) * S, 6 * S),
                    ((x + 20) * S, 52 * S)], fill=CREAM + (255,))
    layer = layer.rotate(14, resample=Image.BICUBIC, expand=True)
    c.img.paste(layer, (int(168 * S), int(62 * S)), layer)
    c.d = ImageDraw.Draw(c.img, "RGBA")

def m_spotlight(c):
    c.poly([(320, 40), (170, 350), (470, 350)], (250, 220, 130, 120))
    c.ell([205, 320, 435, 362], (250, 220, 130, 150))
    c.ell([272, 150, 368, 246], c.deep)                       # head
    c.poly([(235, 350), (262, 262), (378, 262), (405, 350)], c.deep)  # shoulders
    c.text((320, 205), "?", font(SERIF, 56), CREAM)

def m_notes(c):
    rng = c.rng
    for i in range(5):
        x, y = 130 + i * 92, 250 - (i % 3) * 55 - rng.randint(0, 25)
        col = [c.deep, c.acc, c.mid][i % 3]
        c.ell([x - 26, y - 18, x + 26, y + 18], col)
        c.line([(x + 24, y - 4), (x + 24, y - 95)], col, width=6)
        c.poly([(x + 24, y - 95), (x + 62, y - 78), (x + 62, y - 48), (x + 24, y - 62)], col)
    for i in range(4):
        y = 120 + i * 26
        c.line([(80, y), (560, y)], c.deep + (60,), width=2)

def m_wave(c):
    rng = c.rng
    for i in range(26):
        x = 95 + i * 18
        h = 30 + abs(math.sin(i * 0.75)) * 105 + rng.randint(0, 18)
        col = c.acc if i in (12, 13) else c.deep
        c.rr([x, 200 - h / 2, x + 10, 200 + h / 2], 5, col)
    c.text((320, 330), "NAME THAT TUNE", font(MONO, 21), c.deep)

def m_vinyl(c):
    cx, cy = 300, 198
    c.ell([cx - 132, cy - 132, cx + 132, cy + 132], INK)
    for r in (112, 92, 74):
        c.ell([cx - r, cy - r, cx + r, cy + r], None, outline=CREAM + (70,), width=2)
    c.ell([cx - 48, cy - 48, cx + 48, cy + 48], c.acc)
    c.ell([cx - 9, cy - 9, cx + 9, cy + 9], CREAM)
    c.line([(470, 80), (400, 210)], (90, 90, 90), width=9)
    c.ell([452, 58, 492, 98], c.deep)

def m_sports_grid(c):
    n, tw = 4, 76
    x0, y0 = 320 - n * tw / 2, 200 - n * tw / 2
    rng = c.rng
    for r in range(n):
        for col in range(n):
            x, y = x0 + col * tw, y0 + r * tw
            fill = CREAM if rng.random() < 0.7 else c.mid + (130,)
            c.rect([x, y, x + tw, y + tw], fill, outline=c.deep, width=2)
            if rng.random() < 0.55:
                c.text((x + tw / 2, y + tw / 2), str(rng.randint(1, 99)),
                       font(SANS, 30), c.deep)
    c.ell([x0 + 3 * tw + 8, y0 - 34, x0 + 3 * tw + 62, y0 + 20], (235, 130, 60),
          outline=INK, width=2.5)

def m_puck(c):
    c.ell([215, 235, 425, 320], INK)
    c.rect([215, 262, 425, 320], INK)
    c.ell([215, 235, 425, 292], (60, 60, 66))
    c.text((320, 264), "DAILY", font(MONO, 24), CREAM)
    c.line([(455, 70), (380, 255)], (150, 105, 60), width=13)
    c.line([(380, 255), (300, 285)], (150, 105, 60), width=13)
    for (x, y) in [(150, 120), (205, 85), (110, 185)]:
        c.text((x, y), "✦", font(SANS, 34), c.deep)

def m_basketball(c):
    cx, cy, R = 290, 198, 118
    c.ell([cx - R, cy - R, cx + R, cy + R], (232, 126, 58), outline=INK, width=4)
    c.line([(cx - R, cy), (cx + R, cy)], INK, width=3.5)
    c.line([(cx, cy - R), (cx, cy + R)], INK, width=3.5)
    c.arc([cx - R * 0.55, cy - R, cx + R * 0.55, cy + R], 90, 270, INK, width=3.5)
    c.arc([cx - R * 0.55, cy - R, cx + R * 0.55, cy + R], 270, 90, INK, width=3.5)
    c.rect([445, 95, 545, 165], None, outline=c.deep, width=5)
    c.ell([462, 160, 528, 182], RED, outline=INK, width=3)
    for i in range(4):
        c.line([(468 + i * 18, 180), (482 + i * 12, 238)], CREAM, width=2.5)
        c.line([(522 - i * 18, 180), (508 - i * 12, 238)], CREAM, width=2.5)

def m_clock_photo(c):
    c.rr([130, 70, 400, 330], 8, CREAM, outline=INK + (130,), width=2)
    c.rect([150, 90, 380, 270], c.mid)
    c.ell([320, 108, 362, 150], (245, 205, 90))
    c.poly([(150, 270), (240, 175), (310, 235), (380, 190), (380, 270)], c.deep)
    cx, cy, R = 455, 255, 78
    c.ell([cx - R, cy - R, cx + R, cy + R], CREAM, outline=c.deep, width=6)
    for i in range(12):
        a = i * 30 * math.pi / 180
        c.line([(cx + (R - 14) * math.cos(a), cy + (R - 14) * math.sin(a)),
                (cx + (R - 5) * math.cos(a), cy + (R - 5) * math.sin(a))], INK, width=3)
    c.line([(cx, cy), (cx + 34, cy - 40)], INK, width=6)
    c.line([(cx, cy), (cx - 48, cy + 14)], RED, width=5)
    c.ell([cx - 8, cy - 8, cx + 8, cy + 8], INK)

def m_camera(c):
    c.rr([150, 125, 490, 320], 22, c.deep, outline=INK + (90,), width=2)
    c.rr([255, 92, 385, 140], 12, c.deep)
    c.ell([425, 145, 465, 185], (245, 205, 90), outline=INK, width=2.5)
    cx, cy = 320, 225
    c.ell([cx - 72, cy - 72, cx + 72, cy + 72], INK)
    c.ell([cx - 52, cy - 52, cx + 52, cy + 52], (90, 150, 190))
    c.ell([cx - 30, cy - 30, cx + 30, cy + 30], (40, 70, 110))
    c.ell([cx - 34, cy - 44, cx - 8, cy - 18], CREAM + (200,))

def m_cloche(c):
    c.ell([320 - 150, 105, 320 + 150, 330], c.mid, outline=c.deep, width=4)
    c.rect([170, 218, 470, 330], c.sky)
    c.ell([296, 82, 344, 118], c.deep)
    c.arc([205, 125, 360, 250], 180, 300, CREAM + (190,), width=9)
    c.rr([130, 292, 510, 316], 12, c.deep)
    for x in (235, 320, 405):
        pts = [(x + 14 * math.sin(t / 9), 88 - t) for t in range(0, 46, 6)]
        c.line(pts, c.deep + (140,), width=5)

def m_calendar(c):
    c.rr([175, 70, 465, 340], 14, CREAM, outline=INK + (130,), width=2.5)
    c.rr([175, 70, 465, 140], 14, RED)
    c.rect([175, 118, 465, 140], RED)
    c.text((320, 106), "EVERY DAY", font(SANS, 30), CREAM)
    for x in (235, 405):
        c.rr([x - 9, 48, x + 9, 92], 8, INK)
    rng = c.rng
    for r in range(3):
        for col in range(4):
            x, y = 205 + col * 62, 162 + r * 56
            hl = (r * 4 + col) == 6
            c.rr([x, y, x + 48, y + 42], 8, c.acc if hl else (238, 232, 215),
                 outline=INK + (70,), width=1.2)
            c.text((x + 24, y + 22), str(r * 4 + col + 1), font(SANS, 22),
                   CREAM if hl else INK)

def m_tag(c):
    c.poly([(190, 90), (420, 90), (520, 200), (420, 315), (190, 315)], c.acc,
           outline=INK + (90,))
    c.ell([228, 178, 272, 222], CREAM, outline=INK + (120,), width=2.5)
    c.text((385, 178), "$ ?", font(SERIF, 64), CREAM)
    c.text((385, 248), "GUESS IT", font(MONO, 22), CREAM)
    c.arc([150, 120, 250, 230], 90, 300, c.deep, width=5)

def m_bird(c):
    c.poly([(215, 255), (120, 330), (245, 315)], c.deep)          # tail
    c.ell([205, 150, 435, 320], c.mid)                            # body
    c.ell([360, 95, 478, 213], c.deep)                            # head
    c.poly([(468, 140), (540, 162), (466, 182)], (245, 170, 60))  # beak
    c.ell([425, 132, 449, 156], CREAM)
    c.ell([433, 140, 445, 152], INK)
    c.ell([255, 195, 395, 300], c.acc + (200,))                   # wing
    c.line([(300, 318), (300, 352)], INK, width=5)
    c.line([(345, 318), (345, 352)], INK, width=5)
    c.line([(90, 356), (560, 356)], (120, 85, 55), width=9)

def m_controller(c):
    c.rr([140, 130, 500, 300], 70, c.deep, outline=INK + (90,), width=2.5)
    c.rect([205, 185, 265, 205], CREAM)
    c.rect([225, 165, 245, 225], CREAM)
    for (x, y, col) in [(420, 175, (240, 100, 100)), (455, 205, (245, 200, 80)),
                        (420, 235, (110, 200, 140)), (385, 205, (120, 170, 240))]:
        c.ell([x - 17, y - 17, x + 17, y + 17], col, outline=INK + (80,), width=1.5)
    c.ell([300, 225, 336, 261], INK + (90,))
    c.ell([348, 225, 384, 261], INK + (90,))

def m_pixel(c):
    rng = c.rng
    n, tw = 9, 34
    x0, y0 = 320 - n * tw / 2, 200 - 7 * tw / 2
    shape = ["001000100", "000101000", "001111100", "011011110",
             "111111111", "101111101", "101000101"]
    for r, row in enumerate(shape):
        for col, ch in enumerate(row):
            if ch == "1":
                c.rect([x0 + col * tw, y0 + r * tw, x0 + (col + 1) * tw - 3,
                        y0 + (r + 1) * tw - 3], c.deep)
    c.rect([x0 + 3 * tw, y0 + 3 * tw, x0 + 4 * tw - 3, y0 + 4 * tw - 3], CREAM)
    c.rect([x0 + 5 * tw, y0 + 3 * tw, x0 + 6 * tw - 3, y0 + 4 * tw - 3], CREAM)

def m_swirl(c):
    cx, cy = 320, 198
    for i in range(5):
        r = 128 - i * 24
        c.arc([cx - r, cy - r, cx + r, cy + r], i * 55, i * 55 + 265,
              [c.deep, c.mid, c.acc][i % 3], width=17)
    c.ell([cx - 17, cy - 17, cx + 17, cy + 17], c.deep)
    c.rr([cx - 150, cy - 168, cx + 150, cy - 128], 10, c.deep)
    c.text((cx, cy - 147), "★ ★ ★", font(SANS, 26), CREAM)

def m_ship(c):
    c.poly([(320, 55), (320, 245), (445, 245)], CREAM, outline=INK + (90,))
    c.poly([(308, 85), (308, 245), (215, 245)], c.acc, outline=INK + (90,))
    c.line([(320, 45), (320, 275)], (110, 80, 50), width=8)
    c.poly([(320, 45), (385, 62), (320, 82)], RED)
    c.poly([(165, 272), (475, 272), (430, 332), (215, 332)], (130, 85, 50),
           outline=INK + (90,))
    for i in range(6):
        x = 90 + i * 85
        c.arc([x, 330, x + 70, 362], 180, 360, c.deep, width=5)

def m_burst(c):
    cx, cy = 320, 198
    pts = []
    for i in range(24):
        a = i * math.pi / 12
        r = 148 if i % 2 == 0 else 88
        pts.append((cx + r * math.cos(a), cy + r * math.sin(a) * 0.85))
    c.poly(pts, (245, 190, 60), outline=INK + (90,))
    c.text((cx, cy + 2), "VS", font(SERIF, 72), RED)

def m_sword_shield(c):
    c.poly([(320, 60), (430, 100), (430, 215), (320, 335), (210, 215), (210, 100)],
           c.mid, outline=c.deep)
    c.poly([(320, 85), (405, 115), (405, 208), (320, 305), (235, 208), (235, 115)],
           CREAM + (200,))
    c.poly([(320, 105), (338, 140), (332, 240), (320, 262), (308, 240), (302, 140)],
           (190, 200, 215), outline=INK + (100,))
    c.rect([282, 238, 358, 254], (245, 190, 60), outline=INK + (90,), width=1.5)
    c.rect([312, 254, 328, 292], (120, 85, 55))

def m_gem(c):
    c.poly([(320, 70), (445, 165), (320, 335), (195, 165)], c.mid, outline=c.deep)
    c.poly([(320, 70), (380, 165), (320, 335), (260, 165)], CREAM + (130,))
    c.poly([(195, 165), (445, 165), (320, 70)], c.acc + (170,))
    c.line([(195, 165), (445, 165)], c.deep, width=3)
    for (x, y) in [(150, 110), (500, 95), (485, 285)]:
        c.text((x, y), "✦", font(SANS, 38), c.deep)

def m_paw(c):
    c.ell([245, 205, 395, 330], c.deep)
    for (x, y) in [(215, 165), (285, 125), (360, 125), (428, 168)]:
        c.ell([x - 34, y - 44, x + 34, y + 44], c.deep)
    c.text((320, 272), "?", font(SERIF, 62), CREAM)

def m_road(c, car_color=None):
    # sunset road-trip scene (Milepost / car games)
    c.ell([455, 38, 565, 148], (245, 170, 70))
    c.poly([(0, 250), (150, 150), (300, 250)], c.mid + (160,))
    c.poly([(250, 250), (420, 140), (580, 250)], c.deep + (130,))
    c.rect([0, 248, 640, 400], (225, 190, 140))
    c.poly([(255, 400), (315, 252), (345, 252), (435, 400)], (70, 68, 75))
    for i in range(4):
        y = 268 + i * 34
        w = 3 + i * 2.2
        c.poly([(330 - w, y), (330 + w, y), (330 + w + 2, y + 16 + i * 4),
                (330 - w - 2, y + 16 + i * 4)], (250, 230, 170))
    # signpost
    c.rect([120, 150, 132, 300], (110, 80, 50))
    c.rr([62, 128, 196, 172], 8, c.deep, outline=CREAM, width=2.5)
    c.text((129, 151), "DAILY →", font(SANS, 24), CREAM)
    # simple level sedan
    col = car_color or (235, 120, 45)
    c.rr([400, 272, 565, 318], 16, col, outline=INK + (90,), width=2)
    c.poly([(438, 274), (462, 238), (522, 238), (545, 274)], col, outline=INK + (90,))
    c.poly([(452, 270), (470, 247), (492, 247), (492, 270)], (190, 225, 240))
    c.poly([(500, 270), (500, 247), (518, 247), (533, 270)], (190, 225, 240))
    for x in (438, 528):
        c.ell([x - 21, 300, x + 21, 342], INK)
        c.ell([x - 9, 312, x + 9, 330], (200, 200, 200))

def m_ocean(c):
    for i in range(6):
        y = 78 + i * 52
        col = [(120, 195, 225), (85, 165, 205), (55, 135, 185), (38, 105, 160),
               (26, 78, 130), (18, 55, 100)][i]
        pts = [(0, 400), (0, y)]
        for x in range(0, 641, 40):
            pts.append((x, y + 13 * math.sin(x / 55 + i * 1.4)))
        pts.append((640, 400))
        c.poly(pts, col)
    # fish
    for (x, y, s) in [(215, 215, 1.0), (420, 290, 0.75), (480, 165, 0.55)]:
        c.ell([x - 52 * s, y - 24 * s, x + 52 * s, y + 24 * s], (245, 170, 80))
        c.poly([(x + 45 * s, y), (x + 85 * s, y - 28 * s), (x + 85 * s, y + 28 * s)],
               (235, 140, 60))
        c.ell([x - 36 * s, y - 7 * s, x - 22 * s, y + 7 * s], INK)
    for (x, y, r) in [(150, 130, 9), (175, 95, 6), (520, 240, 8), (545, 205, 5)]:
        c.ell([x - r, y - r, x + r, y + r], None, outline=CREAM + (200,), width=2.5)

def m_lane(c):
    c.rect([0, 235, 640, 400], (125, 185, 105))
    c.ell([70, 55, 180, 165], (250, 210, 110))
    c.poly([(270, 400), (312, 240), (340, 240), (415, 400)], (215, 200, 170))
    for i in range(4):
        y = 262 + i * 36
        c.ell([326 - 4 - i * 2, y, 326 + 4 + i * 2, y + 8 + i * 3], CREAM)
    for (x, y, s) in [(120, 250, 1.0), (510, 235, 1.2), (565, 300, 0.8), (70, 320, 0.75)]:
        c.rect([x - 6 * s, y, x + 6 * s, y + 52 * s], (110, 80, 50))
        c.ell([x - 42 * s, y - 78 * s, x + 42 * s, y + 8 * s], (60, 140, 75))
    # robin
    c.ell([215, 150, 300, 222], (150, 110, 80))
    c.ell([248, 168, 302, 224], (225, 110, 70))
    c.poly([(298, 168), (332, 180), (298, 192)], (245, 170, 60))
    c.ell([278, 160, 292, 174], INK)

def m_iceberg(c):
    c.rect([0, 238, 640, 400], (70, 150, 195))
    for i in range(5):
        y = 262 + i * 30
        pts = [(x, y + 8 * math.sin(x / 48 + i)) for x in range(0, 641, 32)]
        c.line(pts, CREAM + (110,), width=3)
    c.poly([(215, 245), (285, 105), (345, 160), (395, 90), (455, 245)], CREAM,
           outline=(150, 195, 220))
    c.poly([(285, 105), (345, 160), (320, 245), (255, 245)], (205, 232, 245))
    c.poly([(215, 245), (455, 245), (400, 360), (320, 395), (255, 345)],
           (150, 205, 235, 190))
    c.text((320, 320), "?", font(SERIF, 54), CREAM)

def m_balloon(c):
    cx, cy = 320, 158
    stripes = [RED, (245, 190, 60), c.mid, CREAM, c.deep]
    for i, col in enumerate(stripes):
        x0 = cx - 105 + i * 42
        c.ell([x0, cy - 105, x0 + 84, cy + 105], col)
    c.ell([cx - 105, cy - 105, cx + 105, cy + 105], None, outline=INK + (80,), width=2)
    c.line([(cx - 62, cy + 82), (cx - 30, cy + 150)], INK, width=3)
    c.line([(cx + 62, cy + 82), (cx + 30, cy + 150)], INK, width=3)
    c.rr([cx - 36, cy + 148, cx + 36, cy + 192], 8, (150, 105, 60), outline=INK + (90,), width=2)
    for (x, y) in [(120, 110), (520, 90), (150, 300), (505, 285)]:
        c.ell([x - 42, y - 17, x + 42, y + 17], CREAM + (220,))
        c.ell([x - 24, y - 30, x + 24, y + 12], CREAM + (220,))

MOTIFS = {
    "milepost": lambda c: m_road(c),
    "krillion": m_ocean, "boreen": m_lane, "icillion": m_iceberg,
    "carillion": lambda c: m_road(c, (60, 110, 180)), "noillirk": m_balloon,
    "wordle": lambda c: m_tiles(c, 4, 5), "connections": m_groups,
    "strands": m_path, "spelling-bee": m_hex, "letter-boxed": m_box,
    "the-mini": m_crossword, "crossclimb": m_ladder, "semantle": m_rings,
    "contexto": m_rings, "redactle": m_redacted,
    "squardle": lambda c: m_tiles(c, 4, 4), "octordle": lambda c: m_tiles(c, 3, 6),
    "waffle": lambda c: m_tiles(c, 4, 4), "squaredle": lambda c: m_tiles(c, 4, 5),
    "queens": m_crown_grid, "tango": m_sunmoon, "zip": lambda c: m_path(c, False),
    "pips": m_domino, "mini-sudoku": m_sudoku, "nerdle": m_equation,
    "mathler": m_equation,
    "globle": m_globe, "worldle": m_silhouette, "statele": m_signpost,
    "tradle": m_ship, "flagle": m_flag, "travle": m_route,
    "countryle": lambda c: (m_globe(c), pin(c, 470, 285, 1.15)),
    "geoguessr-daily": m_signpost, "seterra": m_compass,
    "framed": lambda c: m_film(c), "framed-one-frame": lambda c: m_film(c, True),
    "moviedle": m_clapper, "actorle": m_spotlight, "bandle": m_notes,
    "heardle-decades": m_wave, "spotle": m_vinyl,
    "immaculate-grid": m_sports_grid, "puckdoku": m_puck, "poeltl": m_basketball,
    "pinpoint": lambda c: (m_rings(c), pin(c, 320, 128, 1.0)),
    "timeguessr": m_clock_photo, "chronophoto": m_camera,
    "foodguessr": m_cloche, "daily-dozen": m_calendar, "costcodle": m_tag,
    "birdle": m_bird,
    "pokedoku": m_paw, "guess-the-game": m_controller, "gamedle": m_pixel,
    "narutodle": m_swirl, "onepiecedle": m_ship, "smashdle": m_burst,
    "loldle": m_sword_shield, "dotadle": m_gem,
}
CAT_FALLBACK = {"Word": lambda c: m_tiles(c), "Logic": m_sudoku,
                "Geography": m_globe, "Movies and music": m_notes,
                "Sports": m_sports_grid, "Trivia and guessing": m_rings,
                "Fandom": m_controller, "Rare answers": m_road}

def main():
    os.makedirs(OUT, exist_ok=True)
    games = json.load(open(os.path.join(ROOT, "games.json")))
    total = 0
    for g in games:
        c = Ctx(g)
        c.background()
        MOTIFS.get(g["slug"], CAT_FALLBACK[g["category"]])(c)
        path = c.finish()
        total += os.path.getsize(path)
    print(f"{len(games)} thumbnails, avg {total//len(games)//1024} KB, total {total//1024} KB")

if __name__ == "__main__":
    main()
