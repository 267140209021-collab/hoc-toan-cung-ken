"""Phiên âm file giọng thu, lấy mốc thời gian từng từ (chạy trên GitHub Actions).

Cắt file thành từng đoạn ~20 giây tại chỗ lặng nhất rồi phiên âm từng đoạn: Whisper
hay "bịa chữ" (kiểu "hãy subscribe cho kênh...") khi phiên âm một mạch file dài.
"""
import json, os, re, sys, wave
import numpy as np
from faster_whisper import WhisperModel

SR = 16000
RAC = re.compile(r"subscribe|đăng ký kênh|ghiền mì gõ|like và share|cảm ơn các bạn đã theo dõi", re.I)

src, out = sys.argv[1], sys.argv[2]
with wave.open(src) as f:  # wav 16 kHz mono 16-bit
    pcm = f.readframes(f.getnframes())
audio = np.frombuffer(pcm, np.int16).astype(np.float32) / 32768
audio = audio / (np.abs(audio).max() + 1e-9) * 0.9


def diem_cat(x, dai=20.0, lech=4.0):
    """Các điểm cắt (giây) gần mỗi 'dai' giây, chọn chỗ âm lượng nhỏ nhất trong ±lech giây."""
    khung = int(0.05 * SR)
    rms = np.sqrt(np.convolve(x ** 2, np.ones(khung) / khung, mode="same"))
    tong = len(x) / SR
    cat, t = [0.0], dai
    while t < tong - 6:
        a, b = int((t - lech) * SR), int(min(t + lech, tong) * SR)
        i = a + int(np.argmin(rms[a:b]))
        cat.append(i / SR)
        t = i / SR + dai
    cat.append(tong)
    return cat


# Gợi ý từ vựng: lấy từ loi.txt cạnh file giọng nếu có (giúp nghe đúng thuật ngữ)
loi = os.path.join(os.path.dirname(src), "loi.txt")
goi_y = "Toán học, tích phân, đạo hàm, hình trụ, hình nón, mặt cầu, căn, bình phương, pi."
if os.path.exists(loi):
    # Chỉ đưa DANH SÁCH TỪ (không đưa nguyên câu): đưa nguyên đoạn đầu lời thu làm Whisper
    # tưởng đoạn đó "đã nói rồi" và bỏ qua cả mấy câu khi nghe.
    tu = re.findall(r"[^\W\d_]+", open(loi, encoding="utf-8").read().lower())
    tu_rieng = list(dict.fromkeys(w for w in tu if len(w) > 1))
    goi_y = "Từ vựng: " + ", ".join(tu_rieng)[:380]

ket_qua = {}
for ten in os.environ.get("MO_HINH", "large-v3").split(","):
    model = WhisperModel(ten, device="cpu", compute_type="int8")
    res = []
    print("=====", ten, flush=True)
    cat = diem_cat(audio)
    for a, b in zip(cat[:-1], cat[1:]):
        doan = audio[int(a * SR):int(b * SR)]
        def nghe(prompt):
            segs, _ = model.transcribe(
                doan, language="vi", word_timestamps=True, beam_size=5,
                vad_filter=True, vad_parameters={"min_silence_duration_ms": 250},
                condition_on_previous_text=False, initial_prompt=prompt)
            return list(segs)
        segs = nghe(goi_y)
        # Soát sót chữ: tiếng Việt đọc ~3–4 từ/giây; đoạn có tiếng mà ra quá ít từ thì nghe lại không gợi ý
        so_tu = sum(len(s.words or []) for s in segs)
        co_tieng = float((np.abs(doan) > 0.04).mean()) * len(doan) / SR
        if co_tieng > 3 and so_tu < 1.2 * co_tieng:
            lai = nghe(None)
            if sum(len(s.words or []) for s in lai) > so_tu:
                print(f"  (đoạn {a:.0f}-{b:.0f}s nghe lại vì sót chữ: {so_tu} từ / {co_tieng:.0f}s có tiếng)", flush=True)
                segs = lai
        for s in segs:
            if RAC.search(s.text) or not s.words:
                print(f"  (bỏ đoạn bịa: {s.text.strip()})", flush=True)
                continue
            res.append({"start": s.start + a, "end": s.end + a, "text": s.text.strip(),
                        "words": [{"w": w.word, "s": w.start + a, "e": w.end + a} for w in s.words]})
            print(f"[{s.start + a:6.2f}-{s.end + a:6.2f}] {s.text.strip()}", flush=True)
    ket_qua[ten] = res
json.dump(ket_qua, open(out, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
