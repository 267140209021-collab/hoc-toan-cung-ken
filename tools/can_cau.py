#!/usr/bin/env python3
"""Căn từng câu của lời thu (cau.txt) với bản phiên âm có mốc từng từ.

Dùng:
    python tools/can_cau.py videos/04_logarit [mo_hinh]
Đọc  cau.txt  (mỗi dòng một câu, số viết bằng chữ)
     giong_16k_phien_am.json  (do workflow phiên âm tạo)
Ghi  moc.json   {"cat_dau": giây cắt bỏ ở đầu file giọng,
                 "cau": {"s01": [bắt đầu, kết thúc], ...},   # giây sau khi cắt
                 "het": độ dài video}
"""
import difflib
import json
import re
import sys
import unicodedata
from pathlib import Path

SO = "không một hai ba bốn năm sáu bảy tám chín".split()


def bo_dau(s):
    s = s.lower().replace("đ", "d")
    s = unicodedata.normalize("NFD", s)
    return "".join(c for c in s if unicodedata.category(c) != "Mn")


def doc_ba_so(n, day_du):
    tram, chuc, dv = n // 100, n // 10 % 10, n % 10
    out = []
    if day_du or tram:
        out += [SO[tram], "trăm"]
    if chuc == 0:
        if dv and out:
            out.append("linh")
    elif chuc == 1:
        out.append("mười")
    else:
        out += [SO[chuc], "mươi"]
    if dv:
        out.append(SO[dv])
    return out


def doc_so(n):
    if n == 0:
        return ["không"]
    nhom, ten = [], ["", "nghìn", "triệu", "tỉ"]
    i = 0
    while n:
        nhom.append((n % 1000, ten[i]))
        n //= 1000
        i += 1
    out = []
    for j, (g, t) in enumerate(reversed(nhom)):
        if g == 0:
            continue
        out += doc_ba_so(g, j > 0)
        if t:
            out.append(t)
    return out


def tach_am_tiet(chuoi):
    """Chuỗi bất kỳ (có thể chứa số) -> danh sách âm tiết đã bỏ dấu."""
    ket = []
    for tu in re.findall(r"\d[\d.,/]*|[^\W\d_]+", chuoi):
        if tu[0].isdigit():
            tu = tu.rstrip(".,")
            if "/" in tu:
                a, b = tu.split("/", 1)
                ket += tach_am_tiet(a) + ["phan"] + tach_am_tiet(b)
                continue
            nguyen, _, le = tu.partition(",")
            nguyen = nguyen.replace(".", "")
            if nguyen.isdigit():
                ket += [bo_dau(x) for x in doc_so(int(nguyen))]
            if le.isdigit():
                ket += ["phay"] + [bo_dau(SO[int(c)]) for c in le]
        else:
            ket.append(bo_dau(tu))
    return ket


def main():
    vdir = Path(sys.argv[1])
    mo_hinh = sys.argv[2] if len(sys.argv) > 2 else "large-v3"
    if (vdir / "cau.txt").exists():
        cau = [d.strip() for d in (vdir / "cau.txt").read_text(encoding="utf-8").splitlines() if d.strip()]
    else:
        # loi.txt: lời thu viết liền thành đoạn -> tự tách câu theo dấu . ? !
        van = " ".join((vdir / "loi.txt").read_text(encoding="utf-8").split())
        cau = [c.strip() for c in re.split(r"(?<=[.?!])\s+", van) if c.strip()]
        (vdir / "cau.txt").write_text("\n".join(cau) + "\n", encoding="utf-8")
        print(f"Tách loi.txt thành {len(cau)} câu -> cau.txt")
    pa = json.loads((vdir / "giong_16k_phien_am.json").read_text(encoding="utf-8"))
    if isinstance(pa, dict):
        pa = pa.get(mo_hinh) or next(iter(pa.values()))

    A, chi_so_cau = [], []
    for k, c in enumerate(cau):
        for a in tach_am_tiet(c):
            A.append(a)
            chi_so_cau.append(k)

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

    sm = difflib.SequenceMatcher(None, A, B, autojunk=False)
    bd = [None] * len(A)
    kt = [None] * len(A)
    khop = 0
    for blk in sm.get_matching_blocks():
        for i in range(blk.size):
            bd[blk.a + i], kt[blk.a + i] = gio[blk.b + i]
            khop += 1
    print(f"Khớp {khop}/{len(A)} âm tiết ({100 * khop / len(A):.0f}%)")

    # Nội suy những âm tiết không khớp
    biet = [i for i in range(len(A)) if bd[i] is not None]
    for i in range(len(A)):
        if bd[i] is None:
            truoc = max([j for j in biet if j < i], default=None)
            sau = min([j for j in biet if j > i], default=None)
            if truoc is None:
                bd[i] = kt[i] = bd[sau]
            elif sau is None:
                bd[i] = kt[i] = kt[truoc]
            else:
                f = (i - truoc) / (sau - truoc)
                bd[i] = kt[i] = kt[truoc] + f * (bd[sau] - kt[truoc])

    cat_dau = max(0.0, round(bd[0] - 0.4, 2))
    moc = {}
    for k in range(len(cau)):
        idx = [i for i in range(len(A)) if chi_so_cau[i] == k]
        moc[f"s{k + 1:02d}"] = [round(bd[idx[0]] - cat_dau, 2), round(kt[idx[-1]] - cat_dau, 2)]
        so_khop = sum(1 for i in idx if i in set(biet))
        print(f"s{k + 1:02d} {moc[f's{k + 1:02d}'][0]:7.2f}–{moc[f's{k + 1:02d}'][1]:7.2f}"
              f"  khớp {so_khop}/{len(idx)}  {cau[k][:50]}")
    ket = {"cat_dau": cat_dau, "cau": moc, "het": round(kt[-1] - cat_dau + 2.5, 2)}
    (vdir / "moc.json").write_text(json.dumps(ket, ensure_ascii=False, indent=1), encoding="utf-8")
    (vdir / "khop_giong.json").write_text(json.dumps({"cat_dau": cat_dau}), encoding="utf-8")


if __name__ == "__main__":
    main()
