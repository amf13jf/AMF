"""Pilates 60+: on-screen text per take over the concatenated footage + background music.
usage: python3 texts.py cat.mp4 music.wav out.mp4"""
import sys, subprocess
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

W, H, FPS = 1080, 1920, 30
FONT = ImageFont.truetype("/root/.fonts/Montserrat-800.ttf", 58)
NAVY = (12, 38, 84)
TAKES = [  # (start, end, text) on the final timeline
    (0.0, 4.2, "Todo mundo com 60+ deveria conhecer o Pilates"),
    (4.2, 9.2, "Ele ajuda a ficar mais firme ao andar e subir um degrau"),
    (9.2, 15.7, "Fortalece pernas e abdômen. Isso ajuda a levantar da cadeira e carregar a sacola"),
    (15.7, 21.9, "Cada movimento pede controle e atenção. Isso ajuda a caminhar com mais segurança"),
    (21.9, 26.9, "Movimentar o corpo com regularidade ajuda no bem-estar e na disposição"),
    (26.9, 33.8, "Cada um no seu ritmo, com acompanhamento"),
]
MAXW, TOP = 800, 1180

def wrap(text):
    lines, cur = [], ""
    for w in text.replace("60+ ", "60+\u00a0").split(" "):
        t = (cur + " " + w).strip()
        if FONT.getlength(t) > MAXW and cur: lines.append(cur); cur = w
        else: cur = t
    lines.append(cur)
    # balance: avoid a very short last line
    if len(lines) > 1 and FONT.getlength(lines[-1]) < MAXW * 0.35:
        prev = lines[-2].split(" ")
        if len(prev) > 2:
            lines[-1] = prev[-1] + " " + lines[-1]; lines[-2] = " ".join(prev[:-1])
    return [l.replace("\u00a0", " ") for l in lines]

def card(text):
    """Instagram-like text background: one rounded white box per line, merged, navy text, soft shadow."""
    lines = wrap(text)
    lh, padx, pady, r = 78, 30, 12, 22
    asc, desc = FONT.getmetrics()
    ws = [FONT.getlength(l) for l in lines]
    bw = int(max(ws) + 2 * padx + 40); bh = lh * len(lines) + 2 * pady + 40
    mask = Image.new("L", (bw, bh), 0); d = ImageDraw.Draw(mask)
    for i, w in enumerate(ws):
        x0 = (bw - w) / 2 - padx; y0 = 20 + i * lh
        d.rounded_rectangle([x0, y0, x0 + w + 2 * padx, y0 + lh + 2 * pady], radius=r, fill=255)
    img = Image.new("RGBA", (bw, bh), (0, 0, 0, 0))
    sh = Image.new("RGBA", (bw, bh), (0, 0, 0, 0)); sh.putalpha(mask.point(lambda v: v * 70 // 255))
    img.alpha_composite(sh.filter(ImageFilter.GaussianBlur(10)), (0, 0))
    white = Image.new("RGBA", (bw, bh), (255, 255, 255, 0)); white.putalpha(mask); img.alpha_composite(white)
    d = ImageDraw.Draw(img)
    for i, (l, w) in enumerate(zip(lines, ws)):
        d.text(((bw - w) / 2, 20 + pady + i * lh + (lh - (asc + desc)) / 2 + 4), l, font=FONT, fill=NAVY)
    return img

def ease_back(x, s=1.5):
    x = min(max(x, 0), 1) - 1
    return x * x * ((s + 1) * x + s) + 1

cards = [(a, b, card(t)) for a, b, t in TAKES]
src, music, out = sys.argv[1:4]
raw = subprocess.Popen(["ffmpeg", "-v", "error", "-i", src, "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE)
total = TAKES[-1][1]
enc = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", "30", "-i", "-",
                        "-i", music, "-filter_complex", f"[1:a]volume=0.9,afade=t=in:d=0.4,afade=t=out:st={total - 2.2}:d=2.2,alimiter=limit=0.95[a]",
                        "-map", "0:v", "-map", "[a]", "-shortest", "-c:v", "libx264", "-preset", "slow", "-crf", "18", "-pix_fmt", "yuv420p",
                        "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", out], stdin=subprocess.PIPE)
i = 0
while True:
    buf = raw.stdout.read(W * H * 3)
    if len(buf) < W * H * 3: break
    t = i / FPS
    fr = Image.frombuffer("RGB", (W, H), buf).convert("RGBA")
    for a, b, im in cards:
        if a <= t < b:
            k = ease_back((t - a) / 0.35)
            alpha = min(1, (t - a) / 0.15) * min(1, (b - t) / 0.12 if b < total else 1)
            sc = 0.86 + 0.14 * k
            im2 = im.resize((int(im.size[0] * sc), int(im.size[1] * sc)), Image.BICUBIC)
            if alpha < 1: im2.putalpha(im2.split()[3].point(lambda v: int(v * alpha)))
            fr.alpha_composite(im2, (int(W / 2 - im2.size[0] / 2), int(TOP + (1 - min(k, 1)) * 30)))
    if t > total - 0.6:   # fade to black at the very end
        f = (total - t) / 0.6
        fr = Image.blend(Image.new("RGBA", (W, H), (0, 0, 0, 255)), fr, max(0, f))
    enc.stdin.write(fr.convert("RGB").tobytes()); i += 1
enc.stdin.close(); enc.wait(); print("frames", i)
