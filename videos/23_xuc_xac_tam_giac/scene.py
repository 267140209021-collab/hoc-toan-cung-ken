"""Video 23: Tung 3 con xúc xắc — xác suất 3 số chấm lập thành 3 cạnh tam giác (lập phương 6x6x6)."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
from ken_video import *     # noqa: E402,F403

# Chiếu isometric chuẩn cho lưới lập phương 6x6x6
ISO_S = 0.43
U_A = ISO_S * np.array([-np.cos(PI / 6), -np.sin(PI / 6), 0.0])   # trục a: trái-dưới
U_B = ISO_S * np.array([np.cos(PI / 6), -np.sin(PI / 6), 0.0])    # trục b: phải-dưới
U_C = ISO_S * np.array([0.0, 1.0, 0.0])                           # trục c: lên trên
TAM_LP = UP * 1.85


def iso_pt(a, b, c, tam=TAM_LP, n=6):
    """Chiếu điểm 3D (a, b, c) với 0..n sang tọa độ 2D tâm tại tam."""
    mid = n / 2.0
    return tam + (a - mid) * U_A + (b - mid) * U_B + (c - mid) * U_C


def tao_voxel(ia, ib, ic, mau_tren, mau_trai, mau_phai, tam=TAM_LP, n=6, stroke_w=0.9):
    """Một khối lập phương đơn vị isometric (3 mặt nhìn thấy)."""
    p = lambda da, db, dc: iso_pt(ia + da, ib + db, ic + dc, tam=tam, n=n)
    f_tren = Polygon(p(0, 0, 1), p(1, 0, 1), p(1, 1, 1), p(0, 1, 1),
                     color=NEN, fill_color=mau_tren, fill_opacity=0.95, stroke_width=stroke_w)
    f_trai = Polygon(p(1, 0, 0), p(1, 1, 0), p(1, 1, 1), p(1, 0, 1),
                     color=NEN, fill_color=mau_trai, fill_opacity=0.95, stroke_width=stroke_w)
    f_phai = Polygon(p(0, 1, 0), p(1, 1, 0), p(1, 1, 1), p(0, 1, 1),
                     color=NEN, fill_color=mau_phai, fill_opacity=0.95, stroke_width=stroke_w)
    return VGroup(f_tren, f_trai, f_phai)


def tao_xuc_xac(so_cham, mau_vien=XANH):
    """Viên xúc xắc có chấm thật (1..6)."""
    hop = RoundedRectangle(
        corner_radius=0.16, width=1.18, height=1.18,
        color=mau_vien, fill_color=O_TOI, fill_opacity=0.95, stroke_width=3.5,
    )
    d = 0.28
    pos_map = {
        1: [(0, 0)],
        2: [(-d, d), (d, -d)],
        3: [(-d, d), (0, 0), (d, -d)],
        4: [(-d, d), (d, d), (-d, -d), (d, -d)],
        5: [(-d, d), (d, d), (0, 0), (-d, -d), (d, -d)],
        6: [(-d, d), (d, d), (-d, 0), (d, 0), (-d, -d), (d, -d)],
    }
    chams = VGroup(*[Dot([x, y, 0], radius=0.09, color=VANG) for x, y in pos_map[so_cham]])
    return VGroup(hop, chams)


def tao_khung_lp(tam=TAM_LP, n=6, mau=XANH):
    """Khung dây lập phương nxnxn + 3 mặt trong mờ + nhãn 3 trục."""
    p = lambda a, b, c: iso_pt(a, b, c, tam=tam, n=n)
    f_tren = Polygon(p(0, 0, n), p(n, 0, n), p(n, n, n), p(0, n, n),
                     color=mau, fill_color=mau, fill_opacity=0.18, stroke_width=2.5)
    f_trai = Polygon(p(n, 0, 0), p(n, n, 0), p(n, n, n), p(n, 0, n),
                     color=mau, fill_color=mau, fill_opacity=0.12, stroke_width=2.5)
    f_phai = Polygon(p(0, n, 0), p(n, n, 0), p(n, n, n), p(0, n, n),
                     color=mau, fill_color=mau, fill_opacity=0.08, stroke_width=2.5)
    luoi = VGroup()
    for i in range(1, n):
        luoi.add(Line(p(i, 0, n), p(i, n, n), color=mau, stroke_width=1, stroke_opacity=0.4))
        luoi.add(Line(p(0, i, n), p(n, i, n), color=mau, stroke_width=1, stroke_opacity=0.4))
        luoi.add(Line(p(n, i, 0), p(n, i, n), color=mau, stroke_width=1, stroke_opacity=0.4))
        luoi.add(Line(p(n, 0, i), p(n, n, i), color=mau, stroke_width=1, stroke_opacity=0.4))
        luoi.add(Line(p(i, n, 0), p(i, n, n), color=mau, stroke_width=1, stroke_opacity=0.4))
        luoi.add(Line(p(0, n, i), p(n, n, i), color=mau, stroke_width=1, stroke_opacity=0.4))
    return VGroup(f_tren, f_trai, f_phai, luoi)


def tao_khoi_voxel(tap_diem, mau_bo, tam=TAM_LP, n=6):
    """Chỉ dựng các voxel bề mặt (lộ ít nhất 1 trong 3 mặt trước) theo đúng thứ tự chiều sâu."""
    s = set(tap_diem)
    lo = [
        pt for pt in s
        if (pt[0] + 1, pt[1], pt[2]) not in s
        or (pt[0], pt[1] + 1, pt[2]) not in s
        or (pt[0], pt[1], pt[2] + 1) not in s
    ]
    lo.sort(key=lambda t: (t[0] + t[1] + t[2], t[2], t[0]))
    return VGroup(*[tao_voxel(a, b, c, *mau_bo, tam=tam, n=n) for a, b, c in lo])


class XucXacTamGiac(KenVideo):

    def noi_dung(self):
        self.mo_dau()
        self.lap_phuong_va_bien_co_doi()
        self.lat_cat_va_tach_chop()
        self.ket_qua_va_ket()

    # ---------- Mở đầu: 3 xúc xắc + ví dụ 3-4-5 và 1-2-5 (s01 - s05) ----------
    def mo_dau(self):
        xx = VGroup(tao_xuc_xac(3, VANG), tao_xuc_xac(4, VANG), tao_xuc_xac(5, VANG)).arrange(RIGHT, buff=0.55)
        xx.move_to(UP * 4.55)
        self.am("lach_cach")
        self.play(LaggedStart(*[FadeIn(x, shift=DOWN * 0.3) for x in xx], lag_ratio=0.12), run_time=0.6)

        self.den("s02")
        # Tam giác 3 - 4 - 5 (tỉ lệ 0.72)
        sc = 0.72
        p0 = np.array([-1.44, 0.25, 0.0])
        p1 = p0 + RIGHT * (4 * sc)
        p2 = p0 + UP * (3 * sc)
        tg345 = VGroup(
            Line(p0, p1, color=LUC, stroke_width=6),
            Line(p0, p2, color=LUC, stroke_width=6),
            Line(p1, p2, color=LUC, stroke_width=6),
            chu("4", co=36, mau=LUC, dam=True).next_to(Line(p0, p1), DOWN, buff=0.16),
            chu("3", co=36, mau=LUC, dam=True).next_to(Line(p0, p2), LEFT, buff=0.18),
            chu("5", co=36, mau=LUC, dam=True).move_to((p1 + p2) / 2 + UR * 0.32),
        )
        ok_txt = chu("(3, 4, 5) → ghép được tam giác!", co=42, mau=LUC, dam=True).move_to(DOWN * 1.45)
        self.am("ding")
        self.play(Create(tg345[:3]), FadeIn(tg345[3:]), FadeIn(ok_txt), run_time=0.7)

        self.den("s03")
        xx_bad = VGroup(tao_xuc_xac(1, DO), tao_xuc_xac(2, DO), tao_xuc_xac(5, DO)).arrange(RIGHT, buff=0.55)
        xx_bad.move_to(UP * 4.55)
        # Bộ 1, 2, 5: đáy dài 5, hai cạnh 1 và 2 không chạm nhau
        b0 = np.array([-2.25, 0.55, 0.0])
        b1 = np.array([2.25, 0.55, 0.0])
        u = 4.5 / 5.0
        c_day = Line(b0, b1, color=DO, stroke_width=6)
        c_1 = Line(b0, b0 + np.array([u * np.cos(0.45), u * np.sin(0.45), 0]), color=VANG, stroke_width=6)
        c_2 = Line(b1, b1 + np.array([-2 * u * np.cos(0.35), 2 * u * np.sin(0.35), 0]), color=VANG, stroke_width=6)
        khong_khep = VGroup(
            c_day, c_1, c_2,
            chu("5", co=36, mau=DO, dam=True).next_to(c_day, DOWN, buff=0.16),
            chu("1", co=34, mau=VANG, dam=True).next_to(c_1, UP, buff=0.14),
            chu("2", co=34, mau=VANG, dam=True).next_to(c_2, UP, buff=0.14),
        )
        bad_txt = khoi(["(1, 2, 5) → quá ngắn,", "không khép nổi tam giác!"], co=42, mau=DO, dam=True).move_to(DOWN * 1.55)
        self.am("bup")
        self.play(
            Transform(xx, xx_bad),
            FadeOut(VGroup(tg345, ok_txt)),
            FadeIn(khong_khep), FadeIn(bad_txt),
            run_time=0.65,
        )

        self.den("s04")
        de = chu("P(tạo thành tam giác) = ?", co=48, mau=VANG, dam=True).move_to(DOWN * 2.85)
        self.hien(de, am="bup", run_time=0.4)

        self.den("s05")
        doan = chu("Đoán thử: lớn hơn hay nhỏ hơn 1/2?", co=42, mau=TRANG).next_to(de, DOWN, buff=0.5)
        self.hien(doan, am="pop", run_time=0.35)

    # ---------- Lập phương 6x6x6 + Biến cố đối 3 nhóm rời nhau (s06 - s15) ----------
    def lap_phuong_va_bien_co_doi(self):
        self.den("s06")
        self.sang()
        kg = tex(r"6 \times 6 \times 6 = 216", co=56, mau=VANG).move_to(UP * 5.85)
        self.am("ding")
        self.play(Write(kg), run_time=0.65)

        self.den("s07")
        khung = tao_khung_lp(TAM_LP, n=6, mau=XANH)
        la = tex("a", co=40, mau=VANG).next_to(iso_pt(6, 0, 0), DL, buff=0.18)
        lb = tex("b", co=40, mau=VANG).next_to(iso_pt(0, 6, 0), DR, buff=0.18)
        lc = tex("c", co=40, mau=VANG).next_to(iso_pt(0, 0, 6), UP, buff=0.14)
        self.am("vut")
        self.play(FadeIn(khung), FadeIn(VGroup(la, lb, lc)), run_time=0.65)

        self.den("s08")
        bdt = VGroup(
            tex(r"a+b>c,\quad b+c>a", co=42, mau=LUC),
            tex(r"c+a>b", co=42, mau=LUC),
        ).arrange(DOWN, buff=0.25).move_to(DOWN * 2.0)
        self.play(Write(bdt), run_time=0.7)

        self.den("s09")
        roi = khoi(["3 điều kiện cùng lúc", "→ đếm thẳng rất rối"], co=42, mau=DO).next_to(bdt, DOWN, buff=0.45)
        self.hien(roi, am="bup", run_time=0.35)

        self.den("s10")
        self.play(FadeOut(VGroup(bdt, roi)), run_time=0.25)
        doi = khoi(["Đếm ngược lại:", "KHÔNG thành tam giác"], co=42, mau=DO, dam=True).move_to(DOWN * 1.85)
        self.hien(doi, am="pop", run_time=0.35)

        self.den("s11")
        dk_ko = chu("1 cạnh ≥ tổng 2 cạnh kia", co=42, mau=VANG, dam=True).next_to(doi, DOWN, buff=0.38)
        self.hien(dk_ko, am="pop", run_time=0.35)

        self.den("s12")
        ba_nhom = VGroup(
            tex(r"a \ge b+c \quad|\quad b \ge a+c", co=40, mau=TRANG),
            tex(r"c \ge a+b", co=40, mau=TRANG),
        ).arrange(DOWN, buff=0.22).next_to(dk_ko, DOWN, buff=0.38)
        self.play(Write(ba_nhom), run_time=0.65)

        self.den("s13")
        self.play(FadeOut(VGroup(doi, dk_ko)), ba_nhom.animate.move_to(DOWN * 1.85), run_time=0.25)
        hoi_trung = khoi(["2 khả năng có xảy ra", "cùng lúc được không?"], co=42, mau=XANH).next_to(ba_nhom, DOWN, buff=0.45)
        self.hien(hoi_trung, am="pop", run_time=0.35)

        self.den("s14")
        self.play(FadeOut(hoi_trung), run_time=0.2)
        ko_the = VGroup(
            chu("Không thể!", co=44, mau=DO, dam=True),
            tex(r"a \ge b+c \Rightarrow a > b,\; a > c", co=40, mau=TRANG),
        ).arrange(DOWN, buff=0.25).next_to(ba_nhom, DOWN, buff=0.42)
        self.hien(ko_the, am="bup", run_time=0.4)

        self.den("s15")
        self.play(FadeOut(ko_the), run_time=0.25)
        roi_nhau = khoi(["3 nhóm hoàn toàn rời nhau", "→ đếm 1 nhóm rồi nhân 3"], co=44, mau=LUC, dam=True).next_to(ba_nhom, DOWN, buff=0.48)
        self.hien(roi_nhau, am="ding", run_time=0.45)

    # ---------- Lát cắt theo a + Tách 3 khối chóp bậc thang (s16 - s25) ----------
    def lat_cat_va_tach_chop(self):
        self.den("s16")
        self.sang()
        tieu = hang(
            chu("Nhóm 1:", co=44, mau=TRANG, dam=True),
            tex(r"a \ge b + c", co=52, mau=VANG),
        ).move_to(UP * 5.65)
        self.hien(tieu, am="pop", run_time=0.35)

        # Lưới 6x6 cho (b, c) ở giữa trên
        sz = 0.78
        x0, y0 = -2.34, 4.15
        o_luoi = {}
        nhom_luoi = VGroup()
        for r in range(6):      # c = 1..6 (từ trên xuống)
            for col in range(6):  # b = 1..6 (từ trái sang phải)
                sq = Square(side_length=sz - 0.05, color=XAM, fill_color=O_TOI, fill_opacity=0.9, stroke_width=2)
                sq.move_to([x0 + (col + 0.5) * sz, y0 - (r + 0.5) * sz, 0])
                o_luoi[(col + 1, r + 1)] = sq
                nhom_luoi.add(sq)
        nhan_b = VGroup(*[
            chu(str(k), co=28, mau=XAM).next_to(o_luoi[(k, 1)], UP, buff=0.14)
            for k in range(1, 7)
        ])
        nhan_c = VGroup(*[
            chu(str(k), co=28, mau=XAM).next_to(o_luoi[(1, k)], LEFT, buff=0.16)
            for k in range(1, 7)
        ])
        lb_t = tex("b", co=38, mau=XANH).next_to(nhan_b, RIGHT, buff=0.2)
        lc_t = tex("c", co=38, mau=XANH).next_to(nhan_c, DOWN, buff=0.15)
        self.play(FadeIn(nhom_luoi), FadeIn(VGroup(nhan_b, nhan_c, lb_t, lc_t)), run_time=0.55)

        self.den("s17")
        lbl_a = chu("Lát cắt a = 2", co=44, mau=VANG, dam=True).move_to(DOWN * 1.15)
        self.hien(lbl_a, am="pop", run_time=0.3)

        self.den("s18")
        self.am("tick")
        self.play(o_luoi[(1, 1)].animate.set_fill(DO, opacity=0.95).set_stroke(VANG, width=3), run_time=0.35)
        dem_txt = chu("1 ô  (b = 1, c = 1)", co=40, mau=TRANG).next_to(lbl_a, DOWN, buff=0.4)
        self.hien(dem_txt, am=None, run_time=0.3)

        self.den("s19")
        self.am("tick")
        self.play(
            Transform(lbl_a, chu("Lát cắt a = 3", co=44, mau=VANG, dam=True).move_to(DOWN * 1.15)),
            Transform(dem_txt, chu("3 ô xếp góc tam giác", co=40, mau=TRANG).next_to(lbl_a, DOWN, buff=0.4)),
            o_luoi[(2, 1)].animate.set_fill(DO, opacity=0.95).set_stroke(VANG, width=3),
            o_luoi[(1, 2)].animate.set_fill(DO, opacity=0.95).set_stroke(VANG, width=3),
            run_time=0.5,
        )

        self.den("s20")
        tong_day = tex(r"1 + 3 + 6 + 10 + 15", co=46, mau=VANG).next_to(dem_txt, DOWN, buff=0.45)
        for a_val, so_o in ((4, 6), (5, 10), (6, 15)):
            moi_o = [
                o_luoi[(b, c)].animate.set_fill(DO, opacity=0.95).set_stroke(VANG, width=3)
                for b in range(1, 7) for c in range(1, 7) if b + c == a_val
            ]
            self.am("tick")
            self.play(
                Transform(lbl_a, chu(f"Lát cắt a = {a_val}  →  {so_o} ô", co=42, mau=VANG, dam=True).move_to(DOWN * 1.15)),
                *moi_o,
                run_time=0.38,
            )
        self.play(Write(tong_day), run_time=0.55)

        self.den("s21")
        # Ghép 5 tầng thành khối chóp bậc thang 35 ô (isometric)
        self.play(FadeOut(VGroup(nhom_luoi, nhan_b, nhan_c, lb_t, lc_t, lbl_a, dem_txt, tieu)),
                  tong_day.animate.move_to(DOWN * 2.15), run_time=0.35)

        g1_pts = [(a - 1, b - 1, c - 1) for a in range(1, 7) for b in range(1, 7) for c in range(1, 7) if a >= b + c]
        g2_pts = [(a - 1, b - 1, c - 1) for a in range(1, 7) for b in range(1, 7) for c in range(1, 7) if b >= a + c]
        g3_pts = [(a - 1, b - 1, c - 1) for a in range(1, 7) for b in range(1, 7) for c in range(1, 7) if c >= a + b]
        bad_all = set(g1_pts) | set(g2_pts) | set(g3_pts)
        loi_pts = [(a, b, c) for a in range(6) for b in range(6) for c in range(6) if (a, b, c) not in bad_all]

        mau_do = ("#FF8585", "#F07070", "#C94D4D")
        mau_cam = ("#FFD166", "#F4A261", "#D97C36")
        mau_tim = ("#C59BFF", "#9E6FF5", "#7649C7")
        mau_luc = ("#8FE6B3", "#6FD39A", "#46A874")

        chop1 = tao_khoi_voxel(g1_pts, mau_do, tam=TAM_LP)
        chop2 = tao_khoi_voxel(g2_pts, mau_cam, tam=TAM_LP)
        chop3 = tao_khoi_voxel(g3_pts, mau_tim, tam=TAM_LP)
        loi_giua = tao_khoi_voxel(loi_pts, mau_luc, tam=TAM_LP)
        khung_lp = tao_khung_lp(TAM_LP, n=6, mau=XANH)

        ba_lam = tex(r"= 35", co=54, mau=DO).next_to(tong_day, DOWN, buff=0.35)
        self.am("ding")
        self.play(FadeIn(chop1, scale=0.9), Write(ba_lam), run_time=0.7)

        self.den("s22")
        self.play(FadeIn(khung_lp), chop1.animate.shift(U_A * 1.4), run_time=0.65)

        self.den("s23")
        self.am("pop")
        self.play(FadeIn(chop2), FadeIn(chop3), run_time=0.55)

        self.den("s24")
        self.play(FadeOut(VGroup(tong_day, ba_lam)), run_time=0.2)
        mat_105 = hang(
            chu("3 khối chóp:", co=40, mau=DO, dam=True),
            tex(r"3 \times 35 = 105", co=46, mau=DO),
        ).move_to(DOWN * 2.45)
        self.am("vut")
        self.play(
            chop1.animate.shift(U_A * 0.8),
            chop2.animate.shift(U_B * 2.2),
            chop3.animate.shift(U_C * 2.0),
            FadeIn(mat_105),
            run_time=0.75,
        )

        self.den("s25")
        con_111 = hang(
            chu("Phần lõi:", co=40, mau=LUC, dam=True),
            tex(r"216 - 105 = 111", co=46, mau=LUC),
        ).next_to(mat_105, DOWN, buff=0.45)
        self.am("ding")
        self.play(FadeOut(VGroup(chop1, chop2, chop3)), FadeIn(loi_giua), FadeIn(con_111), run_time=0.75)

    # ---------- Kết quả & Kết (s26 - s29) ----------
    def ket_qua_va_ket(self):
        self.den("s26")
        self.sang()
        tieu = chu("Xác suất 3 số lập thành tam giác", co=44, mau=XAM).move_to(UP * 5.2)
        kq = tex(r"P = \frac{111}{216} = \frac{37}{72}", co=60, mau=VANG).next_to(tieu, DOWN, buff=0.85)
        self.hien(tieu, am="pop", run_time=0.3)
        self.am("cao_trao")
        self.play(Write(kq), run_time=0.75)
        khung_kq = SurroundingRectangle(kq, color=VANG, buff=0.25, corner_radius=0.12)
        self.am("ding")
        self.play(Create(khung_kq), run_time=0.35)

        self.den("s27")
        xap_xi = tex(r"\approx 0,51 \;\; (51\%)", co=52, mau=LUC).next_to(khung_kq, DOWN, buff=0.6)
        khung = Rectangle(width=6.8, height=0.8, color=XAM, stroke_width=3).next_to(xap_xi, DOWN, buff=0.7)
        thanh = Rectangle(
            width=0.01, height=0.8, color=VANG, fill_color=VANG, fill_opacity=0.9, stroke_width=0
        ).align_to(khung, LEFT).move_to(khung.get_left() + RIGHT * 0.005)
        vach = DashedLine(
            khung.get_center() + UP * 0.52, khung.get_center() + DOWN * 0.52,
            color=TRANG, stroke_width=3,
        )
        nua = chu("50%", co=36, mau=TRANG).next_to(vach, DOWN, buff=0.18)
        self.play(Write(xap_xi), Create(khung), Create(vach), FadeIn(nua), run_time=0.55)
        self.add(thanh)
        self.play(thanh.animate.stretch_to_fit_width(6.8 * (37 / 72)).align_to(khung, LEFT), run_time=0.75)
        nhinh = chu("Nhỉnh hơn một nửa một chút!", co=44, mau=VANG, dam=True).next_to(nua, DOWN, buff=0.5)
        self.hien(nhinh, am="ding", run_time=0.35)

        self.den("s28")
        self.sang()
        xx4 = VGroup(*[
            VGroup(
                RegularPolygon(n=3, color=VANG, fill_color=O_TOI, fill_opacity=0.9, stroke_width=3.5).scale(0.68),
                chu(str(k), co=36, mau=VANG, dam=True).shift(DOWN * 0.14),
            )
            for k in (1, 2, 4)
        ]).arrange(RIGHT, buff=0.6).move_to(UP * 3.55)
        self.play(LaggedStart(*[FadeIn(x, scale=0.8) for x in xx4], lag_ratio=0.12), run_time=0.5)
        hoi = khoi(
            ["Đổi thành 3 xúc xắc 4 mặt", "(từ 1 đến 4).", "Xác suất lập thành tam giác", "là bao nhiêu?"],
            co=44, dam=True,
        ).next_to(xx4, DOWN, buff=0.75)
        self.hien(hoi, am="bup", run_time=0.45)

        self.den("s29")
        self.hien(the("Bình luận nhé!", VANG, co=56).next_to(hoi, DOWN, buff=0.9), am="ding")
