"""Foto de perfil (800x800) y banner (2560x1440) del canal Sexta Estrella.
Arte original: atardecer synthwave de Leonida, sin logos ni personajes de Rockstar."""
import math, random, sys
import cairocffi as cairo
import numpy as np
import cv2

OUT = sys.argv[1] if len(sys.argv) > 1 else "."
random.seed(6)

def hexc(h, a=1.0):
    h = h.lstrip("#")
    return tuple(int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)) + (a,)

def surf(w, h):
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, w, h)
    return s, cairo.Context(s)

def to_np(s):
    s.flush()
    return np.ndarray((s.get_height(), s.get_width(), 4), np.uint8, s.get_data()).copy()

def glow(base, layer, k, strength=1.0):
    """Suma un brillo desenfocado de 'layer' (BGRA premultiplicado) sobre base."""
    h, w = layer.shape[:2]
    small = cv2.resize(layer, (w // 4, h // 4), interpolation=cv2.INTER_AREA)
    kk = max(3, (k // 4) | 1)
    small = cv2.GaussianBlur(small, (kk, kk), 0)
    big = cv2.resize(small, (w, h), interpolation=cv2.INTER_LINEAR)
    return cv2.addWeighted(base, 1.0, big, strength, 0)

def over(base, layer):
    a = layer[..., 3:4].astype(np.uint16)
    out = (layer[..., :3].astype(np.uint16) + base[..., :3].astype(np.uint16) * (255 - a) // 255)
    res = base.copy()
    res[..., :3] = np.clip(out, 0, 255).astype(np.uint8)
    return res

def star_path(ctx, cx, cy, r, rot=-math.pi / 2, inner=0.45):
    for i in range(10):
        rr = r if i % 2 == 0 else r * inner
        a = rot + i * math.pi / 5
        (ctx.move_to if i == 0 else ctx.line_to)(cx + rr * math.cos(a), cy + rr * math.sin(a))
    ctx.close_path()

def palm(ctx, x, base_y, h, lean, scale=1.0, color="#12062a"):
    ctx.set_source_rgba(*hexc(color))
    # tronco curvo que se estrecha
    top_x, top_y = x + lean, base_y - h
    steps = 40
    left, right = [], []
    for i in range(steps + 1):
        t = i / steps
        px = x + lean * (t ** 1.6)
        py = base_y - h * t
        wdt = (26 - 14 * t) * scale
        left.append((px - wdt, py)); right.append((px + wdt, py))
    ctx.move_to(*left[0])
    for p in left[1:]: ctx.line_to(*p)
    for p in reversed(right): ctx.line_to(*p)
    ctx.close_path(); ctx.fill()
    # hojas
    for ang, ln in [(-170, 330), (-140, 360), (-110, 300), (-70, 300), (-40, 360), (-10, 330), (-200, 250), (20, 250), (-90, 230)]:
        a = math.radians(ang)
        ln *= scale
        ex, ey = top_x + ln * math.cos(a), top_y + ln * math.sin(a) + ln * 0.35
        cx1, cy1 = top_x + ln * 0.5 * math.cos(a), top_y + ln * 0.5 * math.sin(a) - 60 * scale
        nx, ny = -math.sin(a), math.cos(a)
        wdt = 34 * scale
        ctx.move_to(top_x, top_y)
        ctx.curve_to(cx1 + nx * wdt, cy1 + ny * wdt, ex, ey - 10 * scale, ex, ey)
        ctx.curve_to(ex, ey + 10 * scale, cx1 - nx * wdt, cy1 - ny * wdt, top_x, top_y)
        ctx.fill()
    ctx.arc(top_x, top_y, 22 * scale, 0, 2 * math.pi); ctx.fill()

def sky(ctx, w, h, horizon):
    g = cairo.LinearGradient(0, 0, 0, horizon)
    for o, c in [(0, "#0b0624"), (0.35, "#2a0b52"), (0.62, "#6d1a7e"), (0.82, "#d42f7d"), (1, "#ff8a4c")]:
        g.add_color_stop_rgba(o, *hexc(c))
    ctx.set_source(g); ctx.rectangle(0, 0, w, horizon); ctx.fill()
    for _ in range(int(w * horizon / 9000)):
        x, y = random.uniform(0, w), random.uniform(0, horizon * 0.55)
        ctx.set_source_rgba(1, 1, 1, random.uniform(0.25, 0.9))
        ctx.arc(x, y, random.uniform(0.8, 2.4), 0, 2 * math.pi); ctx.fill()

def sun(ctx, cx, cy, r, horizon):
    g = cairo.LinearGradient(0, cy - r, 0, cy + r)
    for o, c in [(0, "#fff27a"), (0.45, "#ffb03a"), (0.8, "#ff4f7b"), (1, "#c2187a")]:
        g.add_color_stop_rgba(o, *hexc(c))
    ctx.save()
    ctx.rectangle(0, 0, 99999, horizon); ctx.clip()
    ctx.arc(cx, cy, r, 0, 2 * math.pi); ctx.set_source(g); ctx.fill()
    # franjas retro en la mitad inferior
    ctx.set_operator(cairo.OPERATOR_CLEAR)
    y, gap = cy + r * 0.08, r * 0.035
    while y < cy + r:
        ctx.rectangle(cx - r - 2, y, 2 * r + 4, gap); ctx.fill()
        y += gap * 2.3; gap *= 1.22
    ctx.restore()

def skyline(ctx, w, horizon, x0, x1, hmin, hmax, color="#1a0838"):
    x = x0
    while x < x1:
        bw = random.uniform(40, 120)
        bh = random.uniform(hmin, hmax)
        ctx.set_source_rgba(*hexc(color))
        ctx.rectangle(x, horizon - bh, bw, bh); ctx.fill()
        if random.random() < 0.25:  # antena
            ctx.rectangle(x + bw / 2 - 2, horizon - bh - 40, 4, 40); ctx.fill()
        for wy in np.arange(horizon - bh + 14, horizon - 10, 22):
            for wx in np.arange(x + 10, x + bw - 12, 18):
                if random.random() < 0.28:
                    ctx.set_source_rgba(*hexc(random.choice(["#ffd36b", "#5ff4ff", "#ff6fb5"]), 0.85))
                    ctx.rectangle(wx, wy, 7, 9); ctx.fill()
        x += bw + random.uniform(4, 20)

def sea(ctx, w, h, horizon, sun_x, sun_r):
    g = cairo.LinearGradient(0, horizon, 0, h)
    for o, c in [(0, "#4a1466"), (0.4, "#1d0a3d"), (1, "#07031a")]:
        g.add_color_stop_rgba(o, *hexc(c))
    ctx.set_source(g); ctx.rectangle(0, horizon, w, h - horizon); ctx.fill()
    y, i = horizon + 8, 0
    while y < h:
        half = sun_r * (0.95 - i * 0.06)
        if half < 30: break
        ctx.set_source_rgba(*hexc("#ff8a4c" if i < 4 else "#ff4f7b", 0.75 - i * 0.05))
        ctx.rectangle(sun_x - half, y, 2 * half, 6 + i * 1.5); ctx.fill()
        y += 18 + i * 9; i += 1

def text_layer(w, h, text, family, size, cx, cy, fill, outline=None, ow=0, weight=cairo.FONT_WEIGHT_NORMAL, spacing=0):
    s, ctx = surf(w, h)
    ctx.select_font_face(family, cairo.FONT_SLANT_NORMAL, weight)
    ctx.set_font_size(size)
    xb, yb, tw, th, xa, _ = ctx.text_extents(text)
    total = xa + spacing * (len(text) - 1)
    x = cx - total / 2
    y = cy - (yb + th / 2)
    for ch in text:
        ctx.move_to(x, y); ctx.text_path(ch)
        x += ctx.text_extents(ch)[4] + spacing
    if outline:
        ctx.set_source_rgba(*hexc(outline)); ctx.set_line_width(ow)
        ctx.set_line_join(cairo.LINE_JOIN_ROUND); ctx.stroke_preserve()
    ctx.set_source_rgba(*hexc(fill)); ctx.fill()
    return to_np(s), total

# ---------------------------------------------------------------- banner
def banner():
    W, H = 2560, 1440
    HZ = 930  # horizonte: justo en el borde inferior de la zona segura
    s, ctx = surf(W, H)
    sky(ctx, W, H, HZ)
    sun(ctx, 1280, HZ - 40, 420, HZ)
    skyline(ctx, W, HZ, 0, 760, 60, 230)
    skyline(ctx, W, HZ, 1800, W, 60, 260)
    skyline(ctx, W, HZ, 760, 1800, 20, 70, color="#2a0c4a")
    sea(ctx, W, H, HZ, 1280, 420)
    palm(ctx, 330, H + 40, 1150, 150, 1.25)
    palm(ctx, 560, H + 60, 820, -90, 0.95)
    palm(ctx, 2250, H + 40, 1180, -170, 1.3)
    palm(ctx, 1990, H + 60, 780, 110, 0.9)
    img = to_np(s)

    # seis estrellas: cinco blancas y la sexta dorada (la del nombre)
    st, sc = surf(W, H)
    xs = [1280 + (i - 2.5) * 96 for i in range(6)]
    for i, x in enumerate(xs):
        r = 40 if i < 5 else 52
        star_path(sc, x, 572, r)
        sc.set_source_rgba(*hexc("#ffffff" if i < 5 else "#ffd23f")); sc.fill_preserve()
        sc.set_source_rgba(*hexc("#1a0838")); sc.set_line_width(6); sc.stroke()
    stars = to_np(st)
    gold, gc = surf(W, H); star_path(gc, xs[5], 572, 70); gc.set_source_rgba(*hexc("#ffb000")); gc.fill()
    img = glow(img, to_np(gold), 81, 1.4)
    img = over(img, stars)

    # título neón
    pink, _ = text_layer(W, H, "SEXTA ESTRELLA", "Anton", 215, 1280, 718, "#ff2d95", spacing=6)
    cyan, _ = text_layer(W, H, "SEXTA ESTRELLA", "Anton", 215, 1288, 726, "#00e5ff", spacing=6)
    title, _ = text_layer(W, H, "SEXTA ESTRELLA", "Anton", 215, 1280, 718, "#ffffff", "#1a0838", 14, spacing=6)
    img = glow(img, pink, 121, 1.6)
    img = over(img, cyan)
    img = over(img, title)

    # subtítulo en cápsula
    sub_text = "EASTER EGGS Y SECRETOS DE GTA 6"
    probe, sw = text_layer(W, H, sub_text, "Poppins Black", 50, 1280, 856, "#ffffff", spacing=2)
    ps, pc = surf(W, H)
    pw, ph = sw + 80, 78
    x0, y0, rr = 1280 - pw / 2, 856 - ph / 2, ph / 2
    pc.new_sub_path()
    pc.arc(x0 + pw - rr, y0 + rr, rr, -math.pi / 2, math.pi / 2)
    pc.arc(x0 + rr, y0 + rr, rr, math.pi / 2, 3 * math.pi / 2)
    pc.close_path()
    pc.set_source_rgba(*hexc("#0b0624", 0.88)); pc.fill_preserve()
    pc.set_source_rgba(*hexc("#00e5ff")); pc.set_line_width(5); pc.stroke()
    img = over(img, to_np(ps))
    img = over(img, probe)
    handle, _ = text_layer(W, H, "@laasextaestrella  ·  un Short nuevo cada día", "Poppins", 34, 1280, 912, "#ffffff", "#0b0624", 8, weight=cairo.FONT_WEIGHT_BOLD)
    img = over(img, handle)
    cv2.imwrite(f"{OUT}/banner_youtube_2560x1440.png", img[..., :3])

# ---------------------------------------------------------------- perfil
def profile():
    S = 800
    HZ = 560
    s, ctx = surf(S, S)
    sky(ctx, S, S, HZ)
    sun(ctx, 400, HZ - 10, 300, HZ)
    skyline(ctx, S, HZ, 0, 230, 30, 120)
    skyline(ctx, S, HZ, 570, S, 30, 130)
    sea(ctx, S, S, HZ, 400, 300)
    palm(ctx, 70, S + 30, 640, 90, 0.7)
    palm(ctx, 740, S + 30, 600, -100, 0.68)
    img = to_np(s)

    cx, cy, R = 400, 395, 285
    rot = -math.pi / 2 + math.radians(-8)
    g, gc = surf(S, S); star_path(gc, cx, cy, R + 20, rot, 0.5); gc.set_source_rgba(*hexc("#ff2d95")); gc.fill()
    img = glow(img, to_np(g), 71, 1.7)
    st, sc = surf(S, S)
    star_path(sc, cx, cy, R, rot, 0.5)
    grad = cairo.LinearGradient(0, cy - R, 0, cy + R)
    for o, c in [(0, "#fff27a"), (0.55, "#ffc02e"), (1, "#ff8a1f")]:
        grad.add_color_stop_rgba(o, *hexc(c))
    sc.set_source(grad); sc.fill_preserve()
    sc.set_source_rgba(*hexc("#1a0838")); sc.set_line_width(16); sc.set_line_join(cairo.LINE_JOIN_ROUND); sc.stroke()
    img = over(img, to_np(st))
    six, _ = text_layer(S, S, "6", "Anton", 250, cx + 2, cy + 18, "#1a0838")
    six_c, _ = text_layer(S, S, "6", "Anton", 250, cx + 9, cy + 24, "#00b8d4")
    img = over(img, six_c)
    img = over(img, six)
    cv2.imwrite(f"{OUT}/perfil_youtube_800x800.png", img[..., :3])

banner()
profile()
