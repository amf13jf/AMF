"""Roteiro do vídeo "Aura - ADS Estética no final de ano" (20s).

Transcrito com Whisper e revisado à mão. Só legenda (pedido): Outfit Bold,
um pouco mais alta que o normal para ficar sobre o jaleco escuro (a mesa
branca embaixo tiraria o contraste). O .mov original (1440x2560, HEVC) é
convertido antes para 1216x2160; o antes/depois no canto e as transições já
vieram no vídeo.
"""

DYN_ROLE_SIZES = {"n": 62, "s": 52, "b": 116}
DYN_CENTER_Y = 1290  # abaixo do rosto (no 1º plano ela está mais baixa no quadro)
DYN_MAX_HOLD = 1.2

# Legenda dinâmica (Outfit Bold): cada bloco é uma lista de linhas
# (papel, alinhamento, [(início, palavra), ...]). Papéis: "n" normal,
# "s" pequena, "b" grande. Alinhamento dentro do bloco: "l", "c" ou "r".
DYNAMIC_CHUNKS = [
    [("n", "c", [(0.00, "Você"), (0.16, "já"), (0.36, "pensou")])],
    [("n", "c", [(0.80, "ter"), (1.18, "seu")])],
    [("n", "c", [(1.34, "sorriso")])],
    [("s", "l", [(1.80, "assim"), (2.06, "nas")]),
     ("b", "l", [(2.24, "fotos")])],
    [("s", "l", [(2.56, "de")]),
     ("b", "l", [(2.84, "fim"), (2.98, "de"), (3.12, "ano?")])],
    [("s", "l", [(3.60, "Se"), (3.70, "o"), (3.78, "que"), (3.86, "te")]),
     ("b", "l", [(4.00, "incomoda")])],
    [("s", "l", [(4.56, "é"), (4.80, "a")]),
     ("b", "l", [(4.92, "cor")])],
    [("s", "l", [(5.12, "e"), (5.24, "o")]),
     ("b", "l", [(5.28, "formato,")])],
    [("n", "c", [(6.02, "ainda"), (6.28, "dá")])],
    [("s", "l", [(6.52, "tempo"), (6.76, "de")]),
     ("b", "l", [(6.94, "mudar")])],
    [("n", "c", [(7.18, "isso,")])],
    [("s", "l", [(7.80, "a"), (7.90, "hora"), (8.08, "é")]),
     ("b", "l", [(8.16, "agora.")])],
    [("s", "l", [(8.74, "Aqui"), (8.94, "na")]),
     ("b", "l", [(9.12, "Aura")])],
    [("n", "c", [(9.34, "nós"), (9.52, "temos"), (9.70, "opções")])],
    [("n", "c", [(10.12, "de"), (10.22, "tratamento,")])],
    [("s", "l", [(10.88, "como"), (10.96, "o")]),
     ("b", "l", [(11.08, "clareamento")])],
    [("s", "l", [(11.76, "e"), (12.04, "as")]),
     ("b", "l", [(12.18, "facetas.")])],
    [("n", "c", [(13.08, "E"), (13.14, "nós"), (13.22, "vamos")])],
    [("n", "c", [(13.46, "te"), (13.60, "orientar")])],
    [("n", "c", [(14.20, "para")])],
    [("s", "l", [(14.42, "a"), (14.48, "melhor")]),
     ("b", "l", [(14.72, "solução")])],
    [("n", "c", [(15.18, "para"), (15.32, "o"), (15.34, "seu")])],
    [("n", "c", [(15.42, "caso.")])],
    [("n", "c", [(15.92, "Então"), (16.10, "não")])],
    [("s", "l", [(16.26, "deixe"), (16.58, "para")]),
     ("b", "l", [(16.70, "depois,")])],
    [("n", "c", [(17.28, "clique"), (17.46, "no"), (17.70, "link")])],
    [("s", "l", [(17.98, "e"), (18.22, "vem")]),
     ("b", "l", [(18.38, "transformar")])],
    [("s", "l", [(18.96, "o"), (18.98, "seu")]),
     ("b", "l", [(19.06, "sorriso")])],
    [("n", "c", [(19.44, "com"), (19.52, "a"), (19.58, "gente.")])],
]

OUTPUT_SIZE = (1080, 1920)
