"""Blue motions for 'Phisiofisica - segurança' (style of the user's references: soft blue gradient bg + faint grid,
a big circle with a cut-out sticker illustration, serif-italic kicker + big condensed headline).
usage: python3 motion.py m1|m2|m3|m4|m5 out.mov   (runs from the folder holding src.mov)"""
import sys, math, subprocess
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

W, H, FPS = 1440, 2560, 30
K = W / 1080
SRC = "src.mov"
NAVY = (12, 38, 84); DEEP = (24, 86, 178); SKY = (98, 168, 230); WHITE = (255, 255, 255)
RED = (226, 64, 52); YEL = (250, 200, 40); GRN = (46, 170, 90)
ANTON = "/root/.fonts/Anton-400.ttf"; SERIF = "/root/.fonts/Playfair-400i.ttf"
rng = np.random.default_rng(3)

def ease(x): x = min(max(x, 0), 1); return 1 - (1 - x) ** 3
def back(x, s=1.6):
    x = min(max(x, 0), 1) - 1
    return x * x * ((s + 1) * x + s) + 1

# ---------------- background: soft blue gradient (ref 1) + faint grid and light streaks (ref 2) ----------------
def make_bg():
    yy, xx = np.mgrid[0:H // 4, 0:W // 4].astype(np.float32)
    h, w = yy.shape
    base = np.zeros((h, w, 3), np.float32)
    top = np.array([150, 200, 242], np.float32); bot = np.array([80, 150, 215], np.float32)
    t = (yy / h)[..., None]
    base = top * (1 - t) + bot * t
    glow = np.exp(-(((xx) / (w * 0.55)) ** 2 + ((yy) / (h * 0.32)) ** 2))[..., None]   # white glow top-left
    base = base * (1 - 0.75 * glow) + 255 * 0.75 * glow
    # low-frequency blobs
    noise = rng.normal(0, 1, (h // 40 + 2, w // 40 + 2)).astype(np.float32)
    n = np.asarray(Image.fromarray(((noise - noise.min()) / np.ptp(noise) * 255).astype(np.uint8)).resize((w, h), Image.BICUBIC), np.float32) / 255
    base += (n[..., None] - 0.5) * 34
    img = Image.fromarray(np.clip(base, 0, 255).astype(np.uint8)).resize((W + 200, H + 200), Image.BICUBIC).filter(ImageFilter.GaussianBlur(40))
    img = img.convert("RGBA")
    # faint grid
    g = Image.new("RGBA", img.size, (0, 0, 0, 0)); d = ImageDraw.Draw(g)
    step = int(70 * K)
    for x in range(0, img.size[0], step): d.line([(x, 0), (x, img.size[1])], fill=(255, 255, 255, 34), width=2)
    for y in range(0, img.size[1], step): d.line([(0, y), (img.size[0], y)], fill=(255, 255, 255, 34), width=2)
    img.alpha_composite(g)
    # diagonal light streaks (window light)
    s = Image.new("L", img.size, 0); d = ImageDraw.Draw(s)
    for off in (-300, 500, 1300):
        d.polygon([(0, 900 + off), (img.size[0], 300 + off), (img.size[0], 520 + off), (0, 1120 + off)], fill=60)
    s = s.filter(ImageFilter.GaussianBlur(60))
    img.alpha_composite(Image.merge("RGBA", (*[Image.new("L", img.size, 255)] * 3, s)))
    return img
BG = make_bg()

# ---------------- stickers (flat illustrations with a white cut-out border + shadow) ----------------
S = 2  # draw at 2x
def sticker(draw_fn, size):
    w, h = int(size[0] * K * S), int(size[1] * K * S)
    art = Image.new("RGBA", (w, h), (0, 0, 0, 0)); draw_fn(ImageDraw.Draw(art), w, h, art)
    a = art.split()[3]
    pad = int(40 * S)
    big = Image.new("L", (w + 2 * pad, h + 2 * pad), 0); big.paste(a, (pad, pad))
    border = big.filter(ImageFilter.MaxFilter(int(14 * S) * 2 + 1)).filter(ImageFilter.GaussianBlur(1.5))
    out = Image.new("RGBA", big.size, (0, 0, 0, 0))
    sh = Image.new("RGBA", big.size, (8, 30, 70, 0)); sh.putalpha(border.point(lambda v: int(v * 0.45)))
    out.alpha_composite(sh.filter(ImageFilter.GaussianBlur(14 * S)), (int(10 * S), int(18 * S)))
    wl = Image.new("RGBA", big.size, (255, 255, 255, 0)); wl.putalpha(border); out.alpha_composite(wl)
    out.alpha_composite(art, (pad, pad))
    # paper grain
    arr = np.array(out).astype(np.int16); m = arr[..., 3:] > 0
    arr[..., :3] += (rng.normal(0, 5, arr[..., :3].shape) * m).astype(np.int16)
    out = Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8))
    return out.resize((out.size[0] // S, out.size[1] // S), Image.LANCZOS)

def lifebuoy(d, w, h, im):
    cx, cy, R, r = w / 2, h / 2, min(w, h) / 2 - 4, min(w, h) * 0.24
    d.ellipse([cx - R, cy - R, cx + R, cy + R], fill=WHITE)
    for k in range(4):
        a0 = k * 90 + 20
        d.pieslice([cx - R, cy - R, cx + R, cy + R], a0, a0 + 50, fill=RED)
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(0, 0, 0, 0))
    # rope
    lw = int(w * 0.018)
    for k in range(4):
        a = math.radians(k * 90 + 45 + 90)
        d.arc([cx - R * 0.98, cy - R * 0.98, cx + R * 0.98, cy + R * 0.98], k * 90 - 25 + 90, k * 90 + 25 + 90, fill=(225, 205, 160), width=lw)
    d.ellipse([cx - R, cy - R, cx + R, cy + R], outline=(205, 215, 230), width=int(w * 0.01))
    d.ellipse([cx - r, cy - r, cx + r, cy + r], outline=(205, 215, 230), width=int(w * 0.01))

def ladder(d, w, h, im):
    # water
    d.rounded_rectangle([0, h * 0.62, w, h], radius=int(w * 0.06), fill=(40, 150, 220))
    for k in range(4):
        y = h * (0.70 + k * 0.08)
        pts = [(x, y + math.sin(x / w * 12 + k) * h * 0.012) for x in np.linspace(w * 0.05, w * 0.95, 30)]
        d.line(pts, fill=(170, 220, 250), width=int(w * 0.012))
    steel = (200, 210, 222); dark = (130, 145, 165); lw = int(w * 0.055)
    for x in (w * 0.30, w * 0.70):
        d.line([(x, h * 0.92), (x, h * 0.25)], fill=steel, width=lw)
        d.arc([x - w * 0.16, h * 0.05, x + w * 0.0, h * 0.45], 180, 360, fill=steel, width=lw) if False else None
        d.arc([x - w * 0.0, h * 0.08, x + w * 0.24, h * 0.42], 180, 270, fill=steel, width=lw)
    for y in (0.50, 0.66, 0.82):
        d.line([(w * 0.30, h * y), (w * 0.70, h * y)], fill=dark, width=int(w * 0.04))
    d.rectangle([w * 0.05, h * 0.56, w * 0.95, h * 0.62], fill=(240, 236, 226))

def flags(d, w, h, im):
    cols = [GRN, YEL, RED]
    for k, c in enumerate(cols):
        x = w * (0.17 + 0.33 * k); top = h * (0.10 + 0.04 * (k % 2))
        d.line([(x, top), (x, h * 0.96)], fill=(110, 90, 70), width=int(w * 0.025))
        wave = [(x, top), (x + w * 0.10, top + h * 0.02), (x + w * 0.22, top + h * 0.06), (x + w * 0.24, top + h * 0.20),
                (x + w * 0.12, top + h * 0.22), (x, top + h * 0.26)]
        d.polygon(wave, fill=c)
    d.rounded_rectangle([0, h * 0.86, w, h * 0.98], radius=int(h * 0.05), fill=(238, 214, 160))

def warning(d, w, h, im):
    m = w * 0.04
    d.rounded_rectangle([m, m, w - m, h - m], radius=int(w * 0.08), fill=YEL) if False else None
    tri = [(w / 2, h * 0.05), (w * 0.97, h * 0.92), (w * 0.03, h * 0.92)]
    d.polygon(tri, fill=YEL)
    d.line(tri + [tri[0]], fill=(30, 30, 30), width=int(w * 0.05), joint="curve")
    d.rounded_rectangle([w * 0.46, h * 0.32, w * 0.54, h * 0.68], radius=int(w * 0.04), fill=(30, 30, 30))
    d.ellipse([w * 0.455, h * 0.74, w * 0.545, h * 0.83], fill=(30, 30, 30))

def whistle(d, w, h, im):
    body = (255, 120, 40)
    d.ellipse([w * 0.08, h * 0.30, w * 0.62, h * 0.84], fill=body)
    d.rounded_rectangle([w * 0.35, h * 0.30, w * 0.95, h * 0.52], radius=int(h * 0.06), fill=body)
    d.ellipse([w * 0.24, h * 0.45, w * 0.46, h * 0.67], fill=(255, 190, 140))
    d.rectangle([w * 0.62, h * 0.30, w * 0.74, h * 0.38], fill=(30, 30, 30))
    d.ellipse([w * 0.05, h * 0.06, w * 0.30, h * 0.31], outline=(200, 210, 225), width=int(w * 0.035))
    d.line([(w * 0.05, h * 0.18), (w * 0.0, h * 0.0)], fill=(40, 90, 200), width=int(w * 0.03))

def goggles(d, w, h, im):
    d.line([(0, h * 0.5), (w, h * 0.5)], fill=(20, 40, 90), width=int(h * 0.09))
    for cx in (w * 0.29, w * 0.71):
        d.ellipse([cx - w * 0.21, h * 0.24, cx + w * 0.21, h * 0.76], fill=(20, 40, 90))
        d.ellipse([cx - w * 0.17, h * 0.30, cx + w * 0.17, h * 0.70], fill=(60, 170, 240))
        d.ellipse([cx - w * 0.11, h * 0.34, cx - w * 0.01, h * 0.46], fill=(200, 240, 255))
    d.rounded_rectangle([w * 0.45, h * 0.44, w * 0.55, h * 0.54], radius=int(h * 0.04), fill=(20, 40, 90))

# ---------------- text ----------------
def text_img(t, font, color, track=0):
    b = font.getbbox(t)
    im = Image.new("RGBA", (b[2] - b[0] + 20, b[3] - b[1] + 20), (0, 0, 0, 0))
    ImageDraw.Draw(im).text((10 - b[0], 10 - b[1]), t, font=font, fill=color)
    return im

def fit(t, path, size, maxw):
    while True:
        f = ImageFont.truetype(path, int(size * K))
        if f.getlength(t) <= maxw * K or size < 60: return f
        size -= 4

# ---------------- composition ----------------
CX, CY, CR = 540, 800, 330
class Card:
    def __init__(s, t_in, t_out, icon, icon_size, kicker, lines, rot=-6):
        s.t_in, s.t_out = t_in, t_out
        s.icon = sticker(icon, (icon_size[0] * 1.22, icon_size[1] * 1.22)); s.rot = rot
        s.kick = text_img(kicker, ImageFont.truetype(SERIF, int(80 * K)), NAVY)
        fz = min(fit(l, ANTON, 250 if len(lines) == 1 else 210, 960).size for l in lines)
        s.lines = [text_img(l, ImageFont.truetype(ANTON, fz), NAVY) for l in lines]
        s.ph = rng.uniform(0, 6)
    def alpha(s, t):
        a = ease((t - s.t_in) / 0.25)
        if t > s.t_out: a *= 1 - ease((t - s.t_out) / 0.2)
        return a
    def draw(s, c, t):
        if t < s.t_in or t > s.t_out + 0.25: return
        out = ease((t - s.t_out) / 0.2) if t > s.t_out else 0
        dx = -out * 300 * K
        # circle
        k = back((t - s.t_in) / 0.45)
        r = CR * K * (0.2 + 0.8 * k) * (1 - 0.3 * out)
        circ = Image.new("RGBA", c.size, (0, 0, 0, 0))
        ImageDraw.Draw(circ).ellipse([CX * K - r + dx, CY * K - r, CX * K + r + dx, CY * K + r], fill=DEEP + (int(255 * (1 - out)),))
        c.alpha_composite(circ)
        # sticker: drops in, slight wobble
        k2 = back((t - s.t_in - 0.12) / 0.5, 1.9)
        if k2 > 0:
            ang = s.rot * (1 - 0.2 * k2) + (1 - k2) * 18 + 1.6 * math.sin(t * 2.1 + s.ph)
            sc = 0.6 + 0.4 * k2
            im = s.icon.resize((int(s.icon.size[0] * sc), int(s.icon.size[1] * sc)), Image.BICUBIC).rotate(ang, Image.BICUBIC, expand=True)
            if out > 0: im.putalpha(im.split()[3].point(lambda v: int(v * (1 - out))))
            y = CY * K + 10 * K * math.sin(t * 1.5 + s.ph) - (1 - min(1, k2)) * 120 * K
            c.alpha_composite(im, (int(CX * K - im.size[0] / 2 + dx), int(y - im.size[1] / 2)))
        # kicker (serif italic) overlapping the bottom of the circle, then the headline
        y = (CY + CR + 30) * K
        items = [(s.kick, 0.28)] + [(l, 0.40 + 0.10 * i) for i, l in enumerate(s.lines)]
        for im, dt in items:
            kk = ease((t - s.t_in - dt) / 0.3)
            if kk > 0:
                a = kk * (1 - out)
                im2 = im if a >= 1 else im.copy()
                if a < 1: im2.putalpha(im.split()[3].point(lambda v: int(v * a)))
                c.alpha_composite(im2, (int(W / 2 - im.size[0] / 2 + dx), int(y + (1 - kk) * 60 * K)))
            y += im.size[1] - (-10 if im is s.kick else 2) * K

def frames(t0, dur):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{t0}", "-t", f"{dur}", "-i", SRC, "-vf", f"scale={W}:{H},fps=30",
                          "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.uint8).reshape(-1, H, W, 3)

def render(t0, dur, cards, out):
    vid = frames(t0, dur); n = min(len(vid), int(round(dur * FPS)))
    enc = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", "30", "-i", "-",
                            "-c:v", "libx264", "-preset", "medium", "-crf", "16", "-pix_fmt", "yuv420p", out], stdin=subprocess.PIPE)
    TR = 0.25
    for i in range(n):
        t = i / FPS
        ox = 100 - 60 * (t / dur); oy = 100 - 40 * (t / dur)          # slow drift of the background
        c = BG.crop((int(ox), int(oy), int(ox) + W, int(oy) + H))
        for cd in cards: cd.draw(c, t)
        k = min(ease(t / TR), ease((dur - t) / TR))
        if k < 1:   # circular wipe from / back to the footage
            v = Image.fromarray(vid[i]).convert("RGBA")
            r = k * math.hypot(W, H) / 2
            m = Image.new("L", (W, H), 0)
            ImageDraw.Draw(m).ellipse([CX * K - r, CY * K - r, CX * K + r, CY * K + r], fill=255)
            v.paste(c, (0, 0), m.filter(ImageFilter.GaussianBlur(6))); c = v
        enc.stdin.write(c.convert("RGB").tobytes())
    enc.stdin.close(); enc.wait(); print("done", out, n)

def one_flag(color):
    def fn(d, w, h, im):
        d.line([(w * 0.12, h * 0.02), (w * 0.12, h * 0.98)], fill=(110, 90, 70), width=int(w * 0.07))
        top = h * 0.04
        pts = [(w * 0.12, top)]
        for x in np.linspace(0.12, 0.98, 24):
            pts.append((w * x, top + h * 0.05 * math.sin((x - 0.12) * 7) + h * 0.03 * (x - 0.12)))
        bot = [(w * x, top + h * 0.46 + h * 0.05 * math.sin((x - 0.12) * 7) - h * 0.02 * (x - 0.12)) for x in np.linspace(0.98, 0.12, 24)]
        d.polygon(pts + bot, fill=color)
    return fn

class Flags:
    """header + three flags popping in one by one (as she names them), meaning written under each."""
    def __init__(s, t_out, items):
        s.t_out = t_out
        s.kick = text_img("na praia, fique de olho", ImageFont.truetype(SERIF, int(80 * K)), NAVY)
        s.head = text_img("NAS BANDEIRAS", ImageFont.truetype(ANTON, int(150 * K)), NAVY)
        s.items = []
        for color, t_flag, t_lab, lines in items:
            fl = sticker(one_flag(color), (250, 320))
            fz = int(74 * K)
            labs = [text_img(l, ImageFont.truetype(ANTON, fz), NAVY) for l in lines]
            s.items.append((fl, t_flag, t_lab, labs, rng.uniform(0, 6)))
    def draw(s, c, t):
        if t > s.t_out + 0.3: return
        out = ease((t - s.t_out) / 0.25) if t > s.t_out else 0
        dx = -out * 300 * K
        def put(im, x, y, a):
            if a <= 0: return
            im2 = im
            if a < 1: im2 = im.copy(); im2.putalpha(im.split()[3].point(lambda v: int(v * a)))
            c.alpha_composite(im2, (int(x - im.size[0] / 2 + dx), int(y)))
        k = ease((t - 0.1) / 0.35); put(s.kick, W / 2, 560 * K + (1 - k) * 50 * K, k * (1 - out))
        k = ease((t - 0.3) / 0.35); put(s.head, W / 2, 650 * K + (1 - k) * 60 * K, k * (1 - out))
        cols = [190, 540, 890]
        for (fl, tf, tl, labs, ph), cx in zip(s.items, cols):
            kf = back((t - tf) / 0.5, 1.9)
            if kf > 0:
                r = 158 * K * (0.2 + 0.8 * back((t - tf) / 0.4)) * (1 - 0.3 * out)
                circ = Image.new("RGBA", c.size, (0, 0, 0, 0))
                ImageDraw.Draw(circ).ellipse([cx * K - r + dx, 1050 * K - r, cx * K + r + dx, 1050 * K + r], fill=DEEP + (int(255 * (1 - out)),))
                c.alpha_composite(circ)
                ang = (1 - min(kf, 1)) * 25 + 2.5 * math.sin(t * 2.3 + ph)
                sc = 0.5 + 0.5 * kf
                im = fl.resize((max(1, int(fl.size[0] * sc)), max(1, int(fl.size[1] * sc))), Image.BICUBIC).rotate(ang, Image.BICUBIC, expand=True)
                y = 1030 * K - im.size[1] / 2 - (1 - min(kf, 1)) * 150 * K
                put(im, cx * K + 22 * K, y, min(1, kf * 2) * (1 - out))
            y = 1250 * K
            for j, lab in enumerate(labs):
                kl = ease((t - tl - 0.08 * j) / 0.3)
                put(lab, cx * K, y + (1 - kl) * 40 * K, kl * (1 - out))
                y += lab.size[1] - 6 * K

M = {  # name: (t0, dur, [scenes with times relative to t0])
    "m1": (6.55, 2.75, [Card(0.10, 9.9, lifebuoy, (460, 460), "antes da diversão começar", ["3 CUIDADOS"])]),
    "m2": (14.25, 2.70, [Card(0.10, 9.9, ladder, (430, 470), "cuidado nº 1", ["NA PISCINA"], rot=5)]),
    "m3": (23.90, 2.80, [Card(0.10, 9.9, warning, (440, 400), "todo cuidado é sempre", ["IMPORTANTE"], rot=-4)]),
    # flags narrated one by one (29.55 ->) and straight into "cuidado nº 3" (-> 43.25)
    "m4": (29.55, 13.70, [Flags(40.55 - 29.55, [(GRN, 31.20 - 29.55, 31.80 - 29.55, ["LIBERADO", "PRA NADAR"]),
                                                (YEL, 35.05 - 29.55, 35.95 - 29.55, ["ATENÇÃO"]),
                                                (RED, 37.45 - 29.55, 38.15 - 29.55, ["NÃO PODE", "NADAR"])]),
                          Card(40.80 - 29.55, 99, whistle, (480, 360), "cuidado nº 3", ["ESTEJA", "ACOMPANHADO"], rot=-8)]),
}
if __name__ == "__main__":
    name, out = sys.argv[1], sys.argv[2]
    t0, dur, cards = M[name]
    render(t0, dur, cards, out)
