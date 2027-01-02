"""Roteiro do vídeo "Aura - Dor de dente ADS" (20s).

Transcrito com Whisper e revisado ("dor de dente", "o quanto é
agoniante", "em um só lugar", "clique no link"). Legenda Outfit Bold sobre
o jaleco escuro e dois motions entre os escurecimentos que já vieram no
vídeo (7,3s, 12,0s e 16,9s): a checklist "Aqui na Aura" e o "compromisso de
indicar apenas o tratamento que você precisa". Os motions terminam
dissolvendo no escuro. Sem música e sem filtro.
"""

DYN_ROLE_SIZES = {"n": 62, "s": 52, "b": 116}
DYN_CENTER_Y = 1330
DYN_MAX_HOLD = 1.3

DYNAMIC_CHUNKS = [
    [('n', 'c', [(0.0, 'Só'), (0.32, 'quem'), (0.54, 'já'), (0.7, 'teve')])],
    [('b', 'c', [(0.94, 'dor'), (1.22, 'de'), (1.36, 'dente')])],
    [('n', 'c', [(1.72, 'sabe'), (1.94, 'o')])],
    [('s', 'l', [(2.06, 'quanto')]), ('b', 'l', [(2.36, 'é')])],
    [('b', 'c', [(2.72, 'agoniante.')])],
    [('n', 'c', [(3.58, 'E'), (3.7, 'se'), (3.78, 'você')])],
    [('n', 'c', [(4.08, 'está'), (4.3, 'sentindo')])],
    [('s', 'l', [(4.64, 'uma')]), ('b', 'l', [(4.84, 'dor,')])],
    [('s', 'l', [(5.22, 'nesse')]), ('b', 'l', [(5.44, 'momento,')])],
    [('n', 'c', [(6.08, 'não'), (6.28, 'precisa')])],
    [('s', 'l', [(6.6, 'mais')]), ('b', 'l', [(6.9, 'sofrer.')])],
    [('n', 'c', [(7.52, 'Aqui'), (7.8, 'na')])],
    [('b', 'c', [(8.02, 'Aura')])],
    [('n', 'c', [(8.26, 'você'), (8.56, 'encontra')])],
    [('n', 'c', [(8.88, 'diferentes')])],
    [('b', 'c', [(9.56, 'especialidades')])],
    [('s', 'l', [(10.3, 'e')]), ('b', 'l', [(10.46, 'tecnologias')])],
    [('n', 'c', [(11.14, 'em'), (11.36, 'um só')])],
    [('b', 'c', [(11.54, 'lugar.')])],
    [('n', 'c', [(12.26, 'A'), (12.36, 'nossa')])],
    [('b', 'c', [(12.58, 'equipe')])],
    [('n', 'c', [(13.02, 'tem'), (13.26, 'o')])],
    [('b', 'c', [(13.38, 'compromisso')])],
    [('n', 'c', [(13.94, 'de'), (14.12, 'indicar')])],
    [('b', 'c', [(14.46, 'apenas')])],
    [('s', 'l', [(15.0, 'o')]), ('b', 'l', [(15.2, 'tratamento')])],
    [('n', 'c', [(15.48, 'que'), (15.72, 'você')])],
    [('b', 'c', [(16.04, 'precisa.')])],
    [('n', 'c', [(16.94, 'Estamos'), (17.24, 'aqui')])],
    [('s', 'l', [(17.46, 'na')]), ('b', 'l', [(17.58, 'Zona'), (17.76, 'Norte,')])],
    [('n', 'c', [(18.28, 'clique'), (18.4, 'no')])],
    [('b', 'c', [(18.62, 'link')])],
    [('n', 'c', [(18.86, 'e'), (19.12, 'converse')])],
    [('n', 'c', [(19.4, 'com'), (19.56, 'a'), (19.72, 'nossa')])],
    [('b', 'c', [(19.72, 'equipe.')])],
]

MOTIONS = [
    {
        # "Aqui na Aura você encontra diferentes especialidades e tecnologias
        #  em um só lugar."
        "kind": "checklist",
        "start": 7.55,
        "end": 11.95,  # dissolve no escurecimento que já vem no vídeo (~12,0s)
        "title": [(7.55, "Aqui"), (7.80, "na"), (8.02, "*Aura")],
        "items": [
            [(8.88, "Diferentes"), (9.56, "*especialidades")],
            [(10.46, "*Tecnologias")],
            [(11.14, "Tudo"), (11.36, "em"), (11.50, "*um só lugar")],
        ],
        "marks": ["check", "check", "check"],
    },
    {
        # "A nossa equipe tem o compromisso de indicar apenas o tratamento que
        #  você precisa."
        "kind": "signals",
        "start": 12.20,
        "end": 16.80,  # dissolve no escurecimento (~16,85s)
        "switch": 14.95,
        "phase1": {
            "label": "NOSSO COMPROMISSO",
            "icon": "tooth",
            "line": [(13.38, "*compromisso"), (13.94, "de")],
            "big": (14.12, "indicar"),
        },
        "phase2": {
            "label": "APENAS O TRATAMENTO",
            "icon": "tooth",
            "badge": ("check", 16.04),
            "line": [(15.48, "que"), (15.72, "você")],
            "big": (16.04, "precisa."),
        },
    },
]

CAMERA = {
    "cuts": [7.33, 12.00, 16.85],
    "punch_ins": [(2.72, 1.10), (5.44, 1.0), (6.60, 1.10), (18.28, 1.10)],
    "drift": 0.03,
    "cut_zoom": 0.05,
    "cut_blur": 0,  # sem filtro
    "anchor": [(0.0, (0.45, 0.30)), (12.00, (0.50, 0.30)), (16.85, (0.35, 0.40))],
}

OUTPUT_SIZE = (1080, 1920)
