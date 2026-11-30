"""Roteiro do vídeo "Aura - org1" (50s): perder um dente "não faz falta"?

Transcrito com Whisper e revisado à mão. O vídeo já veio montado (rua, modelo
de arcada, consultório). Edição: legenda Outfit Bold, entrada leve nos cortes
secos, enquadramentos mais fechados e um motion na explicação da perda óssea
(sai em círculo depois do corte, por cima da cena seguinte).
"""

DYN_ROLE_SIZES = {"n": 62, "s": 52, "b": 116}
DYN_CENTER_Y = 1420
DYN_MAX_HOLD = 1.2

# Legenda dinâmica (Outfit Bold): cada bloco é uma lista de linhas
# (papel, alinhamento, [(início, palavra), ...]). Papéis: "n" normal,
# "s" pequena, "b" grande. Alinhamento dentro do bloco: "l", "c" ou "r".
DYNAMIC_CHUNKS = [
    [("n", "c", [(0.00, "Você"), (0.40, "quer")])],
    [("s", "l", [(0.56, "daqui"), (0.76, "da")]),
     ("b", "l", [(0.90, "Zona"), (1.06, "Norte,")])],
    [("s", "l", [(1.50, "perder"), (1.86, "um"), (2.12, "ou"), (2.20, "mais")]),
     ("b", "l", [(2.46, "dentes")])],
    [("n", "c", [(2.94, "e"), (3.10, "acha"), (3.28, "que")])],
    [("s", "l", [(3.46, "não"), (3.56, "tá"), (3.72, "fazendo")]),
     ("b", "l", [(3.98, "falta,")])],
    [("s", "l", [(4.48, "preste")]),
     ("b", "l", [(4.70, "atenção!")])],
    [("n", "c", [(5.16, "Desde"), (5.36, "que"), (5.52, "você")])],
    [("n", "c", [(5.72, "perdeu"), (6.14, "um"), (6.20, "dente,")])],
    [("n", "c", [(6.76, "aposto")])],
    [("n", "c", [(7.32, "que"), (7.44, "tá"), (7.60, "mastigando")])],
    [("s", "l", [(8.02, "só"), (8.30, "de"), (8.48, "um")]),
     ("b", "l", [(8.58, "lado"), (8.74, "da"), (8.88, "boca,")])],
    [("n", "c", [(9.22, "né?"), (9.62, "Só")])],
    [("n", "c", [(9.82, "que"), (9.96, "fazendo")])],
    [("n", "c", [(10.34, "isso,")])],
    [("n", "c", [(11.00, "todos"), (11.10, "os"), (11.42, "dias")])],
    [("s", "l", [(11.64, "você"), (11.96, "vai")]),
     ("b", "l", [(12.12, "desgastar")])],
    [("n", "c", [(12.56, "mais"), (12.90, "os")])],
    [("n", "c", [(13.08, "dentes"), (13.34, "de"), (13.50, "um")])],
    [("n", "c", [(13.58, "lado"), (13.82, "do"), (14.00, "que")])],
    [("n", "c", [(14.06, "do"), (14.24, "outro.")])],
    [("s", "l", [(14.94, "E"), (14.98, "esse")]),
     ("b", "l", [(15.18, "espaço"), (15.42, "vazio")])],
    [("n", "c", [(16.02, "que"), (16.10, "fica,"), (16.44, "além")])],
    [("n", "c", [(16.60, "de"), (16.72, "atrapalhar")])],
    [("s", "l", [(17.12, "a"), (17.24, "sua")]),
     ("b", "l", [(17.34, "mastigação,")])],
    [("s", "l", [(18.20, "olha"), (18.30, "o"), (18.38, "que")]),
     ("b", "l", [(18.38, "acontece.")])],
    [("n", "c", [(19.08, "Os"), (19.20, "dentes"), (19.52, "de")])],
    [("n", "c", [(19.72, "cima")])],
    [("s", "l", [(19.96, "eles"), (20.16, "vão")]),
     ("b", "l", [(20.40, "descer")])],
    [("n", "c", [(20.94, "com o"), (21.14, "passar")])],
    [("n", "c", [(21.44, "do"), (21.68, "tempo,")])],
    [("n", "c", [(22.52, "essa"), (22.86, "região")])],
    [("s", "l", [(23.30, "ela"), (23.76, "não")]),
     ("b", "l", [(24.00, "mastiga.")])],
    [("n", "c", [(25.00, "E"), (25.44, "esses")])],
    [("n", "c", [(25.74, "dentes"), (26.12, "da")])],
    [("n", "c", [(26.24, "lateral")])],
    [("s", "l", [(26.58, "eles"), (26.92, "vão")]),
     ("b", "l", [(27.18, "inclinar")])],
    [("s", "l", [(27.72, "em"), (27.84, "direção"), (28.22, "à")]),
     ("b", "l", [(28.44, "falha.")])],
    [("n", "c", [(28.76, "Outra"), (29.24, "coisa")])],
    [("n", "c", [(29.40, "que"), (29.58, "muita"), (29.72, "gente")])],
    [("n", "c", [(29.96, "não"), (30.16, "sabe,")])],
    [("n", "c", [(38.86, "Então"), (39.06, "não"), (39.22, "é")])],
    [("n", "c", [(39.30, "porque")])],
    [("s", "l", [(39.50, "você"), (39.72, "se")]),
     ("b", "l", [(39.86, "acostumou")])],
    [("n", "c", [(40.30, "a"), (40.48, "viver"), (40.62, "sem")])],
    [("n", "c", [(40.94, "ele,")])],
    [("n", "c", [(41.46, "que"), (41.64, "ele")])],
    [("s", "l", [(41.74, "deixou"), (42.04, "de"), (42.14, "fazer")]),
     ("b", "l", [(42.32, "falta.")])],
    [("n", "c", [(42.90, "Se"), (43.10, "esse"), (43.32, "é")])],
    [("n", "c", [(43.50, "seu"), (43.56, "caso,")])],
    [("n", "c", [(44.06, "vem")])],
    [("n", "c", [(44.24, "conversar"), (44.62, "com")])],
    [("n", "c", [(44.74, "a"), (44.80, "gente")])],
    [("s", "l", [(44.92, "aqui"), (45.14, "na")]),
     ("b", "l", [(45.30, "Aura.")])],
    [("n", "c", [(45.96, "Nós"), (46.06, "vamos"), (46.24, "entender")])],
    [("s", "l", [(46.56, "a"), (46.74, "sua")]),
     ("b", "l", [(46.86, "situação")])],
    [("n", "c", [(47.34, "e"), (47.64, "definir")])],
    [("n", "c", [(48.00, "a"), (48.08, "melhor")])],
    [("s", "l", [(48.24, "maneira"), (48.56, "de"), (48.74, "te")]),
     ("b", "l", [(48.80, "ajudar.")])],
]

MOTIONS = [{
    # "quando a gente tem a perda de um dente nessa região, a gente vai começar a ter
    #  perda óssea. Com o passar do tempo, isso vai impossibilitar que você possa
    #  colocar um implante nessa região."
    "kind": "signals",
    "start": 30.55,
    "end": 39.12,
    "exit_wipe": 0.35,  # corte em 38,767s
    "switch": 34.85,
    "phase1": {
        "label": "PERDA DE UM DENTE",
        "icon": "lost",
        "lose": 31.22,
        "line": [(30.60, "quando"), (30.74, "a"), (30.86, "gente"), (30.92, "tem"), (31.14, "a"),
                 (31.22, "perda"), (31.50, "de"), (31.64, "um"), (31.74, "*dente")],
        "line2": [(32.90, "a"), (33.00, "gente"), (33.14, "vai"), (33.30, "começar"), (33.58, "a"),
                  (33.74, "ter")],
        "big": (33.80, "perda óssea."),
    },
    "phase2": {
        "label": "COM O PASSAR DO TEMPO",
        "icon": "implant",
        "badge": ("cross", 36.08),
        "line": [(35.76, "isso"), (35.94, "vai"), (36.08, "*impossibilitar")],
        "line2": [(36.68, "que"), (36.80, "você"), (37.00, "possa"), (37.24, "colocar"), (37.52, "um")],
        "big": (37.74, "implante"),
    },
}]

CAMERA = {
    "cuts": [9.567, 28.767, 38.767, 42.733],
    "punch_ins": [(11.0, 1.12), (19.0, 1.1), (22.5, 1.0), (25.0, 1.1), (45.9, 1.12)],
    "drift": 0.025,
    "cut_zoom": 0.05,
    "cut_blur": 4,
    "anchor": [(0.0, (0.50, 0.25)), (4.967, (0.50, 0.40)), (9.567, (0.50, 0.20)),
               (14.533, (0.50, 0.40)), (28.767, (0.50, 0.20))],
}

OUTPUT_SIZE = (1080, 1920)
