"""Roteiro do vídeo "Aura - Dor de dente" (52s): conversa paciente x dentista.

Transcrito com Whisper e revisado à mão ("remedinho", "nada passa", "no
início", "Fica economizando", "sentiu dor de dente"). Legenda Outfit Bold
abaixo dos rostos e dois motions: "remédio mascara / com o tempo piora"
(dente com a mancha crescendo) e a lista final "sentiu dor de dente?".
Sem música e sem filtro; transições só com um leve zoom nos cortes. O .mov
(1440x2560, SDR) vira 1216x2160 com 1,8s de quadro congelado no fim para a
lista final respirar.
"""

DYN_ROLE_SIZES = {"n": 62, "s": 52, "b": 116}
DYN_CENTER_Y = 1300
DYN_MAX_HOLD = 1.3

DYNAMIC_CHUNKS = [
    [('n', 'c', [(0.0, 'Ai,'), (0.7, 'doutora,')])],
    [('n', 'c', [(1.06, 'eu'), (1.14, 'tô'), (1.22, 'com')])],
    [('s', 'l', [(1.4, 'muita')]), ('b', 'l', [(1.8, 'dor,')])],
    [('n', 'c', [(2.26, 'eu'), (2.34, 'não'), (2.4, 'consegui')])],
    [('s', 'l', [(2.8, 'nem')]), ('b', 'l', [(3.02, 'dormir')])],
    [('s', 'l', [(3.4, 'essa')]), ('b', 'l', [(3.76, 'noite.')])],
    [('n', 'c', [(4.58, 'Mas'), (4.7, 'me'), (4.86, 'conta,')])],
    [('n', 'c', [(5.22, 'quanto'), (5.38, 'tempo')])],
    [('s', 'l', [(5.66, 'esse')]), ('b', 'l', [(5.86, 'dente')])],
    [('s', 'l', [(6.04, 'tá')]), ('b', 'l', [(6.2, 'doendo?')])],
    [('n', 'c', [(6.72, 'Ah,'), (6.94, 'já'), (7.08, 'tem')])],
    [('s', 'l', [(7.26, 'alguns')]), ('b', 'l', [(7.56, 'meses,')])],
    [('n', 'c', [(8.28, 'mas'), (8.4, 'eu'), (8.56, 'tomava')])],
    [('s', 'l', [(8.9, 'um')]), ('b', 'l', [(9.0, 'remedinho')])],
    [('s', 'l', [(9.62, 'e')]), ('b', 'l', [(9.94, 'passava.')])],
    [('n', 'c', [(10.84, 'Mas'), (10.96, 'por'), (11.16, 'que')])],
    [('s', 'l', [(11.32, 'você')]), ('b', 'l', [(11.54, 'esperou')])],
    [('s', 'l', [(11.82, 'esse'), (11.96, 'tempo')]), ('b', 'l', [(12.14, 'todo')])],
    [('s', 'l', [(12.4, 'e'), (12.54, 'não')]), ('b', 'l', [(12.64, 'procurou?')])],
    [('n', 'c', [(13.44, 'Ah,'), (13.72, 'é'), (13.78, 'porque')])],
    [('n', 'c', [(14.0, 'eu'), (14.18, 'tomava')])],
    [('s', 'l', [(14.58, 'um')]), ('b', 'l', [(14.7, 'remédio')])],
    [('s', 'l', [(15.26, 'e')]), ('b', 'l', [(15.32, 'melhorava,')])],
    [('n', 'c', [(16.1, 'mas'), (16.32, 'dessa'), (16.54, 'vez')])],
    [('s', 'l', [(16.92, 'nada')]), ('b', 'l', [(17.36, 'passa.')])],
    [('n', 'c', [(18.1, 'Então,'), (18.3, 'quando')])],
    [('n', 'c', [(18.4, 'você'), (18.6, 'toma')])],
    [('n', 'c', [(18.72, 'um'), (18.84, 'remédio,')])],
    [('s', 'l', [(19.28, 'você')]), ('b', 'l', [(19.48, 'mascara')])],
    [('s', 'l', [(20.22, 'o')]), ('b', 'l', [(20.3, 'problema,')])],
    [('n', 'c', [(21.0, 'você'), (21.2, 'não')])],
    [('b', 'c', [(21.32, 'resolve'), (21.86, 'ele.')])],
    [('n', 'c', [(22.38, 'E'), (22.46, 'com'), (22.6, 'o')])],
    [('s', 'l', [(22.68, 'passar'), (22.9, 'do')]), ('b', 'l', [(23.12, 'tempo,')])],
    [('s', 'l', [(23.62, 'ele')]), ('b', 'l', [(23.82, 'piora.')])],
    [('s', 'l', [(24.86, 'mas'), (24.94, 'tinha')]), ('b', 'l', [(25.14, 'meses')])],
    [('n', 'c', [(25.68, 'que'), (25.88, 'eu'), (25.96, 'não')])],
    [('s', 'l', [(26.04, 'sentia')]), ('b', 'l', [(26.38, 'nada.')])],
    [('n', 'c', [(27.2, 'E'), (27.28, 'agora,')])],
    [('n', 'c', [(27.74, 'será'), (27.88, 'que'), (28.02, 'eu'), (28.1, 'vou')])],
    [('s', 'l', [(28.18, 'precisar')]), ('b', 'l', [(28.62, 'arrancar')])],
    [('s', 'l', [(28.88, 'esse')]), ('b', 'l', [(29.12, 'dente?')])],
    [('b', 'c', [(29.4, 'Calma,')])],
    [('s', 'l', [(30.24, 'vamos')]), ('b', 'l', [(30.24, 'avaliar')])],
    [('s', 'l', [(30.62, 'o'), (30.74, 'seu')]), ('b', 'l', [(30.82, 'caso')])],
    [('b', 'c', [(31.2, 'primeiro.')])],
    [('n', 'c', [(31.92, 'Se'), (32.0, 'você')])],
    [('n', 'c', [(32.26, 'tivesse'), (32.5, 'vindo')])],
    [('s', 'l', [(32.86, 'no')]), ('b', 'l', [(33.04, 'início,')])],
    [('n', 'c', [(33.88, 'provavelmente')])],
    [('s', 'l', [(34.48, 'uma')]), ('b', 'l', [(34.64, 'restauração')])],
    [('n', 'c', [(35.32, 'seria'), (35.52, 'o')])],
    [('b', 'c', [(35.64, 'suficiente.')])],
    [('n', 'c', [(36.74, 'Mas'), (36.92, 'agora,')])],
    [('n', 'c', [(37.34, 'pode'), (37.48, 'ser'), (37.68, 'que')])],
    [('n', 'c', [(37.8, 'a'), (37.82, 'gente'), (37.94, 'precise')])],
    [('n', 'c', [(38.3, 'de'), (38.48, 'algo'), (38.68, 'mais')])],
    [('b', 'c', [(38.94, 'complexo.')])],
    [('n', 'c', [(39.64, 'É,'), (39.94, 'a'), (40.02, 'gente')])],
    [('n', 'c', [(40.18, 'sempre'), (40.46, 'acha'), (40.74, 'que')])],
    [('n', 'c', [(40.9, 'não'), (41.04, 'vai'), (41.16, 'dar')])],
    [('s', 'l', [(41.36, 'em')]), ('b', 'l', [(41.46, 'nada.')])],
    [('s', 'l', [(41.96, 'Fica')]), ('b', 'l', [(42.02, 'economizando,')])],
    [('n', 'c', [(43.06, 'mas'), (43.2, 'agora')])],
    [('n', 'c', [(43.48, 'acaba'), (43.8, 'que')])],
    [('n', 'c', [(43.98, 'eu'), (44.06, 'vou'), (44.14, 'ter'), (44.26, 'que')])],
    [('s', 'l', [(44.34, 'gastar')]), ('b', 'l', [(44.78, 'mais.')])],
    [('n', 'c', [(45.1, 'Por'), (45.2, 'isso'), (45.38, 'que')])],
    [('n', 'c', [(45.5, 'eu'), (45.58, 'sempre'), (45.78, 'falo,')])],
    [('n', 'c', [(46.34, 'sentiu'), (46.68, 'dor')])],
    [('s', 'l', [(46.8, 'de')]), ('b', 'l', [(46.92, 'dente,')])],
    [('n', 'c', [(47.34, 'procure'), (47.56, 'um')])],
    [('b', 'c', [(47.76, 'dentista.')])],
    [('n', 'c', [(48.44, 'Não'), (48.52, 'espere')])],
    [('n', 'c', [(48.96, 'ao'), (49.08, 'ponto'), (49.3, 'de')])],
    [('s', 'l', [(49.48, 'não'), (49.6, 'conseguir')]), ('b', 'l', [(50.0, 'dormir')])],
    [('n', 'c', [(50.3, 'para'), (50.56, 'procurar')])],
    [('s', 'l', [(50.94, 'o')]), ('b', 'l', [(51.0, 'atendimento.')])],
]

MOTIONS = [
    {
        # "Quando você toma um remédio, você mascara o problema, você não
        #  resolve ele. E com o passar do tempo, ele piora."
        "kind": "signals",
        "start": 18.10,
        "end": 24.70,  # sai em círculo por cima da cena seguinte (corte em 24,37s)
        "exit_wipe": 0.35,
        "switch": 22.35,
        "phase1": {
            "label": "O REMÉDIO",
            "icon": "drop",
            "line": [(18.60, "Você"), (19.30, "*mascara")],
            "big": (20.20, "o problema"),
        },
        "phase2": {
            "label": "COM O TEMPO",
            "icon": "tooth",
            "spot": 23.10,  # a cárie aparece em "piora"
            "line": [(22.40, "ele")],
            "big": (23.75, "piora."),
        },
    },
    {
        # "Por isso que eu sempre falo, sentiu dor de dente, procure um dentista.
        #  Não espere ao ponto de não conseguir dormir para procurar o atendimento."
        "kind": "checklist",
        "start": 46.20,
        "end": 53.50,
        "title": [(46.30, "Sentiu"), (46.70, "*dor"), (46.80, "*de"), (46.90, "*dente?")],
        "items": [
            [(47.30, "Procure"), (47.60, "um"), (47.80, "*dentista")],
            [(48.40, "Não"), (48.50, "espere"), (49.60, "*perder"), (49.90, "*o"), (50.00, "*sono")],
        ],
        "marks": ["check", "cross"],
    },
]

CAMERA = {
    "cuts": [4.60, 6.70, 10.87, 13.33, 18.07, 24.37, 27.13, 29.60, 39.63, 45.13],
    "punch_ins": [(1.80, 1.10), (27.70, 1.12), (36.70, 1.10), (41.90, 1.10)],
    "drift": 0.03,
    "cut_zoom": 0.05,
    "cut_blur": 0,  # sem filtro
    "anchor": [(0.0, (0.50, 0.40)), (4.60, (0.40, 0.30)), (10.87, (0.45, 0.30)),
               (13.33, (0.55, 0.35)), (18.07, (0.40, 0.30)), (24.37, (0.40, 0.30)),
               (27.13, (0.55, 0.35)), (29.60, (0.40, 0.30)), (39.63, (0.50, 0.35)),
               (45.13, (0.40, 0.30))],
}

OUTPUT_SIZE = (1080, 1920)
