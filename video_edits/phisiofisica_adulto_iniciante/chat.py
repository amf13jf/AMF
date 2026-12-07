"""Intro: the Instagram DM from the screenshot appearing / being typed, same look (light mode, grey bubbles)."""
import subprocess, math, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFont

W, H, FPS = 1080, 1920, 30
DUR = 10.0
S = 3  # supersampling for smooth edges
FONT = ImageFont.truetype("/root/.fonts/Inter-400.ttf", 50 * S)
FONT_T = ImageFont.truetype("/root/.fonts/Inter-400.ttf", 36 * S)
BUB = (239, 240, 243)
TXT = (10, 10, 10)
PADX, PADY, RAD, LH = 40 * S, 27 * S, 46 * S, 66 * S
X0 = 46 * S

msgs = ["Bom dia", "Tudo bem?"]
long_lines = ["Tenho interesse em começar a fazer",
              "natação.Sou adulto e totalmente",
              "iniciante, vou começar do zero mesmo.",
              "Queria saber como funcionam as aulas",
              "para esse nível."]

def tw(t): return FONT.getlength(t)
# layout (in supersampled px)
y = 600 * S
boxes = []
for m in msgs:
    boxes.append((X0, y, X0 + tw(m) + 2 * PADX, y + LH + 2 * PADY)); y = boxes[-1][3] + 12 * S
big_w = max(tw(l) for l in long_lines) + 2 * PADX
big_top = y
big_full_h = LH * len(long_lines) + 2 * PADY
time_y = big_top + big_full_h + 60 * S

full = " ".join(long_lines)   # typing order (line breaks fixed as in the print)
T_B1, T_B2, T_DOTS, T_TYPE, T_END = 0.35, 0.95, 1.55, 2.6, 8.2
CPS = len(full) / (T_END - T_TYPE)

def ease_out_back(x, s=1.6):
    x = min(max(x, 0), 1) - 1
    return x * x * ((s + 1) * x + s) + 1

def draw_bubble(img, box, k, text_lines=None, dots_t=None):
    """k: appear progress 0..1 (scale + fade)."""
    if k <= 0: return
    x0, y0, x1, y1 = box
    sc = 0.85 + 0.15 * ease_out_back(k)
    alpha = int(255 * min(1, k * 1.6))
    layer = Image.new("RGBA", (int(x1 - x0) + 4, int(y1 - y0) + 4), (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    d.rounded_rectangle([0, 0, x1 - x0, y1 - y0], radius=RAD, fill=BUB + (255,))
    if text_lines:
        ty = PADY
        for l in text_lines:
            d.text((PADX, ty + (LH - 50 * S) / 2 - 6 * S), l, font=FONT, fill=TXT + (255,))
            ty += LH
    if dots_t is not None:
        cx = (x1 - x0) / 2; cy = (y1 - y0) / 2
        for i in range(3):
            ph = dots_t * 2 * math.pi * 1.4 - i * 0.9
            off = -8 * S * max(0, math.sin(ph))
            g = int(150 - 40 * max(0, math.sin(ph)))
            d.ellipse([cx + (i - 1) * 34 * S - 11 * S, cy - 11 * S + off, cx + (i - 1) * 34 * S + 11 * S, cy + 11 * S + off], fill=(g, g, g + 4, 255))
    if alpha < 255:
        a = layer.split()[3].point(lambda v: v * alpha // 255); layer.putalpha(a)
    if abs(sc - 1) > 1e-3:
        layer = layer.resize((max(1, int(layer.size[0] * sc)), max(1, int(layer.size[1] * sc))), Image.BICUBIC)
    # scale from the bubble's left-bottom corner (like iOS)
    img.alpha_composite(layer, (int(x0), int(y1 - layer.size[1])))

def frame(t):
    img = Image.new("RGBA", (W * S, H * S), (255, 255, 255, 255))
    draw_bubble(img, boxes[0], (t - T_B1) / 0.3, [msgs[0]])
    draw_bubble(img, boxes[1], (t - T_B2) / 0.3, [msgs[1]])
    if T_DOTS <= t < T_TYPE:
        b = (X0, big_top, X0 + 170 * S, big_top + LH + 2 * PADY)
        draw_bubble(img, b, (t - T_DOTS) / 0.25, None, dots_t=t)
    if t >= T_TYPE:
        n = int((t - T_TYPE) * CPS)
        shown, left = [], n
        for l in long_lines:
            if left <= 0: break
            shown.append(l[:left]); left -= len(l) + 1
        if not shown: shown = [""]
        cursor = (int(t * 2.2) % 2 == 0) and t < T_END + 0.3
        if cursor: shown[-1] = shown[-1] + "|"
        h = LH * len(shown) + 2 * PADY
        w = big_w if len(shown) > 1 else max(tw(shown[0]) + 2 * PADX, 170 * S)
        draw_bubble(img, (X0, big_top, X0 + w, big_top + h), 1.0, shown)
    if t >= T_END + 0.2:
        k = min(1, (t - T_END - 0.2) / 0.4)
        d = ImageDraw.Draw(img)
        g = int(255 - (255 - 120) * k)
        tt = "10:11"; d.text((W * S / 2 - FONT_T.getlength(tt) / 2, time_y), tt, font=FONT_T, fill=(g, g, g, 255))
    out = img.resize((W, H), Image.LANCZOS)
    # gentle push-in for life
    z = 1.0 + 0.04 * (t / DUR)
    cw, ch = W / z, H / z
    out = out.transform((W, H), Image.EXTENT, ((W - cw) / 2, (H - ch) * 0.42, (W + cw) / 2, (H - ch) * 0.42 + ch), Image.BICUBIC)
    return out.convert("RGB")

out = sys.argv[1]
enc = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                        "-f", "lavfi", "-t", str(DUR), "-i", "anullsrc=r=48000:cl=stereo",
                        "-c:v", "libx264", "-preset", "medium", "-crf", "16", "-pix_fmt", "yuv420p", "-c:a", "pcm_s16le", "-shortest", out], stdin=subprocess.PIPE)
for i in range(int(DUR * FPS)):
    enc.stdin.write(frame(i / FPS).tobytes())
enc.stdin.close(); enc.wait(); print("done")
