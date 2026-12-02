"""Phiên âm file giọng thu, lấy mốc thời gian từng từ (chạy trên GitHub Actions)."""
import json, sys, wave
import numpy as np
from faster_whisper import WhisperModel

src, out = sys.argv[1], sys.argv[2]
model = WhisperModel("large-v3", device="cpu", compute_type="int8")
with wave.open(src) as f:  # wav 16 kHz mono 16-bit
    pcm = f.readframes(f.getnframes())
audio = np.frombuffer(pcm, np.int16).astype(np.float32) / 32768
segs, info = model.transcribe(audio, language="vi", word_timestamps=True, beam_size=5,
                              vad_filter=False)
res = []
for s in segs:
    res.append({"start": s.start, "end": s.end, "text": s.text.strip(),
                "words": [{"w": w.word, "s": w.start, "e": w.end} for w in s.words]})
    print(f"[{s.start:6.2f}-{s.end:6.2f}] {s.text.strip()}", flush=True)
json.dump(res, open(out, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
