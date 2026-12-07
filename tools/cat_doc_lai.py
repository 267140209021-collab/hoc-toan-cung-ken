"""Tự cắt những đoạn ĐỌC SAI RỒI ĐỌC LẠI trong file giọng.

Cách thu: đọc sai thì cứ dừng một nhịp rồi đọc lại từ đầu câu (hoặc từ đầu vế). Không cần cắt tay.
Nguyên tắc: với mỗi câu trong loi.txt, giữ LẦN ĐỌC CUỐI CÙNG; mọi tiếng nói nằm giữa hai câu
được giữ mà không thuộc lời thu (đọc vấp, đọc dở, "à nhầm") bị cắt bỏ.

    python tools/cat_doc_lai.py videos/<tên>

Cần có sẵn: <vdir>/giong.flac, <vdir>/giong_16k_phien_am.json (từ phien_am.py), loi.txt.
Ghi đè: giong.flac, giong_16k.wav, giong_16k_phien_am.json (thời gian đã dời theo bản cắt).
Bản gốc giữ ở giong_goc.flac. Báo cáo: dist/<tên>_cat_doc_lai.txt.
Tắt: thêm "cat_doc_lai": false vào meta.json.
"""
import json
import re
import subprocess
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
from can_cau import tach_am_tiet  # noqa: E402

SR = 48000
DEM = 0.12          # giữ thêm trước/sau mỗi câu (giây)
NGHI_THAY = 0.35    # khoảng lặng chèn vào chỗ vừa cắt
NGHI_MAX = 1.2      # khoảng lặng tự nhiên dài hơn thì rút về mức này


def doc_am_thanh(f):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", str(f), "-ac", "1", "-ar", str(SR),
                          "-f", "f32le", "-"], capture_output=True, check=True).stdout
    return np.frombuffer(raw, dtype=np.float32).copy()


def ghi_am_thanh(x, f, *args):
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ar", str(SR), "-ac", "1", "-i", "-",
                    *args, str(f)], input=x.astype(np.float32).tobytes(), check=True)


def main():
    vdir = Path(sys.argv[1])
    ten = vdir.name
    meta = json.loads((vdir / "meta.json").read_text(encoding="utf-8"))
    if meta.get("cat_doc_lai") is False:
        print("meta.json tắt cat_doc_lai, bỏ qua.")
        return
    van = " ".join((vdir / "loi.txt").read_text(encoding="utf-8").split())
    cau = [c.strip() for c in re.split(r"(?<=[.?!])\s+", van) if c.strip()]
    S = [tach_am_tiet(c) for c in cau]

    pa_file = vdir / "giong_16k_phien_am.json"
    pa_goc = json.loads(pa_file.read_text(encoding="utf-8"))
    khoa = next(iter(pa_goc)) if isinstance(pa_goc, dict) else None
    pa = pa_goc[khoa] if khoa else pa_goc

    # Âm tiết phiên âm kèm thời gian
    B, gio = [], []
    for seg in pa:
        for w in seg["words"]:
            am = tach_am_tiet(w["w"])
            if not am:
                continue
            d = (w["e"] - w["s"]) / len(am)
            for i, a in enumerate(am):
                B.append(a)
                gio.append((w["s"] + i * d, w["s"] + (i + 1) * d))
    n = len(B)
    if n == 0 or not cau:
        print("Không có phiên âm, bỏ qua.")
        return

    # So lời thu (A) với phiên âm (B). Lần đọc trọn vẹn khớp thành khối dài nhất; lần đọc dở
    # nằm ngoài các khối khớp. Một đoạn KHÔNG khớp được coi là "đọc lại" khi ngay sau nó người
    # đọc bắt đầu lại đúng những chữ đầu của đoạn đó (hoặc có chữ "nhầm", "lại"...).
    import difflib
    A = [a for c in S for a in c]
    sm = difflib.SequenceMatcher(None, A, B, autojunk=False)
    khop = [False] * n
    for blk in sm.get_matching_blocks():
        for i in range(blk.size):
            khop[blk.b + i] = True

    khop_tong = sum(khop)
    DEM_LAI = {"nham", "lai", "thoi", "sai"}
    cat = []                                  # (chỉ số đầu, chỉ số bắt đầu lần đọc cuối)
    het_cat = 0
    i = 0
    while i < n:
        if khop[i]:
            i += 1
            continue
        j = i
        while j < n and not khop[j]:
            j += 1
        # B[i:j] không khớp lời thu. Tìm lần bắt đầu lại MUỘN NHẤT r (≤ j) mà hai chữ đầu
        # đã xuất hiện trước đó ở p (lần đọc dở) trong vòng 12 âm tiết trước đoạn này.
        lo = max(het_cat, i - 12)
        tot = None
        for p_ in range(lo, j):                  # lần đọc dở sớm nhất ...
            bg = B[p_:p_ + 2]
            for r in range(min(j, n - 2), max(p_, i - 1), -1):   # ... và lần đọc lại muộn nhất
                if r > p_ and B[r:r + 2] == bg:
                    tot = (p_, r)
                    break
            if tot:
                break
        if tot:
            p_, r = tot
            doan, sau = B[p_:r], B[r:r + (r - p_)]
            giong = difflib.SequenceMatcher(None, doan, sau).ratio()
            # Kiểm chứng: bỏ đoạn này đi mà lời thu vẫn khớp đủ như cũ thì đó đúng là phần thừa;
            # nếu khớp kém đi (đoạn chứa lời thật, ví dụ hai câu có cụm từ giống nhau) thì KHÔNG cắt.
            bo_di = B[:p_] + B[r:]
            khop_sau = sum(b.size for b in difflib.SequenceMatcher(None, A, bo_di, autojunk=False).get_matching_blocks())
            thua = khop_sau >= khop_tong - 1
            if thua and (giong >= 0.45 or any(t in DEM_LAI for t in doan)) and gio[r][0] - gio[p_][0] < 25:
                cat.append((p_, r))
                het_cat = r
        i = j

    x = doc_am_thanh(vdir / "giong.flac")
    tong = len(x) / SR
    if not cat:
        print("Không thấy đoạn đọc lại nào, giữ nguyên file giọng.")
        return
    bo = [(gio[a][0], gio[b][0], " ".join(B[a:b])) for a, b in cat]
    if sum(b - a for a, b, _ in bo) > 0.4 * tong:
        print("Đoạn cần cắt quá dài (>40%) → nghi nhận nhầm, KHÔNG cắt gì.")
        return
    giu, dau_t = [], 0.0
    for a, b in cat:
        t_cat = max(dau_t, gio[a][0] - 0.03)
        t_tiep = max(t_cat, gio[b][0] - DEM) if b < n else tong
        giu.append((dau_t, t_cat))
        giu.append(("lang", NGHI_THAY))
        dau_t = t_tiep
    giu.append((dau_t, tong))
    giu = [g for g in giu if g[0] == "lang" or g[1] - g[0] > 0.01]


    # Ghép âm thanh + bảng dời thời gian
    ra, bang, t_moi = [], [], 0.0
    mo = int(0.012 * SR)
    for g in giu:
        if g[0] == "lang":
            ra.append(np.zeros(int(g[1] * SR), dtype=np.float32)); t_moi += g[1]
            continue
        a, b = g
        doan = x[int(a * SR):int(b * SR)].copy()
        if len(doan) > 2 * mo:
            doan[:mo] *= np.linspace(0, 1, mo); doan[-mo:] *= np.linspace(1, 0, mo)
        bang.append((a, b, t_moi))
        ra.append(doan); t_moi += len(doan) / SR
    y = np.concatenate(ra)

    def doi(t):
        for a, b, t0 in bang:
            if a - 1e-3 <= t <= b + 1e-3:
                return t0 + (min(max(t, a), b) - a)
        return None

    # Phiên âm mới theo thời gian mới
    pa_moi = []
    for seg in pa:
        tu = []
        for w in seg["words"]:
            s, e = doi(w["s"]), doi(w["e"])
            if s is not None and e is not None and e >= s:
                tu.append({**w, "s": round(s, 3), "e": round(e, 3)})
        if tu:
            pa_moi.append({"start": tu[0]["s"], "end": tu[-1]["e"],
                           "text": " ".join(t["w"].strip() for t in tu), "words": tu})

    goc = vdir / "giong_goc.flac"
    if not goc.exists():
        (vdir / "giong.flac").rename(goc)
    ghi_am_thanh(y, vdir / "giong.flac", "-c:a", "flac")
    ghi_am_thanh(y, vdir / "giong_16k.wav", "-ar", "16000", "-c:a", "pcm_s16le")
    pa_file.write_text(json.dumps({khoa: pa_moi} if khoa else pa_moi, ensure_ascii=False), encoding="utf-8")

    dong = [f"TỰ CẮT ĐOẠN ĐỌC LẠI: {ten}",
            f"Độ dài: {tong:.1f} s → {len(y) / SR:.1f} s (bỏ {tong - len(y) / SR:.1f} s)"]
    for a, b, chu in bo:
        dong.append(f"  cắt {a:6.1f}–{b:6.1f}s: {chu[:90]}")
    Path("dist").mkdir(exist_ok=True)
    Path("dist", f"{ten}_cat_doc_lai.txt").write_text("\n".join(dong) + "\n", encoding="utf-8")
    print("\n".join(dong))


if __name__ == "__main__":
    main()
