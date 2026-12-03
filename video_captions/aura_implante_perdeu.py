"""Roteiro do vídeo "Aura - Implante perdeu um dente" (19s, gravado na rua).

Transcrito com Whisper e revisado à mão. O vídeo já veio montado. Edição:
legenda Outfit Bold, enquadramentos mais fechados nos planos abertos, entrada
leve no corte seco e um motion rápido em "resolver apenas a falta de um dente
pode ficar mais caro e complicado" (sai em círculo depois do corte).
"""

DYN_ROLE_SIZES = {"n": 62, "s": 52, "b": 116}
DYN_CENTER_Y = 1420
DYN_MAX_HOLD = 1.2

# Legenda dinâmica (Outfit Bold): cada bloco é uma lista de linhas
# (papel, alinhamento, [(início, palavra), ...]). Papéis: "n" normal,
# "s" pequena, "b" grande. Alinhamento dentro do bloco: "l", "c" ou "r".
DYNAMIC_CHUNKS = [
    [("n", "c", [(0.00, "Você"), (0.22, "que"), (0.36, "é")])],
    [("s", "l", [(0.42, "daqui"), (0.54, "da")]),
     ("b", "l", [(0.70, "Zona"), (0.86, "Norte,")])],
    [("s", "l", [(1.30, "perdeu"), (1.82, "um"), (1.92, "ou"), (2.00, "mais")]),
     ("b", "l", [(2.26, "dentes")])],
    [("n", "c", [(2.74, "e"), (2.90, "acha"), (3.10, "que")])],
    [("s", "l", [(3.24, "não"), (3.36, "está"), (3.52, "fazendo")]),
     ("b", "l", [(3.78, "falta,")])],
    [("s", "l", [(4.30, "preste")]),
     ("b", "l", [(4.52, "atenção.")])],
    [("n", "c", [(5.04, "Com"), (5.16, "o"), (5.20, "tempo,")])],
    [("s", "l", [(5.46, "a"), (5.60, "sua"), (5.70, "mordida")]),
     ("b", "l", [(6.06, "muda,")])],
    [("n", "c", [(6.56, "os"), (6.58, "seus")])],
    [("s", "l", [(6.72, "dentes"), (7.06, "vão se")]),
     ("b", "l", [(7.14, "movimentando")])],
    [("n", "c", [(7.68, "e")])],
    [("s", "l", [(7.82, "até"), (7.98, "comer"), (8.26, "uma")]),
     ("b", "l", [(8.48, "carne")])],
    [("s", "l", [(8.74, "vai"), (8.88, "ficar")]),
     ("b", "l", [(9.06, "difícil.")])],
    [("n", "c", [(14.44, "Então"), (14.66, "não")])],
    [("s", "l", [(14.86, "deixe"), (15.18, "isso")]),
     ("b", "l", [(15.24, "acontecer,")])],
    [("s", "l", [(15.90, "toque"), (16.10, "no")]),
     ("b", "l", [(16.20, "botão")])],
    [("n", "c", [(16.50, "aqui"), (16.68, "embaixo")])],
    [("n", "c", [(17.04, "e"), (17.36, "entre")])],
    [("n", "c", [(17.56, "em"), (17.68, "contato"), (18.00, "com")])],
    [("n", "c", [(18.12, "a")])],
    [("s", "l", [(18.16, "equipe"), (18.40, "da")]),
     ("b", "l", [(18.56, "Aura.")])],
]

MOTIONS = [{
    # "O que seria resolver apenas a falta de um dente pode ficar mais caro e complicado."
    "kind": "signals",
    "start": 9.467,
    "end": 14.82,
    "exit_wipe": 0.35,  # corte em 14,467s
    "switch": 12.05,
    "phase1": {
        "label": "HOJE",
        "icon": "lost",
        "lose": 11.18,  # o dente some em "falta"
        "line": [(9.70, "O"), (9.80, "que"), (9.92, "seria"), (10.22, "resolver"), (10.56, "apenas")],
        "line2": [(10.94, "a"), (11.18, "falta"), (11.40, "de")],
        "big": (11.64, "um dente"),
    },
    "phase2": {
        "label": "DEPOIS",
        "icon": "implant",
        "line": [(12.16, "pode"), (12.46, "ficar"), (12.80, "*mais"), (13.08, "*caro"), (13.56, "e")],
        "big": (13.66, "complicado."),
    },
}]

CAMERA = {
    "cuts": [14.467],
    "punch_ins": [(2.70, 1.15), (7.62, 1.15), (16.90, 1.1)],
    "drift": 0.025,
    "cut_zoom": 0.05,
    "cut_blur": 4,
    "anchor": [(0.0, (0.50, 0.22))],
}

OUTPUT_SIZE = (1080, 1920)
