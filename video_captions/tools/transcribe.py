"""Transcreve vídeos palavra a palavra (faster-whisper) e salva words.json.

Uso:
    python video_captions/tools/transcribe.py MODELO saida.json video1.mp4 [video2 ...]
"""
import json
import subprocess
import sys

import numpy as np
from faster_whisper import WhisperModel

model = WhisperModel(sys.argv[1], device="cpu", compute_type="int8")
out = {}
for f in sys.argv[3:]:
    raw = subprocess.check_output(["ffmpeg", "-v", "error", "-i", f, "-ac", "1", "-ar", "16000",
                                   "-f", "s16le", "-"])
    audio = np.frombuffer(raw, np.int16).astype(np.float32) / 32768
    segs, _ = model.transcribe(audio, language="pt", word_timestamps=True, beam_size=5)
    out[f.split("/")[-1]] = [(round(w.start, 2), round(w.end, 2), w.word.strip())
                             for s in segs for w in s.words]
json.dump(out, open(sys.argv[2], "w"), ensure_ascii=False, indent=1)
