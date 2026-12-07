"""Tách file giọng thành từng cụm lời (giữa các chỗ ngừng). Dùng cho công cụ cắt giọng thô:
nghe riêng từng cụm thì Whisper không gộp/bỏ những lần đọc lặp lại.

    python tools/cum_loi.py <giọng 16 kHz .wav> <thư mục ra> [số phần tối đa]
→ ghi <thư mục ra>/phan_<k>.json (danh sách [đầu, cuối] giây) để nhiều máy nghe song song.
"""
import json
import sys
import wave
from pathlib import Path

import numpy as np

SR = 16000


def diem_cum(x, nghi=0.25, dai_max=8.0):
    """Tách theo từng CỤM LỜI (giữa các chỗ ngừng ≥ nghi giây). Nghe từng cụm riêng thì Whisper
    không gộp/bỏ những lần đọc lặp lại — cần cho việc dò đọc sai rồi đọc lại."""
    k = int(0.02 * SR)
    m = len(x) // k
    e = 10 * np.log10(np.mean(x[:m * k].reshape(m, k) ** 2, axis=1) + 1e-10)
    nen, noi = np.percentile(e, 10), np.percentile(e, 90)
    lang = e < nen + max(6.0, 0.25 * (noi - nen))
    cum, i = [], 0
    while i < m:
        while i < m and lang[i]:
            i += 1
        if i >= m:
            break
        j, dem = i, 0
        while j < m:
            dem = dem + 1 if lang[j] else 0
            if dem * 0.02 >= nghi:
                break
            j += 1
        cum.append([i * k / SR, (j - dem + 1) * k / SR])
        i = j
    # gộp mảnh quá ngắn (< 0,5 s) vào mảnh sát bên; tách mảnh quá dài tại chỗ lặng nhất
    gop = []
    for a, b in cum:
        if gop and (b - a < 0.5 or gop[-1][1] - gop[-1][0] < 0.5) and a - gop[-1][1] < 0.8:
            gop[-1][1] = b
        else:
            gop.append([a, b])
    ra = []
    for a, b in gop:
        while b - a > dai_max:
            i0, i1 = int((a + dai_max / 2) / 0.02), int((a + dai_max) / 0.02)
            c = (i0 + int(np.argmin(e[i0:i1]))) * 0.02
            ra.append((a, c)); a = c
        ra.append((a, b))
    tong = len(x) / SR
    return [(max(0.0, a - 0.15), min(tong, b + 0.2)) for a, b in ra]



def chia_phan(cum, so_phan):
    """Chia các cụm thành so_phan nhóm có tổng thời lượng gần bằng nhau (giữ thứ tự)."""
    tong = sum(b - a for a, b in cum)
    muc = tong / so_phan
    nhom, cur, dem = [], [], 0.0
    for c in cum:
        cur.append(c); dem += c[1] - c[0]
        if dem >= muc and len(nhom) < so_phan - 1:
            nhom.append(cur); cur, dem = [], 0.0
    if cur:
        nhom.append(cur)
    return nhom


if __name__ == "__main__":
    src, ra = sys.argv[1], Path(sys.argv[2])
    toi_da = int(sys.argv[3]) if len(sys.argv) > 3 else 8
    with wave.open(src) as f:
        x = np.frombuffer(f.readframes(f.getnframes()), np.int16).astype(np.float32) / 32768
    cum = diem_cum(x)
    so_phan = max(1, min(toi_da, round(len(cum) / 7)))   # ~7 cụm mỗi máy
    ra.mkdir(parents=True, exist_ok=True)
    nhom = chia_phan(cum, so_phan)
    for k, g in enumerate(nhom):
        (ra / f"phan_{k}.json").write_text(json.dumps(g), encoding="utf-8")
    print(f"{len(cum)} cụm lời → {len(nhom)} phần")
