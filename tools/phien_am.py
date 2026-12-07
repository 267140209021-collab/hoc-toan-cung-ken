"""Phiên âm file giọng thu, lấy mốc thời gian từng từ (chạy trên GitHub Actions).

Cắt file thành từng đoạn ~20 giây tại chỗ lặng nhất rồi phiên âm từng đoạn: Whisper
hay "bịa chữ" (kiểu "hãy subscribe cho kênh...") khi phiên âm một mạch file dài.
"""
import json, os, re, sys, wave
import numpy as np
from faster_whisper import WhisperModel
from cum_loi import diem_cum  # noqa: E402

SR = 16000
RAC = re.compile(r"subscribe|đăng ký kênh|ghiền mì gõ|like và share|cảm ơn các bạn đã (theo dõi|xem|lắng nghe)|hẹn gặp lại các bạn", re.I)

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
    model = WhisperModel(ten, device="cpu", compute_type="int8", cpu_threads=os.cpu_count() or 4)
    res = []
    print("=====", ten, flush=True)
    cat = diem_cat(audio)

    def nghe(doan, prompt):
        segs, _ = model.transcribe(
            doan, language="vi", word_timestamps=True, beam_size=5,
            vad_filter=True, vad_parameters={"min_silence_duration_ms": 250},
            condition_on_previous_text=False, initial_prompt=prompt)
        return list(segs)

    def danh_gia(segs):
        """(số từ thật, có đoạn bịa không)"""
        bia = any(RAC.search(x.text) for x in segs)
        return sum(len(x.words or []) for x in segs if not RAC.search(x.text)), bia

    def phien(doan, a, sau=0):
        """Phiên âm một đoạn; nếu bịa chữ hoặc sót chữ thì nghe lại không gợi ý, rồi chia nhỏ ra nghe."""
        segs = nghe(doan, goi_y)
        so_tu, bia = danh_gia(segs)
        co_tieng = float((np.abs(doan) > 0.04).mean()) * len(doan) / SR
        kem = lambda n, b_: b_ or (co_tieng > 3 and n < 1.2 * co_tieng)
        if kem(so_tu, bia):
            lai = nghe(doan, None)
            n2, b2 = danh_gia(lai)
            if n2 > so_tu or (bia and not b2):
                print(f"  (đoạn {a:.0f}s nghe lại không gợi ý: {so_tu} → {n2} từ)", flush=True)
                segs, so_tu, bia = lai, n2, b2
        if kem(so_tu, bia) and sau < 2 and len(doan) > 8 * SR:
            # chia đôi tại chỗ lặng nhất ở giữa rồi nghe từng nửa
            giua = len(doan) // 2
            khung = int(0.05 * SR)
            rms = np.sqrt(np.convolve(doan ** 2, np.ones(khung) / khung, mode="same"))
            lo, hi = giua - int(2.5 * SR), giua + int(2.5 * SR)
            m = lo + int(np.argmin(rms[lo:hi]))
            trai = phien(doan[:m], a, sau + 1)
            phai = phien(doan[m:], a + m / SR, sau + 1)
            n3 = sum(len(x["words"]) for x in trai + phai)
            if n3 > so_tu:
                print(f"  (đoạn {a:.0f}s chia nhỏ nghe lại: {so_tu} → {n3} từ)", flush=True)
                return trai + phai
        ra = []
        for x in segs:
            if RAC.search(x.text) or not x.words or len(x.words) > 7 * len(doan) / SR + 2:
                print(f"  (bỏ đoạn bịa: {x.text.strip()})", flush=True)
                continue
            ra.append({"start": x.start + a, "end": x.end + a, "text": x.text.strip(),
                       "words": [{"w": w.word, "s": w.start + a, "e": w.end + a} for w in x.words]})
        return ra

    if os.environ.get("DOAN_JSON"):        # chỉ nghe các cụm được giao (chạy song song nhiều máy)
        cap = [tuple(c) for c in json.load(open(os.environ["DOAN_JSON"]))]
    elif os.environ.get("THEO_CUM") == "1":
        cap = diem_cum(audio)
    else:
        cap = list(zip(cat[:-1], cat[1:]))
    for a, b in cap:
        for x in phien(audio[int(a * SR):int(b * SR)], a):
            res.append(x)
            print(f"[{x['start']:6.2f}-{x['end']:6.2f}] {x['text']}", flush=True)
    ket_qua[ten] = res
json.dump(ket_qua, open(out, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
