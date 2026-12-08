"""Video 20: Tin đồn qua 3 đứa bạn (uy tín 2/3) — C khẳng định Có, xác suất ban đầu đúng là Có?"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
from ken_video import *     # noqa: E402,F403

Y_CHUOI = 2.65
X_NODE = [-2.85, -0.95, 0.95, 2.85]


def tao_nguoi(ten, x, y=Y_CHUOI, mau=XANH):
    vong = Circle(radius=0.48, color=mau, fill_color=O_TOI, fill_opacity=0.95, stroke_width=4).move_to([x, y, 0])
    chu_t = chu(ten, co=36, mau=TRANG, dam=True).move_to(vong)
    return VGroup(vong, chu_t)


def tao_the_tin(chu_tin, mau_nen):
    hop = RoundedRectangle(
        corner_radius=0.14, width=1.65, height=0.72,
        color=TRANG, fill_color=mau_nen, fill_opacity=0.95, stroke_width=3,
    )
    txt = chu(chu_tin, co=34, mau=NEN, dam=True).move_to(hop)
    return VGroup(hop, txt)


def tao_nhanh(mau_ba, ten_mau_vien=XANH):
    """Một thẻ nhỏ gồm 3 chấm biểu thị Thật (LUC) / Dối (DO) của A, B, C."""
    khung = RoundedRectangle(
        corner_radius=0.1, width=1.68, height=0.66,
        color=ten_mau_vien, fill_color=O_TOI, fill_opacity=0.95, stroke_width=2.5,
    )
    chams = VGroup(*[
        VGroup(
            Circle(radius=0.19, color=m, fill_color=m, fill_opacity=0.95, stroke_width=1.5),
            chu("T" if m == LUC else "D", co=22, mau=NEN, dam=True),
        )
        for m in mau_ba
    ]).arrange(RIGHT, buff=0.14).move_to(khung)
    return VGroup(khung, chams)


class TinDonBaBan(KenVideo):

    def noi_dung(self):
        self.mo_dau_va_lat_the()
        self.tam_nhanh_hai_cot()
        self.bayes_va_ket()

    # ---------- Mở đầu + Truyền tin + Lật thẻ (s01 - s13) ----------
    def mo_dau_va_lat_the(self):
        self.node_a = tao_nguoi("A", X_NODE[1])
        self.node_b = tao_nguoi("B", X_NODE[2])
        self.node_c = tao_nguoi("C", X_NODE[3])
        self.m_ab = Arrow(self.node_a.get_right(), self.node_b.get_left(), buff=0.12, color=XAM, stroke_width=4)
        self.m_bc = Arrow(self.node_b.get_right(), self.node_c.get_left(), buff=0.12, color=XAM, stroke_width=4)
        uy_tin = VGroup(*[
            chu("67%", co=34, mau=LUC, dam=True).next_to(n, UP, buff=0.22)
            for n in (self.node_a, self.node_b, self.node_c)
        ])

        self.am("pop")
        self.play(
            LaggedStart(
                FadeIn(self.node_a), GrowArrow(self.m_ab),
                FadeIn(self.node_b), GrowArrow(self.m_bc),
                FadeIn(self.node_c),
                lag_ratio=0.12,
            ),
            run_time=0.85,
        )
        self.play(FadeIn(uy_tin, shift=UP * 0.15), run_time=0.35)

        self.den("s02")
        hoi_mo = khoi(["Tin tới người cuối", "còn đáng tin bao nhiêu %?"], co=46, mau=VANG, dam=True).move_to(DOWN * 1.4)
        self.hien(hoi_mo, am="bup", run_time=0.4)

        self.den("s03")
        self.play(FadeOut(VGroup(hoi_mo, uy_tin)), run_time=0.25)
        self.node_lt = tao_nguoi("LT", X_NODE[0], mau=VANG)
        self.m_la = Arrow(self.node_lt.get_right(), self.node_a.get_left(), buff=0.12, color=XAM, stroke_width=4)
        hai_kn = hang(
            the("CÓ (50%)", LUC, NEN, co=36),
            the("KHÔNG (50%)", DO, NEN, co=36),
            buff=0.4,
        ).move_to(DOWN * 1.2)
        self.am("pop")
        self.play(FadeIn(self.node_lt, shift=RIGHT * 0.2), FadeIn(hai_kn), run_time=0.5)

        self.den("s04")
        self.am("vut")
        self.play(GrowArrow(self.m_la), run_time=0.35)
        self.play(
            Indicate(self.node_a, color=VANG),
            Indicate(self.node_b, color=VANG),
            Indicate(self.node_c, color=VANG),
            run_time=0.65,
        )

        self.den("s05")
        self.play(FadeOut(hai_kn), run_time=0.2)
        xs_that = hang(chu("Nói thật:", co=40, mau=LUC, dam=True), tex(r"\frac{2}{3}", co=44, mau=LUC))
        xs_doi = hang(chu("Nói ngược:", co=40, mau=DO, dam=True), tex(r"\frac{1}{3}", co=44, mau=DO))
        xs_nhom = VGroup(xs_that, xs_doi).arrange(DOWN, buff=0.35).move_to(DOWN * 1.4)
        self.hien(xs_nhom, am="pop", run_time=0.45)

        self.den("s06")
        c_noi = the("CÓ!", VANG, NEN, co=44).next_to(self.node_c, UP, buff=0.45)
        self.hien(c_noi, am="ding", run_time=0.4)

        self.den("s07")
        self.play(FadeOut(xs_nhom), run_time=0.2)
        de_chot = khoi(["P(Ban đầu CÓ | C nói CÓ) = ?"], co=44, mau=VANG, dam=True).move_to(DOWN * 1.2)
        self.hien(de_chot, am="bup", run_time=0.4)

        self.den("s08")
        doan = chu("Đoán thử: tầm 70% không?", co=44, mau=XAM).next_to(de_chot, DOWN, buff=0.55)
        self.hien(doan, am="pop", run_time=0.35)

        # --- Mô phỏng lật thẻ tin ---
        self.den("s09")
        self.play(FadeOut(VGroup(de_chot, doan, c_noi)), run_time=0.25)
        the_tin = tao_the_tin("CÓ", LUC).move_to([X_NODE[0], Y_CHUOI - 1.45, 0])
        self.hien(the_tin, am="pop", run_time=0.35)

        self.den("s10")
        # 1 đứa nói dối (B)
        self.play(
            self.node_a[0].animate.set_stroke(LUC),
            self.node_b[0].animate.set_stroke(DO),
            self.node_c[0].animate.set_stroke(LUC),
            run_time=0.25,
        )
        self.play(the_tin.animate.move_to([X_NODE[2], Y_CHUOI - 1.45, 0]), run_time=0.45)
        the_khong = tao_the_tin("KHÔNG", DO).move_to([X_NODE[2], Y_CHUOI - 1.45, 0])
        self.am("bup")
        self.play(Transform(the_tin, the_khong), run_time=0.35)
        chu_1d = chu("1 đứa nói dối → thẻ bị lật ngược!", co=42, mau=DO, dam=True).move_to(DOWN * 1.9)
        self.hien(chu_1d, am=None, run_time=0.3)

        self.den("s11")
        self.play(FadeOut(chu_1d), run_time=0.2)
        the_co_lai = tao_the_tin("CÓ", LUC).move_to([X_NODE[0], Y_CHUOI - 1.45, 0])
        self.play(
            Transform(the_tin, the_co_lai),
            self.node_c[0].animate.set_stroke(DO),
            run_time=0.35,
        )
        hoi_2d = chu("Nếu 2 đứa nói dối (B và C)?", co=42, mau=VANG).move_to(DOWN * 1.9)
        self.hien(hoi_2d, am="pop", run_time=0.3)

        self.den("s12")
        self.play(the_tin.animate.move_to([X_NODE[2], Y_CHUOI - 1.45, 0]), run_time=0.35)
        self.am("tick")
        self.play(Transform(the_tin, tao_the_tin("KHÔNG", DO).move_to([X_NODE[2], Y_CHUOI - 1.45, 0])), run_time=0.28)
        self.play(the_tin.animate.move_to([X_NODE[3], Y_CHUOI - 1.45, 0]), run_time=0.35)
        self.am("ding")
        self.play(Transform(the_tin, tao_the_tin("CÓ", LUC).move_to([X_NODE[3], Y_CHUOI - 1.45, 0])), run_time=0.28)

        self.den("s13")
        self.play(FadeOut(hoi_2d), run_time=0.2)
        chot_chan = khoi(
            ["Tin giữ nguyên khi", "số đứa nói dối CHẴN (0 hoặc 2)"],
            co=42, mau=LUC, dam=True,
        ).move_to(DOWN * 2.2)
        self.hien(chot_chan, am="ding", run_time=0.45)

    # ---------- 8 nhánh gom thành 2 cột (s14 - s19) ----------
    def tam_nhanh_hai_cot(self):
        self.den("s14")
        self.sang()
        tieu = chu("8 khả năng của 3 bạn (A, B, C)", co=46, mau=VANG, dam=True).move_to(UP * 5.75)
        self.hien(tieu, am="pop", run_time=0.3)

        # 4 nhánh giữ nguyên (chẵn dối) + 4 nhánh bị đảo (lẻ dối)
        ds_giu = [
            (LUC, LUC, LUC),
            (LUC, DO, DO),
            (DO, LUC, DO),
            (DO, DO, LUC),
        ]
        ds_dao = [
            (DO, LUC, LUC),
            (LUC, DO, LUC),
            (LUC, LUC, DO),
            (DO, DO, DO),
        ]
        n_giu = [tao_nhanh(m, LUC) for m in ds_giu]
        n_dao = [tao_nhanh(m, DO) for m in ds_dao]
        luoi = VGroup(*n_giu, *n_dao).arrange_in_grid(rows=2, cols=4, buff=0.22).move_to(UP * 3.3)
        self.play(LaggedStart(*[FadeIn(c, scale=0.8) for c in luoi], lag_ratio=0.06), run_time=0.7)

        self.den("s15")
        self.play(Indicate(n_giu[0], color=VANG), run_time=0.35)
        ct_0d = hang(
            chu("0 dối:", co=42, mau=LUC, dam=True),
            tex(r"\left(\frac{2}{3}\right)^3 = \frac{8}{27}", co=44, mau=VANG),
        ).move_to(UP * 0.7)
        self.am("ding")
        self.play(FadeIn(ct_0d[0]), Write(ct_0d[1]), run_time=0.65)

        self.den("s16")
        self.play(*[Indicate(n_giu[i], color=VANG) for i in (1, 2, 3)], run_time=0.35)
        ct_2d_t = chu("3 nhánh có 2 dối, mỗi nhánh:", co=40, mau=TRANG).next_to(ct_0d, DOWN, buff=0.45)
        ct_2d_f = tex(r"\frac{2}{3}\left(\frac{1}{3}\right)^2 = \frac{2}{27}", co=44, mau=VANG).next_to(ct_2d_t, DOWN, buff=0.3)
        ct_2d = VGroup(ct_2d_t, ct_2d_f)
        self.am("pop")
        self.play(FadeIn(ct_2d_t), Write(ct_2d_f), run_time=0.65)

        self.den("s17")
        self.play(FadeOut(VGroup(tieu, ct_0d, ct_2d)), run_time=0.25)
        # Xếp 4 nhánh giữ nguyên thành cột trái, 4 nhánh bị đảo thành cột phải
        td_trai = chu("Giữ nguyên", co=42, mau=LUC, dam=True).move_to([-2.0, 5.55, 0])
        td_phai = chu("Bị đảo tin", co=42, mau=DO, dam=True).move_to([2.0, 5.55, 0])
        self.am("vut")
        self.play(
            FadeIn(td_trai),
            *[n_giu[i].animate.move_to([-2.0, 4.45 - i * 0.85, 0]) for i in range(4)],
            *[n_dao[i].animate.move_to([2.0, 4.45 - i * 0.85, 0]) for i in range(4)],
            run_time=0.6,
        )
        tg_a = tex(r"\frac{8}{27} + 3\cdot\frac{2}{27}", co=36, mau=TRANG).move_to([-2.0, 0.95, 0])
        tg_b = tex(r"= \frac{14}{27}", co=44, mau=LUC).next_to(tg_a, DOWN, buff=0.22)
        tong_giu = VGroup(tg_a, tg_b)
        self.am("ding")
        self.play(Write(tg_a), Write(tg_b), run_time=0.65)

        self.den("s18")
        td_a = tex(r"3\cdot\frac{4}{27} + \frac{1}{27}", co=36, mau=TRANG).move_to([2.0, 0.95, 0])
        td_b = tex(r"= \frac{13}{27}", co=44, mau=DO).next_to(td_a, DOWN, buff=0.22)
        tong_dao = VGroup(td_a, td_b)
        self.am("pop")
        self.play(FadeIn(td_phai), Write(td_a), Write(td_b), run_time=0.65)

        self.den("s19")
        # Dọn công thức tổng cũ để nửa dưới thoáng cho 2 cột biểu đồ
        self.play(FadeOut(VGroup(tong_giu, tong_dao)), run_time=0.25)
        day_y = -4.55
        c1 = Rectangle(width=1.6, height=2.6 * (14 / 15), color=LUC, fill_color=LUC, fill_opacity=0.85, stroke_width=2)
        c1.move_to([-1.6, day_y + c1.height / 2, 0])
        c2 = Rectangle(width=1.6, height=2.6 * (13 / 15), color=DO, fill_color=DO, fill_opacity=0.85, stroke_width=2)
        c2.move_to([1.6, day_y + c2.height / 2, 0])
        l1 = tex(r"\frac{14}{27}", co=44, mau=LUC).next_to(c1, UP, buff=0.18)
        l2 = tex(r"\frac{13}{27}", co=44, mau=DO).next_to(c2, UP, buff=0.18)
        suyt = chu("Suýt soát bằng nhau!", co=44, mau=VANG, dam=True).move_to(DOWN * 5.35)
        self.am("bup")
        self.play(
            GrowFromEdge(c1, DOWN), GrowFromEdge(c2, DOWN),
            FadeIn(l1), FadeIn(l2), FadeIn(suyt),
            run_time=0.75,
        )

    # ---------- Tính Bayes + So sánh đồng xu + Kết (s20 - s27) ----------
    def bayes_va_ket(self):
        self.den("s20")
        self.sang()
        c_khang = the("C khẳng định: CÓ!", VANG, NEN, co=44).move_to(UP * 5.55)
        self.hien(c_khang, am="pop", run_time=0.35)

        self.den("s21")
        nh1 = hang(
            the("CÓ", LUC, NEN, co=36),
            chu("→ giữ nguyên:", co=38, mau=TRANG),
            tex(r"\frac{1}{2}\cdot\frac{14}{27}", co=42, mau=LUC),
            buff=0.2,
        ).next_to(c_khang, DOWN, buff=0.75)
        nh2 = hang(
            the("KHÔNG", DO, NEN, co=36),
            chu("→ bị đảo:", co=38, mau=TRANG),
            tex(r"\frac{1}{2}\cdot\frac{13}{27}", co=42, mau=DO),
            buff=0.2,
        ).next_to(nh1, DOWN, buff=0.45)
        self.am("pop")
        self.play(FadeIn(nh1, shift=UP * 0.15), run_time=0.45)
        self.play(FadeIn(nh2, shift=UP * 0.15), run_time=0.45)

        self.den("s22")
        ct_b = tex(
            r"P = \frac{\frac{1}{2}\cdot\frac{14}{27}}{\frac{1}{2}\cdot\frac{14}{27} + \frac{1}{2}\cdot\frac{13}{27}}",
            co=44, mau=TRANG,
        ).next_to(nh2, DOWN, buff=0.65)
        self.play(Write(ct_b), run_time=0.7)
        triet = chu("Hai số 1/2 tự triệt tiêu!", co=40, mau=VANG, dam=True).next_to(ct_b, DOWN, buff=0.35)
        self.hien(triet, am="bup", run_time=0.35)

        self.den("s23")
        self.play(FadeOut(triet), run_time=0.2)
        kq = tex(r"P = \frac{14}{27} \approx 0,52", co=56, mau=VANG).next_to(ct_b, DOWN, buff=0.55)
        self.am("cao_trao")
        self.play(Write(kq), run_time=0.75)
        khung_kq = SurroundingRectangle(kq, color=VANG, buff=0.22, corner_radius=0.12)
        self.am("ding")
        self.play(Create(khung_kq), run_time=0.3)

        self.den("s24")
        self.play(FadeOut(VGroup(c_khang, nh1, nh2, ct_b)), VGroup(kq, khung_kq).animate.move_to(UP * 4.4), run_time=0.4)
        khung = Rectangle(width=6.8, height=0.82, color=XAM, stroke_width=3).move_to(UP * 1.4)
        thanh = Rectangle(
            width=6.8 * 0.67, height=0.82, color=LUC, fill_color=LUC, fill_opacity=0.85, stroke_width=0
        ).align_to(khung, LEFT).move_to(khung.get_left() + RIGHT * (6.8 * 0.67 / 2))
        nhan_tut = chu("67% → 52%", co=50, mau=VANG, dam=True).next_to(khung, UP, buff=0.4)
        self.play(Create(khung), FadeIn(thanh), FadeIn(nhan_tut), run_time=0.45)
        self.am("vut")
        self.play(
            thanh.animate.stretch_to_fit_width(6.8 * (14 / 27)).align_to(khung, LEFT).set_fill(VANG),
            run_time=0.85,
        )

        self.den("s25")
        vach = DashedLine(
            khung.get_center() + UP * 0.55, khung.get_center() + DOWN * 0.55,
            color=DO, stroke_width=4,
        )
        xu = chu("50% — gần như tung đồng xu!", co=44, mau=DO, dam=True).next_to(khung, DOWN, buff=0.7)
        self.am("ding")
        self.play(Create(vach), FadeIn(xu, shift=UP * 0.15), run_time=0.5)

        self.den("s26")
        self.sang()
        # Chuỗi 4 bạn A -> B -> C -> D
        bon_ban = VGroup(*[tao_nguoi(t, -2.7 + i * 1.8, y=3.6, mau=XANH) for i, t in enumerate("ABCD")])
        self.play(LaggedStart(*[FadeIn(n, scale=0.8) for n in bon_ban], lag_ratio=0.1), run_time=0.55)
        hoi = khoi(
            ["Nếu tin truyền qua 4 đứa bạn,", "xác suất sự thật ban đầu", "đúng là Có còn bao nhiêu?"],
            co=46, dam=True,
        ).next_to(bon_ban, DOWN, buff=0.9)
        self.hien(hoi, am="bup", run_time=0.45)

        self.den("s27")
        self.hien(the("Bình luận nhé!", VANG, co=56).next_to(hoi, DOWN, buff=0.95), am="ding")
