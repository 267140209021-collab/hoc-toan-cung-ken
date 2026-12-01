"""Tạo bộ hiệu ứng âm thanh của kênh bằng code (không dùng âm thanh của ai, không lo bản quyền).

Chạy:  python tools/tao_am_thanh.py   -> ghi các file .wav vào tools/am/
Mọi âm đều nhỏ (đỉnh khoảng -12 dBFS) để sau này nằm dưới giọng đọc.
"""
import wave
from pathlib import Path

import numpy as np

SR = 48000
RA = Path(__file__).resolve().parent / "am"
rng = np.random.default_rng(2026)


def t(giay):
    return np.arange(int(SR * giay)) / SR


def bao(x, tan_dan, len_nhanh=0.004):
    """Bao biên độ: lên rất nhanh, tắt dần theo hàm mũ."""
    tt = np.arange(len(x)) / SR
    env = np.exp(-tt / tan_dan) * np.clip(tt / len_nhanh, 0, 1)
    return x * env


def loc_thong_thap(x, a):
    y = np.empty_like(x)
    acc = 0.0
    for i, v in enumerate(x):
        acc += a * (v - acc)
        y[i] = acc
    return y


def ghi(ten, x, dinh_db=-12.0):
    x = x / (np.max(np.abs(x)) + 1e-9) * 10 ** (dinh_db / 20)
    fade = min(len(x), int(0.01 * SR))
    x[-fade:] *= np.linspace(1, 0, fade)
    d = (np.clip(x, -1, 1) * 32767).astype(np.int16)
    with wave.open(str(RA / f"{ten}.wav"), "wb") as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes(d.tobytes())


def pop():                       # chữ hiện ra: "póc" nhẹ
    tt = t(0.12)
    f = 520 + 900 * np.exp(-tt / 0.02)
    return bao(np.sin(2 * np.pi * np.cumsum(f) / SR), 0.03)


def tick():                      # đếm ngược
    tt = t(0.06)
    return bao(np.sin(2 * np.pi * 1900 * tt) + 0.3 * rng.standard_normal(len(tt)), 0.008)


def cach():                      # cửa mở: tiếng chốt + "thụp" trầm
    tt = t(0.35)
    chot = bao(rng.standard_normal(len(tt)), 0.006)
    tram = bao(np.sin(2 * np.pi * (140 * np.exp(-tt / 0.15)) * tt), 0.08)
    return 0.6 * chot + tram


def vut():                       # chuyển cảnh: tiếng gió lướt
    tt = t(0.55)
    n = rng.standard_normal(len(tt))
    a = 0.03 + 0.25 * np.sin(np.pi * tt / tt[-1]) ** 2
    y = np.empty_like(n)
    acc = 0.0
    for i, v in enumerate(n):
        acc += a[i] * (v - acc)
        y[i] = acc
    return y * np.sin(np.pi * tt / tt[-1]) ** 1.5


def ding():                      # kết quả đúng: chuông nhỏ
    tt = t(1.6)
    x = sum(b * np.sin(2 * np.pi * f * tt) * np.exp(-tt / d)
            for f, b, d in [(1046.5, 1.0, 0.6), (2093, 0.45, 0.35), (3136, 0.25, 0.2), (1568, 0.3, 0.45)])
    return bao(x, 10.0, 0.002)


def bup():                       # loại bỏ / làm mờ: "bụp" trầm
    tt = t(0.25)
    return bao(np.sin(2 * np.pi * (180 * np.exp(-tt / 0.05) + 60) * tt), 0.07)


def sot():                       # thư rơi: tiếng giấy sột soạt kéo dài ~3 s
    tt = t(3.2)
    y = np.zeros(len(tt))
    for k in range(60):
        bd = int(rng.uniform(0, 2.9) * SR)
        dai = int(rng.uniform(0.03, 0.09) * SR)
        y[bd:bd + dai] += bao(rng.standard_normal(dai), rng.uniform(0.01, 0.03)) * rng.uniform(0.3, 1)
    y = y - loc_thong_thap(y, 0.15)          # bỏ bớt âm trầm cho giống giấy
    return y * np.clip(tt / 0.2, 0, 1)


def cao_trao():                  # dấu "?" cuối: âm dâng lên
    tt = t(1.4)
    f = 220 * 2 ** (tt / tt[-1] * 1.5)
    x = np.sin(2 * np.pi * np.cumsum(f) / SR) + 0.5 * np.sin(4 * np.pi * np.cumsum(f) / SR)
    return x * (tt / tt[-1]) ** 2


def lach_cach():                 # 98 cửa mở liên tục
    tt = t(5.0)
    y = np.zeros(len(tt))
    for k in range(98):
        bd = int((k / 98) * 4.8 * SR)
        dai = int(0.05 * SR)
        y[bd:bd + dai] += bao(np.sin(2 * np.pi * rng.uniform(900, 1400) * t(0.05)), 0.01)
    return y


if __name__ == "__main__":
    RA.mkdir(exist_ok=True)
    for ten, ham, db in [("pop", pop, -16), ("tick", tick, -15), ("cach", cach, -12), ("vut", vut, -18),
                         ("ding", ding, -13), ("bup", bup, -14), ("sot", sot, -19),
                         ("cao_trao", cao_trao, -18), ("lach_cach", lach_cach, -18)]:
        ghi(ten, ham(), db)
        print("đã tạo", ten)
