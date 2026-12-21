"""On-screen quote in the usual caption style (Montserrat ExtraBold white + soft shadow).
Each block builds word by word, stays on screen, then the whole block swaps for the next one."""
from fontTools.ttLib import TTFont

W, H = 1080, 1920
EM = 66; FS = round(EM * 1.562); MAX_W = 860; Y = 960; LH = 92
tt = TTFont("/root/.fonts/Montserrat-800.ttf"); cmap = tt.getBestCmap(); hm = tt["hmtx"]
def width(s): return sum(hm[cmap.get(ord(c), cmap[ord("?")])][0] for c in s) * EM / 1000

BLOCKS = [  # (start, end, text)
    (0.25, 5.40, "“Na Phisiofisica, a chuva não impede a gente de ser feliz."),
    (5.40, 12.10, "Piscina aquecida, professor animado e turma cheia de energia:"),
    (12.10, 17.55, "o combo perfeito para espantar o desânimo.”"),
]

def lines_of(text):
    out, cur = [], ""
    for w in text.split(" "):
        t = (cur + " " + w).strip()
        if width(t) > MAX_W and cur: out.append(cur); cur = w
        else: cur = t
    out.append(cur)
    if len(out) > 1 and len(out[-1].split(" ")) == 1:      # no lone last word
        p = out[-2].split(" "); out[-1] = p[-1] + " " + out[-1]; out[-2] = " ".join(p[:-1])
    STOP = set("a o e de da do que em no na para um uma com".split())
    for i in range(len(out) - 1):               # carry a dangling short word to the next line
        p = out[i].split(" ")
        if len(p) > 1 and p[-1].lower() in STOP and width(p[-1] + " " + out[i + 1]) <= MAX_W:
            out[i] = " ".join(p[:-1]); out[i + 1] = p[-1] + " " + out[i + 1]
    return out

def ts(t):
    c = int(round(t * 100)); h, c = divmod(c, 360000); m, c = divmod(c, 6000); s, c = divmod(c, 100)
    return f"{h}:{m:02d}:{s:02d}.{c:02d}"

L = ["[Script Info]", "ScriptType: v4.00+", f"PlayResX: {W}", f"PlayResY: {H}", "WrapStyle: 2", "ScaledBorderAndShadow: yes", "",
     "[V4+ Styles]",
     "Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding",
     f"Style: Main,Montserrat ExtraBold,{FS},&H00FFFFFF,&H00FFFFFF,&H00000000,&H00000000,0,0,0,0,100,100,0,0,1,0,0,5,40,40,0,1",
     f"Style: Shadow,Montserrat ExtraBold,{FS},&H59000000,&H59000000,&H59000000,&H00000000,0,0,0,0,100,100,0,0,1,0,0,5,40,40,0,1",
     "", "[Events]", "Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text"]
for a, b, text in BLOCKS:
    lines = lines_of(text)
    nwords = sum(len(l.split(" ")) for l in lines)
    build = min(3.2, (b - a) * 0.55)              # words appear during the first part, then the block holds
    step = build / nwords
    y0 = Y - (len(lines) - 1) * LH / 2
    k = 0
    for i, line in enumerate(lines):
        y = y0 + i * LH
        for style, full, pos, extra in (("Shadow", "59", (W // 2 + 3, y + 4), r"\blur3"), ("Main", "00", (W // 2, y), "")):
            parts = []
            for j, w in enumerate(line.split(" ")):
                d = int((k + j) * step * 1000)
                parts.append(f"{{\\1a&HFF&\\t({d},{d + 160},\\1a&H{full}&)}}{w}")
            layer = 0 if style == "Shadow" else 1
            L.append(f"Dialogue: {layer},{ts(a)},{ts(b)},{style},,0,0,0,,{{\\pos({pos[0]},{pos[1]:.0f}){extra}\\fad(0,160)}}" + " ".join(parts))
        k += len(line.split(" "))
    print(f"{a:5.2f}-{b:5.2f}", " / ".join(lines))
open("subs.ass", "w").write("\n".join(L) + "\n")
