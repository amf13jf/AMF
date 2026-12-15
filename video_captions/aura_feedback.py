"""Roteiro do vídeo de feedback (depoimento) montado a partir de 9 clipes.

Montagem (feita antes, ver EDIT): gancho no espelho ("É outra pessoa"), antes
x depois com etiquetas, a Dra mostrando o espelho na cadeira, o depoimento em
frente ao logo, a comemoração com a equipe e um cartão final com as fotos de
antes e depois lado a lado. O vídeo do WhatsApp é cópia do IMG_9268 e ficou de
fora. Tempos abaixo = montagem final (39s).
"""

# (clipe convertido, início, fim) na ordem; depois vem uma cauda de 4,8s com o
# último quadro congelado e silêncio, coberta pelo cartão final.
EDIT = [
    ("IMG_9276", 3.40, 6.95),    # espelho: "É outra coisa. É outra pessoa."
    ("IMG_9255", 0.40, 2.60),    # ANTES
    ("IMG_9259", 5.40, 8.70),    # DEPOIS: "Dá um sorrisão. Isso!"
    ("IMG_9198", 24.10, 26.85),  # cadeira: "Segura aqui. Dá um sorriso."
    ("IMG_9198", 33.35, 40.55),  # "Que lindo, mulher! Gostou de se ver?" "Amei! Amei!"
    ("IMG_9261", 0.00, 12.90),   # depoimento
    ("IMG_9268", 0.00, 2.30),    # comemoração com a equipe
]

DYN_ROLE_SIZES = {"n": 62, "s": 52, "b": 116}
DYN_CENTER_Y = 1450
DYN_MAX_HOLD = 1.3

# Legenda dinâmica (Outfit Bold): cada bloco é uma lista de linhas
# (papel, alinhamento, [(início, palavra), ...]). Papéis: "n" normal,
# "s" pequena, "b" grande. Alinhamento dentro do bloco: "l", "c" ou "r".
DYNAMIC_CHUNKS = [
    [("s", "l", [(0.28, "É"), (0.96, "outra")]),
     ("b", "l", [(1.52, "coisa.")])],
    [("s", "l", [(2.36, "É"), (2.64, "outra")]),
     ("b", "l", [(2.88, "pessoa.")])],
    [("n", "c", [(3.89, "Dá"), (4.10, "um"), (4.25, "sorriso.")])],
    [("s", "l", [(6.21, "Dá"), (6.55, "um")]),
     ("b", "l", [(6.67, "sorrisão.")])],
    [("b", "c", [(8.08, "Isso!")])],
    [("n", "c", [(9.25, "Segura"), (9.85, "aqui.")])],
    [("s", "l", [(10.85, "Dá"), (11.05, "um")]),
     ("b", "l", [(11.15, "sorriso.")])],
    [("s", "l", [(12.07, "Que")]),
     ("b", "l", [(12.91, "lindo,"), (13.59, "mulher!")])],
    [("s", "l", [(14.31, "Gostou"), (15.03, "de"), (15.27, "se")]),
     ("b", "l", [(15.37, "ver?")])],
    [("b", "c", [(16.75, "Amei!")])],
    [("b", "c", [(18.03, "Amei!")])],
    [("s", "l", [(19.60, "Ficou")]),
     ("b", "l", [(20.90, "chique?")])],
    [("s", "l", [(21.76, "O"), (21.96, "que"), (21.98, "você"), (22.14, "achou"), (22.48, "do")]),
     ("b", "l", [(22.58, "tratamento?")])],
    [("b", "c", [(23.56, "Lindo!")])],
    [("b", "c", [(25.14, "Amei!")])],
    [("n", "c", [(27.56, "Recomenda?")])],
    [("b", "c", [(29.85, "Bastante!")])],
    [("s", "l", [(31.90, "É"), (31.95, "muito"), (32.24, "lindo,")]),
     ("b", "l", [(32.76, "lindo,"), (33.32, "lindo!")])],
    [("n", "c", [(33.78, "Meu"), (33.82, "Deus!")])],
]

MOTIONS = [
    {"kind": "tag", "text": "ANTES", "style": "gray", "start": 3.60, "end": 5.75,
     "keep_captions": True},
    {"kind": "tag", "text": "DEPOIS", "start": 5.80, "end": 9.05, "keep_captions": True},
    {
        # cartão final (sobre a cauda congelada, só com a música)
        "kind": "beforeafter",
        "start": 34.20,
        "end": 39.10,
        "label": "TRANSFORMAÇÃO",
        "before": "feedback_antes.jpg",
        "after": "feedback_depois.jpg",
        "line": [(35.40, "Transformamos"), (35.60, "sorrisos"), (35.80, "com")],
        "line2": [(36.00, "*técnica"), (36.20, "e")],
        "big": (36.40, "cuidado."),
        "handle": (37.30, "@auraodontologiahumanizada"),
    },
]

CAMERA = {
    "cuts": [3.55, 5.75, 9.05, 11.80, 19.00, 31.90],
    "punch_ins": [(11.80, 1.22), (16.70, 1.32), (23.45, 1.15), (27.40, 1.0), (29.75, 1.15)],
    "drift": 0.03,
    "cut_zoom": 0.05,
    "cut_blur": 0,  # sem desfoque nas transições (pedido: sem filtro)
    "anchor": [(0.0, (0.45, 0.25)), (3.55, (0.50, 0.30)), (9.05, (0.42, 0.42)),
               (19.00, (0.66, 0.30)), (31.90, (0.60, 0.30))],
}

# sem música nem whoosh (pedido): entregar só o render, sem passar pelo sound.py

OUTPUT_SIZE = (1080, 1920)
