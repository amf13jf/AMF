"""Roteiro do vídeo "Aura - ADS Prótese e reabilitação" (23s).

Transcrito com Whisper e revisado à mão. O .mov original (1440x2560, HEVC) é
convertido antes para 1216x2160. Todos os cortes do vídeo já passam por um
escurecimento rápido (o mais escuro ~0,17s depois do corte), então os dois
motions entram e saem dentro desses escurecimentos.
"""

DYN_ROLE_SIZES = {"n": 62, "s": 52, "b": 116}
DYN_CENTER_Y = 1420
DYN_MAX_HOLD = 1.2

# Legenda dinâmica (Outfit Bold): cada bloco é uma lista de linhas
# (papel, alinhamento, [(início, palavra), ...]). Papéis: "n" normal,
# "s" pequena, "b" grande. Alinhamento dentro do bloco: "l", "c" ou "r".
DYNAMIC_CHUNKS = [
    [("n", "c", [(4.88, "Se")])],
    [("s", "l", [(5.02, "você"), (5.24, "perder"), (5.58, "os")]),
     ("b", "l", [(5.80, "dentes")])],
    [("n", "c", [(6.22, "e")])],
    [("s", "l", [(6.42, "usar"), (6.54, "uma")]),
     ("b", "l", [(6.74, "dentadura")])],
    [("s", "l", [(7.28, "que"), (7.44, "fica")]),
     ("b", "l", [(7.68, "soltando,")])],
    [("n", "c", [(8.44, "sabe")])],
    [("s", "l", [(8.60, "o"), (8.72, "quão")]),
     ("b", "l", [(9.00, "ruim")])],
    [("n", "c", [(9.34, "é"), (9.70, "não")])],
    [("n", "c", [(10.24, "poder")])],
    [("s", "l", [(10.46, "comer"), (10.66, "uma"), (10.82, "coisa"), (11.02, "que")]),
     ("b", "l", [(11.16, "gosta.")])],
    [("s", "l", [(11.72, "Não"), (11.94, "se"), (12.08, "acostume"), (12.46, "com o")]),
     ("b", "l", [(12.78, "desconforto,")])],
    [("n", "c", [(13.40, "aqui")])],
    [("s", "l", [(13.58, "nós"), (13.72, "temos")]),
     ("b", "l", [(13.94, "soluções")])],
    [("n", "c", [(14.52, "que")])],
    [("s", "l", [(14.66, "podem"), (14.92, "te")]),
     ("b", "l", [(15.06, "ajudar.")])],
    [("n", "c", [(19.82, "Então")])],
    [("s", "l", [(19.90, "clique"), (20.18, "no")]),
     ("b", "l", [(20.42, "link")])],
    [("n", "c", [(20.68, "e"), (20.92, "venha")])],
    [("s", "l", [(21.18, "conhecer"), (21.46, "as"), (21.64, "opções"), (21.92, "de")]),
     ("b", "l", [(22.04, "tratamento")])],
    [("s", "l", [(22.36, "para"), (22.56, "o"), (22.60, "seu")]),
     ("b", "l", [(22.74, "caso.")])],
]

MOTIONS = [
    {
        # "Comer um torresmo, mastigar o amendoim, morder uma maçã, são coisas que você tem dificuldade?"
        "kind": "checklist",
        "start": -0.4,  # já aparece inteiro no primeiro quadro
        "end": 4.93,  # some no escurecimento do corte (4,77s)
        "title": [(3.08, "São"), (3.18, "coisas"), (3.50, "que"), (3.68, "você"), (3.88, "tem"),
                  (4.06, "*dificuldade?")],
        "items": [
            [(0.00, "comer"), (0.18, "um"), (0.28, "*torresmo")],
            [(0.96, "mastigar"), (1.42, "o"), (1.52, "*amendoim")],
            [(2.06, "morder"), (2.44, "uma"), (2.58, "*maçã")],
        ],
        "marks": ["cross", "cross", "cross"],
    },
    {
        # "Temos diferentes opções de próteses para que você possa voltar a mastigar com segurança."
        "kind": "signals",
        "start": 15.40,  # entra no escurecimento do corte (15,23s)
        "end": 20.05,  # sai dissolvendo junto com o escurecimento do corte seguinte (19,6s)
        "switch": 17.30,
        "phase1": {
            "label": "OPÇÕES",
            "icon": "implant",
            "line": [(15.50, "Temos"), (15.72, "diferentes"), (16.20, "opções"), (16.60, "de")],
            "big": (16.78, "próteses"),
        },
        "phase2": {
            "label": "PARA VOCÊ",
            "icon": "tooth",
            "line": [(17.38, "para"), (17.46, "que"), (17.60, "você"), (17.88, "possa"),
                     (18.18, "voltar"), (18.48, "a")],
            "line2": [(18.68, "*mastigar"), (19.00, "com")],
            "big": (19.12, "segurança."),
        },
    },
]

CAMERA = {
    "cuts": [],  # os cortes já têm transição pelo preto no vídeo
    "punch_ins": [(8.44, 1.1), (13.40, 1.1), (20.90, 1.15)],
    "drift": 0.02,
    "anchor": [(0.0, (0.50, 0.22))],
}

OUTPUT_SIZE = (1080, 1920)
