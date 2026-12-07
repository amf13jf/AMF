"""Gera as duas versões do print do Instagram para o cartão "seguir".

Uso:
    python video_captions/tools/ig_follow_assets.py print.jpg pasta_saida

Remove a linha "Seguido(a) por ..." e cria:
  ig_seguir.png    — perfil ainda não seguido (botão azul "Seguir")
  ig_seguindo.png  — perfil seguido (botão "Seguindo ⌄", igual ao print)
Coordenadas medidas no print de 1206x1123 da Aura.
"""
import os
import sys

from PIL import Image, ImageDraw, ImageFont

src = Image.open(sys.argv[1]).convert("RGB")
out_dir = sys.argv[2]
w, h = src.size
CUT_TOP, CUT_BOTTOM = 805, 975  # faixa do "Seguido(a) por" (avatares + texto)
img = Image.new("RGB", (w, h - (CUT_BOTTOM - CUT_TOP)))
img.paste(src.crop((0, 0, w, CUT_TOP)), (0, 0))
img.paste(src.crop((0, CUT_BOTTOM, w, h)), (0, CUT_TOP))
img.save(os.path.join(out_dir, "ig_seguindo.png"))

# botão "Seguindo" original: x 48-370, y 998-1093 no print -> desloca para cima
x0, y0, x1, y1 = 48, 998 - (CUT_BOTTOM - CUT_TOP), 370, 1093 - (CUT_BOTTOM - CUT_TOP)
seguir = img.copy()
ss = 4
btn = Image.new("RGBA", ((x1 - x0) * ss, (y1 - y0) * ss), (0, 0, 0, 0))
ImageDraw.Draw(btn).rounded_rectangle([0, 0, btn.width - 1, btn.height - 1], radius=22 * ss,
                                      fill=(0, 149, 246, 255))
btn = btn.resize((x1 - x0, y1 - y0), Image.LANCZOS)
bg = seguir.crop((x0 - 4, y0 - 4, x1 + 4, y1 + 4))
bg.paste(Image.new("RGB", bg.size, (12, 16, 20)), (0, 0))  # apaga o botão cinza
seguir.paste(bg, (x0 - 4, y0 - 4))
seguir.paste(btn, (x0, y0), btn)
fonts = ["/usr/share/fonts/opentype/inter/Inter-SemiBold.otf",
         os.path.join(os.path.dirname(__file__), "..", "fonts", "Outfit-SemiBold.woff")]
fnt = ImageFont.truetype(next(f for f in fonts if os.path.exists(f)), 42)
ImageDraw.Draw(seguir).text(((x0 + x1) / 2, (y0 + y1) / 2), "Seguir", font=fnt, anchor="mm",
                            fill=(255, 255, 255))
seguir.save(os.path.join(out_dir, "ig_seguir.png"))
print("ok", img.size, "botão", (x0, y0, x1, y1))
