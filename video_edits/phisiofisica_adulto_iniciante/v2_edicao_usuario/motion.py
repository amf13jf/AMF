"""Full-screen motions that hide the jump cuts. Background = pool water from the same footage (no faces), white cards
in the same clean look as the chat intro. usage: python3 motion.py m1|m2|m3 out.mov"""
import sys, subprocess, math
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

W, H, FPS = 1440, 2560, 30
SRC = "src.mov"
K = W / 1080  # design in 1080 units
MONT = "/root/.fonts/Montserrat-800.ttf"
MONT7 = "/root/.fonts/Montserrat-700.ttf"
INTER = "/root/.fonts/Inter-500.ttf"
NAVY = (16, 38, 76); BLUE = (0, 132, 199); GREY = (239, 240, 243)

def f(p, s): return ImageFont.truetype(p, int(s * K))

def frames(t0, dur, vf):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{t0}", "-t", f"{dur}", "-i", SRC, "-vf", vf + ",fps=30",
                          "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True, check=True).stdout
    n = len(raw) // (W * H * 3)
    return np.frombuffer(raw, np.uint8).reshape(n, H, W, 3)

def ease(x): x = min(max(x, 0), 1); return 1 - (1 - x) ** 3
def back(x, s=1.5):
    x = min(max(x, 0), 1) - 1
    return x * x * ((s + 1) * x + s) + 1

def card(lines, pill=None, bubble=False):
    """lines: list of (text, font, color). returns RGBA card with soft shadow."""
    pad = int(64 * K); gap = int(18 * K)
    d0 = ImageDraw.Draw(Image.new("RGB", (1, 1)))
    sizes = [d0.textbbox((0, 0), t, font=ft) for t, ft, c in lines]
    tw = max(b[2] - b[0] for b in sizes); th = sum(b[3] - b[1] for b in sizes) + gap * (len(lines) - 1)
    ph = 0
    if pill:
        pf = f(MONT, 40); pb = d0.textbbox((0, 0), pill, font=pf); ph = pb[3] - pb[1] + int(36 * K) + int(30 * K)
    cw = max(tw, int(560 * K)) + 2 * pad; chh = th + ph + 2 * pad
    sh = int(40 * K)
    img = Image.new("RGBA", (cw + 2 * sh, chh + 2 * sh), (0, 0, 0, 0))
    shadow = Image.new("RGBA", img.size, (0, 0, 0, 0))
    ImageDraw.Draw(shadow).rounded_rectangle([sh, sh + 14 * K, sh + cw, sh + chh + 14 * K], radius=int(56 * K), fill=(0, 30, 60, 90))
    img.alpha_composite(shadow.filter(ImageFilter.GaussianBlur(26 * K)))
    d = ImageDraw.Draw(img)
    d.rounded_rectangle([sh, sh, sh + cw, sh + chh], radius=int(56 * K), fill=(255, 255, 255, 255))
    y = sh + pad
    if pill:
        pw = pb[2] - pb[0] + int(56 * K); phh = pb[3] - pb[1] + int(36 * K)
        x = sh + (cw - pw) / 2
        d.rounded_rectangle([x, y, x + pw, y + phh], radius=phh / 2, fill=BLUE)
        d.text((x + pw / 2, y + phh / 2), pill, font=pf, fill="white", anchor="mm")
        y += ph
    for (t, ft, c), b in zip(lines, sizes):
        if bubble and c == "bubble":
            bw = b[2] - b[0] + int(80 * K); bh = b[3] - b[1] + int(56 * K)
            x = sh + (cw - bw) / 2
            d.rounded_rectangle([x, y - 14 * K, x + bw, y - 14 * K + bh], radius=int(44 * K), fill=GREY)
            d.text((sh + cw / 2, y - 14 * K + bh / 2), t, font=ft, fill=(10, 10, 10), anchor="mm")
            y += bh
        else:
            d.text((sh + cw / 2 - (b[2] - b[0]) / 2 - b[0], y - b[1]), t, font=ft, fill=c)
            y += b[3] - b[1] + gap
    return img

def place(canvas, im, cx, cy, k, alpha=1.0, dx=0):
    """pop-in: scale + fade, k = 0..1 (back easing)."""
    if k <= 0 or alpha <= 0: return
    sc = 0.82 + 0.18 * back(k)
    a = min(1, k * 1.8) * alpha
    im2 = im.resize((max(1, int(im.size[0] * sc)), max(1, int(im.size[1] * sc))), Image.BICUBIC)
    if a < 1:
        im2 = im2.copy(); im2.putalpha(im2.split()[3].point(lambda v: int(v * a)))
    canvas.alpha_composite(im2, (int(cx - im2.size[0] / 2 + dx), int(cy - im2.size[1] / 2)))

# pool water crop (left side of the frame, the teacher is in the centre) -> soft, moving blue background
WATER = "crop=iw*0.24:ih*0.22:0:ih*0.60,scale={}:{}:flags=bicubic,boxblur=14:2,eq=brightness=0.04:saturation=1.15".format(W, H)
SCALE = f"scale={W}:{H}"

def render(name, t0, dur, scenes, out, bg_t0=None):
    bg = frames(36.0, dur, WATER)   # clean water-only stretch, no people
    vid = frames(t0, dur, SCALE)
    n = min(len(bg), len(vid), int(round(dur * FPS)))
    enc = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", "30", "-i", "-",
                            "-c:v", "libx264", "-preset", "medium", "-crf", "16", "-pix_fmt", "yuv420p", out], stdin=subprocess.PIPE)
    TR = 0.22   # in/out transition (seconds) – covers the cut fully once opaque
    for i in range(n):
        t = i / FPS
        # wipe of the water layer: circle opening from the centre, closing at the end
        k_in = ease(t / TR); k_out = ease((dur - t) / TR)
        k = min(k_in, k_out)
        b = Image.fromarray(bg[i]).convert("RGBA")
        # gentle wash so the white cards read well
        b.alpha_composite(Image.new("RGBA", (W, H), (255, 255, 255, 38)))
        for s in scenes: s(b, t)
        if k < 1:
            v = Image.fromarray(vid[i]).convert("RGBA")
            r = k * math.hypot(W, H) / 2
            m = Image.new("L", (W, H), 0)
            ImageDraw.Draw(m).ellipse([W / 2 - r, H * 0.45 - r, W / 2 + r, H * 0.45 + r], fill=255)
            v.paste(b, (0, 0), m.filter(ImageFilter.GaussianBlur(6)))
            b = v
        enc.stdin.write(b.convert("RGB").tobytes())
    enc.stdin.close(); enc.wait(); print("done", name, n)

def scene(im, t_in, t_out, cy=930, slide=True):
    def draw(c, t):
        if t < t_in or t > t_out + 0.3: return
        k = (t - t_in) / 0.35
        alpha = 1 - ease((t - t_out) / 0.25) if t > t_out else 1
        dx = -ease((t - t_out) / 0.25) * 260 * K if (t > t_out and slide) else 0
        place(c, im, W / 2, cy * K, k, alpha, dx)
    return draw

mode, out = sys.argv[1], sys.argv[2]
BIG = f(MONT, 112); MID = f(MONT, 84); SUB = f(MONT7, 56); BUB = f(INTER, 84); LAB = f(MONT7, 54)
if mode == "m1":     # 20.60 -> 27.30 : primeiro passo / na água
    T0, D = 20.60, 6.70
    c1 = card([("Avaliação", BIG, NAVY), ("rápida", BIG, BLUE), ("pra te conhecer", SUB, (90, 100, 120))], pill="PASSO 1")
    c2 = card([("Na água", BIG, BLUE), ("O que você", MID, NAVY), ("já sabe fazer?", MID, NAVY)], pill="PASSO 2")
    render(mode, T0, D, [scene(c1, 0.10, 24.70 - T0), scene(c2, 24.95 - T0, 99)], out)
elif mode == "m2":   # 31.30 -> 33.15 : "eu já sei nadar"
    T0, D = 31.30, 1.85
    c = card([("Muitos alunos falam:", LAB, (90, 100, 120)), ("Eu já sei nadar", BUB, "bubble")], bubble=True)
    render(mode, T0, D, [scene(c, 0.06, 99)], out)
elif mode == "m3":   # 78.70 -> 80.95 : sabe nadar ou não -> aqui é o seu lugar
    T0, D = 78.70, 2.25
    c1 = card([("Sabe nadar", BIG, NAVY), ("ou não?", BIG, BLUE)])
    c2 = card([("Aqui é o", MID, NAVY), ("seu lugar", BIG, BLUE)])
    render(mode, T0, D, [scene(c1, 0.06, 79.35 - T0), scene(c2, 79.55 - T0, 99)], out, bg_t0=60.0)
