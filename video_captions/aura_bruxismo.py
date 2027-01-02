"""Roteiro do vídeo "Aura - Bruxismo" (51s + 2s congelados).

Transcrito com Whisper e revisado. O .mov tinha ~1 min de tela preta depois
da fala: cortado em 50,8s e o último quadro fica 2s parado. Legenda Outfit
Bold abaixo do rosto e quatro motions: o 1º take (ilustração
"Efeitos do Bruxismo" no "ficando assim"), checklist dos sinais, o dente que
encurta/racha com o tempo e a checklist "fique atento se". Sem música e sem
filtro; só zoom leve nos cortes e alguns closes. Os cliques de teclado
que vieram no áudio original (12,3s, 20,6s, 27,2s e 42,7s) foram
silenciados na base (base_clean).
"""

DYN_ROLE_SIZES = {"n": 62, "s": 52, "b": 116}
DYN_CENTER_Y = 1360
DYN_MAX_HOLD = 1.3

DYNAMIC_CHUNKS = [
    [('n', 'c', [(0.0, 'Sabia'), (0.46, 'que')])],
    [('s', 'l', [(0.58, 'seus')]), ('b', 'l', [(0.72, 'dentes')])],
    [('n', 'c', [(1.12, 'podem'), (1.34, 'estar')])],
    [('s', 'l', [(1.7, 'ficando')]), ('b', 'l', [(2.1, 'assim')])],
    [('n', 'c', [(2.44, 'enquanto'), (2.74, 'você')])],
    [('b', 'c', [(3.14, 'dorme,')])],
    [('n', 'c', [(3.56, 'você'), (3.82, 'nem')])],
    [('b', 'c', [(4.04, 'percebe?')])],
    [('n', 'c', [(4.88, 'Sabe'), (5.06, 'aqueles')])],
    [('n', 'c', [(5.26, 'momentos'), (5.66, 'de')])],
    [('b', 'c', [(5.94, 'estresse')])],
    [('s', 'l', [(6.3, 'no')]), ('b', 'l', [(6.54, 'trabalho')])],
    [('n', 'c', [(6.9, 'ou'), (7.1, 'quando'), (7.24, 'você')])],
    [('n', 'c', [(7.52, 'está'), (7.64, 'tentando')])],
    [('n', 'c', [(8.04, 'resolver'), (8.36, 'algum')])],
    [('b', 'c', [(8.72, 'problema?')])],
    [('n', 'c', [(9.46, 'Comece'), (9.74, 'a')])],
    [('b', 'c', [(9.86, 'reparar')])],
    [('n', 'c', [(10.24, 'se'), (10.34, 'você'), (10.58, 'não')])],
    [('s', 'l', [(10.66, 'está')]), ('b', 'l', [(10.88, 'apertando')])],
    [('n', 'c', [(11.32, 'os'), (11.54, 'dentes')])],
    [('s', 'l', [(11.8, 'com')]), ('b', 'l', [(11.96, 'força.')])],
    [('n', 'c', [(12.72, 'Acordar'), (13.0, 'com')])],
    [('s', 'l', [(13.2, 'dor'), (13.44, 'de')]), ('b', 'l', [(13.62, 'cabeça,')])],
    [('n', 'c', [(14.26, 'sentir'), (14.6, 'o')])],
    [('s', 'l', [(14.78, 'rosto')]), ('b', 'l', [(15.0, 'cansado,')])],
    [('s', 'l', [(15.88, 'sentir')]), ('b', 'l', [(16.28, 'sensibilidade')])],
    [('s', 'l', [(17.2, 'ao'), (17.48, 'tomar')]), ('b', 'l', [(17.8, 'sorvete')])],
    [('s', 'l', [(18.46, 'são'), (19.08, 'os')]), ('b', 'l', [(19.26, 'sinais')])],
    [('s', 'l', [(19.58, 'que'), (19.74, 'merecem')]), ('b', 'l', [(20.22, 'atenção.')])],
    [('n', 'c', [(20.86, 'Com'), (20.98, 'o'), (21.1, 'tempo,')])],
    [('s', 'l', [(21.6, 'o')]), ('b', 'l', [(21.68, 'bruxismo')])],
    [('n', 'c', [(22.0, 'pode'), (22.26, 'deixar')])],
    [('n', 'c', [(22.6, 'os'), (22.82, 'dentes')])],
    [('s', 'l', [(23.12, 'mais')]), ('b', 'l', [(23.34, 'curtos,')])],
    [('s', 'l', [(24.22, 'causar')]), ('b', 'l', [(24.62, 'rachaduras')])],
    [('s', 'l', [(25.34, 'e'), (25.76, 'até')]), ('b', 'l', [(26.04, 'quebrar')])],
    [('s', 'l', [(26.44, 'a')]), ('b', 'l', [(26.58, 'restauração.')])],
    [('n', 'c', [(27.42, 'E'), (27.54, 'tem'), (27.68, 'gente')])],
    [('s', 'l', [(27.88, 'que'), (28.14, 'só')]), ('b', 'l', [(28.36, 'descobre')])],
    [('s', 'l', [(28.9, 'que'), (29.04, 'tem')]), ('b', 'l', [(29.16, 'bruxismo')])],
    [('n', 'c', [(29.64, 'quando'), (29.94, 'chega')])],
    [('n', 'c', [(30.3, 'aqui'), (30.56, 'no')])],
    [('b', 'c', [(30.68, 'consultório')])],
    [('n', 'c', [(31.28, 'procurando')])],
    [('s', 'l', [(31.96, 'outro')]), ('b', 'l', [(32.24, 'problema.')])],
    [('s', 'l', [(33.2, 'O')]), ('b', 'l', [(33.36, 'bruxismo')])],
    [('s', 'l', [(33.86, 'pode')]), ('b', 'l', [(34.1, 'acontecer')])],
    [('s', 'l', [(34.56, 'durante'), (35.1, 'a')]), ('b', 'l', [(35.32, 'noite')])],
    [('n', 'c', [(35.54, 'ou'), (35.76, 'durante')])],
    [('s', 'l', [(36.1, 'o')]), ('b', 'l', [(36.34, 'dia')])],
    [('n', 'c', [(36.46, 'e'), (36.66, 'tem'), (36.82, 'causas')])],
    [('b', 'c', [(37.24, 'diferentes.')])],
    [('n', 'c', [(38.14, 'Se'), (38.16, 'você'), (38.32, 'é')])],
    [('n', 'c', [(38.46, 'uma'), (38.54, 'pessoa')])],
    [('b', 'c', [(38.82, 'ansiosa')])],
    [('n', 'c', [(39.42, 'ou'), (39.7, 'tem')])],
    [('n', 'c', [(39.82, 'uma'), (40.0, 'rotina')])],
    [('b', 'c', [(40.34, 'estressante,')])],
    [('s', 'l', [(41.36, 'vale')]), ('b', 'l', [(41.54, 'observar')])],
    [('n', 'c', [(42.06, 'se'), (42.16, 'tem'), (42.32, 'esse')])],
    [('b', 'c', [(42.6, 'hábito.')])],
    [('n', 'c', [(42.92, 'Agora'), (43.12, 'me'), (43.34, 'conta,')])],
    [('n', 'c', [(43.9, 'se'), (44.0, 'você'), (44.12, 'se')])],
    [('b', 'c', [(44.28, 'identificou')])],
    [('n', 'c', [(44.72, 'com'), (44.86, 'alguma')])],
    [('s', 'l', [(45.18, 'dessas')]), ('b', 'l', [(45.46, 'situações,')])],
    [('n', 'c', [(46.56, 'se'), (46.74, 'isso')])],
    [('n', 'c', [(46.86, 'acontece'), (47.22, 'com')])],
    [('b', 'c', [(47.48, 'frequência')])],
    [('n', 'c', [(47.98, 'com'), (48.18, 'você,')])],
    [('n', 'c', [(48.86, 'vem')])],
    [('b', 'c', [(49.3, 'conversar')])],
    [('n', 'c', [(49.74, 'sobre'), (49.96, 'seu')])],
    [('b', 'c', [(50.14, 'caso.')])],
]

MOTIONS = [
    {
        # 1º take: "Sabia que seus dentes podem estar ficando assim enquanto
        #  você dorme, você nem percebe?" — com a ilustração "Efeitos do
        #  Bruxismo" (enviada) entrando no "assim".
        "kind": "image",
        "start": 0.0,
        "enter": "cut",  # o vídeo já abre no motion, sem mostrar a doutora antes
        "end": 5.10,  # sai em círculo por cima da cena seguinte (corte em 4,77s)
        "exit_wipe": 0.35,
        "label": "BRUXISMO",
        "label_y": 470, "top_y": 600, "image_y": 1200, "bottom_y": 1660,
        "line": [(0.00, "Sabia"), (0.50, "que"), (0.60, "seus"), (0.70, "*dentes"),
                 (1.10, "podem"), (1.30, "estar")],
        "big": (1.70, "ficando assim"),
        "image": "assets/bruxismo_efeitos.jpg",
        "image_at": 2.05,
        "line2": [(2.40, "enquanto"), (2.70, "você"), (3.10, "*dorme,"), (3.60, "você")],
        "big2": (3.80, "nem percebe?"),
    },
    {
        # "Acordar com dor de cabeça, sentir o rosto cansado, sentir sensibilidade
        #  ao tomar sorvete são os sinais que merecem atenção."
        "kind": "checklist",
        "start": 12.55,
        "end": 20.95,
        "title": [(12.60, "Sinais"), (12.60, "de"), (12.60, "*alerta")],
        "items": [
            [(12.70, "Acordar"), (13.00, "com"), (13.20, "*dor"), (13.40, "*de"), (13.60, "*cabeça")],
            [(14.30, "Rosto"), (15.00, "*cansado")],
            [(15.90, "*Sensibilidade"), (17.50, "ao"), (17.80, "*sorvete")],
        ],
        "marks": ["check", "check", "check"],
    },
    {
        # "Com o tempo, o bruxismo pode deixar os dentes mais curtos, causar
        #  rachaduras e até quebrar a restauração."
        "kind": "signals",
        "start": 20.95,
        "end": 27.50,  # sai em círculo por cima da cena seguinte (corte em 27,17s)
        "exit_wipe": 0.35,
        "switch": 24.15,
        "phase1": {
            "label": "COM O TEMPO",
            "icon": "tooth",
            "line": [(21.70, "*bruxismo"), (22.30, "deixa"), (22.60, "os"), (22.80, "dentes")],
            "big": (23.10, "mais curtos"),
        },
        "phase2": {
            "label": "E PODE",
            "icon": "tooth",
            "spot": 24.60,  # a lesão aparece em "rachaduras"
            "line": [(24.20, "causar"), (24.60, "*rachaduras")],
            "line2": [(25.80, "e"), (25.90, "até"), (26.00, "*quebrar"), (26.40, "a")],
            "big": (26.60, "restauração."),
        },
    },
    {
        # "Se você é uma pessoa ansiosa ou tem uma rotina estressante,
        #  vale observar se tem esse hábito."
        "kind": "checklist",
        "start": 37.95,
        "end": 42.85,
        "title": [(38.10, "Fique"), (38.20, "*atento"), (38.30, "se")],
        "items": [
            [(38.50, "Você"), (38.55, "é"), (38.80, "*ansioso(a)")],
            [(39.70, "Tem"), (39.80, "rotina"), (40.30, "*estressante")],
        ],
        "marks": ["check", "check"],
    },
]

CAMERA = {
    "cuts": [4.77, 9.40, 27.17, 33.00],
    "punch_ins": [(2.40, 1.10), (30.70, 1.12), (44.30, 1.12), (48.90, 1.0)],
    "drift": 0.03,
    "cut_zoom": 0.05,
    "cut_blur": 0,  # sem filtro
    "anchor": [(0.0, (0.45, 0.35)), (4.77, (0.50, 0.35)), (9.40, (0.50, 0.30)),
               (27.17, (0.50, 0.30)), (33.00, (0.45, 0.35))],
}

OUTPUT_SIZE = (1080, 1920)
