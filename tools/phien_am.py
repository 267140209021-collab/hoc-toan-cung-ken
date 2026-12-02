"""Phiên âm file giọng thu, lấy mốc thời gian từng từ (chạy trên GitHub Actions)."""
import json, os, sys, wave
import numpy as np
from faster_whisper import WhisperModel

src, out = sys.argv[1], sys.argv[2]
with wave.open(src) as f:  # wav 16 kHz mono 16-bit
    pcm = f.readframes(f.getnframes())
audio = np.frombuffer(pcm, np.int16).astype(np.float32) / 32768
audio = audio / (np.abs(audio).max() + 1e-9) * 0.9

ket_qua = {}
for ten in os.environ.get("MO_HINH", "large-v3").split(","):
    model = WhisperModel(ten, device="cpu", compute_type="int8")
    segs, info = model.transcribe(
        audio, language="vi", word_timestamps=True, beam_size=5,
        vad_filter=True, vad_parameters={"min_silence_duration_ms": 250},
        condition_on_previous_text=False, temperature=0.0,
        initial_prompt="Logarit, cơ số, lũy thừa, gấp tờ giấy, Mặt Trăng, xác suất.")
    res = []
    print("=====", ten, flush=True)
    for s in segs:
        res.append({"start": s.start, "end": s.end, "text": s.text.strip(),
                    "words": [{"w": w.word, "s": w.start, "e": w.end} for w in s.words]})
        print(f"[{s.start:6.2f}-{s.end:6.2f}] {s.text.strip()}", flush=True)
    ket_qua[ten] = res
json.dump(ket_qua, open(out, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
