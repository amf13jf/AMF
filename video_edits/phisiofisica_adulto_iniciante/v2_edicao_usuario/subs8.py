"""Captions for v6 timeline: hook (new mom) + coordinator + new mom testimony. Style = reference 'Texto padrão'."""
import json, re
from fontTools.ttLib import TTFont

W, H = 1080, 1920
EM = 58; FS = round(EM * 1.562); MAX_W = 820; Y = 1160
tt = TTFont("/root/.fonts/Montserrat-800.ttf"); cmap = tt.getBestCmap(); hm = tt["hmtx"]
def width(s): return sum(hm[cmap.get(ord(c), cmap[ord("?")])][0] for c in s) * EM / 1000

def seg_words(s, fixes, offset, lo, hi):
    """Corrected words of a whisper segment, timed by char-position mapping, kept if inside [lo,hi] (source time)."""
    txt = s["text"].strip()
    for k, v in fixes:
        if k in txt: txt = v
    txt = txt.replace("20 minutos", "20\u00a0minutos").replace("15 dias", "15\u00a0dias").replace("ainda esse mês", "ainda\u00a0esse\u00a0mês")
    ws = s["words"]; marks = []; pos = 0
    for w in ws:
        marks.append((pos, w["s"])); pos += len(w["w"]); marks.append((pos, w["e"]))
    def at(fr):
        p = fr * pos
        for (p0, t0), (p1, t1) in zip(marks, marks[1:]):
            if p <= p1: return t0 + (t1 - t0) * ((p - p0) / (p1 - p0) if p1 > p0 else 0)
        return marks[-1][1]
    out = []; c = 0; total = len(txt)
    for w in txt.split(" "):
        a = at(c / total); c += len(w); b = at(c / total); c += 1
        if a >= lo - 0.05 and b <= hi + 0.05:
            out.append([w, a + offset, b + offset])
    return out

# --- adulto iniciante (edição do usuário, arquivo único): legenda em cima do vídeo inteiro
fixes = [
    ("recebemos essa", "Recebemos essa mensagem esses dias, e essa dúvida também pode ser a sua. Então, vou te explicar direitinho"),
    ("como funciona", "como funciona, passo a passo. Bom, o primeiro passo é uma avaliação rápida, pra estar conhecendo,"),
    ("Alunia", "depois vamos pra água, pergunto ao aluno: o que você sabe fazer? Muitos falam: eu já sei nadar, sabe?"),
    ("me mostro", "Então me mostra o que você sabe fazer. Ali já tenho uma noção por onde vou começar. Outro ponto é aquele aluno que tem medo,"),
    ("muito medo", "muito medo. Às vezes aconteceu alguma coisa no passado, então ali começo com uma conversa na água, eu e ele."),
    ("começo as explicações", "Depois começo as explicações: como pegar o ar, como soltar o ar, tudo isso na vertical."),
    ("entendendo aquilo", "E entendendo aquilo ali, começamos a trabalhar a horizontal, explico as posições da prancha,"),
    ("pega da alta", "a pegada alta, a pegada baixa, e ali eu começo a desenvolver o nado. Bom, independente se você sabe nadar ou não,"),
    ("escola de natação", "então aqui na Escola de natação Phisiofisica\u00a0é\u00a0o\u00a0seu\u00a0lugar, sabe por\u00a0quê? Aqui a base é boa. Vem!"),
]
groups = [seg_words(s, fixes, 0.0, 0.0, 999) for s in json.load(open("t.json"))]
T = 0
print("total", T)
STOP = set("ou a o as os e de da do das dos que em no na pra para um uma com é eu se te sou à".split())
def chunks(words):
    out, cur, i = [], [], 0
    while i < len(words):
        w = words[i]
        if cur and (width(" ".join(x[0] for x in cur + [w])) > MAX_W or len(cur) >= 5):
            carry = []
            while len(cur) > 1 and cur[-1][0].lower().strip(",.?!") in STOP:
                carry.insert(0, cur.pop())
            out.append(cur); cur = carry; continue
        cur.append(w); i += 1
        if re.search(r"[,.?!:]$", w[0]): out.append(cur); cur = []
    if cur: out.append(cur)
    for k in range(1, len(out)):   # avoid a lone last word: borrow one from the previous chunk
        if len(out[k]) == 1 and len(out[k-1]) > 2 and width(" ".join(x[0] for x in out[k-1][-1:] + out[k])) <= MAX_W and not re.search(r"[,.?!]$", out[k-1][-1][0]):
            out[k].insert(0, out[k-1].pop())
    for k in range(1, len(out)):   # glue a filler like "né," onto the previous chunk
        if len(out[k]) == 1 and out[k][0][0].lower() == "né," and width(" ".join(x[0] for x in out[k-1] + out[k])) <= MAX_W:
            out[k-1] += out[k]; out[k] = []
    return [c for c in out if c]

def ts(t):
    c = int(round(t * 100)); h, c = divmod(c, 360000); m, c = divmod(c, 6000); s, c = divmod(c, 100)
    return f"{h}:{m:02d}:{s:02d}.{c:02d}"

events = [ch for g in groups for ch in chunks(g)]
L = ["[Script Info]", "ScriptType: v4.00+", f"PlayResX: {W}", f"PlayResY: {H}", "WrapStyle: 2", "ScaledBorderAndShadow: yes", "",
     "[V4+ Styles]",
     "Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding",
     f"Style: Main,Montserrat ExtraBold,{FS},&H00FFFFFF,&H00FFFFFF,&H00000000,&H00000000,0,0,0,0,100,100,0,0,1,0,0,5,40,40,0,1",
     f"Style: Shadow,Montserrat ExtraBold,{FS},&H59000000,&H59000000,&H59000000,&H00000000,0,0,0,0,100,100,0,0,1,0,0,5,40,40,0,1",
     "", "[Events]", "Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text"]
anim = r"\fad(0,90)\fscx96\fscy96\t(0,120,\fscx100\fscy100)"
def reveal(ws, a, full):
    """dynamic: each word fades in exactly when it is spoken (layout fixed, so the line never jumps)."""
    parts = []
    for k, (w, s, e) in enumerate(ws):
        d = max(0, int((s - a) * 1000))
        if k == 0: d = 0
        parts.append(f"{{\\1a&HFF&\\t({d},{d + 110},\\1a&H{full}&)}}{w}")
    return " ".join(parts)
for i, ws in enumerate(events):
    a = ws[0][1]; nxt = events[i + 1][0][1] if i + 1 < len(events) else 1e9
    b = max(ws[-1][2] + 0.25, a + 0.5)
    if nxt - b < 0.4: b = nxt
    b = min(b, nxt)
    SKIP = [(20.60, 27.30), (31.30, 33.15), (78.70, 80.95)]   # motions: no captions
    hit = [y for x, y in SKIP if x - 0.05 <= a < y]
    if hit:
        if ws[-1][2] < hit[0] + 0.35: continue          # chunk spoken entirely under the motion
        a = hit[0]                                       # show the whole phrase right after the motion
    for x, y in SKIP:
        if a < x < b: b = x
    txt = " ".join(w[0] for w in ws); assert width(txt) <= MAX_W, txt
    L.append(f"Dialogue: 0,{ts(a)},{ts(b)},Shadow,,0,0,0,,{{\\pos({W//2+3},{Y+4})\\blur3{anim}}}{reveal(ws, a, '59')}")
    L.append(f"Dialogue: 1,{ts(a)},{ts(b)},Main,,0,0,0,,{{\\pos({W//2},{Y}){anim}}}{reveal(ws, a, '00')}")
    print(f"{a:6.2f}-{b:6.2f} {txt}")
open("subs.ass", "w").write("\n".join(L) + "\n")
