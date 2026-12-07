"""Tự cắt những đoạn ĐỌC SAI RỒI ĐỌC LẠI trong file giọng.

Cách thu: đọc sai thì cứ dừng một nhịp rồi đọc lại từ đầu câu (hoặc từ đầu vế). Không cần cắt tay.
Nguyên tắc: với mỗi câu trong loi.txt, giữ LẦN ĐỌC CUỐI CÙNG; mọi tiếng nói nằm giữa hai câu
được giữ mà không thuộc lời thu (đọc vấp, đọc dở, "à nhầm") bị cắt bỏ.

    python tools/cat_doc_lai.py videos/<tên> [--rut-lang]

Cần có sẵn: <vdir>/giong.flac, <vdir>/giong_16k_phien_am.json (từ phien_am.py), loi.txt.
Ghi đè: giong.flac, giong_16k.wav, giong_16k_phien_am.json (thời gian đã dời theo bản cắt).
Bản gốc giữ ở giong_goc.flac. Báo cáo: dist/<tên>_cat_doc_lai.txt.
Rút khoảng lặng dài (> NGHI_MAX) và lặng đầu/cuối file. Không có loi.txt → chỉ rút khoảng lặng.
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
NGHI_MAX = 1.0      # khoảng lặng dài hơn thì rút về mức này
DAU_GIU = 0.3       # giữ lại bao nhiêu giây lặng ở đầu file
CUOI_GIU = 0.6      # ... và ở cuối file


def doc_am_thanh(f):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", str(f), "-ac", "1", "-ar", str(SR),
                          "-f", "f32le", "-"], capture_output=True, check=True).stdout
    return np.frombuffer(raw, dtype=np.float32).copy()


def ghi_am_thanh(x, f, *args):
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ar", str(SR), "-ac", "1", "-i", "-",
                    *args, str(f)], input=x.astype(np.float32).tobytes(), check=True)



def ghep(x, giu):
    """giu: danh sách (a, b) giây cần giữ, hoặc ("lang", (giây, mẫu_lặng)).
    Trả (tín hiệu mới, bảng dời [(a, b, t_mới)])."""
    ra, bang, t_moi = [], [], 0.0
    mo = int(0.012 * SR)
    for g in giu:
        if g[0] == "lang":
            d, mau = g[1]
            n = int(d * SR)
            ra.append(mau[:n] if mau is not None and len(mau) >= n else np.zeros(n, dtype=np.float32))
            t_moi += n / SR
            continue
        a, b = g
        doan = x[int(a * SR):int(b * SR)].copy()
        if len(doan) > 2 * mo:
            doan[:mo] *= np.linspace(0, 1, mo); doan[-mo:] *= np.linspace(1, 0, mo)
        bang.append((a, b, t_moi))
        ra.append(doan); t_moi += len(doan) / SR
    return (np.concatenate(ra) if ra else x[:0]), bang


def lam_doi(bang):
    def doi(t):
        if t is None:
            return None
        for a, b, t0 in bang:
            if a - 1e-3 <= t <= b + 1e-3:
                return t0 + (min(max(t, a), b) - a)
        return None
    return doi


def muc_db(x):
    """Độ lớn từng khung 20 ms (dB) và ngưỡng 'lặng'."""
    k = int(0.02 * SR)
    m = len(x) // k
    if m == 0:
        return np.array([]), 0.0, k
    e = 10 * np.log10(np.mean(x[:m * k].reshape(m, k) ** 2, axis=1) + 1e-10)
    nen = np.percentile(e, 10)
    noi = np.percentile(e, 90)
    return e, nen + max(6.0, 0.25 * (noi - nen)), k


def nen_phong(x, a, b, d):
    """Lấy đoạn yên nhất dài d giây trong [a, b] (tiếng nền phòng) để lấp chỗ cắt cho tự nhiên."""
    i0, i1, n = int(a * SR), int(b * SR), int(d * SR)
    if i1 - i0 < n:
        return None
    buoc = int(0.02 * SR)
    tot, best = None, None
    for i in range(i0, i1 - n + 1, buoc):
        v = float(np.mean(x[i:i + n] ** 2))
        if best is None or v < best:
            best, tot = v, i
    return x[tot:tot + n].copy()


def rut_lang(x, khong_noi=()):
    """Rút khoảng lặng dài hơn NGHI_MAX và lặng đầu/cuối. Trả danh sách đoạn giữ + số giây bỏ.
    khong_noi: các khoảng không có lời theo phiên âm (tiếng động, thở) — coi như lặng."""
    e, nguong, k = muc_db(x)
    tong = len(x) / SR
    if len(e) == 0:
        return [(0.0, tong)], 0.0
    lang = e < nguong
    chay, i = [], 0
    while i < len(lang):
        if lang[i]:
            j = i
            while j < len(lang) and lang[j]:
                j += 1
            chay.append((i * k / SR, min(j * k / SR, tong)))
            i = j
        else:
            i += 1
    # gộp với khoảng không lời theo phiên âm — CHỈ khi khoảng đó không có tiếng kéo dài
    # (máy nghe có thể bỏ sót lời; lời nói thật luôn có chuỗi âm to liên tục > 0,35 s)
    def co_tieng(a, b):
        i0, i1 = int(a * SR / k), int(b * SR / k)
        dai = 0
        for v in lang[i0:i1]:
            dai = 0 if v else dai + 1
            if dai * 0.02 > 0.35:
                return True
        return False
    them = [(max(0.0, a), min(tong, b)) for a, b in khong_noi if b - a > 0.05 and not co_tieng(a, b)]
    chay = sorted(list(chay) + them)
    hop = []
    for a, b in chay:
        if hop and a <= hop[-1][1] + 0.02:
            hop[-1] = (hop[-1][0], max(hop[-1][1], b))
        else:
            hop.append((a, b))
    chay = hop
    giu, dau = [], 0.0
    for a, b in chay:
        if a <= 0.001 and b - a > DAU_GIU:                 # lặng đầu file
            dau = b - DAU_GIU
            continue
        if b >= tong - 0.03 and b - a > CUOI_GIU:          # lặng cuối file
            giu.append((dau, a + CUOI_GIU)); dau = None
            break
        if b - a > NGHI_MAX:
            giu.append((dau, a + NGHI_MAX / 2)); dau = b - NGHI_MAX / 2
    if dau is not None:
        giu.append((dau, tong))
    giu = [g for g in giu if g[1] - g[0] > 0.01]
    return giu, tong - sum(b - a for a, b in giu)


RUT_LANG = "--rut-lang" in sys.argv     # chỉ công cụ cắt giọng thô bật; khi dựng video thì giữ nhịp nghỉ


# Tên chữ cái máy hay nghe thành chữ khác: "R" → "error"/"rơ", "h" → "hắt"/"hát"…
CHU_CAI = {"error": "r", "ro": "r", "erro": "r", "hat": "h", "hach": "h", "tay": "t", "te": "t"}


def chuan(am):
    return [CHU_CAI.get(a, a) for a in am]


def gan(a, b):
    import difflib
    return a == b or (len(a) > 1 and len(b) > 1 and difflib.SequenceMatcher(None, a, b).ratio() >= 0.6)


def do_doc_lai(A, B, gio, tong):
    """So lời thu (A) với phiên âm (B). Lần đọc trọn vẹn khớp thành khối dài nhất; lần đọc dở
    nằm ngoài các khối khớp. Một đoạn KHÔNG khớp được coi là "đọc lại" khi ngay sau nó người
    đọc bắt đầu lại đúng những chữ đầu của đoạn đó (hoặc có chữ "nhầm", "lại"...).
    Trả [(p, r)]: bỏ B[p:r], r là chỗ bắt đầu lần đọc được giữ."""
    import difflib
    n = len(B)
    sm = difflib.SequenceMatcher(None, A, B, autojunk=False)
    khop = [False] * n
    a_cua = {}                                   # chỉ số B → chỉ số A mà nó khớp
    for blk in sm.get_matching_blocks():
        for i in range(blk.size):
            khop[blk.b + i] = True
            a_cua[blk.b + i] = blk.a + i
    khop_tong = sum(khop)

    def cung_cho(p_, r):
        """Lần đọc dở B[p:r] khớp vào CÙNG chỗ trong lời thu với lần đọc lại từ r → đúng là đọc lại
        (dù máy nghe lần đọc lại méo chữ). Cụm từ lặp thật trong lời thu thì khớp vào chỗ khác."""
        L = r - p_
        a0 = next((a_cua[k] - (k - r) for k in range(r, min(n, r + L + 4)) if k in a_cua), None)
        cu = [a_cua[k] for k in range(p_, r) if k in a_cua]
        return L >= 4 and a0 is not None and bool(cu) and all(a0 - 3 <= a <= a0 + L + 3 for a in cu)
    DEM_LAI = {"nham", "lai", "thoi", "sai"}
    cat, het_cat, i = [], 0, 0
    while i < n:
        if khop[i]:
            i += 1
            continue
        j = i
        while j < n and not khop[j]:
            j += 1
        # B[i:j] không khớp lời thu. Tìm lần bắt đầu lại MUỘN NHẤT r (≤ j) mà hai chữ đầu
        # đã xuất hiện trước đó ở p (lần đọc dở) trong vòng 12 âm tiết trước đoạn này.
        lo = max(het_cat, i - 30)

        def thu(p_, r):
            """Kiểm cặp (lần đọc dở p, lần đọc lại r); đạt thì trả (p, r) đã chỉnh mốc, không thì None."""
            # lùi cả hai mốc khi chữ đứng trước cũng giống nhau ("TẤT cả các dạng…" đọc lại)
            while (p_ > het_cat and r - 1 > p_ and gan(B[p_ - 1], B[r - 1])
                   and gio[p_][0] - gio[p_ - 1][1] < 0.2):   # không lùi qua chỗ ngừng sang câu trước
                p_ -= 1; r -= 1
            # lần đọc dở thường bắt đầu ở đầu một cụm lời; nếu chỉ lệch 1–2 âm tiết (máy nghe sai
            # chữ đầu, ví dụ "Lát" thành "Hắt") thì kéo mốc cắt về đầu cụm
            q = p_
            while q > het_cat and p_ - q < 2 and gio[q][0] - gio[q - 1][1] < 0.2:
                q -= 1
            if q < p_ and (q == 0 or gio[q][0] - gio[q - 1][1] >= 0.2) and not any(khop[q:p_]):
                # lần đọc lại cũng có chữ đầu bị nghe sai tương ứng ("Đổi ra…" ↔ "Được ra…") → lùi theo
                k = p_ - q
                while k and r - 1 > p_ and gio[r][0] - gio[r - 1][1] < 0.2:
                    r -= 1; k -= 1
                p_ = q
            doan, sau = B[p_:r], B[r:r + (r - p_)]
            giong = difflib.SequenceMatcher(None, doan, sau).ratio()
            # Kiểm chứng: bỏ đoạn này mà lời thu vẫn khớp gần đủ như cũ thì đó là phần thừa;
            # cụm từ lặp THẬT trong lời thu thì bỏ đi sẽ hụt gần hết độ dài đoạn → không cắt.
            bo_di = B[:p_] + B[r:]
            khop_sau = sum(b.size for b in difflib.SequenceMatcher(None, A, bo_di, autojunk=False).get_matching_blocks())
            thua = khop_sau >= khop_tong - max(1, int(0.3 * (r - p_))) or cung_cho(p_, r)
            dai = gio[r][0] - gio[p_][0]
            # đoạn rất ngắn (≤ 3 âm tiết) chỉ tính là đọc lại khi có ngừng trước lần đọc lại —
            # tránh nhầm chỗ máy nghe một chữ thành chữ lặp ("cho ba bạn, mỗi bạn" → "ba bạn, ba bạn")
            ngung = gio[r][0] - gio[r - 1][1] >= 0.2
            if (r - p_ >= 4 or ngung) and thua and (giong >= 0.45 or any(t in DEM_LAI for t in doan)) and 0.3 <= dai < 25:
                return p_, r
            return None

        # B[i:j] không khớp lời thu. Thử lần lượt: lần đọc dở p sớm nhất (trong 12 âm tiết trước
        # đoạn, hoặc tới 30 nếu p ở đầu một cụm lời) với lần đọc lại MUỘN NHẤT r ≤ j có hai chữ đầu
        # giống p; cặp đầu tiên qua được kiểm chứng thì cắt.
        tot = None
        for p_ in range(lo, j):
            if p_ < i - 12 and not (p_ == 0 or gio[p_][0] - gio[p_ - 1][1] >= 0.2):
                continue
            bg = B[p_:p_ + 2]
            for r in range(min(j, n - 2), max(p_, i - 1), -1):
                # hai chữ đầu phải liền nhau trong một cụm lời (không vắt qua chỗ ngừng sang câu khác)
                if (r > p_ and B[r:r + 2] == bg and gio[p_ + 1][0] - gio[p_][1] < 0.25
                        and gio[r + 1][0] - gio[r][1] < 0.25):
                    tot = thu(p_, r)
                    if tot:
                        break
            if tot:
                break
        if tot:
            p_, r = tot
            cat.append((p_, r))
            het_cat = r
            i = max(r, i + 1)
            continue
        i = j
    return cat


def main():
    vdir = Path([a for a in sys.argv[1:] if not a.startswith("--")][0])
    ten = vdir.name
    f_meta = vdir / "meta.json"
    meta = json.loads(f_meta.read_text(encoding="utf-8")) if f_meta.exists() else {}
    if meta.get("cat_doc_lai") is False:
        print("meta.json tắt cat_doc_lai, bỏ qua.")
        return
    f_loi = vdir / "loi.txt"
    van = " ".join(f_loi.read_text(encoding="utf-8").split()) if f_loi.exists() else ""
    cau = [c.strip() for c in re.split(r"(?<=[.?!])\s+", van) if c.strip()]
    S = [tach_am_tiet(c) for c in cau]

    pa_file = vdir / "giong_16k_phien_am.json"
    pa_goc = json.loads(pa_file.read_text(encoding="utf-8")) if pa_file.exists() else []
    khoa = next(iter(pa_goc)) if isinstance(pa_goc, dict) and pa_goc else None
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
    import difflib
    A = [a for c in S for a in c]
    if not B or not A:
        print("Không có loi.txt/phiên âm → chỉ rút khoảng lặng.")

    x = doc_am_thanh(vdir / "giong.flac")
    tong = len(x) / SR
    # Dò nhiều lượt trên chính phiên âm: lượt sau bỏ các chữ đã cắt rồi dò lại
    # (cắt xong một chỗ thì cách khớp lời thu đổi, lộ thêm chỗ đọc lại khác) — không cần nghe lại.
    bo = []
    if A:
        con = list(range(len(B)))
        for _ in range(5):
            moi = do_doc_lai(chuan(A), chuan([B[k] for k in con]), [gio[k] for k in con], tong)
            if not moi:
                break
            xoa = set()
            for p_, r in moi:
                bo.append((gio[con[p_]][0], gio[con[r]][0] if r < len(con) else tong,
                           " ".join(B[con[k]] for k in range(p_, r))))
                xoa.update(range(p_, r))
            con = [k for i, k in enumerate(con) if i not in xoa]
    bo.sort()
    gop = []
    for t in bo:                                   # gộp các đoạn chồng nhau
        if gop and t[0] <= gop[-1][1] + 0.05:
            gop[-1] = (gop[-1][0], max(gop[-1][1], t[1]), gop[-1][2] + " | " + t[2])
        else:
            gop.append(t)
    bo = gop
    if sum(b - a for a, b, _ in bo) > 0.4 * tong:
        print("Đoạn cần cắt quá dài (>40%) → nghi nhận nhầm, KHÔNG cắt đoạn đọc lại.")
        bo = []
    cat = bo

    # Lượt 1: bỏ đoạn đọc lại, lấp bằng tiếng nền phòng ngắn
    giu, dau_t = [], 0.0
    for a, b, _ in cat:
        t_cat = max(dau_t, a - 0.03)
        t_tiep = max(t_cat, b - DEM) if b < tong else tong
        giu.append((dau_t, t_cat))
        giu.append(("lang", (NGHI_THAY, nen_phong(x, t_cat, t_tiep, NGHI_THAY))))
        dau_t = t_tiep
    giu.append((dau_t, tong))
    giu = [g for g in giu if g[0] == "lang" or g[1] - g[0] > 0.01]
    y1, bang1 = ghep(x, giu)
    doi1 = lam_doi(bang1)

    # Lượt 2: rút khoảng lặng dài và lặng đầu/cuối (theo độ lớn âm + chỗ không có lời trong phiên âm)
    tg = [(doi1(w["s"]), doi1(w["e"])) for seg in pa for w in seg["words"]]
    tg = sorted((a, b) for a, b in tg if a is not None and b is not None)
    t1 = len(y1) / SR
    khong_noi = []
    if tg:
        khong_noi.append((0.0, tg[0][0] - 0.15))
        het = tg[0][1]
        for a, b in tg[1:]:
            if a - het > NGHI_MAX + 0.4:                # chừa 0,2 s mỗi bên vì mốc phiên âm hơi lệch
                khong_noi.append((het + 0.2, a - 0.2))
            het = max(het, b)
        khong_noi.append((het + 0.3, t1))
    if RUT_LANG:
        giu2, bo_lang = rut_lang(y1, khong_noi)
    else:
        giu2, bo_lang = [(0.0, t1)], 0.0
    y, bang2 = ghep(y1, giu2)
    doi2 = lam_doi(bang2)

    def doi(t):
        return doi2(doi1(t))

    if not cat and bo_lang < 0.05:
        print("Không có gì cần cắt, giữ nguyên file giọng.")
        return

    # Phiên âm mới theo thời gian mới
    pa_moi = []
    for seg in pa:
        tu = []
        for w in seg["words"]:
            s_, e_ = doi(w["s"]), doi(w["e"])
            if s_ is not None and e_ is not None and e_ >= s_:
                tu.append({**w, "s": round(s_, 3), "e": round(e_, 3)})
        if tu:
            pa_moi.append({"start": tu[0]["s"], "end": tu[-1]["e"],
                           "text": " ".join(t["w"].strip() for t in tu), "words": tu})

    goc = vdir / "giong_goc.flac"
    if not goc.exists():
        (vdir / "giong.flac").rename(goc)
    ghi_am_thanh(y, vdir / "giong.flac", "-c:a", "flac")
    ghi_am_thanh(y, vdir / "giong_16k.wav", "-ar", "16000", "-c:a", "pcm_s16le")
    if pa_file.exists():
        pa_file.write_text(json.dumps({khoa: pa_moi} if khoa else pa_moi, ensure_ascii=False), encoding="utf-8")

    dong = [f"TỰ CẮT: {ten}",
            f"Độ dài: {tong:.1f} s → {len(y) / SR:.1f} s (bỏ {tong - len(y) / SR:.1f} s)",
            f"Đoạn đọc lại đã cắt: {len(bo)}" + ("" if cau else " (không có loi.txt nên không dò đọc lại)")]
    for a, b, chu in bo:
        dong.append(f"  cắt {a:6.1f}–{b:6.1f}s: {chu[:90]}")
    if RUT_LANG:
        dong.append(f"Rút khoảng lặng dài (> {NGHI_MAX:g} s) và lặng đầu/cuối: bỏ {bo_lang:.1f} s")
    Path("dist").mkdir(exist_ok=True)
    Path("dist", f"{ten}_cat_doc_lai.txt").write_text("\n".join(dong) + "\n", encoding="utf-8")
    print("\n".join(dong))


if __name__ == "__main__":
    main()
