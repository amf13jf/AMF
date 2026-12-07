"""Roteiro do vídeo "Aura - Halitose" (versão longa, 52s, diálogo paciente x Dra).

Transcrito com Whisper e revisado à mão. O .mov original (1440x2560, HEVC) é
convertido antes para 1216x2160. Edição: legenda Outfit Bold, entrada leve nos
cortes secos do diálogo, enquadramentos mais fechados e um motion de lista com
as causas (falta de saliva, camada esbranquiçada sobre a língua). Em 42,4s o
vídeo já tem uma transição pelo preto, que fica como está.
"""

DYN_ROLE_SIZES = {"n": 62, "s": 52, "b": 116}
DYN_CENTER_Y = 1420
DYN_MAX_HOLD = 1.2

# Legenda dinâmica (Outfit Bold): cada bloco é uma lista de linhas
# (papel, alinhamento, [(início, palavra), ...]). Papéis: "n" normal,
# "s" pequena, "b" grande. Alinhamento dentro do bloco: "l", "c" ou "r".
DYNAMIC_CHUNKS = [
    [("n", "c", [(0.00, "Doutora,")])],
    [("n", "c", [(0.46, "meu"), (0.50, "marido"), (0.80, "vive")])],
    [("n", "c", [(0.96, "falando"), (1.24, "que")])],
    [("s", "l", [(1.44, "eu"), (1.52, "tô"), (1.60, "com")]),
     ("b", "l", [(1.72, "mau"), (1.92, "hálito,")])],
    [("n", "c", [(2.38, "mas"), (2.52, "eu"), (2.68, "escovo")])],
    [("n", "c", [(2.96, "todos"), (3.08, "os"), (3.24, "dias")])],
    [("s", "l", [(3.42, "e"), (3.62, "passo")]),
     ("b", "l", [(3.92, "fio dental,")])],
    [("s", "l", [(4.38, "não"), (4.50, "tô")]),
     ("b", "l", [(4.60, "entendendo.")])],
    [("n", "c", [(5.28, "E"), (5.38, "mesmo"), (5.66, "depois")])],
    [("n", "c", [(6.04, "de"), (6.16, "passar"), (6.30, "o")])],
    [("n", "c", [(6.60, "fio dental,")])],
    [("s", "l", [(7.12, "o"), (7.18, "cheiro"), (7.36, "ruim")]),
     ("b", "l", [(7.60, "volta?")])],
    [("b", "c", [(8.34, "Volta,")])],
    [("n", "c", [(8.84, "e"), (8.86, "eu")])],
    [("s", "l", [(8.98, "fico"), (9.18, "até"), (9.40, "com")]),
     ("b", "l", [(9.54, "vergonha")])],
    [("n", "c", [(9.94, "de"), (10.06, "conversar")])],
    [("n", "c", [(10.48, "perto"), (10.72, "das"), (10.94, "pessoas.")])],
    [("n", "c", [(11.70, "E"), (11.70, "quando"), (11.88, "você")])],
    [("n", "c", [(12.14, "passa"), (12.38, "o"), (12.62, "fio dental,")])],
    [("s", "l", [(13.08, "a"), (13.10, "sua"), (13.14, "gengiva")]),
     ("b", "l", [(13.54, "sangra?")])],
    [("n", "c", [(14.16, "Às"), (14.48, "vezes,")])],
    [("n", "c", [(14.90, "mas"), (15.06, "eu"), (15.20, "achei")])],
    [("n", "c", [(15.42, "que"), (15.60, "é"), (15.64, "porque")])],
    [("n", "c", [(15.68, "eu"), (15.80, "escovo")])],
    [("s", "l", [(16.18, "com"), (16.32, "muita")]),
     ("b", "l", [(16.48, "força.")])],
    [("n", "c", [(17.06, "Isso"), (17.20, "pode"), (17.38, "estar")])],
    [("n", "c", [(17.54, "acontecendo"), (17.96, "porque")])],
    [("n", "c", [(18.34, "a"), (18.42, "sua"), (18.50, "gengiva")])],
    [("s", "l", [(18.84, "pode"), (19.06, "estar")]),
     ("b", "l", [(19.24, "inflamada,")])],
    [("n", "c", [(20.16, "e"), (20.24, "isso"), (20.42, "pode")])],
    [("n", "c", [(20.68, "ser")])],
    [("s", "l", [(20.88, "a"), (20.98, "causa"), (21.14, "do"), (21.32, "seu")]),
     ("b", "l", [(21.42, "mau"), (21.60, "hálito.")])],
    [("s", "l", [(22.10, "Nossa,"), (22.46, "eu"), (22.50, "não")]),
     ("b", "l", [(22.62, "sabia,")])],
    [("n", "c", [(23.10, "eu"), (23.16, "usava")])],
    [("s", "l", [(23.36, "até"), (23.56, "o")]),
     ("b", "l", [(23.60, "enxaguante"), (23.98, "bucal")])],
    [("n", "c", [(24.28, "pra"), (24.42, "ver"), (24.56, "se")])],
    [("n", "c", [(24.62, "melhorava.")])],
    [("n", "c", [(25.32, "O"), (25.40, "enxaguante"), (25.80, "bucal")])],
    [("n", "c", [(26.20, "pode"), (26.46, "até"), (26.64, "deixar")])],
    [("n", "c", [(26.88, "a")])],
    [("s", "l", [(27.08, "boca"), (27.30, "mais")]),
     ("b", "l", [(27.54, "refrescante.")])],
    [("n", "c", [(28.32, "Mas")])],
    [("n", "c", [(28.88, "enquanto")])],
    [("s", "l", [(29.22, "você"), (29.54, "não")]),
     ("b", "l", [(29.64, "tratar")])],
    [("n", "c", [(29.90, "o"), (30.08, "problema,")])],
    [("n", "c", [(30.52, "esse")])],
    [("s", "l", [(30.66, "cheiro"), (30.96, "tende"), (31.24, "a")]),
     ("b", "l", [(31.30, "voltar.")])],
    [("n", "c", [(31.80, "Então,"), (32.18, "mas"), (32.30, "mesmo")])],
    [("n", "c", [(32.62, "escovando"), (33.00, "os")])],
    [("n", "c", [(33.18, "dentes"), (33.42, "direitinho,")])],
    [("s", "l", [(34.18, "eu"), (34.20, "posso"), (34.38, "ter")]),
     ("b", "l", [(34.62, "mau"), (34.82, "hálito?")])],
    [("n", "c", [(40.98, "Por"), (41.22, "isso")])],
    [("s", "l", [(41.34, "é")]),
     ("b", "l", [(41.42, "importante")])],
    [("s", "l", [(41.82, "a")]),
     ("b", "l", [(42.00, "avaliação.")])],
    [("n", "c", [(43.00, "Se"), (43.10, "você"), (43.40, "evita")])],
    [("n", "c", [(44.02, "conversar"), (44.48, "de")])],
    [("n", "c", [(44.58, "perto"), (44.82, "com"), (45.00, "as")])],
    [("n", "c", [(45.06, "pessoas,")])],
    [("s", "l", [(45.72, "vive"), (45.86, "mascando")]),
     ("b", "l", [(46.30, "chiclete,")])],
    [("n", "c", [(46.96, "chupando"), (47.24, "bala")])],
    [("n", "c", [(47.56, "pra")])],
    [("s", "l", [(47.66, "disfarçar"), (48.16, "o")]),
     ("b", "l", [(48.28, "mau"), (48.40, "hálito,")])],
    [("s", "l", [(48.88, "tá"), (48.98, "na"), (49.08, "hora"), (49.24, "de")]),
     ("b", "l", [(49.40, "mudar")])],
    [("n", "c", [(49.62, "isso."), (50.06, "Vamos")])],
    [("n", "c", [(50.26, "juntos"), (50.60, "resolver")])],
    [("n", "c", [(50.96, "isso"), (51.36, "de")])],
    [("s", "l", [(51.48, "uma"), (51.62, "vez"), (51.82, "por")]),
     ("b", "l", [(52.00, "todas.")])],
]

MOTIONS = [{
    # "Sim, a falta de saliva e aquela camada esbranquiçada sobre a língua pode ser o
    #  causador do mau hálito."
    "kind": "checklist",
    "start": 35.233,  # entra junto com o corte
    "end": 40.60,  # sai no mesmo plano (fade normal)
    "title": [(35.25, "Pode"), (35.30, "ser"), (35.35, "o"), (35.40, "*causador")],
    "items": [
        [(35.52, "falta"), (35.84, "de"), (36.06, "*saliva")],
        [(36.72, "camada"), (37.44, "*esbranquiçada")],
        [(38.12, "sobre"), (38.40, "a"), (38.52, "*língua")],
    ],
}]

CAMERA = {
    "cuts": [5.233, 8.267, 11.633, 14.1, 17.067, 22.067, 25.367, 31.8, 50.0],
    "punch_ins": [(19.04, 1.1), (27.28, 1.1), (29.52, 1.0), (45.70, 1.1)],
    "drift": 0.025,
    "cut_zoom": 0.05,
    "cut_blur": 4,
    "anchor": [(0.0, (0.45, 0.22)), (5.233, (0.50, 0.20)), (8.267, (0.45, 0.22)),
               (11.633, (0.50, 0.20)), (14.1, (0.45, 0.22)), (17.067, (0.50, 0.20)),
               (22.067, (0.45, 0.22)), (25.367, (0.50, 0.20)), (31.8, (0.45, 0.22)),
               (35.233, (0.50, 0.20))],
}

OUTPUT_SIZE = (1080, 1920)
