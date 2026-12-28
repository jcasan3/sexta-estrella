# -*- coding: utf-8 -*-
"""Render v2: fondos animados estilo Vice City (ilustración original), tipografía grande,
transiciones, sacudidas y subtítulos palabra a palabra. 1080x1920 a 30 fps."""
import json, math, os, subprocess, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageChops
sys.path.insert(0, os.path.dirname(__file__))
from content2 import VIDEOS2, CHANNEL, HANDLE

ROOT = os.environ.get("SE_ROOT", os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
W, H, FPS = 1080, 1920, 30
FONTS = os.path.join(ROOT, "fonts")
GF = "/usr/share/fonts/truetype/google-fonts/"
_fc = {}
def F(size, kind="anton"):
    path = {"anton": f"{FONTS}/Anton-Regular.ttf", "black": f"{FONTS}/Poppins-Black.ttf",
            "xbold": f"{FONTS}/Poppins-ExtraBold.ttf", "bold": f"{GF}Poppins-Bold.ttf"}[kind]
    k = (size, kind)
    if k not in _fc: _fc[k] = ImageFont.truetype(path, size)
    return _fc[k]

YEL = (255, 214, 64); PINK = (255, 64, 160); CYAN = (64, 230, 255); WHITE = (255, 255, 255)
RED = (255, 52, 72); GREEN = (60, 230, 120); GREY = (190, 190, 210); BLACK = (0, 0, 0)
rng = np.random.default_rng(11)

def ease(x): x = max(0.0, min(1.0, x)); return 1 - (1 - x) ** 3
def back(x):
    x = max(0.0, min(1.0, x)); c = 2.2; return 1 + (c + 1) * (x - 1) ** 3 + c * (x - 1) ** 2
def lerp(a, b, t): return a + (b - a) * t

def grad(h, stops, w=1):
    ys = np.linspace(0, 1, h)[:, None]; out = np.zeros((h, 3), np.float32)
    for (p0, c0), (p1, c1) in zip(stops[:-1], stops[1:]):
        m = ((ys[:, 0] >= p0) & (ys[:, 0] <= p1)); t = ((ys[:, 0] - p0) / max(1e-6, p1 - p0))[m][:, None]
        out[m] = np.array(c0) * (1 - t) + np.array(c1) * t
    return Image.fromarray(np.repeat(out[:, None, :], w, axis=1).astype(np.uint8), "RGB").convert("RGBA")

def glow(img, r=18, k=1.0):
    g = img.filter(ImageFilter.GaussianBlur(r))
    if k != 1: g.putalpha(g.getchannel("A").point(lambda a: min(255, int(a * k))))
    out = Image.new("RGBA", img.size, (0, 0, 0, 0)); out.alpha_composite(g); out.alpha_composite(img); return out

# ---------------- fondos (ilustración original) ----------------
EXT = 1500  # ancho de las capas para el paneo
def palm(h, lean=0.0, color=(10, 4, 22, 255)):
    im = Image.new("RGBA", (int(h * 0.9), h), (0, 0, 0, 0)); d = ImageDraw.Draw(im); cx = im.width // 2
    pts = []
    for i in range(40):
        t = i / 39; x = cx + lean * h * 0.25 * t ** 2; y = h - t * h * 0.82; pts.append((x, y))
    for i in range(len(pts) - 1):
        wdt = int(lerp(h * 0.05, h * 0.025, i / 39)); d.line([pts[i], pts[i + 1]], fill=color, width=wdt)
    tx, ty = pts[-1]
    for a in range(9):
        ang = -math.pi + a * math.pi / 8 + 0.15 * math.sin(a); L = h * (0.38 + 0.08 * (a % 3))
        seg = []
        for j in range(16):
            s = j / 15; seg.append((tx + math.cos(ang) * L * s, ty + math.sin(ang) * L * s * 0.55 + (s ** 2) * L * 0.35))
        for j in range(len(seg) - 1):
            d.line([seg[j], seg[j + 1]], fill=color, width=max(3, int(h * 0.03 * (1 - j / 16))))
            if j % 2 == 0:
                px, py = seg[j]; d.line([(px, py), (px + 14 * math.cos(ang + 1.3), py + 26)], fill=color, width=4)
    return im

def skyline(w, h, base, n, hmin, hmax, col, win=None, neon=None, seed=0):
    r = np.random.default_rng(seed); im = Image.new("RGBA", (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im); x = 0
    while x < w:
        bw = int(r.uniform(60, 150)); bh = int(r.uniform(hmin, hmax)); top = base - bh
        d.rectangle([x, top, x + bw, base], fill=col)
        if r.random() < 0.3: d.rectangle([x + bw * 0.4, top - 40, x + bw * 0.45, top], fill=col)
        if neon is not None and r.random() < 0.45:
            d.line([(x, top), (x + bw, top)], fill=neon + (255,), width=4)
        if win:
            for wy in range(int(top + 14), int(base - 10), 22):
                for wx in range(int(x + 8), int(x + bw - 8), 16):
                    if r.random() < 0.28: d.rectangle([wx, wy, wx + 6, wy + 9], fill=win[r.integers(len(win))] + (int(r.uniform(140, 255)),))
        x += bw + int(r.uniform(2, 14))
    return im

class Scenes:
    def __init__(self):
        self.c = {}
    def get(self, name):
        if name not in self.c: self.c[name] = getattr(self, "mk_" + name)()
        return self.c[name]

    def mk_city(self):
        sky = grad(H, [(0, (8, 2, 30)), (0.38, (40, 8, 80)), (0.6, (160, 30, 120)), (0.66, (255, 120, 90)), (1, (20, 6, 40))], EXT)
        d = ImageDraw.Draw(sky)
        for _ in range(140):
            x, y = rng.uniform(0, EXT), rng.uniform(0, 800); r = rng.choice([1, 1, 2]); d.ellipse([x - r, y - r, x + r, y + r], fill=(255, 255, 255, int(rng.uniform(80, 200))))
        sun = Image.new("RGBA", (EXT, H), (0, 0, 0, 0)); ImageDraw.Draw(sun).ellipse([EXT / 2 - 260, 1000, EXT / 2 + 260, 1520], fill=(255, 150, 80, 200))
        sky.alpha_composite(sun.filter(ImageFilter.GaussianBlur(60)))
        far = skyline(EXT, H, 1270, 0, 160, 420, (70, 20, 110, 255), seed=1, neon=PINK)
        near = skyline(EXT, H, 1270, 0, 90, 300, (22, 6, 42, 255), win=[YEL, CYAN, (255, 140, 200)], seed=2, neon=CYAN)
        water = grad(H - 1270, [(0, (40, 10, 70)), (1, (6, 2, 18))], EXT)
        refl = Image.alpha_composite(far, near).crop((0, 1270 - 420, EXT, 1270)).transpose(Image.FLIP_TOP_BOTTOM)
        refl.putalpha(refl.getchannel("A").point(lambda a: a // 3)); water.alpha_composite(refl.resize((EXT, H - 1270)).filter(ImageFilter.GaussianBlur(3)))
        palms = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        palms.alpha_composite(palm(980, 0.5), (-260, 1000)); palms.alpha_composite(palm(860, -0.6).transpose(Image.FLIP_LEFT_RIGHT), (W - 560, 1120))
        return dict(sky=sky, far=far, near=near, water=water, palms=palms)

    def mk_beach(self):
        sky = grad(H, [(0, (40, 10, 90)), (0.35, (220, 60, 130)), (0.58, (255, 170, 80)), (0.62, (255, 220, 140)), (1, (255, 220, 140))], EXT)
        sun = Image.new("RGBA", (600, 600), (0, 0, 0, 0)); sd = ImageDraw.Draw(sun)
        for i in range(600):
            t = i / 600; sd.line([(0, i), (600, i)], fill=(255, int(lerp(240, 80, t)), int(lerp(120, 140, t)), 255))
        m = Image.new("L", (600, 600), 0); md = ImageDraw.Draw(m); md.ellipse([0, 0, 599, 599], fill=255)
        for k in range(8): yy = 300 + k * 36; md.rectangle([0, yy, 600, yy + 5 + k * 3], fill=0)
        sun.putalpha(m); sky.alpha_composite(glow(sun, 40), (EXT // 2 - 300, 640))
        sea = grad(H - 1180, [(0, (60, 30, 120)), (0.5, (30, 90, 150)), (1, (20, 140, 160))], EXT)
        sand = grad(380, [(0, (255, 200, 140)), (1, (230, 150, 110))], EXT)
        palms = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        palms.alpha_composite(palm(1250, 0.7, (20, 6, 30, 255)), (-420, 760)); palms.alpha_composite(palm(1050, -0.5, (20, 6, 30, 255)).transpose(Image.FLIP_LEFT_RIGHT), (W - 620, 900))
        return dict(sky=sky, sea=sea, sand=sand, palms=palms)

    def mk_highway(self):
        sky = grad(H, [(0, (6, 2, 24)), (0.42, (50, 10, 90)), (0.52, (255, 80, 140)), (0.56, (30, 8, 50)), (1, (10, 4, 20))], EXT)
        city = skyline(EXT, H, 1000, 0, 60, 230, (30, 8, 60, 255), win=[YEL, CYAN], seed=5, neon=PINK)
        car = Image.new("RGBA", (620, 330), (0, 0, 0, 0)); d = ImageDraw.Draw(car)
        d.rounded_rectangle([40, 90, 580, 300], radius=40, fill=(14, 6, 24, 255)); d.polygon([(120, 95), (180, 10), (440, 10), (500, 95)], fill=(14, 6, 24, 255))
        d.polygon([(150, 92), (196, 28), (424, 28), (470, 92)], fill=(60, 30, 90, 255))
        tl = Image.new("RGBA", car.size, (0, 0, 0, 0)); td = ImageDraw.Draw(tl)
        td.rounded_rectangle([60, 150, 230, 185], radius=12, fill=RED + (255,)); td.rounded_rectangle([390, 150, 560, 185], radius=12, fill=RED + (255,))
        car.alpha_composite(glow(tl, 22, 2.0)); d.rounded_rectangle([250, 210, 370, 245], radius=6, fill=(230, 230, 230, 255))
        d.rectangle([70, 290, 160, 330], fill=(5, 2, 8, 255)); d.rectangle([460, 290, 550, 330], fill=(5, 2, 8, 255))
        return dict(sky=sky, city=city, car=car)

    def mk_police(self):
        c = self.get("city"); base = Image.alpha_composite(c["sky"], c["far"]); base.alpha_composite(c["near"])
        dark = Image.new("RGBA", base.size, (0, 0, 10, 150)); base.alpha_composite(dark)
        red = Image.new("RGBA", (W, H), (0, 0, 0, 0)); ImageDraw.Draw(red).ellipse([-500, 300, 600, 1700], fill=(255, 20, 40, 150))
        blue = Image.new("RGBA", (W, H), (0, 0, 0, 0)); ImageDraw.Draw(blue).ellipse([480, 300, 1580, 1700], fill=(30, 80, 255, 150))
        return dict(base=base, red=red.filter(ImageFilter.GaussianBlur(120)), blue=blue.filter(ImageFilter.GaussianBlur(120)), water=c["water"])

    def mk_map(self):
        MW, MH = 1800, 2600
        im = grad(MH, [(0, (6, 20, 50)), (1, (4, 10, 30))], MW); d = ImageDraw.Draw(im)
        for x in range(0, MW, 90): d.line([(x, 0), (x, MH)], fill=(40, 120, 180, 50), width=2)
        for y in range(0, MH, 90): d.line([(0, y), (MW, y)], fill=(40, 120, 180, 50), width=2)
        land = [(150, 520), (700, 470), (900, 560), (1180, 540), (1380, 600), (1420, 760), (1460, 1000), (1520, 1260), (1560, 1500),
                (1600, 1760), (1560, 1990), (1440, 2120), (1300, 2060), (1210, 1900), (1110, 1720), (1000, 1560), (960, 1380), (900, 1180),
                (860, 960), (760, 820), (560, 760), (360, 790), (160, 740)]
        lay = Image.new("RGBA", (MW, MH), (0, 0, 0, 0)); ld = ImageDraw.Draw(lay)
        ld.polygon(land, fill=(30, 150, 120, 255))
        for i, (x, y) in enumerate([(1330, 2200), (1240, 2270), (1140, 2320), (1030, 2350), (920, 2360)]):
            ld.ellipse([x - 34 + i * 3, y - 18, x + 34, y + 18], fill=(30, 150, 120, 255))
        edge = Image.new("RGBA", (MW, MH), (0, 0, 0, 0)); ImageDraw.Draw(edge).line(land + [land[0]], fill=CYAN + (255,), width=8)
        im.alpha_composite(glow(edge, 16)); im.alpha_composite(lay)
        sw = Image.new("RGBA", (MW, MH), (0, 0, 0, 0)); ImageDraw.Draw(sw).ellipse([1150, 1550, 1450, 1950], fill=(20, 100, 70, 200)); im.alpha_composite(sw.filter(ImageFilter.GaussianBlur(30)))
        pins = [(1500, 1820), (1180, 2300), (1290, 1760), (380, 640), (1050, 900), (1240, 700)]
        return dict(map=im, pins=pins, size=(MW, MH))

    def mk_night(self):
        sky = grad(H, [(0, (2, 4, 18)), (0.45, (10, 20, 50)), (0.62, (30, 50, 70)), (0.68, (8, 18, 26)), (1, (2, 6, 10))], EXT)
        d = ImageDraw.Draw(sky)
        for _ in range(260):
            x, y = rng.uniform(0, EXT), rng.uniform(0, 1100); r = rng.choice([1, 1, 1, 2]); d.ellipse([x - r, y - r, x + r, y + r], fill=(255, 255, 255, int(rng.uniform(60, 230))))
        moon = Image.new("RGBA", (520, 520), (0, 0, 0, 0)); ImageDraw.Draw(moon).ellipse([110, 110, 410, 410], fill=(235, 240, 255, 255))
        md = ImageDraw.Draw(moon)
        for cx, cy, r in ((200, 210, 30), (300, 300, 22), (250, 330, 14)): md.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(205, 212, 235, 255))
        sky.alpha_composite(glow(moon, 50, 1.2), (EXT // 2 + 80, 200))
        trees = Image.new("RGBA", (EXT, H), (0, 0, 0, 0)); td = ImageDraw.Draw(trees); r = np.random.default_rng(21)
        x = 0
        while x < EXT:
            h = r.uniform(250, 620); w = r.uniform(18, 34); base = 1240
            td.rectangle([x, base - h, x + w, base], fill=(3, 8, 10, 255))
            for k in range(6):
                yy = base - h + k * h / 7; ww = (40 + 22 * k) * r.uniform(0.7, 1.2)
                td.ellipse([x + w / 2 - ww, yy - 26, x + w / 2 + ww, yy + 26], fill=(3, 8, 10, 255))
            x += r.uniform(70, 190)
        water = grad(H - 1240, [(0, (10, 22, 34)), (1, (2, 4, 8))], EXT)
        refl = trees.crop((0, 1240 - 620, EXT, 1240)).transpose(Image.FLIP_TOP_BOTTOM)
        refl.putalpha(refl.getchannel("A").point(lambda a: a // 4)); water.alpha_composite(refl.resize((EXT, H - 1240)).filter(ImageFilter.GaussianBlur(4)))
        fog = Image.new("RGBA", (EXT, H), (0, 0, 0, 0)); fd = ImageDraw.Draw(fog)
        for k in range(9): fd.ellipse([k * 180 - 200, 1120 + (k % 3) * 40, k * 180 + 260, 1300 + (k % 3) * 40], fill=(150, 190, 210, 60))
        ufo = Image.new("RGBA", (560, 1400), (0, 0, 0, 0)); ud = ImageDraw.Draw(ufo)
        ud.polygon([(250, 120), (310, 120), (520, 1400), (40, 1400)], fill=(190, 255, 230, 60))
        ud.ellipse([110, 70, 450, 170], fill=(40, 50, 70, 255), outline=(150, 255, 220, 255), width=6); ud.ellipse([200, 20, 360, 110], fill=(120, 230, 210, 220))
        for i in range(6): ud.ellipse([135 + i * 55, 115, 155 + i * 55, 135], fill=YEL + (255,))
        return dict(sky=sky, trees=trees, water=water, fog=fog.filter(ImageFilter.GaussianBlur(40)), ufo=glow(ufo, 25, 1.2))

    def mk_studio(self):
        """Cuarto gamer nocturno (ilustración original): pared con LEDs, tele con atardecer synthwave, consola y mando."""
        wall = grad(H, [(0, (10, 4, 26)), (0.5, (24, 8, 52)), (0.7, (14, 6, 30)), (1, (4, 2, 10))], EXT); d = ImageDraw.Draw(wall)
        for x in range(0, EXT, 120): d.line([(x, 0), (x, 1180)], fill=(255, 255, 255, 10), width=2)
        shelf = Image.new("RGBA", (EXT, H), (0, 0, 0, 0)); sd = ImageDraw.Draw(shelf); r = np.random.default_rng(7)
        for sx in (60, EXT - 420):
            for k in range(3):
                y = 360 + k * 230; sd.rectangle([sx, y, sx + 360, y + 16], fill=(40, 20, 70, 255))
                x = sx + 20
                while x < sx + 330:
                    w = r.uniform(30, 70); h = r.uniform(60, 170); col = [PINK, CYAN, YEL, (140, 90, 255)][int(r.integers(4))]
                    sd.rounded_rectangle([x, y - h, x + w, y], radius=8, fill=(20, 10, 40, 255), outline=col + (200,), width=4); x += w + r.uniform(12, 30)
        tv = Image.new("RGBA", (860, 520), (0, 0, 0, 0)); td = ImageDraw.Draw(tv)
        scr = grad(460, [(0, (40, 10, 90)), (0.55, (255, 70, 150)), (0.62, (255, 190, 90)), (0.63, (30, 10, 60)), (1, (10, 4, 30))], 800)
        sdd = ImageDraw.Draw(scr); sdd.ellipse([280, 120, 520, 360], fill=(255, 190, 90, 255))
        for k in range(7): yy = 245 + k * 16; sdd.rectangle([270, yy, 530, yy + 3 + k], fill=(255, 70, 150, 255))
        for k in range(12):
            z = k / 12; yy = 290 + 170 * z ** 1.6; sdd.line([(0, yy), (800, yy)], fill=(255, 80, 200, 160), width=2)
        for k in range(-8, 9): sdd.line([(400 + k * 30, 290), (400 + k * 140, 460)], fill=(255, 80, 200, 140), width=2)
        td.rounded_rectangle([0, 0, 860, 520], radius=26, fill=(6, 4, 10, 255)); tv.alpha_composite(scr, (30, 30))
        desk = grad(H - 1430, [(0, (30, 14, 50)), (1, (8, 4, 14))], EXT)
        pad = Image.new("RGBA", (360, 220), (0, 0, 0, 0)); pd = ImageDraw.Draw(pad)
        pd.ellipse([0, 40, 170, 220], fill=(16, 10, 26, 255)); pd.ellipse([190, 40, 360, 220], fill=(16, 10, 26, 255)); pd.rounded_rectangle([60, 30, 300, 150], radius=60, fill=(16, 10, 26, 255))
        pd.rounded_rectangle([130, 56, 230, 76], radius=8, fill=CYAN + (255,))
        for cx, cy in ((90, 100), (270, 100)): pd.ellipse([cx - 18, cy - 18, cx + 18, cy + 18], fill=(60, 50, 80, 255))
        return dict(wall=wall, shelf=shelf, tv=tv, desk=desk, pad=pad)

    def mk_island(self):
        """Isla nocturna (ilustración original): mar oscuro, colina con puerta de búnker y faro."""
        sky = grad(H, [(0, (2, 6, 20)), (0.4, (8, 24, 48)), (0.6, (20, 60, 80)), (0.64, (6, 16, 24)), (1, (2, 6, 10))], EXT)
        d = ImageDraw.Draw(sky); r = np.random.default_rng(31)
        for _ in range(220):
            x, y = r.uniform(0, EXT), r.uniform(0, 1000); rr = r.choice([1, 1, 2]); d.ellipse([x - rr, y - rr, x + rr, y + rr], fill=(255, 255, 255, int(r.uniform(60, 220))))
        isl = Image.new("RGBA", (EXT, H), (0, 0, 0, 0)); idr = ImageDraw.Draw(isl)
        pts = [(0, 1230)] + [(x, 1230 - 330 * math.exp(-((x - 820) / 330) ** 2) - 60 * math.exp(-((x - 300) / 160) ** 2)) for x in range(0, EXT + 1, 20)] + [(EXT, 1230)]
        idr.polygon(pts, fill=(4, 12, 14, 255))
        idr.rectangle([1180, 820, 1196, 1180], fill=(4, 12, 14, 255)); idr.polygon([(1166, 820), (1210, 820), (1188, 780)], fill=(4, 12, 14, 255))
        door = Image.new("RGBA", (EXT, H), (0, 0, 0, 0)); dd = ImageDraw.Draw(door)
        dd.rounded_rectangle([770, 1050, 870, 1180], radius=10, fill=(40, 160, 90, 255)); dd.rectangle([886, 1090, 916, 1130], fill=(255, 220, 90, 255))
        isl.alpha_composite(glow(door, 26, 1.5))
        water = grad(H - 1230, [(0, (10, 30, 44)), (1, (2, 6, 10))], EXT)
        return dict(sky=sky, isl=isl, water=water)

    def mk_stage(self):
        """Escenario de gala (ilustración original): telón, suelo brillante y trofeo genérico."""
        bg = grad(H, [(0, (6, 2, 14)), (0.5, (30, 8, 40)), (0.72, (12, 4, 20)), (1, (4, 2, 8))], W)
        d = ImageDraw.Draw(bg)
        for x in range(0, W, 54): d.line([(x, 0), (x, 1300)], fill=(80, 10, 50, 90), width=22)
        floor = grad(H - 1300, [(0, (40, 20, 60)), (1, (6, 2, 12))], W); fd = ImageDraw.Draw(floor)
        for k in range(10): fd.line([(0, 30 + k * 62), (W, 30 + k * 62)], fill=(255, 200, 120, 25), width=2)
        tro = Image.new("RGBA", (360, 520), (0, 0, 0, 0)); td = ImageDraw.Draw(tro)
        td.polygon(star_pts(180, 150, 130), fill=YEL + (255,), outline=(120, 80, 0, 255)); td.rectangle([160, 260, 200, 400], fill=(230, 170, 40, 255))
        td.rounded_rectangle([90, 400, 270, 470], radius=12, fill=(200, 140, 30, 255)); td.rectangle([60, 470, 300, 520], fill=(30, 20, 40, 255))
        tro = tro.resize((216, 312), Image.LANCZOS)
        return dict(bg=bg, floor=floor, tro=glow(tro, 24, 1.0))

    def mk_sewer(self):
        """Desagüe nocturno (ilustración original): muro de hormigón, boca de túnel y agua verde fluorescente."""
        wall = grad(H, [(0, (4, 8, 14)), (0.35, (18, 26, 30)), (0.7, (26, 34, 36)), (1, (6, 10, 12))], EXT); d = ImageDraw.Draw(wall); r = np.random.default_rng(41)
        for y in range(120, 1400, 110): d.line([(0, y), (EXT, y)], fill=(0, 0, 0, 60), width=4)
        for _ in range(900):
            x, y = r.uniform(0, EXT), r.uniform(0, 1500); d.point((x, y), fill=(60, 70, 70, 255))
        for k in range(18):
            x = r.uniform(0, EXT); d.line([(x, 0), (x + r.uniform(-30, 30), r.uniform(120, 420))], fill=(20, 40, 30, 200), width=int(r.uniform(4, 12)))
        cx = EXT // 2; tun = Image.new("RGBA", (EXT, H), (0, 0, 0, 0)); td = ImageDraw.Draw(tun)
        td.ellipse([cx - 470, 560, cx + 470, 1500], fill=(70, 80, 78, 255)); td.ellipse([cx - 400, 630, cx + 400, 1430], fill=(2, 6, 4, 255))
        for k in range(6): td.ellipse([cx - 400 + k * 40, 630 + k * 40, cx + 400 - k * 40, 1430 - k * 40], outline=(20, 60, 30, 120 - k * 18), width=6)
        g = Image.new("RGBA", (EXT, H), (0, 0, 0, 0)); ImageDraw.Draw(g).ellipse([cx - 300, 1180, cx + 300, 1450], fill=(80, 255, 120, 150))
        tun.alpha_composite(g.filter(ImageFilter.GaussianBlur(60)))
        water = grad(H - 1360, [(0, (40, 200, 90)), (0.5, (20, 120, 60)), (1, (6, 40, 20))], EXT)
        bank = Image.new("RGBA", (EXT, H), (0, 0, 0, 0)); bd = ImageDraw.Draw(bank)
        bd.polygon([(0, 1360), (cx - 380, 1360), (cx - 700, H), (0, H)], fill=(12, 30, 16, 255)); bd.polygon([(EXT, 1360), (cx + 380, 1360), (cx + 700, H), (EXT, H)], fill=(12, 30, 16, 255))
        for k in range(160):
            x = r.uniform(0, EXT); y = r.uniform(1360, H); 
            if abs(x - cx) < 380 + (y - 1360) * 0.57: continue
            bd.line([(x, y), (x + r.uniform(-12, 12), y - r.uniform(20, 60))], fill=(30, 80, 40, 255), width=4)
        return dict(wall=wall, tun=tun, water=water, bank=bank)

    def mk_motel(self):
        """Motel de dos plantas de noche (ilustración original): pasarela, escalera y letrero de neón."""
        sky = grad(H, [(0, (6, 2, 22)), (0.4, (40, 8, 70)), (0.55, (120, 30, 100)), (1, (10, 4, 20))], EXT)
        d = ImageDraw.Draw(sky); r = np.random.default_rng(51)
        for _ in range(120):
            x, y = r.uniform(0, EXT), r.uniform(0, 500); d.ellipse([x - 1, y - 1, x + 1, y + 1], fill=(255, 255, 255, int(r.uniform(80, 200))))
        b = Image.new("RGBA", (EXT, H), (0, 0, 0, 0)); bd = ImageDraw.Draw(b)
        bd.rectangle([0, 620, EXT, 1460], fill=(236, 200, 170, 255)); bd.rectangle([0, 600, EXT, 640], fill=(60, 170, 170, 255))
        bd.rectangle([0, 1020, EXT, 1050], fill=(60, 170, 170, 255))
        for fl, y0 in ((0, 700), (1, 1110)):
            for k in range(9):
                x = 40 + k * 170
                bd.rectangle([x, y0, x + 80, y0 + 250], fill=(70, 150, 150, 255) if (k + fl) % 3 else (230, 120, 90, 255)); bd.ellipse([x + 60, y0 + 120, x + 72, y0 + 132], fill=YEL + (255,))
                bd.rectangle([x + 100, y0 + 40, x + 150, y0 + 130], fill=(255, 230, 160, 255) if (k * 7 + fl) % 4 else (40, 40, 60, 255))
        for x in range(0, EXT, 36): bd.line([(x, 960), (x, 1020)], fill=(40, 40, 50, 255), width=5)
        bd.line([(0, 960), (EXT, 960)], fill=(40, 40, 50, 255), width=8)
        bd.polygon([(1290, 1020), (1340, 1020), (1480, 1460), (1430, 1460)], fill=(80, 70, 70, 255))
        for k in range(10): y = 1050 + k * 41; x = 1300 + (y - 1020) * 0.32; bd.line([(x, y), (x + 70, y)], fill=(40, 30, 30, 255), width=6)
        street = grad(H - 1460, [(0, (40, 30, 50)), (1, (8, 4, 14))], EXT)
        neon = Image.new("RGBA", (520, 220), (0, 0, 0, 0)); nd = ImageDraw.Draw(neon)
        nd.rounded_rectangle([10, 10, 510, 210], radius=30, outline=PINK + (255,), width=10); f = F(130); nd.text((260 - f.getlength("MOTEL") / 2, 20), "MOTEL", font=f, fill=PINK)
        palms = Image.new("RGBA", (W, H), (0, 0, 0, 0)); palms.alpha_composite(palm(1000, 0.5, (12, 4, 20, 255)), (-330, 900))
        return dict(sky=sky, b=b, street=street, neon=glow(neon, 26, 1.6), neon_off=neon, palms=palms)

    def mk_lab(self):
        """Laboratorio secreto bajo tierra (ilustración original): pasillo, rejilla y tubo de cristal con líquido verde."""
        bg = grad(H, [(0, (4, 8, 20)), (0.5, (12, 26, 50)), (1, (2, 4, 10))], W); d = ImageDraw.Draw(bg)
        for k in range(14):
            z = k / 14; y = 1150 + 770 * z ** 1.7; d.line([(0, y), (W, y)], fill=(60, 200, 255, 70), width=2)
        for k in range(-9, 10): d.line([(540 + k * 20, 1150), (540 + k * 170, H)], fill=(60, 200, 255, 60), width=2)
        for x in (60, W - 240):
            for k in range(5): d.rounded_rectangle([x, 300 + k * 160, x + 180, 420 + k * 160], radius=10, fill=(14, 30, 50, 255), outline=(60, 200, 255, 120), width=3)
        tube = Image.new("RGBA", (360, 1000), (0, 0, 0, 0)); td = ImageDraw.Draw(tube)
        td.rounded_rectangle([40, 60, 320, 920], radius=120, fill=(60, 255, 140, 90), outline=(200, 255, 230, 220), width=10)
        td.rectangle([10, 0, 350, 70], fill=(50, 60, 80, 255)); td.rectangle([10, 920, 350, 1000], fill=(50, 60, 80, 255))
        return dict(bg=bg, tube=glow(tube, 30, 1.2))

    def mk_farm(self):
        """Granja al atardecer (ilustración original): campo arado, granero rojo, silo y tractor."""
        sky = grad(H, [(0, (30, 8, 60)), (0.35, (200, 60, 110)), (0.55, (255, 150, 80)), (0.62, (255, 200, 120)), (1, (255, 200, 120))], EXT)
        sun = Image.new("RGBA", (EXT, H), (0, 0, 0, 0)); ImageDraw.Draw(sun).ellipse([EXT / 2 - 200, 900, EXT / 2 + 200, 1300], fill=(255, 210, 120, 230))
        sky.alpha_composite(glow(sun, 50, 1.0))
        hills = Image.new("RGBA", (EXT, H), (0, 0, 0, 0)); d = ImageDraw.Draw(hills)
        d.polygon([(0, 1120)] + [(x, 1120 - 60 * math.sin(x / 260) - 30 * math.sin(x / 90)) for x in range(0, EXT + 20, 20)] + [(EXT, H), (0, H)], fill=(60, 30, 50, 255))
        bx = 900; d.polygon([(bx, 1100), (bx + 170, 980), (bx + 340, 1100)], fill=(120, 20, 30, 255)); d.rectangle([bx + 10, 1100, bx + 330, 1300], fill=(170, 30, 40, 255))
        d.rectangle([bx + 120, 1170, bx + 220, 1300], fill=(70, 10, 20, 255)); d.line([(bx + 120, 1170), (bx + 220, 1300)], fill=(240, 230, 220, 255), width=6); d.line([(bx + 220, 1170), (bx + 120, 1300)], fill=(240, 230, 220, 255), width=6)
        d.rounded_rectangle([bx + 360, 940, bx + 450, 1300], radius=40, fill=(150, 150, 170, 255)); d.ellipse([bx + 360, 900, bx + 450, 980], fill=(170, 170, 190, 255))
        field = Image.new("RGBA", (EXT, H - 1260), (0, 0, 0, 0)); fd = ImageDraw.Draw(field)
        fd.rectangle([0, 0, EXT, H], fill=(90, 50, 30, 255))
        for k in range(-30, 31): fd.line([(EXT / 2 + k * 20, 0), (EXT / 2 + k * 160, H - 1260)], fill=(60, 30, 18, 255), width=6)
        tr = Image.new("RGBA", (520, 330), (0, 0, 0, 0)); td = ImageDraw.Draw(tr)
        td.rectangle([150, 60, 330, 200], fill=(40, 140, 60, 255)); td.rectangle([170, 80, 310, 150], fill=(150, 220, 255, 200))
        td.rectangle([60, 150, 400, 240], fill=(40, 140, 60, 255)); td.rectangle([380, 110, 400, 150], fill=(30, 30, 30, 255))
        td.ellipse([60, 170, 220, 330], fill=(25, 20, 20, 255)); td.ellipse([105, 215, 175, 285], fill=(240, 200, 60, 255))
        td.ellipse([320, 220, 420, 320], fill=(25, 20, 20, 255)); td.ellipse([350, 250, 390, 290], fill=(240, 200, 60, 255))
        td.rectangle([0, 160, 60, 260], fill=(110, 70, 40, 255)); td.rectangle([0, 150, 60, 165], fill=(70, 40, 20, 255))
        return dict(sky=sky, hills=hills, field=field, tractor=tr)

    def mk_dock(self):
        """Muelle de Key Lento al anochecer (ilustración original): casa con palmera, embarcadero y velero."""
        sky = grad(H, [(0, (10, 6, 40)), (0.4, (60, 20, 100)), (0.56, (255, 110, 130)), (0.6, (255, 170, 120)), (1, (255, 170, 120))], EXT)
        house = Image.new("RGBA", (EXT, H), (0, 0, 0, 0)); d = ImageDraw.Draw(house)
        d.rectangle([60, 860, 560, 1150], fill=(30, 14, 50, 255)); d.polygon([(30, 870), (310, 720), (590, 870)], fill=(22, 10, 38, 255))
        for wx in (110, 250, 400): d.rectangle([wx, 930, wx + 90, 1020], fill=(255, 200, 110, 230))
        house.alpha_composite(palm(900, 0.4, (14, 6, 26, 255)), (420, 420))
        water = grad(H - 1150, [(0, (90, 40, 120)), (0.5, (30, 50, 110)), (1, (8, 12, 40))], EXT)
        pier = Image.new("RGBA", (W, H), (0, 0, 0, 0)); pd = ImageDraw.Draw(pier)
        pd.polygon([(0, 1500), (W, 1380), (W, 1440), (0, 1580)], fill=(90, 55, 35, 255))
        for k in range(9): x = 40 + k * 125; pd.rectangle([x, 1480 - k * 13, x + 22, 1700 - k * 13], fill=(60, 35, 22, 255))
        boat = Image.new("RGBA", (760, 900), (0, 0, 0, 0)); bd = ImageDraw.Draw(boat)
        bd.polygon([(40, 640), (720, 640), (640, 780), (110, 780)], fill=(245, 245, 250, 255)); bd.polygon([(60, 680), (700, 680), (690, 700), (68, 700)], fill=(40, 110, 220, 255))
        bd.rectangle([260, 560, 480, 640], fill=(230, 230, 240, 255)); bd.rectangle([280, 580, 460, 615], fill=(60, 160, 220, 255))
        bd.rectangle([372, 40, 384, 640], fill=(220, 220, 230, 255)); bd.polygon([(390, 60), (390, 540), (680, 540)], fill=(250, 245, 235, 235)); bd.polygon([(366, 100), (366, 540), (120, 540)], fill=(240, 235, 225, 210))
        return dict(sky=sky, house=house, water=water, pier=pier, boat=boat)

    def mk_lake(self):
        """Lago Tallaloko de noche (ilustración original): pinos, cabaña con luz en el segundo piso y reflejo en el agua."""
        sky = grad(H, [(0, (2, 4, 16)), (0.5, (14, 18, 48)), (0.6, (40, 30, 70)), (1, (40, 30, 70))], EXT)
        d = ImageDraw.Draw(sky)
        for _ in range(220):
            x, y = rng.uniform(0, EXT), rng.uniform(0, 1000); r = rng.choice([1, 1, 2]); d.ellipse([x - r, y - r, x + r, y + r], fill=(255, 255, 255, int(rng.uniform(60, 210))))
        mo = Image.new("RGBA", (EXT, H), (0, 0, 0, 0)); ImageDraw.Draw(mo).ellipse([EXT * 0.62, 220, EXT * 0.62 + 220, 440], fill=(240, 240, 255, 255)); sky.alpha_composite(glow(mo, 40, 0.8))
        trees = Image.new("RGBA", (EXT, H), (0, 0, 0, 0)); td = ImageDraw.Draw(trees); r_ = np.random.default_rng(11)
        for k in range(60):
            x = k * EXT / 60 + r_.uniform(-20, 20); h = r_.uniform(260, 520); base = 1180
            td.polygon([(x, base - h), (x - h * 0.22, base), (x + h * 0.22, base)], fill=(6, 18, 22, 255))
        cabin = Image.new("RGBA", (620, 560), (0, 0, 0, 0)); cd = ImageDraw.Draw(cabin)
        cd.rectangle([60, 220, 560, 540], fill=(40, 26, 22, 255)); cd.polygon([(20, 230), (310, 40), (600, 230)], fill=(26, 16, 14, 255))
        for i in range(8): cd.line([(60, 250 + i * 36), (560, 250 + i * 36)], fill=(28, 18, 14, 255), width=4)
        cd.rectangle([250, 130, 370, 215], fill=(255, 60, 60, 255)); cd.rectangle([110, 330, 210, 420], fill=(255, 190, 90, 230)); cd.rectangle([410, 330, 510, 420], fill=(60, 40, 30, 255))
        cd.rectangle([270, 430, 350, 540], fill=(18, 10, 8, 255))
        water = grad(H - 1180, [(0, (30, 26, 60)), (0.5, (12, 14, 36)), (1, (2, 4, 12))], EXT)
        reeds = Image.new("RGBA", (W, H), (0, 0, 0, 0)); rd = ImageDraw.Draw(reeds)
        for k in range(40):
            x = (k * 37) % W; h = 160 + (k * 53) % 200; rd.line([(x, H), (x + 10, H - h)], fill=(4, 10, 8, 255), width=6)
        return dict(sky=sky, trees=trees, cabin=glow(cabin, 12, 0.5), water=water, reeds=reeds)

    def mk_garage(self):
        """Garaje con pizarra de conspiración (ilustración original): hilos rojos, notas y bombilla."""
        bg = grad(H, [(0, (20, 18, 24)), (0.6, (34, 30, 36)), (0.62, (50, 46, 50)), (1, (24, 22, 26))], W)
        d = ImageDraw.Draw(bg)
        for i in range(12): d.line([(0, 1200 + i * 60), (W, 1200 + i * 60)], fill=(40, 36, 42, 255), width=3)
        board = Image.new("RGBA", (900, 640), (0, 0, 0, 0)); bd = ImageDraw.Draw(board)
        bd.rectangle([0, 0, 900, 640], fill=(150, 110, 70, 255), outline=(80, 56, 30, 255), width=16); r_ = np.random.default_rng(7)
        pts = [(int(r_.uniform(80, 820)), int(r_.uniform(80, 560))) for _ in range(9)]
        for i in range(len(pts)):
            for j in (i + 2, i + 4):
                if j < len(pts): bd.line([pts[i], pts[j]], fill=(220, 30, 40, 255), width=4)
        cols = [(255, 240, 120), (255, 255, 255), (255, 180, 210), (170, 240, 255)]
        for i, (x, y) in enumerate(pts):
            bd.rectangle([x - 45, y - 35, x + 45, y + 35], fill=cols[i % 4] + (255,)); bd.ellipse([x - 8, y - 42, x + 8, y - 26], fill=(220, 30, 40, 255))
            for k in range(3): bd.line([(x - 30, y - 12 + k * 14), (x + 25, y - 12 + k * 14)], fill=(60, 50, 60, 255), width=3)
        return dict(bg=bg, board=board)

SC = Scenes()

# ---------------- fotos y mapa real (v3, 28/12/2026) ----------------
PHOTOS = os.path.join(ROOT, "assets", "photos")
MAPFILE = "mapa_leonida_gta6mapcity.png"
CARD_CY = 760
_ph = {}
def photo_assets(name):
    if name in _ph: return _ph[name]
    im = Image.open(f"{PHOTOS}/{name}").convert("RGB")
    s = max(W / im.width, H / im.height) * 1.08
    bg = im.resize((int(im.width * s) + 2, int(im.height * s) + 2), Image.BILINEAR)
    bx, by = (bg.width - W) // 2, (bg.height - H) // 2
    bg = bg.crop((bx, by, bx + W, by + H)).resize((W // 4, H // 4), Image.BILINEAR).filter(ImageFilter.GaussianBlur(10)).resize((W, H), Image.BILINEAR)
    bg = Image.blend(bg, Image.new("RGB", (W, H), (12, 4, 30)), 0.5).convert("RGBA")
    cw = 1000; ch = int(cw * im.height / im.width)
    if ch > 1000: ch = 1000; cw = int(ch * im.width / im.height)
    if im.width / im.height > 1.2: ch = 780  # apaisadas: tarjeta más alta, recortada en torno al foco
    mask = Image.new("L", (cw, ch), 0); ImageDraw.Draw(mask).rounded_rectangle([0, 0, cw - 1, ch - 1], radius=34, fill=255)
    frame = Image.new("RGBA", (cw + 40, ch + 40), (0, 0, 0, 0)); fd = ImageDraw.Draw(frame)
    fd.rounded_rectangle([4, 4, cw + 35, ch + 35], radius=46, fill=(0, 0, 0, 255))
    frame = glow(frame, 22, 0.9)
    ImageDraw.Draw(frame).rounded_rectangle([10, 10, cw + 29, ch + 29], radius=42, outline=YEL + (255,), width=8)
    _ph[name] = dict(im=im, bg=bg, cw=cw, ch=ch, mask=mask, frame=frame)
    return _ph[name]

def photo_frame(st, bt):
    a = photo_assets(st["img"]); im = a["im"]; cw, ch = a["cw"], a["ch"]
    fr = a["bg"].copy()
    zm = st.get("zmax", 1.14)
    p = min(1.0, bt / max(0.5, st["dur"])); z = 1.0 + (zm - 1) * ease(p) if st.get("kb", "in") == "in" else zm - (zm - 1) * ease(p)
    fx_, fy_ = st.get("focus", (0.5, 0.4))
    r = cw / ch; bw = min(im.width, im.height * r); bh = bw / r
    sw, sh = bw / z, bh / z
    x0 = min(max(0, fx_ * im.width - sw / 2), im.width - sw); y0 = min(max(0, fy_ * im.height - sh / 2), im.height - sh)
    card = im.crop((int(x0), int(y0), int(x0 + sw), int(y0 + sh))).resize((cw, ch), Image.BILINEAR).convert("RGBA")
    if st.get("fog"):  # niebla que va tapando la foto (p. ej., Silent Hill)
        k = min(1.0, 0.15 + 0.85 * ease(p * 1.4)); card = Image.blend(card, Image.new("RGBA", card.size, (200, 200, 205, 255)), 0.78 * k)
    card.putalpha(a["mask"])
    e = ease(min(1, bt / 0.3)); sc = 0.86 + 0.14 * e; yoff = int(80 * (1 - e))
    fr_ = a["frame"]; cy = CARD_CY + yoff
    paste(fr, fr_, W / 2, cy, sc, e); paste(fr, card, W / 2, cy, sc, e)
    if st.get("credit"):
        d = ImageDraw.Draw(fr); f = F(24, "xbold"); txt = st["credit"]; tw = f.getlength(txt)
        x1 = W / 2 + cw * sc / 2 - 24; y1 = cy - ch * sc / 2 + 22
        d.rounded_rectangle([x1 - tw - 22, y1, x1, y1 + 40], radius=14, fill=(0, 0, 0, 150)); d.text((x1 - tw - 11, y1 + 6), txt, font=f, fill=(235, 235, 245, 230))
    return fr

_mp = {}
def map_assets():
    if not _mp:
        full = Image.open(f"{PHOTOS}/{MAPFILE}").convert("RGB")
        _mp.update(full=full, half=full.resize((full.width // 2, full.height // 2), Image.LANCZOS), size=full.size)
    return _mp

def map_view(view):
    m = map_assets(); MW, MH = m["size"]; cx, cy, z = view
    wh = MH / z; ww = wh * W / H
    if ww > MW: ww = MW; wh = ww * H / W
    x0 = min(max(0, cx - ww / 2), MW - ww); y0 = min(max(0, cy - wh / 2), MH - wh)
    return x0, y0, ww, wh

def realmap_frame(st, bt, T):
    m = map_assets(); e = ease(min(1, bt / 1.3))
    (fx0, fy0, z0), (tx, ty, z1) = st["frm"], st["to"]
    z = math.exp(lerp(math.log(z0), math.log(z1), e)) * (1 + 0.04 * max(0, bt - 1.3))
    cx, cy = lerp(fx0, tx, e), lerp(fy0, ty, e)
    x0, y0, ww, wh = map_view((cx, cy, z))
    if ww > 1500:
        src, k = m["half"], 0.5
    else:
        src, k = m["full"], 1.0
    fr = src.crop((int(x0 * k), int(y0 * k), int((x0 + ww) * k), int((y0 + wh) * k))).resize((W, H), Image.BILINEAR).convert("RGBA")
    d = ImageDraw.Draw(fr)
    if e > 0.75:
        a = min(1, (e - 0.75) / 0.25)
        sx = (tx - x0) / ww * W; sy = (ty - y0) / wh * H
        for kk in range(2):
            ph = ((T * 1.2 + kk * 0.5) % 1)
            r = 30 + 150 * ph
            d.ellipse([sx - r, sy - r, sx + r, sy + r], outline=YEL + (int(255 * (1 - ph) * a),), width=8)
        d.ellipse([sx - 24, sy - 24, sx + 24, sy + 24], fill=PINK + (int(255 * a),), outline=WHITE + (int(255 * a),), width=6)
        if st.get("name"):
            k_ = ("lbl", st["name"])
            if k_ not in _mp: _mp[k_] = label(st["name"], PINK).resize((int(label(st["name"], PINK).width * 1.5), int(78 * 1.5)), Image.LANCZOS)
            lb = _mp[k_]; s_, a_ = slam(bt, 1.05, 0.3)
            paste(fr, lb, min(max(sx, lb.width / 2 + 30), W - lb.width / 2 - 30), max(260, sy - 140), s_, a_ * a)
    d.text((40, 1840), "Mapa: gta6map.city", font=F(28, "xbold"), fill=(255, 255, 255, 190), stroke_width=3, stroke_fill=(0, 0, 0, 160))
    return fr

def background(scene, t, beat_t, pin_state=None):
    if scene == "photo": return photo_frame(pin_state, beat_t)
    if scene == "realmap": return realmap_frame(pin_state, beat_t, t)
    if scene == "city":
        c = SC.get("city"); ox = int(200 + 140 * math.sin(t * 0.25))
        fr = c["sky"].crop((ox // 3, 0, ox // 3 + W, H)).copy()
        fr.alpha_composite(c["far"].crop((ox // 2, 0, ox // 2 + W, H))); fr.alpha_composite(c["near"].crop((ox, 0, ox + W, H)))
        wt = c["water"].crop((ox, 0, ox + W, c["water"].height)); fr.alpha_composite(wt, (0, 1270))
        d = ImageDraw.Draw(fr)
        for k in range(14):
            y = 1290 + k * 45 + (t * 40 % 45); xs = (k * 173 + t * 60) % W
            d.line([(xs, y), (xs + 120, y)], fill=(255, 160, 220, 70), width=3)
        sway = int(10 * math.sin(t * 1.3)); fr.alpha_composite(c["palms"], (sway, 0))
        return fr
    if scene == "beach":
        c = SC.get("beach"); ox = int(200 + 100 * math.sin(t * 0.3))
        fr = c["sky"].crop((ox // 2, 0, ox // 2 + W, H)).copy(); fr.alpha_composite(c["sea"].crop((ox, 0, ox + W, c["sea"].height)), (0, 1180))
        d = ImageDraw.Draw(fr)
        for k in range(18):
            y = 1200 + k * 30; w = 60 + k * 14; xs = (k * 211 + t * (30 + k * 6)) % (W + 200) - 100
            d.line([(xs, y), (xs + w, y)], fill=(255, 230, 180, 120), width=3)
        fr.alpha_composite(c["sand"].crop((0, 0, W, 380)), (0, 1560 + int(6 * math.sin(t))))
        sway = int(14 * math.sin(t * 1.1)); fr.alpha_composite(c["palms"], (sway, 0))
        return fr
    if scene == "highway":
        c = SC.get("highway"); ox = int(200 + 60 * math.sin(t * 0.2))
        fr = c["sky"].crop((ox // 2, 0, ox // 2 + W, H)).copy(); fr.alpha_composite(c["city"].crop((ox, 0, ox + W, H)))
        d = ImageDraw.Draw(fr); hz = 1000
        d.polygon([(470, hz), (610, hz), (W + 500, H), (-500, H)], fill=(20, 10, 34, 255))
        for side in (-1, 1):
            d.line([(540 + side * 70, hz), (540 + side * 1050, H)], fill=PINK + (255,), width=6)
        for k in range(10):
            z = ((k / 10) + t * 1.4) % 1; y0 = hz + (H - hz) * z ** 2.2; y1 = hz + (H - hz) * min(1, (z + 0.04)) ** 2.2
            wd = 4 + 26 * z ** 2; d.polygon([(540 - wd * 0.3, y0), (540 + wd * 0.3, y0), (540 + wd, y1), (540 - wd, y1)], fill=(255, 220, 120, 230))
            for side in (-1, 1):
                x0 = 540 + side * (80 + 1100 * z ** 2.2); d.ellipse([x0 - 6 - 10 * z, y0 - 6 - 10 * z, x0 + 6 + 10 * z, y0 + 6 + 10 * z], fill=(CYAN if side < 0 else YEL) + (200,))
        bob = int(4 * math.sin(t * 9)); fr.alpha_composite(c["car"], (W // 2 - 310, 1330 + bob))
        return fr
    if scene == "police":
        c = SC.get("police"); ox = int(200 + 60 * math.sin(t * 0.3))
        fr = c["base"].crop((ox, 0, ox + W, H)).copy(); fr.alpha_composite(c["water"].crop((ox, 0, ox + W, c["water"].height)), (0, 1270))
        ph = (t * 4) % 2
        a = 1 - abs((ph % 1) - 0.5) * 2
        lay = c["red"] if ph < 1 else c["blue"]
        l2 = lay.copy(); l2.putalpha(l2.getchannel("A").point(lambda v: int(v * (0.4 + 0.6 * a)))); fr.alpha_composite(l2)
        d = ImageDraw.Draw(fr)
        for i in range(8):
            on = (int(t * 8) + i) % 2 == 0; col = (RED if i < 4 else (40, 100, 255)) + (255 if on else 60,)
            d.rounded_rectangle([140 + i * 100, 220, 220 + i * 100, 250], radius=10, fill=col)
        return fr
    if scene == "map":
        c = SC.get("map"); MW, MH = c["size"]
        tgt_zoom, tx, ty = 1.0, MW / 2, MH / 2 + 80
        if pin_state is not None and pin_state.get("target") is not None:
            px, py = pin_state["target"]; tgt_zoom, tx, ty = 1.9, px, py + 120
        prev = pin_state.get("prev", (1.0, MW / 2, MH / 2 + 80)) if pin_state else (1.0, MW / 2, MH / 2 + 80)
        e = ease(beat_t / 0.8); z = lerp(prev[0], tgt_zoom, e); cx = lerp(prev[1], tx, e); cy = lerp(prev[2], ty, e)
        cw, ch = MW / z * (W / MW) * (MW / W), 0
        cw = W * (MW / W) / z * (W / MW) * (MW / 1800) * 1.66 / 1.66  # ventana base = mapa entero en ancho
        cw = min(MW / z * 0.92, (MH / z) * W / H); ch = cw * H / W
        x0 = max(0, min(MW - cw, cx - cw / 2)); y0 = max(0, min(MH - ch, cy - ch / 2))
        fr = c["map"].crop((int(x0), int(y0), int(x0 + cw), int(y0 + ch))).resize((W, H), Image.BILINEAR)
        d = ImageDraw.Draw(fr); d.text((40, 1830), "Ilustración no oficial", font=F(30, "xbold"), fill=(200, 230, 255, 170))
        show = pin_state.get("show", []) if pin_state else []
        for i, (px, py) in enumerate(c["pins"]):
            if i not in show: continue
            sx = (px - x0) * W / cw; sy = (py - y0) * H / ch
            hot = pin_state.get("hot") and i in pin_state["hot"]
            r = 22 + (10 * (0.5 + 0.5 * math.sin(t * 8)) if hot else 0)
            d.ellipse([sx - r - 14, sy - r - 14, sx + r + 14, sy + r + 14], outline=(YEL if hot else WHITE) + (180,), width=5)
            d.ellipse([sx - r * 0.6, sy - r * 0.6, sx + r * 0.6, sy + r * 0.6], fill=(YEL if hot else PINK) + (255,))
        return fr
    if scene in ("night", "ufo"):
        c = SC.get("night"); ox = int(200 + 120 * math.sin(t * 0.22))
        fr = c["sky"].crop((ox // 3, 0, ox // 3 + W, H)).copy()
        if scene == "ufo":
            fr.alpha_composite(c["ufo"], (int(W / 2 - 280 + 60 * math.sin(t * 0.9)), int(80 + 20 * math.sin(t * 2.1))))
        fr.alpha_composite(c["trees"].crop((ox, 0, ox + W, H))); fr.alpha_composite(c["water"].crop((ox, 0, ox + W, c["water"].height)), (0, 1240))
        fx_ = int((t * 25) % 400); fr.alpha_composite(c["fog"].crop((fx_, 0, fx_ + W, H)))
        d = ImageDraw.Draw(fr)
        for k in range(22):  # luciérnagas
            x = (k * 137 + 40 * math.sin(t * 0.8 + k)) % W; y = 900 + (k * 71) % 700 + 30 * math.sin(t * 1.3 + k * 2)
            a = int(120 + 120 * math.sin(t * 3 + k)); r = 5 + k % 3
            d.ellipse([x - r, y - r, x + r, y + r], fill=(220, 255, 120, max(0, a)))
        return fr
    if scene == "studio":
        c = SC.get("studio"); ox = int(200 + 90 * math.sin(t * 0.25))
        fr = c["wall"].crop((ox // 3, 0, ox // 3 + W, H)).copy(); fr.alpha_composite(c["shelf"].crop((ox // 2, 0, ox // 2 + W, H)))
        hue = (t * 0.35) % 1; led = tuple(int(255 * (0.5 + 0.5 * math.sin(2 * math.pi * (hue + k / 3)))) for k in range(3))
        strip = Image.new("RGBA", (W, H), (0, 0, 0, 0)); ImageDraw.Draw(strip).rectangle([0, 1150, W, 1185], fill=led + (255,))
        fr.alpha_composite(glow(strip, 40, 1.6))
        tvx = W // 2 - 430 + int(20 * math.sin(t * 0.25)); g = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        ImageDraw.Draw(g).rounded_rectangle([tvx - 30, 880, tvx + 890, 1440], radius=40, fill=(255, 90, 170, 90)); fr.alpha_composite(g.filter(ImageFilter.GaussianBlur(50)))
        fr.alpha_composite(c["tv"], (tvx, 900)); d = ImageDraw.Draw(fr)
        sl = int((t * 120) % 460); d.rectangle([tvx + 30, 930 + sl, tvx + 830, 936 + sl], fill=(255, 255, 255, 40))
        fr.alpha_composite(c["desk"].crop((ox, 0, ox + W, c["desk"].height)), (0, 1430))
        fr.alpha_composite(c["pad"], (W // 2 - 180, 1610 + int(5 * math.sin(t * 2))))
        return fr
    if scene == "island":
        c = SC.get("island"); ox = int(200 + 110 * math.sin(t * 0.2))
        fr = c["sky"].crop((ox // 3, 0, ox // 3 + W, H)).copy()
        bm = Image.new("RGBA", (W, H), (0, 0, 0, 0)); bd = ImageDraw.Draw(bm); lx, ly = 1188 - ox, 800; ang = t * 0.9
        for k, w_ in ((0, 0.10), (math.pi, 0.10)):
            a1, a2 = ang + k - w_, ang + k + w_; L = 1600
            bd.polygon([(lx, ly), (lx + L * math.cos(a1), ly + 0.35 * L * math.sin(a1)), (lx + L * math.cos(a2), ly + 0.35 * L * math.sin(a2))], fill=(255, 240, 180, 50))
        fr.alpha_composite(bm.filter(ImageFilter.GaussianBlur(14)))
        fr.alpha_composite(c["isl"].crop((ox, 0, ox + W, H))); fr.alpha_composite(c["water"].crop((ox, 0, ox + W, c["water"].height)), (0, 1230))
        d = ImageDraw.Draw(fr)
        for k in range(20):
            y = 1250 + k * 34 + (t * 30 % 34); xs = (k * 197 + t * (25 + k * 4)) % (W + 200) - 100
            d.line([(xs, y), (xs + 80 + k * 8, y)], fill=(120, 220, 220, 70), width=3)
        d.ellipse([lx - 16, ly - 16, lx + 16, ly + 16], fill=(255, 240, 180, 255))
        return fr
    if scene == "stage":
        c = SC.get("stage"); fr = c["bg"].copy(); fr.alpha_composite(c["floor"], (0, 1300))
        sp = Image.new("RGBA", (W, H), (0, 0, 0, 0)); sd = ImageDraw.Draw(sp)
        for k, (x0, col) in enumerate(((120, (255, 80, 180)), (540, (255, 230, 150)), (960, (80, 220, 255)))):
            sw = math.sin(t * (0.8 + 0.2 * k) + k * 2) * 380; xb = x0 + sw
            sd.polygon([(x0 - 30, -20), (x0 + 30, -20), (xb + 230, 1500), (xb - 230, 1500)], fill=col + (60,))
            sd.ellipse([xb - 240, 1440, xb + 240, 1560], fill=col + (90,))
        fr.alpha_composite(sp.filter(ImageFilter.GaussianBlur(18)))
        fr.alpha_composite(c["tro"], (W // 2 - c["tro"].width // 2, 1560 + int(8 * math.sin(t * 2))))
        d = ImageDraw.Draw(fr); r = np.random.default_rng(int(t * 0) + 5)
        for k in range(40):  # confeti dorado
            x = (k * 97 + 30 * math.sin(t + k)) % W; y = (k * 211 + t * (90 + k * 3)) % 1400; ww = 6 + k % 4
            d.rectangle([x, y, x + ww, y + ww * 2], fill=(YEL if k % 3 else PINK) + (200,))
        return fr
    if scene == "sewer":
        c = SC.get("sewer"); ox = int(200 + 70 * math.sin(t * 0.2))
        fr = c["wall"].crop((ox // 2, 0, ox // 2 + W, H)).copy(); fr.alpha_composite(c["tun"].crop((ox // 2, 0, ox // 2 + W, H)))
        fr.alpha_composite(c["water"].crop((ox, 0, ox + W, c["water"].height)), (0, 1360)); d = ImageDraw.Draw(fr)
        for k in range(24):
            y = 1370 + ((k * 23 + t * 160) % 560); xs = 540 + ((k * 97) % 500 - 250) * (1 + (y - 1360) / 560)
            d.line([(xs, y), (xs + 40 + k % 5 * 12, y)], fill=(180, 255, 190, 120), width=4)
        fr.alpha_composite(c["bank"].crop((ox // 2, 0, ox // 2 + W, H)))
        for k in range(5):  # gotas
            x = 330 + k * 110; y = 640 + ((t * 600 + k * 170) % 560)
            d.ellipse([x - 5, y - 9, x + 5, y + 9], fill=(150, 255, 170, 200))
        return fr
    if scene == "motel":
        c = SC.get("motel"); ox = int(200 + 80 * math.sin(t * 0.22))
        fr = c["sky"].crop((ox // 3, 0, ox // 3 + W, H)).copy(); fr.alpha_composite(c["b"].crop((ox, 0, ox + W, H)))
        fr.alpha_composite(c["street"].crop((ox, 0, ox + W, c["street"].height)), (0, 1460)); d = ImageDraw.Draw(fr)
        for k in range(8):
            x = (k * 260 - t * 500) % (W + 400) - 200; d.line([(x, 1600 + k % 3 * 60), (x + 220, 1600 + k % 3 * 60)], fill=(RED if k % 2 else YEL) + (180,), width=8)
        on = not (int(t * 7) % 11 == 0 or int(t * 7) % 17 == 3)
        fr.alpha_composite(c["neon"] if on else c["neon_off"], (W // 2 - 260 + 120 - ox // 4, 1500))
        sway = int(12 * math.sin(t * 1.2)); fr.alpha_composite(c["palms"], (sway, 0))
        return fr
    if scene == "lab":
        c = SC.get("lab"); fr = c["bg"].copy()
        a = 0.5 + 0.5 * math.sin(t * 6); al = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        ImageDraw.Draw(al).ellipse([340, -200, 740, 200], fill=(255, 40, 60, int(140 * a))); fr.alpha_composite(al.filter(ImageFilter.GaussianBlur(60)))
        bob = int(8 * math.sin(t * 1.5)); fr.alpha_composite(c["tube"], (W // 2 - 180, 560 + bob)); d = ImageDraw.Draw(fr)
        for k in range(16):
            x = W // 2 - 110 + (k * 53) % 220 + 10 * math.sin(t * 3 + k); y = 1420 - ((t * 220 + k * 67) % 780) + bob
            r_ = 6 + k % 4 * 3; d.ellipse([x - r_, y - r_, x + r_, y + r_], outline=(220, 255, 230, 200), width=3)
        return fr
    if scene == "farm":
        c = SC.get("farm"); ox = int(200 + 90 * math.sin(t * 0.22))
        fr = c["sky"].crop((ox // 3, 0, ox // 3 + W, H)).copy(); fr.alpha_composite(c["hills"].crop((ox // 2, 0, ox // 2 + W, H)))
        fr.alpha_composite(c["field"].crop((ox, 0, ox + W, c["field"].height)), (0, 1260))
        tx = int((t * 140) % (W + 700)) - 560; bob = int(3 * math.sin(t * 14)); fr.alpha_composite(c["tractor"], (tx, 1330 + bob)); d = ImageDraw.Draw(fr)
        for k in range(26):  # chorro de estiércol del esparcidor
            q = ((t * 2.2 + k / 26) % 1); x = tx + 20 - 420 * q; y = 1420 - 260 * q + 520 * q * q + 30 * math.sin(k * 1.7)
            r_ = 8 + 10 * q; d.ellipse([x - r_, y - r_, x + r_, y + r_], fill=(110, 70, 35, int(230 * (1 - q))))
        return fr
    if scene == "dock":
        c = SC.get("dock"); ox = int(200 + 80 * math.sin(t * 0.2))
        fr = c["sky"].crop((ox // 3, 0, ox // 3 + W, H)).copy(); fr.alpha_composite(c["house"].crop((ox // 2, 0, ox // 2 + W, H)))
        fr.alpha_composite(c["water"].crop((ox, 0, ox + W, c["water"].height)), (0, 1150)); d = ImageDraw.Draw(fr)
        for k in range(20):
            y = 1170 + k * 36 + (t * 25 % 36); xs = (k * 181 + t * (20 + k * 4)) % (W + 200) - 100
            d.line([(xs, y), (xs + 70 + k * 9, y)], fill=(255, 190, 200, 80), width=3)
        bob = int(10 * math.sin(t * 1.6)); fr.alpha_composite(c["boat"].rotate(2.5 * math.sin(t * 1.3), resample=Image.BICUBIC), (W // 2 - 300, 560 + bob))
        fr.alpha_composite(c["pier"])
        return fr
    if scene == "lake":
        c = SC.get("lake"); ox = int(200 + 70 * math.sin(t * 0.18))
        fr = c["sky"].crop((ox // 3, 0, ox // 3 + W, H)).copy(); fr.alpha_composite(c["trees"].crop((ox // 2, 0, ox // 2 + W, H)))
        fr.alpha_composite(c["cabin"], (W // 2 - 310 - (ox // 2 - 100), 640))
        fr.alpha_composite(c["water"].crop((ox, 0, ox + W, c["water"].height)), (0, 1180)); d = ImageDraw.Draw(fr)
        fl = 0.6 + 0.4 * math.sin(t * 7) * math.sin(t * 2.3)
        for k in range(22):
            y = 1200 + k * 30 + (t * 20 % 30); xs = W // 2 - 60 - (ox // 2 - 100) + 40 * math.sin(t * 1.7 + k)
            d.line([(xs, y), (xs + 120 - k * 3, y)], fill=(255, 70, 70, int(120 * fl * (1 - k / 22))), width=4)
        fr.alpha_composite(c["reeds"], (int(6 * math.sin(t * 1.2)), 0))
        return fr
    if scene == "garage":
        c = SC.get("garage"); fr = c["bg"].copy()
        z = 1 + 0.04 * math.sin(t * 0.5); bw = int(900 * z); bh = int(640 * z)
        fr.alpha_composite(c["board"].resize((bw, bh), Image.BILINEAR), (W // 2 - bw // 2, 380))
        fl = 1.0 if (int(t * 8) % 23) not in (0, 3) else 0.35
        li = Image.new("RGBA", (W, H), (0, 0, 0, 0)); ImageDraw.Draw(li).ellipse([W // 2 - 500, -300, W // 2 + 500, 700], fill=(255, 220, 150, int(90 * fl)))
        fr.alpha_composite(li.filter(ImageFilter.GaussianBlur(80))); d = ImageDraw.Draw(fr)
        sw = int(16 * math.sin(t * 1.4)); d.line([(W // 2, 0), (W // 2 + sw, 230)], fill=(30, 30, 30, 255), width=5)
        d.ellipse([W // 2 + sw - 34, 220, W // 2 + sw + 34, 290], fill=(255, 240, 190, int(255 * fl)))
        if fl < 1: fr.alpha_composite(Image.new("RGBA", (W, H), (0, 0, 0, 90)))
        return fr
    raise ValueError(scene)

VIGNETTE = None
def vignette():
    global VIGNETTE
    if VIGNETTE is None:
        y, x = np.mgrid[0:H, 0:W]; r = np.sqrt(((x - W / 2) / (W * 0.75)) ** 2 + ((y - H / 2) / (H * 0.7)) ** 2)
        a = np.clip((r - 0.55) * 300, 0, 200).astype(np.uint8); top = np.zeros((H, W), np.uint8)
        top[:420] = np.linspace(150, 0, 420)[:, None].astype(np.uint8)
        a = np.maximum(a, top); v = np.zeros((H, W, 4), np.uint8); v[..., 3] = a; VIGNETTE = Image.fromarray(v, "RGBA")
    return VIGNETTE

# ---------------- texto ----------------
def parse(markup):
    out, hl, buf = [], False, ""
    for ch in markup + " ":
        if ch == "*": hl = not hl; continue
        if ch == " ":
            if buf: out.append((buf, hl)); buf = ""
        else: buf += ch
    # el resaltado se aplica a la palabra en la que estaba activo
    return out

def words_hl(markup):
    res, hl, cur = [], False, ""
    for ch in markup:
        if ch == "*": hl = not hl; continue
        if ch == " ":
            if cur: res.append((cur, hl_word)); cur = ""
            continue
        if not cur: hl_word = hl
        cur += ch
        if hl: hl_word = True
    if cur: res.append((cur, hl_word))
    return res

def big_text_lines(markup, size, max_w=960, max_lines=3, kind="anton"):
    ws = words_hl(markup)
    while True:
        f = F(size, kind); sp = f.getlength(" "); lines, cur, cw = [], [], 0
        for w, h in ws:
            ww = f.getlength(w)
            if cur and cw + sp + ww > max_w: lines.append(cur); cur, cw = [], 0
            cw = cw + (sp if cur else 0) + ww; cur.append((w, h, ww))
        if cur: lines.append(cur)
        if (len(lines) <= max_lines and all(sum(x[2] for x in l) + sp * (len(l) - 1) <= max_w for l in lines)) or size < 60: break
        size -= 8
    imgs = []
    for l in lines:
        lw = sum(x[2] for x in l) + sp * (len(l) - 1); asc, desc = f.getmetrics(); st = max(6, size // 14)
        im = Image.new("RGBA", (int(lw) + st * 4 + 20, asc + desc + st * 4 + 10), (0, 0, 0, 0)); d = ImageDraw.Draw(im); x = st * 2 + 6
        for w, h, ww in l:
            d.text((x + 8, st * 2 + 10), w, font=f, fill=(0, 0, 0, 150))
            d.text((x, st * 2), w, font=f, fill=YEL if h else WHITE, stroke_width=st, stroke_fill=BLACK); x += ww + sp
        imgs.append(im)
    return imgs

def simple(text, size, fill=WHITE, kind="anton", stroke=None, max_w=980):
    while F(size, kind).getlength(text) > max_w and size > 30: size -= 6
    f = F(size, kind); st = stroke if stroke is not None else max(4, size // 14); asc, desc = f.getmetrics()
    im = Image.new("RGBA", (int(f.getlength(text)) + st * 4 + 20, asc + desc + st * 4 + 10), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.text((st * 2 + 8, st * 2 + 10), text, font=f, fill=(0, 0, 0, 140)); d.text((st * 2, st * 2), text, font=f, fill=fill, stroke_width=st, stroke_fill=BLACK)
    return im

def label(text, color=PINK):
    f = F(40, "black"); tw = int(sum(f.getlength(c) + 5 for c in text))
    im = Image.new("RGBA", (tw + 60, 78), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, im.width - 1, 77], radius=39, fill=color + (255,)); x = 30
    for c in text: d.text((x, 12), c, font=f, fill=WHITE); x += f.getlength(c) + 5
    return im

def paste(fr, img, cx, cy, scale=1.0, alpha=1.0, rot=0):
    if alpha <= 0 or scale <= 0.01: return
    if scale != 1 or rot:
        img = img.resize((max(1, int(img.width * scale)), max(1, int(img.height * scale))), Image.BILINEAR)
        if rot: img = img.rotate(rot, expand=True, resample=Image.BILINEAR)
    if alpha < 1:
        img = img.copy(); img.putalpha(img.getchannel("A").point(lambda a: int(a * alpha)))
    fr.alpha_composite(img, (int(cx - img.width / 2), int(cy - img.height / 2))) if (0 <= cx - img.width / 2 and cy - img.height / 2 >= 0 and cx + img.width / 2 <= W and cy + img.height / 2 <= H) else _paste_clip(fr, img, int(cx - img.width / 2), int(cy - img.height / 2))

def _paste_clip(fr, img, x, y):
    l, t = max(0, -x), max(0, -y); r, b = min(img.width, W - x), min(img.height, H - y)
    if r > l and b > t: fr.alpha_composite(img.crop((l, t, r, b)), (x + l, y + t))

def slam(t, t0=0.0, d=0.28):
    p = (t - t0) / d
    if p <= 0: return 0, 0
    return (1 + 0.6 * (1 - back(p))) if p < 1 else 1, min(1, p * 2.5)

def badge(kind, s=120):
    S = s * 2; im = Image.new("RGBA", (S, S), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    col = {"ok": GREEN, "no": RED, "q": GREY, "star": YEL, "num": YEL}[kind]
    d.ellipse([6, 6, S - 6, S - 6], fill=col + (255,), outline=BLACK + (255,), width=10); lw = S // 10
    if kind == "ok": d.line([(S * .27, S * .52), (S * .44, S * .69), (S * .75, S * .33)], fill=BLACK, width=lw, joint="curve")
    elif kind == "no": d.line([(S * .3, S * .3), (S * .7, S * .7)], fill=BLACK, width=lw); d.line([(S * .7, S * .3), (S * .3, S * .7)], fill=BLACK, width=lw)
    elif kind == "q": f = F(int(S * .62)); d.text((S / 2 - f.getlength("?") / 2, S * .06), "?", font=f, fill=BLACK)
    elif kind == "star": d.polygon(star_pts(S / 2, S / 2 + 4, S * .32), fill=BLACK)
    return im.resize((s, s), Image.LANCZOS)

def star_pts(cx, cy, r):
    return [(cx + (r if i % 2 == 0 else r * .45) * math.cos(-math.pi / 2 + i * math.pi / 5), cy + (r if i % 2 == 0 else r * .45) * math.sin(-math.pi / 2 + i * math.pi / 5)) for i in range(10)]

def star_img(s, on=True):
    im = Image.new("RGBA", (s * 2, s * 2), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.polygon(star_pts(s, s, s * 0.95), fill=(YEL + (255,)) if on else (255, 255, 255, 50), outline=BLACK + (255,) if on else None)
    im = im.resize((s, s), Image.LANCZOS); return glow(im, 10, 1.5) if on else im

# ---------------- subtítulos ----------------
def chunks(say):
    ws = say.split(); out, cur = [], []
    for w in ws:
        cur.append(w)
        if len(cur) >= 3 or w[-1] in ".,:;?!": out.append(cur); cur = []
    if cur: out.append(cur)
    return out

def cap_img(words, active):
    size = 86
    while True:
        f = F(size); sp = f.getlength(" "); tot = sum(f.getlength(w.upper()) for w in words) + sp * (len(words) - 1)
        if tot < 940 or size < 50: break
        size -= 6
    st = 7; asc, desc = f.getmetrics(); im = Image.new("RGBA", (int(tot) + 60, asc + desc + 40), (0, 0, 0, 0)); d = ImageDraw.Draw(im); x = 30
    for i, w in enumerate(words):
        W_ = w.upper(); d.text((x, 14), W_, font=f, fill=(YEL if i == active else WHITE), stroke_width=st, stroke_fill=BLACK); x += f.getlength(W_) + sp
    return im

def fmt_num(v, dec=0):
    if dec: return f"{v:,.{dec}f}".replace(",", "X").replace(".", ",").replace("X", ".")
    return f"{int(round(v)):,}".replace(",", ".")

# ---------------- escena ----------------
class Beat:
    def __init__(self, b, n, idx, prev_pin):
        self.b, self.n, self.idx = b, n, idx; self.dur = n / FPS; self.cache = {}
        self.chunks = chunks(b["say"]); speech = max(0.3, self.dur - 0.25)
        flat = [(ci, wi, w) for ci, ch in enumerate(self.chunks) for wi, w in enumerate(ch)]
        tot = sum(len(w) + 2 for _, _, w in flat); t = 0.06; self.times = []
        for ci, wi, w in flat: self.times.append((t, ci, wi)); t += (len(w) + 2) / tot * (speech - 0.06)
        self.shake_t = 0.0 if b.get("sfx") in ("boom", "slam") else None
        self.prep(prev_pin)

    def prep(self, prev_pin):
        b = self.b; fx = b["fx"]; c = self.cache
        if fx == "title": c["lines"] = big_text_lines(b["text"], 170)
        elif fx == "stamp":
            fs = 430
            while F(fs).getlength(b["text"]) > 760 and fs > 200: fs -= 20
            f = F(fs); tw = int(f.getlength(b["text"])); st = Image.new("RGBA", (tw + 160, 560), (0, 0, 0, 0)); d = ImageDraw.Draw(st)
            d.rounded_rectangle([10, 10, st.width - 10, 550], radius=50, outline=RED + (255,), width=26, fill=(30, 0, 8, 170)); d.text((80, -20 + (430 - fs) * 0.55), b["text"], font=f, fill=RED, stroke_width=10, stroke_fill=BLACK)
            c["stamp"] = glow(st.rotate(-8, expand=True, resample=Image.BICUBIC), 20)
        elif fx == "big":
            c["label"] = label(b["label"]); c["val"] = glow(simple(b["value"], 300, YEL, max_w=1000), 25, 0.8)
            if b.get("sub"): c["sub"] = simple(b["sub"], 56, WHITE, "black", stroke=5, max_w=960)
        elif fx == "list":
            n = len(b["items"]); sz = 120 if n <= 3 else 100
            c["rows"] = []
            for m, txt in b["items"]:
                t = simple(txt, sz, WHITE, max_w=760); bd = badge(m, int(sz * 1.1)); row = Image.new("RGBA", (bd.width + 30 + t.width, max(bd.height, t.height)), (0, 0, 0, 0))
                row.alpha_composite(bd, (0, (row.height - bd.height) // 2)); row.alpha_composite(t, (bd.width + 30, (row.height - t.height) // 2)); c["rows"].append(row)
        elif fx == "timeline":
            c["pts"] = [(simple(a, 86, YEL), simple(l, 92, WHITE)) for a, l in b["points"]]
        elif fx == "stars":
            c["title"] = big_text_lines(b["text"], 170)
        elif fx == "num":
            c["badge"] = badge("num", 260); f = F(200); d = ImageDraw.Draw(c["badge"]); s = str(b["n"]); d.text((130 - f.getlength(s) / 2, 2), s, font=f, fill=BLACK)
            c["lines"] = big_text_lines(b["text"], 150)
        elif fx == "pin":
            c["name"] = simple(b["text"], 130, YEL, max_w=980); c["sub"] = label(b["sub"].upper(), PINK)
        elif fx == "vs":
            c["a"] = simple(b["a"], 210, WHITE); c["b"] = simple(b["b"], 210, YEL)
        elif fx == "counter":
            c["label"] = label(b["label"])
            if b.get("sub"): c["sub"] = simple(b["sub"], 56, WHITE, "black", stroke=5, max_w=960)
        elif fx == "bars":
            vals = [v for _, v in b["bars"]]; c["max"] = max(vals)
            c["names"] = [simple(n, 64, WHITE, "black", stroke=5, max_w=900) for n, _ in b["bars"]]
            c["vals"] = [simple(b["vlabels"][i] if b.get("vlabels") else b.get("fmt", "{}").format(fmt_num(v)), 84, YEL, max_w=400) for i, (_, v) in enumerate(b["bars"])]
            if b.get("title"): c["title"] = big_text_lines(b["title"], 110, max_lines=2)
        elif fx == "gauge":
            c["label"] = label(b["label"])
            if b.get("sub"): c["sub"] = simple(b["sub"], 56, WHITE, "black", stroke=5, max_w=960)
            c["marks"] = [(m, simple(str(m), 64, WHITE, "black", stroke=5)) for m in b.get("marks", [])]
        elif fx == "phone":
            ph = Image.new("RGBA", (640, 1000), (0, 0, 0, 0)); d = ImageDraw.Draw(ph)
            d.rounded_rectangle([0, 0, 640, 1000], radius=70, fill=(10, 8, 18, 255), outline=(255, 255, 255, 200), width=10)
            d.rounded_rectangle([24, 24, 616, 976], radius=52, fill=(26, 14, 48, 255)); d.rounded_rectangle([250, 40, 390, 72], radius=16, fill=(6, 4, 10, 255))
            ttl = b.get("app", "LEONIDA"); d.text((320 - F(54, "black").getlength(ttl) / 2, 90), ttl, font=F(54, "black"), fill=CYAN)
            c["ph"] = glow(ph, 22, 0.7); c["msgs"] = []
            for who, txt in b["items"]:
                f = F(44, "xbold"); words = txt.split(); lines, cur = [], ""
                for w_ in words:
                    if f.getlength((cur + " " + w_).strip()) > 470: lines.append(cur); cur = w_
                    else: cur = (cur + " " + w_).strip()
                lines.append(cur); hh = 40 + 56 * len(lines) + (46 if who else 0)
                m = Image.new("RGBA", (540, hh), (0, 0, 0, 0)); md = ImageDraw.Draw(m)
                md.rounded_rectangle([0, 0, 540, hh], radius=30, fill=(255, 255, 255, 240)); y = 18
                if who: md.text((26, y), who, font=F(36, "black"), fill=PINK); y += 46
                for l in lines: md.text((26, y), l, font=f, fill=(20, 10, 30)); y += 56
                c["msgs"].append(m)
        elif fx == "keypad":
            c["label"] = label(b.get("label", "INTRODUCE EL CÓDIGO")); c["keys"] = {}
            for k_ in list("123456789") + ["*", "0", "#"]:
                for on in (False, True):
                    im = Image.new("RGBA", (190, 150), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
                    d.rounded_rectangle([4, 4, 186, 146], radius=22, fill=((255, 214, 64, 255) if on else (24, 18, 40, 235)), outline=(CYAN if not on else WHITE) + (255,), width=6)
                    f = F(96); d.text((95 - f.getlength(k_) / 2, 4), k_, font=f, fill=BLACK if on else WHITE); c["keys"][(k_, on)] = im
            if b.get("sub"): c["sub"] = simple(b["sub"], 52, WHITE, "black", stroke=5, max_w=960)
        elif fx == "board":
            bd_ = Image.new("RGBA", (980, 1040), (0, 0, 0, 0)); d = ImageDraw.Draw(bd_)
            d.rounded_rectangle([0, 0, 980, 1040], radius=24, fill=(120, 80, 50, 255), outline=(60, 36, 20, 255), width=18)
            rr = np.random.default_rng(4)
            for _ in range(700):
                x, y = rr.uniform(20, 960), rr.uniform(20, 1020); d.point((x, y), fill=(90, 58, 34, 255))
            c["board"] = bd_; c["head"] = simple(b.get("head", ""), 110, RED, max_w=900) if b.get("head") else None
            c["notes"] = []; cols = [(255, 240, 120), (255, 180, 210), (170, 240, 255), (255, 255, 255)]
            for i, txt in enumerate(b["notes"]):
                f = F(46, "xbold"); words = txt.split(); lines, cur = [], ""
                for w_ in words:
                    if f.getlength((cur + " " + w_).strip()) > 330: lines.append(cur); cur = w_
                    else: cur = (cur + " " + w_).strip()
                lines.append(cur); hh = 60 + 56 * len(lines)
                n_ = Image.new("RGBA", (400, hh), (0, 0, 0, 0)); nd = ImageDraw.Draw(n_)
                nd.rectangle([0, 0, 400, hh], fill=cols[i % 4] + (255,)); y = 34
                for l in lines: nd.text((200 - f.getlength(l) / 2, y), l, font=f, fill=(20, 10, 30)); y += 56
                nd.ellipse([186, 4, 214, 32], fill=RED + (255,))
                c["notes"].append(n_.rotate([-6, 5, -3, 7, -5][i % 5], expand=True, resample=Image.BICUBIC))
        elif fx == "card":
            cd = Image.new("RGBA", (600, 860), (0, 0, 0, 0)); d = ImageDraw.Draw(cd)
            tier = b.get("tier", "ROOKIE"); col = {"ROOKIE": CYAN, "ORO": YEL, "PLATA": (220, 220, 235), "BRONCE": (205, 127, 50)}.get(tier, PINK)
            d.rounded_rectangle([0, 0, 600, 860], radius=36, fill=col + (255,)); d.rounded_rectangle([26, 26, 574, 834], radius=24, fill=(30, 12, 50, 255))
            inner = grad(560, [(0, (255, 80, 160)), (0.6, (255, 170, 90)), (1, (60, 20, 90))], 500); cd.alpha_composite(inner, (50, 50)); d = ImageDraw.Draw(cd)
            d.ellipse([230, 140, 370, 280], fill=(20, 8, 30, 255)); d.rounded_rectangle([180, 290, 420, 610], radius=70, fill=(20, 8, 30, 255))
            d.polygon(star_pts(470, 120, 50), fill=YEL + (255,), outline=BLACK + (255,))
            f = F(78); d.text((300 - f.getlength(tier) / 2, 630), tier, font=f, fill=col); f2 = F(40, "black"); nm = b.get("name", "ATLETA FICTICIO")
            d.text((300 - f2.getlength(nm) / 2, 740), nm, font=f2, fill=WHITE)
            c["card"] = glow(cd, 30, 1.0); c["back"] = Image.new("RGBA", cd.size, (0, 0, 0, 0)); bd2 = ImageDraw.Draw(c["back"])
            bd2.rounded_rectangle([0, 0, 600, 860], radius=36, fill=col + (255,)); bd2.rounded_rectangle([26, 26, 574, 834], radius=24, fill=(20, 8, 30, 255))
            bd2.polygon(star_pts(300, 430, 170), fill=col + (255,), outline=BLACK + (255,)); f = F(150); bd2.text((300 - f.getlength("6") / 2, 330), "6", font=f, fill=BLACK)
            if b.get("sub"): c["sub"] = simple(b["sub"], 52, WHITE, "black", stroke=5, max_w=960)
        elif fx == "toggle":
            c["head"] = label(b.get("head", "AJUSTES"), CYAN); c["names"] = [simple(n, 64, WHITE, "black", stroke=5, max_w=540) for n, *_ in b["rows"]]
        elif fx == "alert":
            win = Image.new("RGBA", (920, 700), (0, 0, 0, 0)); d = ImageDraw.Draw(win)
            d.rounded_rectangle([0, 0, 920, 700], radius=34, fill=(245, 245, 250, 255), outline=RED + (255,), width=12)
            d.rounded_rectangle([0, 0, 920, 130], radius=34, fill=RED + (255,)); d.rectangle([0, 90, 920, 130], fill=RED + (255,))
            f = F(80); d.text((460 - f.getlength(b.get("head", "ALERTA")) / 2, 14), b.get("head", "ALERTA"), font=f, fill=WHITE)
            d.polygon([(130, 200), (230, 380), (30, 380)], fill=YEL + (255,), outline=BLACK + (255,)); f = F(150); d.text((130 - f.getlength("!") / 2, 200), "!", font=f, fill=BLACK)
            y = 190
            for i, l in enumerate(b["lines"]):
                ff = F(58 if i == 0 else 48, "black" if i == 0 else "xbold")
                d.text((280, y), l, font=ff, fill=(RED if i == 0 else (30, 20, 40))); y += 76 if i == 0 else 64
            d.rounded_rectangle([250, 560, 670, 660], radius=24, fill=(30, 20, 40, 255)); f = F(60); bt = b.get("btn", "NO LO ABRAS"); d.text((460 - f.getlength(bt) / 2, 568), bt, font=f, fill=WHITE)
            c["win"] = glow(win, 30, 1.0)
            if b.get("sub"): c["sub"] = simple(b["sub"], 52, WHITE, "black", stroke=5, max_w=960)
        elif fx == "cube":
            cb = Image.new("RGBA", (420, 440), (0, 0, 0, 0)); d = ImageDraw.Draw(cb)
            top = [(210, 20), (400, 120), (210, 220), (20, 120)]; lft = [(20, 120), (210, 220), (210, 430), (20, 330)]; rgt = [(400, 120), (210, 220), (210, 430), (400, 330)]
            d.polygon(top, fill=(255, 236, 140, 170)); d.polygon(lft, fill=(230, 170, 40, 150)); d.polygon(rgt, fill=(200, 130, 20, 150))
            for poly in (top, lft, rgt): d.line(poly + [poly[0]], fill=(255, 255, 230, 255), width=6)
            c["cube"] = glow(cb, 30, 1.2)
            caps = []
            for letter, col in (("J", PINK), ("L", CYAN)):
                cp = Image.new("RGBA", (300, 200), (0, 0, 0, 0)); d = ImageDraw.Draw(cp)
                d.chord([30, 20, 250, 220], 180, 360, fill=col + (255,), outline=BLACK + (255,), width=6); d.rounded_rectangle([150, 105, 295, 135], radius=14, fill=col + (255,), outline=BLACK + (255,), width=6)
                d.ellipse([95, 35, 175, 105], fill=WHITE + (255,), outline=BLACK + (255,), width=4); f = F(66); d.text((135 - f.getlength(letter) / 2, 26), letter, font=f, fill=BLACK)
                caps.append(cp)
            c["caps"] = caps; c["title"] = big_text_lines(b["text"], 120, max_lines=2) if b.get("text") else []
            if b.get("sub"): c["sub"] = simple(b["sub"], 52, WHITE, "black", stroke=5, max_w=960)
        elif fx == "steps":
            c["head"] = label(b.get("head", "PASO A PASO"), CYAN); c["rows"] = []
            for i, txt in enumerate(b["steps"]):
                bd = badge("num", 120); f = F(86); d = ImageDraw.Draw(bd); s_ = str(i + 1); d.text((60 - f.getlength(s_) / 2, 4), s_, font=f, fill=BLACK)
                tx = simple(txt, 74, WHITE, "black", stroke=6, max_w=760); row = Image.new("RGBA", (980, max(130, tx.height + 10)), (0, 0, 0, 0))
                rr = ImageDraw.Draw(row); rr.rounded_rectangle([60, 8, 975, row.height - 8], radius=30, fill=(20, 10, 40, 200), outline=CYAN + (255,), width=4)
                row.alpha_composite(bd, (0, (row.height - 120) // 2)); row.alpha_composite(tx, (150, (row.height - tx.height) // 2)); c["rows"].append(row)
        elif fx == "achv":
            tb = Image.new("RGBA", (960, 230), (0, 0, 0, 0)); d = ImageDraw.Draw(tb)
            d.rounded_rectangle([0, 0, 960, 230], radius=115, fill=(28, 28, 34, 245), outline=GREEN + (255,), width=8)
            d.ellipse([22, 22, 208, 208], fill=GREEN + (255,)); d.polygon([(70, 70), (160, 70), (150, 120), (115, 140), (80, 120)], fill=WHITE + (255,))
            d.rectangle([108, 138, 122, 170], fill=WHITE + (255,)); d.rectangle([85, 168, 145, 182], fill=WHITE + (255,))
            d.text((240, 30), b.get("head", "LOGRO DESBLOQUEADO"), font=F(46, "black"), fill=GREEN)
            f = F(64); d.text((240, 96), b["text"], font=f, fill=WHITE)
            c["toast"] = glow(tb, 26, 1.0); c["label"] = label(b["label"], RED) if b.get("label") else None
            if b.get("sub"): c["sub"] = simple(b["sub"], 52, WHITE, "black", stroke=5, max_w=960)
        elif fx == "cta":
            c["name"] = simple(CHANNEL, 140, WHITE); c["handle"] = simple(HANDLE, 64, CYAN, "black", stroke=5)
            c["btn"] = label("SÍGUEME", RED); c["btn"] = c["btn"].resize((c["btn"].width * 2, c["btn"].height * 2), Image.LANCZOS)
            st = Image.new("RGBA", (500, 500), (0, 0, 0, 0)); d = ImageDraw.Draw(st); d.polygon(star_pts(250, 260, 240), fill=YEL, outline=BLACK, width=12)
            f = F(220); d.text((250 - f.getlength("6") / 2, 120), "6", font=f, fill=BLACK); c["star"] = glow(st.resize((330, 330), Image.LANCZOS), 20)
        if fx == "tag":
            lb = label(b["text"], {"pink": PINK, "red": RED, "cyan": (0, 150, 200)}.get(b.get("color", "pink"), PINK))
            c["tag"] = lb.resize((int(lb.width * 1.45), int(lb.height * 1.45)), Image.LANCZOS)
            if b.get("sub"): c["sub"] = simple(b["sub"], 64, YEL, max_w=900)
        # estado de mapa
        self.pin_state = None
        if b["scene"] == "map":
            pins = SC.get("map")["pins"]; p = b.get("pin"); prev = prev_pin or (1.0, 900, 1380)
            if p is None: self.pin_state = dict(target=None, show=[], prev=prev)
            elif p == "all": self.pin_state = dict(target=None, show=list(range(6)), prev=prev, hot=list(range(6)))
            else:
                ids = p if isinstance(p, list) else [p]; xs = [pins[i] for i in ids]; tgt = (sum(x for x, _ in xs) / len(xs), sum(y for _, y in xs) / len(xs))
                self.pin_state = dict(target=tgt, show=list(range(6)), prev=prev, hot=ids)
            st = self.pin_state; self.end_pin = (1.9, st["target"][0], st["target"][1] + 120) if st["target"] else (1.0, 900, 1380)
        else: self.end_pin = None

    def fg(self, fr, t):
        b, c, fx = self.b, self.cache, self.b["fx"]
        if fx == "tag":
            ch = photo_assets(b["img"])["ch"] if b.get("img") else 600
            y = CARD_CY + ch / 2
            s_, a_ = slam(t, 0.25); paste(fr, c["tag"], W / 2, y, s_, a_)
            if "sub" in c: paste(fr, c["sub"], W / 2, CARD_CY - ch / 2 - 48, 1, slam(t, 0.45, 0.3)[1])
            return
        if fx == "title":
            n = len(c["lines"]); hs = sum(l.height for l in c["lines"]) - 20 * (n - 1); y = 700 - hs / 2
            for i, l in enumerate(c["lines"]):
                s, a = slam(t, 0.05 + i * 0.12); paste(fr, l, W / 2, y + l.height / 2, s, a); y += l.height - 20
        elif fx == "stamp":
            s, a = slam(t, 0.02, 0.22); paste(fr, c["stamp"], W / 2, 720, s * (1 + 0.5 * (s > 1)), a)
        elif fx == "big":
            s, a = slam(t, 0.0, 0.25); paste(fr, c["label"], W / 2, 430, 1, a)
            s, a = slam(t, 0.12); paste(fr, c["val"], W / 2, 680, s, a)
            if "sub" in c: s, a = slam(t, 0.35, 0.3); paste(fr, c["sub"], W / 2, 930, 1, a)
        elif fx == "list":
            n = len(c["rows"]); span = max(0.4, self.dur - 0.9); gap = 175 if n <= 3 else 150; y0 = 700 - (n - 1) * gap / 2
            for i, r in enumerate(c["rows"]):
                t0 = 0.1 + span * i / n; s, a = slam(t, t0, 0.22); paste(fr, r, W / 2, y0 + i * gap, s, a)
        elif fx == "timeline":
            d = ImageDraw.Draw(fr); y = 720; t2 = self.dur * 0.5; p = ease((t - t2 + 0.4) / 0.5)
            d.line([(150, y), (930, y)], fill=(255, 255, 255, 90), width=14)
            if p > 0: d.line([(150, y), (150 + 780 * p, y)], fill=YEL + (255,), width=16)
            for i, (x, t0) in enumerate(((220, 0.1), (860, t2))):
                s, a = slam(t, t0)
                if a <= 0: continue
                r = 34 * s; d.ellipse([x - r, y - r, x + r, y + r], fill=YEL + (255,), outline=BLACK + (255,), width=8)
                da, lb = c["pts"][i]; paste(fr, da, x, y - 150, s, a); paste(fr, lb, x, y + 140, s, a)
        elif fx == "stars":
            for i, l in enumerate(c["title"]):
                s, a = slam(t, 0.05); n = len(c["title"]); paste(fr, l, W / 2, 480 - (n - 1) * (l.height - 20) * 0.6 + i * (l.height - 20), s, a)
            for i in range(6):
                on = t > 0.4 + i * 0.22; img = self.cache.setdefault(("st", on), star_img(150, on))
                sc = 1.0
                if on and t - (0.4 + i * 0.22) < 0.2: sc = 1 + 0.6 * (1 - (t - (0.4 + i * 0.22)) / 0.2)
                paste(fr, img, 105 + i * 174, 820, sc, 1)
        elif fx == "num":
            s, a = slam(t, 0.0, 0.25); paste(fr, c["badge"], W / 2, 450, s, a, rot=int(8 * math.sin(t * 3)))
            n = len(c["lines"]); y = 720
            for i, l in enumerate(c["lines"]):
                s, a = slam(t, 0.15 + i * 0.1); paste(fr, l, W / 2, y + l.height / 2, s, a); y += l.height - 20
        elif fx == "pin":
            s, a = slam(t, 0.2); paste(fr, c["name"], W / 2, 420, s, a); s, a = slam(t, 0.35); paste(fr, c["sub"], W / 2, 560, 1, a)
        elif fx == "vs":
            s, a = slam(t, 0.05); paste(fr, c["a"], W / 2, 480, s, a)
            s2, a2 = slam(t, 0.45); paste(fr, c["b"], W / 2, 900, s2, a2)
            if a2 > 0:
                d = ImageDraw.Draw(fr); ang = t * 4
                for k in (0, math.pi):
                    x = W / 2 + 120 * math.cos(ang + k); y = 690 + 40 * math.sin(ang + k); d.ellipse([x - 22, y - 22, x + 22, y + 22], fill=PINK + (255,), outline=BLACK + (255,), width=5)
                d.arc([W / 2 - 140, 630, W / 2 + 140, 750], 0, 360, fill=WHITE + (160,), width=6)
        elif fx == "counter":
            s, a = slam(t, 0.0, 0.25); paste(fr, c["label"], W / 2, 430, 1, a)
            p = ease(min(1, t / max(0.4, b.get("roll", 1.2)))); v = b["value"] * p
            txt = b.get("prefix", "") + fmt_num(v, b.get("dec", 0)) + b.get("suffix", "")
            done = p >= 1; key = ("cnt", txt)
            if key not in c: c[key] = glow(simple(txt, 280, YEL if done else WHITE, max_w=1000), 25, 0.8 if done else 0.4)
            sc = 1.0 + (0.18 * max(0, 1 - (t - b.get("roll", 1.2)) / 0.25) if done else 0)
            paste(fr, c[key], W / 2, 680, sc, 1)
            if "sub" in c: paste(fr, c["sub"], W / 2, 920, 1, slam(t, 0.3, 0.3)[1])
        elif fx == "bars":
            n = len(c["names"]); y0 = 400
            if "title" in c:
                y = 260
                for i, l in enumerate(c["title"]): s, a = slam(t, 0.0); paste(fr, l, W / 2, y + l.height / 2, s, a); y += l.height - 20
                y0 = y + 60
            d = ImageDraw.Draw(fr); gap = min(260, 900 / n)
            for i in range(n):
                t0 = 0.1 + i * min(0.5, (self.dur - 0.8) / n); p = ease((t - t0) / 0.7)
                if t < t0: continue
                y = y0 + i * gap; paste(fr, c["names"][i], 90 + c["names"][i].width / 2, y, 1, min(1, (t - t0) * 4))
                bw = max(8, 900 * (b["bars"][i][1] / c["max"]) * p); col = YEL if b["bars"][i][1] == c["max"] else CYAN
                d.rounded_rectangle([90, y + 50, 90 + bw, y + 130], radius=18, fill=col + (255,), outline=BLACK + (255,), width=6)
                if p > 0.6: v = c["vals"][i]; paste(fr, v, min(W - v.width / 2 - 10, 90 + bw - v.width / 2 - 14) if bw > v.width + 30 else 90 + bw + v.width / 2 + 10, y + 90, 1, 1)
        elif fx == "gauge":
            s, a = slam(t, 0.0, 0.25); paste(fr, c["label"], W / 2, 330, 1, a)
            d = ImageDraw.Draw(fr); cx, cy, R = W / 2, 900, 320; mx = b["max"]
            d.arc([cx - R, cy - R, cx + R, cy + R], 180, 360, fill=(255, 255, 255, 70), width=46)
            p = ease(min(1, t / max(0.4, b.get("roll", 1.0)))); v = b["value"] * p
            d.arc([cx - R, cy - R, cx + R, cy + R], 180, 180 + 180 * v / mx, fill=(YEL if p >= 1 else CYAN) + (255,), width=46)
            for m, img in c["marks"]:
                ang = math.pi * (1 + m / mx); x1, y1 = cx + (R + 40) * math.cos(ang), cy + (R + 40) * math.sin(ang)
                d.line([(cx + (R - 30) * math.cos(ang), cy + (R - 30) * math.sin(ang)), (x1, y1)], fill=WHITE + (255,), width=8)
                paste(fr, img, cx + (R + 95) * math.cos(ang), cy + (R + 75) * math.sin(ang), 1, 1)
            wob = (0.015 * math.sin(t * 40) if p >= 1 else 0); ang = math.pi * (1 + v / mx + wob)
            d.line([(cx, cy), (cx + (R - 50) * math.cos(ang), cy + (R - 50) * math.sin(ang))], fill=RED + (255,), width=16)
            d.ellipse([cx - 34, cy - 34, cx + 34, cy + 34], fill=BLACK + (255,), outline=RED + (255,), width=8)
            txt = fmt_num(v, b.get("dec", 0)) + b.get("suffix", ""); key = ("g", txt)
            if key not in c: c[key] = glow(simple(txt, 220, YEL if p >= 1 else WHITE, max_w=900), 22, 0.7)
            paste(fr, c[key], W / 2, 1050, 1.0 + (0.15 * max(0, 1 - (t - b.get("roll", 1.0)) / 0.25) if p >= 1 else 0), 1)
            if "sub" in c: paste(fr, c["sub"], W / 2, 1200, 1, slam(t, 0.3, 0.3)[1])
        elif fx == "phone":
            e = ease(t / 0.35); paste(fr, c["ph"], W / 2, 760 + 400 * (1 - e), 1, min(1, t * 4))
            n = len(c["msgs"]); span = max(0.4, self.dur - 0.8); y = 470
            for i, m in enumerate(c["msgs"]):
                t0 = 0.25 + span * i / n; s, a = slam(t, t0, 0.22)
                if a > 0: paste(fr, m, W / 2, y + m.height / 2, s, a)
                y += m.height + 26
        elif fx == "keypad":
            s, a = slam(t, 0.0, 0.25); paste(fr, c["label"], W / 2, 300, 1, a)
            code = b["code"]; n = len(code); t1 = b.get("t1", 0.5); dt = b.get("dt", 0.32); typed = sum(1 for i in range(n) if t >= t1 + i * dt)
            d = ImageDraw.Draw(fr); ok = typed >= n and t > t1 + n * dt + 0.15
            d.rounded_rectangle([190, 380, 890, 560], radius=30, fill=(6, 20, 12, 240), outline=((GREEN if ok else CYAN) + (255,)), width=8)
            txt = " ".join(code[:typed] + "_" * (n - typed)); key = ("kd", txt, ok)
            if key not in c: c[key] = glow(simple(txt if not ok else b.get("ok", "ABIERTO"), 140, GREEN if ok else YEL, max_w=660), 20, 0.8)
            paste(fr, c[key], W / 2, 470, 1, 1)
            last = code[typed - 1] if typed and t < t1 + (typed - 1) * dt + 0.2 else None
            keys = list("123456789") + ["*", "0", "#"]
            for i, k_ in enumerate(keys):
                x = W / 2 + (i % 3 - 1) * 210; y = 680 + (i // 3) * 165; on = (k_ == last)
                paste(fr, c["keys"][(k_, on)], x, y, 1.08 if on else 1, 1)
            if "sub" in c: paste(fr, c["sub"], W / 2, 1300, 1, slam(t, 0.3, 0.3)[1])
        elif fx == "board":
            e = ease(t / 0.3); paste(fr, c["board"], W / 2, 760 + 300 * (1 - e), 1, min(1, t * 4))
            pos = [(300, 420), (780, 470), (290, 900), (790, 920), (540, 1130)]
            if c["head"] is not None:
                s, a = slam(t, 0.1); paste(fr, c["head"], W / 2, 640, s, a, rot=-4)
            n = len(c["notes"]); span = max(0.4, self.dur - 0.9); d = ImageDraw.Draw(fr); shown = []
            for i, m in enumerate(c["notes"]):
                t0 = 0.3 + span * i / n; s, a = slam(t, t0, 0.2)
                if a > 0: shown.append(pos[i % 5])
            for i in range(1, len(shown)): d.line([shown[i - 1], shown[i]], fill=RED + (230,), width=6)
            for i, m in enumerate(c["notes"]):
                t0 = 0.3 + span * i / n; s, a = slam(t, t0, 0.2)
                if a > 0: paste(fr, m, pos[i % 5][0], pos[i % 5][1], s, a)
        elif fx == "card":
            fl = b.get("flip", 0.6); p = ease(t / fl); ang = math.pi * (1 - p); sx = abs(math.cos(ang)); img = c["back"] if ang > math.pi / 2 else c["card"]
            if sx > 0.02:
                sc = img.resize((max(2, int(img.width * sx)), img.height), Image.BILINEAR); paste(fr, sc, W / 2, 760 + 18 * math.sin(t * 2.2), 1, 1, rot=int(4 * math.sin(t * 1.5)))
            if "sub" in c: paste(fr, c["sub"], W / 2, 1270, 1, slam(t, fl, 0.3)[1])
        elif fx == "toggle":
            s, a = slam(t, 0.0, 0.25); paste(fr, c["head"], W / 2, 330, 1, a)
            d = ImageDraw.Draw(fr); n = len(b["rows"]); pan_h = 200 * n + 60; y0 = 440
            d.rounded_rectangle([60, y0, W - 60, y0 + pan_h], radius=30, fill=(14, 10, 30, 225), outline=CYAN + (200,), width=6)
            for i, row in enumerate(b["rows"]):
                name, kind, v0, v1 = row; y = y0 + 50 + i * 200; t0 = 0.35 + i * max(0.35, (self.dur - 1.2) / n); p = ease((t - t0) / 0.45)
                hot = 0 <= t - t0 < 0.9
                if hot: d.rounded_rectangle([80, y - 20, W - 80, y + 140], radius=22, fill=(255, 214, 64, 40), outline=YEL + (255,), width=5)
                paste(fr, c["names"][i], 110 + c["names"][i].width / 2, y + 30, 1, 1)
                if kind == "slider":
                    x0, x1 = 110, 760; yy = y + 105; d.rounded_rectangle([x0, yy - 10, x1, yy + 10], radius=10, fill=(255, 255, 255, 70))
                    v = lerp(v0, v1, p); xk = x0 + (x1 - x0) * v / 10; d.rounded_rectangle([x0, yy - 10, xk, yy + 10], radius=10, fill=CYAN + (255,))
                    d.ellipse([xk - 26, yy - 26, xk + 26, yy + 26], fill=WHITE + (255,), outline=BLACK + (255,), width=5)
                    txt = str(int(round(v))); key = ("tv", txt)
                    if key not in c: c[key] = simple(txt, 110, YEL)
                    paste(fr, c[key], 900, y + 70, 1 + (0.15 * (1 - p) if p > 0 else 0), 1)
                else:
                    on = (v1 if p >= 0.5 else v0) == "ON"; xs = 820; d.rounded_rectangle([xs, y + 30, xs + 170, y + 110], radius=40, fill=(GREEN if on else (90, 90, 110)) + (255,))
                    kx = lerp(xs + 40 if v0 == "OFF" else xs + 130, xs + 40 if v1 == "OFF" else xs + 130, p); d.ellipse([kx - 34, y + 36, kx + 34, y + 104], fill=WHITE + (255,))
                    key = ("ts", on)
                    if key not in c: c[key] = simple("SÍ" if on else "NO", 64, GREEN if on else RED, "black", stroke=4)
                    paste(fr, c[key], 740, y + 70, 1, 1)
        elif fx == "alert":
            e = back(min(1, t / 0.35)); sh = int(14 * math.sin(t * 60) * max(0, 1 - t / 0.5)); paste(fr, c["win"], W / 2 + sh, 760, 0.6 + 0.4 * e, min(1, t * 5))
            if int(t * 4) % 2 == 0 and t > 0.4:
                d = ImageDraw.Draw(fr); d.rounded_rectangle([W / 2 - 480, 380, W / 2 + 480, 1140], radius=40, outline=RED + (200,), width=8)
            if "sub" in c: paste(fr, c["sub"], W / 2, 1230, 1, slam(t, 0.4, 0.3)[1])
        elif fx == "cube":
            y = 300
            for l in c["title"]: s, a = slam(t, 0.0); paste(fr, l, W / 2, y + l.height / 2, s, a); y += l.height - 20
            hit = b.get("hit", 99.0); bob = 18 * math.sin(t * 2.4)
            if t < hit: paste(fr, c["cube"], W / 2, 860 + bob, 1.0, 0.85 + 0.15 * math.sin(t * 5), rot=int(4 * math.sin(t * 1.7)))
            else:
                k = t - hit
                if k < 0.25:
                    fl = Image.new("RGBA", (W, H), (255, 240, 160, int(200 * (1 - k / 0.25)))); fr.alpha_composite(fl)
                d = ImageDraw.Draw(fr)
                for j in range(12):
                    ang = j * math.pi / 6; rr = 80 + 600 * k; d.rectangle([W / 2 + rr * math.cos(ang) - 14, 760 + rr * math.sin(ang) + 300 * k * k - 14, W / 2 + rr * math.cos(ang) + 14, 760 + rr * math.sin(ang) + 300 * k * k + 14], fill=YEL + (max(0, int(255 * (1 - k))),))
                for j, cp in enumerate(c["caps"]):
                    p = ease(min(1, k / 0.6)); x = W / 2 + (-210 if j == 0 else 210) * p; yy = 760 - 200 * math.sin(math.pi * min(1, k / 0.6)) + 120 * p
                    paste(fr, cp, x, yy, 0.6 + 0.6 * p, 1, rot=int((1 - p) * (40 if j else -40)))
            if "sub" in c: paste(fr, c["sub"], W / 2, 1230, 1, slam(t, 0.3, 0.3)[1])
        elif fx == "steps":
            paste(fr, c["head"], W / 2, 330, slam(t, 0.0, 0.25)[0], slam(t, 0.0, 0.25)[1])
            n = len(c["rows"]); span = max(0.4, self.dur - 0.8); gap = 170; y0 = 720 - (n - 1) * gap / 2
            cur = max([i for i in range(n) if t >= 0.1 + span * i / n] or [0])
            for i, r in enumerate(c["rows"]):
                t0 = 0.1 + span * i / n; s_, a_ = slam(t, t0, 0.22)
                if a_ <= 0: continue
                paste(fr, r, W / 2, y0 + i * gap, s_ * (1.06 if i == cur else 0.94), a_ * (1.0 if i == cur else 0.55))
        elif fx == "achv":
            e = ease(min(1, t / 0.45)); y = lerp(-200, 640, e); paste(fr, c["toast"], W / 2, y, 1, 1)
            if c["label"] is not None and t > 0.5:
                s_, a_ = slam(t, 0.5); paste(fr, c["label"], W / 2, 900, s_ * 1.4, a_)
            if "sub" in c: paste(fr, c["sub"], W / 2, 1100, 1, slam(t, 0.7, 0.3)[1])
        elif fx == "cta":
            s, a = slam(t, 0.0, 0.3); paste(fr, c["star"], W / 2, 430, s, a, rot=int(10 * math.sin(t * 2.5)))
            s, a = slam(t, 0.15); paste(fr, c["name"], W / 2, 700, s, a); paste(fr, c["handle"], W / 2, 820, 1, slam(t, 0.25)[1])
            pul = 1 + 0.06 * math.sin(t * 9); paste(fr, c["btn"], W / 2, 1010, pul * slam(t, 0.4)[0], slam(t, 0.4)[1])

    def caption(self, fr, t):
        if self.b["fx"] == "cta" and t > self.dur - 0.1: return
        ci, wi = 0, -1
        for t0, c_, w_ in self.times:
            if t >= t0: ci, wi = c_, w_
        if wi < 0: return
        k = ("cap", ci, wi)
        if k not in self.cache: self.cache[k] = cap_img(self.chunks[ci], wi)
        img = self.cache[k]; first = [x for x in self.times if x[1] == ci][0][0]; p = min(1, (t - first) / 0.12)
        paste(fr, img, W / 2, 1390, 0.85 + 0.15 * back(p), 1)

class Video:
    def __init__(self, v):
        self.v = v; self.durs = json.load(open(f"{ROOT}/build/{v['id']}.json")); self.total = sum(self.durs)
        self.beats = []; prev = None; prev_view = None
        for i, (b, n) in enumerate(zip(v["beats"], self.durs)):
            bt = Beat(b, n, i, prev); self.beats.append(bt)
            if bt.end_pin: prev = bt.end_pin
            if b["scene"] == "photo":
                bt.pin_state = dict(img=b["img"], focus=tuple(b.get("focus", (0.5, 0.4))), kb=b.get("kb", "in"), fog=b.get("fog", False), zmax=b.get("zmax", 1.14), dur=bt.dur, credit=b.get("credit", "Imagen: Rockstar Games"))
            elif b["scene"] == "realmap":
                if prev_view is None:
                    MW_, MH_ = map_assets()["size"]; prev_view = (MW_ / 2, MH_ / 2, 1.0)
                to = tuple(b["to"]); bt.pin_state = dict(frm=prev_view, to=to, name=b.get("name"))
                prev_view = (to[0], to[1], to[2] * (1 + 0.04 * max(0, bt.dur - 1.3)))
        self.brand = self.mk_brand()

    def mk_brand(self):
        im = Image.new("RGBA", (W, 200), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
        d.polygon(star_pts(80, 120, 30), fill=YEL, outline=BLACK, width=3); d.text((124, 96), CHANNEL, font=F(40, "black"), fill=WHITE, stroke_width=3, stroke_fill=BLACK)
        return im

    def frame(self, bi, f):
        bt = self.beats[bi]; t = f / FPS; g = sum(self.durs[:bi]) + f; T = g / FPS
        fr = background(bt.b["scene"], T, t, bt.pin_state)
        fr.alpha_composite(vignette())
        layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        bt.fg(layer, t + ((0.6 if bt.b["fx"] not in ("counter", "bars", "gauge", "keypad", "card", "toggle", "alert", "cube", "achv") else 0.35) if bi == 0 else 0)); bt.caption(layer, max(t, 0.07) if bi == 0 else t)
        dx = dy = 0
        if bt.shake_t is not None and t < 0.35:
            k = (1 - t / 0.35) * 18; dx, dy = int(rng.uniform(-k, k)), int(rng.uniform(-k, k))
        fr.alpha_composite(layer, (dx, dy)) if dx >= 0 and dy >= 0 else _paste_clip(fr, layer, dx, dy)
        fr.alpha_composite(self.brand)
        d = ImageDraw.Draw(fr); d.rectangle([0, 0, W, 10], fill=(0, 0, 0, 120)); d.rectangle([0, 0, int(W * (g + 1) / self.total), 10], fill=YEL + (255,))
        if bi > 0 and f < 5:  # transición: destello + barrido
            fl = Image.new("RGBA", (W, H), (255, 255, 255, [150, 90, 50, 25, 10][f])); fr.alpha_composite(fl)
        return fr

    def render(self, out_dir=None):
        out_dir = out_dir or f"{ROOT}/build/{self.v['id']}"; os.makedirs(out_dir, exist_ok=True); files = []
        for bi, n in enumerate(self.durs):
            fin = f"{out_dir}/s{bi:02d}.mp4"; tmp = f"{out_dir}/s{bi:02d}.tmp.mp4"
            p = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                                  "-c:v", "libx264", "-crf", "19", "-preset", "veryfast", "-pix_fmt", "yuv420p", tmp], stdin=subprocess.PIPE)
            for f in range(n): p.stdin.write(self.frame(bi, f).convert("RGB").tobytes())
            p.stdin.close()
            if p.wait() != 0: raise RuntimeError(fin)
            os.replace(tmp, fin); files.append(fin)
        lst = f"{out_dir}/list.txt"; open(lst, "w").write("".join(f"file '{x}'\n" for x in files))
        silent = f"{out_dir}/video.mp4"; subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0", "-i", lst, "-c", "copy", silent], check=True)
        os.makedirs(f"{ROOT}/out", exist_ok=True); final = f"{ROOT}/out/GTA6_{self.v['id']}.mp4"
        subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", silent, "-i", f"{ROOT}/build/{self.v['id']}.wav", "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", "-shortest", final], check=True)
        return final

if __name__ == "__main__":
    mode = sys.argv[1]
    if mode == "frames":
        v = Video(next(x for x in VIDEOS2 if x["id"] == sys.argv[2])); os.makedirs(f"{ROOT}/frames", exist_ok=True)
        for spec in sys.argv[3:]:
            bi, f = map(int, spec.split(":")); f = min(f, v.durs[bi] - 1)
            v.frame(bi, f).convert("RGB").save(f"{ROOT}/frames/{v.v['id']}_{bi}_{f}.jpg", quality=85)
    else:
        for vid in sys.argv[2:]: print(Video(next(x for x in VIDEOS2 if x["id"] == vid)).render(), flush=True)
