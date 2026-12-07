"""Dò đoạn đọc sai rồi đọc lại — cách 2: đặt từng chữ nghe được vào đúng chỗ của nó trong lời thu.

Ý tưởng: khi đọc bình thường, vị trí trong lời thu (loi.txt) chỉ tiến lên. Đọc sai rồi đọc lại thì
vị trí QUAY LẠI chỗ cũ. Vậy:
  1. Chia phiên âm thành từng cụm lời (giữa các chỗ ngừng). Mỗi cụm được "dóng" vào lời thu bằng
     căn chỉnh cục bộ (Smith–Waterman, chấp nhận chữ nghe gần đúng), chỉ tìm quanh chỗ đang đọc
     tới — nên một câu lặp thật ở xa trong lời thu không bị nhận nhầm. Phần còn lại của cụm (nếu
     trong cụm có lần đọc lại liền mạch không ngừng) được dóng tiếp.
  2. Một chữ bị coi là THỪA khi ngay sau đó (trong vòng 25 giây) chính chỗ ấy của lời thu được đọc
     lại. Giữ lần đọc cuối.
  3. Chữ không dóng được (ậm ừ, "à nhầm", chữ nghe méo) nằm kẹp giữa phần thừa và lần đọc lại
     cũng bỏ theo.
"""
import difflib

KHOP, GAN, LECH, HO = 2.0, 1.0, -1.0, -1.0


def _giong(a, b):
    if a == b:
        return KHOP
    if len(a) > 1 and len(b) > 1 and difflib.SequenceMatcher(None, a, b).ratio() >= 0.6:
        return GAN
    return LECH


def dong_cuc_bo(q, A, lo, hi, muc_tieu):
    """Căn chỉnh cục bộ q (âm tiết một cụm) với A[lo:hi]. Trả [(i_q, i_A)] và điểm.
    Khi điểm bằng nhau, chọn chỗ gần muc_tieu (vị trí đang đọc tới)."""
    m, n = len(q), hi - lo
    if m == 0 or n <= 0:
        return [], 0.0
    H = [[0.0] * (n + 1) for _ in range(m + 1)]
    tot, toi = 0.0, None
    for i in range(1, m + 1):
        qi = q[i - 1]
        Hi, Hp = H[i], H[i - 1]
        for j in range(1, n + 1):
            v = max(0.0, Hp[j - 1] + _giong(qi, A[lo + j - 1]), Hp[j] + HO, Hi[j - 1] + HO)
            Hi[j] = v
            if v > tot + 1e-9 or (toi and abs(v - tot) < 1e-9
                                   and abs(lo + j - muc_tieu) < abs(lo + toi[1] - muc_tieu)):
                tot, toi = v, (i, j)
    if not toi:
        return [], 0.0
    i, j = toi
    cap = []
    while i > 0 and j > 0 and H[i][j] > 0:
        s = _giong(q[i - 1], A[lo + j - 1])
        if abs(H[i][j] - (H[i - 1][j - 1] + s)) < 1e-9:
            if s > 0:
                cap.append((i - 1, lo + j - 1))
            i, j = i - 1, j - 1
        elif abs(H[i][j] - (H[i - 1][j] + HO)) < 1e-9:
            i -= 1
        else:
            j -= 1
    cap = cap[::-1]
    # bỏ các cặp lẻ loi ở hai đầu (căn chỉnh nhảy cóc qua lời thu để vớt thêm vài chữ trùng)
    while len(cap) >= 2 and (cap[-1][1] - cap[-2][1] >= 2 or cap[-1][0] - cap[-2][0] > 2):
        cap.pop()
    while len(cap) >= 2 and (cap[1][1] - cap[0][1] > 2 or cap[1][0] - cap[0][0] > 2):
        cap.pop(0)
    return cap, tot


def dong_cum(q, A, lo, hi, muc_tieu, manh, goc=0):
    """Dóng cả cụm: căn đoạn tốt nhất, rồi dóng tiếp phần bên trái/bên phải còn lại.
    Mỗi mảnh dóng được là một lần đọc liền mạch: danh sách (chỉ số trong cụm, vị trí trong A)."""
    if len(q) < 3:
        return
    cap, diem = dong_cuc_bo(q, A, lo, hi, muc_tieu)
    if len(cap) < 3 or diem < 5:
        return
    manh.append([(goc + iq, ia) for iq, ia in cap])
    a0, a1 = cap[0][0], cap[-1][0]
    # phần nói TRƯỚC đoạn dóng được không thể nằm ở chỗ xa hơn trong lời thu (không ai đọc vượt
    # lên rồi mới quay lại); phần nói SAU thì tiếp nối, hoặc quay lại (đọc lại ngay trong cụm)
    dong_cum(q[:a0], A, lo, min(hi, cap[-1][1] + 1), cap[0][1], manh, goc)
    sau = q[a1 + 1:]
    dong_cum(sau, A, lo, min(hi, cap[-1][1] + 2 * len(sau) + 10), cap[-1][1], manh, goc + a1 + 1)


def tim_doc_lai(A, B, gio, nghi=0.25, cua_so=25.0):
    """A: âm tiết lời thu; B: âm tiết nghe được; gio[k] = (đầu, cuối) giây của B[k].
    Trả (danh sách (k_đầu, k_cuối_ngoài) các đoạn thừa theo chỉ số B, vị trí trong A của từng chữ)."""
    n = len(B)
    if not n or not A:
        return [], [None] * n
    # 1. chia cụm theo chỗ ngừng
    cum, dau = [], 0
    for k in range(1, n + 1):
        if k == n or gio[k][0] - gio[k - 1][1] >= nghi:
            cum.append((dau, k))
            dau = k
    # 2. dóng từng cụm quanh vị trí đang đọc tới
    vi_tri = [None] * n
    MANH = []                      # (k_đầu, k_cuối, a_đầu, a_cuối) — mỗi lần đọc liền mạch
    toi = 0
    for a, b in cum:
        manh = []
        lo, hi = max(0, toi - 120), min(len(A), toi + 160)
        dong_cum(B[a:b], A, lo, hi, toi, manh)
        for m in manh:
            for iq, ia in m:
                vi_tri[a + iq] = ia
            MANH.append((a + m[0][0], a + m[-1][0], m[0][1], m[-1][1]))
            toi = max(toi, m[-1][1])
    MANH.sort()
    # 3. chữ thừa: chỗ ấy trong lời thu được một lần đọc liền mạch PHÍA SAU (≤ cua_so giây) đọc lại,
    #    tức là lần đọc sau bắt đầu ở trước hoặc đúng chỗ ấy và đi qua nó.
    thua = [False] * n
    for k in range(n):
        ak = vi_tri[k]
        if ak is None:
            continue
        for (k0, k1, a0, a1) in MANH:
            if k0 <= k:
                continue
            if gio[k0][0] - gio[k][0] > cua_so:
                break
            if a0 <= ak <= a1:
                thua[k] = True
                break
    # 4. chữ không dóng được (ậm ừ, "à nhầm", chữ nghe méo) nằm kẹp giữa hai chữ thừa, hoặc giữa
    #    chữ thừa và lần đọc lại ngay sau → bỏ theo
    k = 0
    while k < n:
        if vi_tri[k] is None:
            t = k
            while t < n and vi_tri[t] is None:
                t += 1
            trai = k > 0 and thua[k - 1]
            phai = t < n and thua[t]
            if trai and phai:
                for u in range(k, t):
                    thua[u] = True
            elif trai and t - k <= 8:
                # chỉ bỏ phần còn trong cùng cụm với chữ thừa; sang cụm mới (sau chỗ ngừng) là lần đọc lại
                # và các cụm KHÔNG dóng được trọn vẹn nằm giữa ("mà qua mức…")
                bat_dau_cum_cuoi = t
                while bat_dau_cum_cuoi > k and gio[bat_dau_cum_cuoi][0] - gio[bat_dau_cum_cuoi - 1][1] < nghi if bat_dau_cum_cuoi < n else False:
                    bat_dau_cum_cuoi -= 1
                for u in range(k, min(t, bat_dau_cum_cuoi) if t < n else t):
                    thua[u] = True
            k = t
        else:
            k += 1
    # chữ không dóng được (≤ 3 chữ) ngay trước phần thừa: lần đọc dở mở đầu bằng chữ nghe méo
    for k in range(1, n):
        if thua[k] and not thua[k - 1]:
            t = k
            while (t > 0 and k - t < 3 and vi_tri[t - 1] is None and not thua[t - 1]
                   and gio[t][0] - gio[t - 1][1] < nghi):
                t -= 1
            if t < k and (t == 0 or vi_tri[t - 1] is not None or gio[t][0] - gio[t - 1][1] >= nghi):
                for u in range(t, k):
                    thua[u] = True
    # cả một cụm ngắn không dóng được, ngay trước (≤ 2 s):
    #   - một cụm mở đầu bằng phần thừa, hoặc
    #   - một cụm bắt đầu gần giống nó ("sửa hoài khả…" rồi "liệu hai khả năng…")
    for c in range(len(cum) - 1):
        a, b = cum[c]
        a2, b2 = cum[c + 1]
        if b - a > 6 or any(vi_tri[k] is not None for k in range(a, b)) or any(thua[a:b]):
            continue
        if gio[a2][0] - gio[b - 1][1] > 2.0:
            continue
        dau_sau = B[a2:a2 + (b - a)]
        gan_giong = difflib.SequenceMatcher(None, " ".join(B[a:b]), " ".join(dau_sau)).ratio() >= 0.6
        if thua[a2] or gan_giong:
            for u in range(a, b):
                thua[u] = True
    # 5. gom thành đoạn
    doan, k = [], 0
    while k < n:
        if thua[k]:
            t = k
            while t < n and thua[t]:
                t += 1
            doan.append((k, t))
            k = t
        else:
            k += 1
    return doan, vi_tri
