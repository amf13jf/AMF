"""Roteiro do vídeo "Aura - Prova social" (34s, Dra + seu Paulo após implantes).

Transcrito com Whisper e revisado à mão. Sem motion (pedido): só legenda Outfit
Bold, zoom no seu Paulo quando ele dá o depoimento, enquadramentos mais
fechados e entrada leve no corte para a Dra sozinha. O começo em P&B e a
transição dos 3s já vieram no vídeo.
"""

DYN_ROLE_SIZES = {"n": 62, "s": 52, "b": 116}
DYN_CENTER_Y = 1420
DYN_MAX_HOLD = 1.0  # segundos que um bloco fica na tela depois da última palavra

# Legenda dinâmica (Outfit Bold): cada bloco é uma lista de linhas
# (papel, alinhamento, [(início, palavra), ...]). Papéis: "n" normal,
# "s" pequena, "b" grande. Alinhamento dentro do bloco: "l", "c" ou "r".
DYNAMIC_CHUNKS = [
    [("s", "l", [(0.00, "Três"), (0.40, "implantes")]),
     ("b", "l", [(1.02, "sem"), (2.04, "nenhuma"), (2.62, "dor.")])],
    [("s", "l", [(3.12, "Estou"), (3.22, "aqui"), (3.36, "com"), (3.52, "o"), (3.62, "seu")]),
     ("b", "l", [(3.70, "Paulo,")])],
    [("n", "c", [(4.20, "mas"), (4.24, "acabamos")])],
    [("s", "l", [(4.66, "de"), (4.82, "fazer"), (5.06, "um")]),
     ("b", "l", [(5.20, "procedimento.")])],
    [("n", "c", [(5.86, "Seu"), (6.00, "Paulo"), (6.18, "vai")])],
    [("n", "c", [(6.38, "contar"), (6.60, "o"), (6.82, "que")])],
    [("n", "c", [(6.90, "que"), (7.04, "a"), (7.04, "gente")])],
    [("n", "c", [(7.18, "acabou"), (7.38, "de"), (7.64, "fazer?")])],
    [("s", "l", [(8.60, "Fizemos"), (9.08, "agora,")]),
     ("b", "l", [(9.76, "três"), (10.06, "implantes")])],
    [("b", "c", [(10.82, "sem"), (11.84, "nenhuma"), (12.38, "dor,")])],
    [("b", "c", [(12.92, "absolutamente.")])],
    [("n", "c", [(14.66, "Vocês"), (14.88, "estão"), (15.14, "convidados")])],
    [("n", "c", [(15.66, "a"), (15.90, "vir,"), (16.05, "hein?")])],
    [("s", "l", [(16.40, "Tá")]),
     ("b", "l", [(16.86, "sentindo"), (17.30, "dor"), (17.62, "aí?")])],
    [("s", "l", [(17.96, "Porque")]),
     ("b", "l", [(18.08, "quer.")])],
    [("b", "c", [(19.12, "Vem"), (19.58, "pra"), (19.76, "cá.")])],
    [("n", "c", [(20.62, "Então"), (20.78, "fica"), (20.96, "o")])],
    [("n", "c", [(21.10, "recado"), (21.48, "pra")])],
    [("n", "c", [(21.66, "você"), (22.00, "que")])],
    [("n", "c", [(22.16, "tem")])],
    [("s", "l", [(22.28, "vontade"), (22.52, "de"), (22.78, "fazer")]),
     ("b", "l", [(22.92, "implante,")])],
    [("s", "l", [(23.36, "mas"), (23.48, "tá"), (23.66, "com")]),
     ("b", "l", [(23.86, "medo.")])],
    [("n", "c", [(24.46, "Acabou"), (24.82, "de")])],
    [("n", "c", [(24.96, "ver")])],
    [("s", "l", [(25.06, "o")]),
     ("b", "l", [(25.14, "depoimento")])],
    [("n", "c", [(25.44, "do"), (25.70, "seu"), (25.84, "Paulo,")])],
    [("n", "c", [(26.22, "que"), (26.28, "acabou")])],
    [("s", "l", [(26.54, "de"), (26.78, "fazer")]),
     ("b", "l", [(27.10, "cirurgia.")])],
    [("s", "l", [(27.64, "Porque"), (27.84, "aqui"), (28.08, "na")]),
     ("b", "l", [(28.28, "Aura,")])],
    [("n", "c", [(28.80, "o que"), (29.10, "nós"), (29.22, "prezamos")])],
    [("s", "l", [(29.94, "é"), (29.96, "o")]),
     ("b", "l", [(30.00, "conforto")])],
    [("s", "l", [(30.52, "e"), (30.58, "o")]),
     ("b", "l", [(30.60, "bem-estar")])],
    [("n", "c", [(30.94, "de")])],
    [("s", "l", [(31.16, "todos"), (31.30, "os"), (31.50, "nossos")]),
     ("b", "l", [(31.66, "pacientes.")])],
    [("s", "l", [(32.64, "Vem"), (32.88, "pra")]),
     ("b", "l", [(33.02, "Aura,")])],
    [("s", "l", [(33.34, "você")]),
     ("b", "l", [(33.54, "também.")])],
]

CAMERA = {
    "cuts": [20.633],
    "punch_ins": [(5.80, 1.10), (8.50, 1.32), (14.55, 1.0), (24.40, 1.12), (27.58, 1.0),
                  (32.58, 1.12)],
    "drift": 0.025,
    "cut_zoom": 0.05,
    "cut_blur": 4,
    # zoom no seu Paulo (à esquerda) no depoimento; depois volta para a dupla
    "anchor": [(0.0, (0.50, 0.20)), (8.50, (0.26, 0.22)), (14.55, (0.50, 0.20)),
               (20.633, (0.50, 0.22))],
}

OUTPUT_SIZE = (1080, 1920)
