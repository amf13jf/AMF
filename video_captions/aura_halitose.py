"""Roteiro do vídeo "Aura - ADS Halitose" (30s, diálogo paciente x Dra).

Transcrito com Whisper e revisado à mão. O .mov original (1440x2560, HEVC) é
convertido antes para 1216x2160. Edição: legenda Outfit Bold, entrada leve nos
cortes do diálogo, enquadramentos mais fechados e um motion de lista com as
possíveis causas (cárie, bactérias na língua, gengiva), que se dissolve no
escurecimento que já existe no vídeo.
"""

DYN_ROLE_SIZES = {"n": 62, "s": 52, "b": 116}
DYN_CENTER_Y = 1420
DYN_MAX_HOLD = 1.2

# Legenda dinâmica (Outfit Bold): cada bloco é uma lista de linhas
# (papel, alinhamento, [(início, palavra), ...]). Papéis: "n" normal,
# "s" pequena, "b" grande. Alinhamento dentro do bloco: "l", "c" ou "r".
DYNAMIC_CHUNKS = [
    [("n", "c", [(0.00, "Doutora,")])],
    [("n", "c", [(0.42, "meu"), (0.48, "marido"), (0.78, "vive")])],
    [("n", "c", [(0.94, "falando"), (1.20, "que")])],
    [("s", "l", [(1.42, "eu"), (1.48, "estou"), (1.58, "com")]),
     ("b", "l", [(1.68, "mau hálito,")])],
    [("n", "c", [(2.32, "mas"), (2.48, "eu"), (2.64, "escovo")])],
    [("n", "c", [(2.96, "os"), (3.18, "dentes")])],
    [("s", "l", [(3.42, "e"), (3.58, "passo"), (3.86, "o")]),
     ("b", "l", [(3.98, "fio dental,")])],
    [("s", "l", [(4.14, "eu"), (4.38, "não"), (4.50, "estou")]),
     ("b", "l", [(4.58, "entendendo.")])],
    [("n", "c", [(5.30, "E"), (5.48, "mesmo"), (5.72, "depois")])],
    [("n", "c", [(6.10, "de"), (6.24, "passar"), (6.38, "o")])],
    [("n", "c", [(6.64, "fio dental,")])],
    [("s", "l", [(7.14, "o"), (7.22, "cheiro"), (7.42, "ruim")]),
     ("b", "l", [(7.68, "volta?")])],
    [("b", "c", [(8.46, "Volta,")])],
    [("n", "c", [(8.98, "e"), (9.04, "eu")])],
    [("s", "l", [(9.14, "fico"), (9.36, "até"), (9.54, "com")]),
     ("b", "l", [(9.70, "vergonha")])],
    [("n", "c", [(10.10, "de"), (10.22, "conversar")])],
    [("n", "c", [(10.64, "perto"), (10.92, "das"), (11.10, "pessoas.")])],
    [("n", "c", [(11.78, "Isso"), (11.92, "pode"), (12.10, "estar")])],
    [("n", "c", [(12.26, "acontecendo"), (12.70, "porque")])],
    [("n", "c", [(13.06, "a"), (13.20, "sua"), (13.24, "gengiva")])],
    [("s", "l", [(13.52, "pode"), (13.78, "estar")]),
     ("b", "l", [(13.96, "inflamada")])],
    [("n", "c", [(14.64, "e")])],
    [("n", "c", [(15.50, "isso"), (15.70, "pode"), (15.94, "ser")])],
    [("s", "l", [(16.14, "a"), (16.24, "causa"), (16.42, "do"), (16.60, "seu")]),
     ("b", "l", [(16.70, "mau hálito.")])],
    [("s", "l", [(17.42, "Nós"), (17.48, "precisamos")]),
     ("b", "l", [(17.96, "investigar")])],
    [("n", "c", [(18.60, "porque"), (18.92, "isso")])],
    [("s", "l", [(24.12, "Você"), (24.38, "também"), (24.76, "passa"), (25.00, "por")]),
     ("b", "l", [(25.28, "isso?")])],
    [("n", "c", [(25.88, "Clique"), (26.16, "no"), (26.36, "link")])],
    [("s", "l", [(26.56, "e"), (26.72, "agende"), (27.10, "sua")]),
     ("b", "l", [(27.20, "consulta")])],
    [("n", "c", [(27.76, "e"), (27.82, "vamos"), (27.96, "descobrir")])],
    [("s", "l", [(28.28, "a"), (28.52, "causa"), (28.78, "do"), (28.98, "seu")]),
     ("b", "l", [(29.18, "mau hálito.")])],
]

MOTIONS = [{
    # "isso pode ser um sinal de cárie, bactérias acumuladas na língua e até problemas de gengiva."
    "kind": "checklist",
    "start": 19.10,
    "end": 24.07,  # some junto com o escurecimento que já existe no vídeo (23,8s - 24,3s)
    "title": [(19.18, "Pode"), (19.42, "ser"), (19.58, "um"), (19.66, "*sinal"), (19.92, "de")],
    "items": [
        [(20.10, "*cárie")],
        [(20.92, "*bactérias"), (21.92, "na"), (22.14, "*língua")],
        [(22.90, "problemas"), (23.26, "de"), (23.46, "*gengiva")],
    ],
}]

CAMERA = {
    "cuts": [5.167, 8.30, 11.767],  # em 23,87s o vídeo já tem transição pelo preto
    "punch_ins": [(2.30, 1.12), (14.60, 1.1), (25.86, 1.12), (27.74, 1.0)],
    "drift": 0.025,
    "cut_zoom": 0.05,
    "cut_blur": 4,
    "anchor": [(0.0, (0.45, 0.22)), (5.167, (0.50, 0.20)), (8.30, (0.45, 0.22)),
               (11.767, (0.50, 0.20))],
}

OUTPUT_SIZE = (1080, 1920)
