"""Bài toán chia kẹo Euler: bản chất vách ngăn và cách quy đổi các dạng."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
from ken_video import *     # noqa: E402,F403


def vien_keo(mau=VANG, r=0.25):
    """Một viên kẹo tròn có chấm phản sáng."""
    than = Circle(radius=r, color=TRANG, fill_color=mau, fill_opacity=0.95, stroke_width=2)
    sang = Dot(point=than.get_center() + UL * (r * 0.35), radius=r * 0.2, color=TRANG, fill_opacity=0.65)
    return VGroup(than, sang)


def hang_keo(n, y=2.0, mau=VANG, r=0.25, dx=0.85):
    """Tạo hàng n viên kẹo căn giữa tại độ cao y."""
    x0 = -(n - 1) * dx / 2
    ds = [vien_keo(mau=mau, r=r).move_to([x0 + i * dx, y, 0]) for i in range(n)]
    return VGroup(*ds)


def vach_ngan(cao=1.15, mau=XANH):
    """Thanh vách ngăn dọc bo tròn hai đầu."""
    return RoundedRectangle(
        corner_radius=0.05, width=0.11, height=cao,
        color=mau, fill_color=mau, fill_opacity=1, stroke_width=0,
    )


def khe_giua(keo_group, r=0.075, mau=XANH):
    """Danh sách chấm đánh dấu các khoảng trống giữa các viên kẹo."""
    cham = []
    for i in range(len(keo_group) - 1):
        p = (keo_group[i].get_center() + keo_group[i + 1].get_center()) / 2
        cham.append(Dot(p, radius=r, color=mau))
    return VGroup(*cham)


def o_ban(ten, mau, w=2.1, h=1.15):
    """Ô đại diện một người nhận kẹo."""
    hop = RoundedRectangle(
        corner_radius=0.16, width=w, height=h,
        color=mau, fill_color=O_TOI, fill_opacity=0.9, stroke_width=3,
    )
    nhan = chu(ten, co=34, mau=mau, dam=True).next_to(hop, DOWN, buff=0.14)
    return VGroup(hop, nhan)


class ChiaKeoEuler(KenVideo):

    def noi_dung(self):
        self.mo_dau()
        self.bai_goc()
        self.dang_bang_khong()
        self.dang_can_duoi()
        self.dang_be_hon_bang()
        self.ket()

    # ---------- Mở đầu (s01 - s03) ----------
    def mo_dau(self):
        # 3 bài toán trông khác nhau
        k_nho = VGroup(*[vien_keo(VANG, r=0.18) for _ in range(3)]).arrange(RIGHT, buff=0.12)
        h1 = VGroup(k_nho, chu("Chia kẹo", co=40, mau=TRANG).next_to(k_nho, DOWN, buff=0.28))

        pt_nho = tex("x+y+z=7", co=34, mau=XANH)
        h2 = VGroup(pt_nho, chu("Đếm nghiệm", co=40, mau=TRANG).next_to(pt_nho, DOWN, buff=0.28))

        gio_than = Polygon([-0.55, 0.2, 0], [0.55, 0.2, 0], [0.4, -0.32, 0], [-0.4, -0.32, 0],
                           color=LUC, fill_color=LUC, fill_opacity=0.35, stroke_width=3.5)
        gio_quai = Arc(radius=0.32, start_angle=0, angle=PI, color=LUC, stroke_width=3.5).move_to([0, 0.34, 0])
        gio = VGroup(gio_than, gio_quai)
        h3 = VGroup(gio, chu("Chọn đồ", co=40, mau=TRANG).next_to(gio, DOWN, buff=0.22))

        ba_hinh = VGroup(h1, h2, h3).arrange(RIGHT, buff=0.45).move_to(UP * 1.8)
        if ba_hinh.width > 7.5:
            ba_hinh.scale_to_fit_width(7.5)

        self.am("pop")
        self.play(LaggedStart(*[FadeIn(h, shift=UP * 0.25) for h in ba_hinh], lag_ratio=0.18), run_time=0.85)

        self.den("s02")
        keo = hang_keo(7, y=1.3, mau=VANG, r=0.27, dx=0.92)
        v1 = vach_ngan(1.15, XANH).move_to((keo[1].get_center() + keo[2].get_center()) / 2)
        v2 = vach_ngan(1.15, XANH).move_to((keo[4].get_center() + keo[5].get_center()) / 2)
        self.am("vut")
        self.play(ReplacementTransform(ba_hinh, keo), run_time=0.65)
        self.am("tick")
        self.play(
            FadeIn(v1, shift=DOWN * 0.5),
            FadeIn(v2, shift=DOWN * 0.5),
            run_time=0.45,
        )
        mo_ta = chu("Xếp kẹo → đặt vách ngăn", co=44, mau=VANG, dam=True).move_to(DOWN * 1.2)
        self.hien(mo_ta, am=None, run_time=0.35)

        self.den("s03")
        tieu = chu("Bài toán chia kẹo Euler", co=52, mau=TRANG, dam=True).move_to(UP * 4.2)
        self.hien(tieu, am="ding", run_time=0.45)

    # ---------- Phần 1: Bài toán gốc (s04 - s15) ----------
    def bai_goc(self):
        self.den("s04")
        self.sang()

        keo = hang_keo(7, y=2.6, mau=VANG, r=0.27, dx=0.92)
        nhan_keo = chu("7 viên kẹo giống hệt nhau", co=42, mau=VANG, dam=True).next_to(keo, UP, buff=0.65)
        b1 = o_ban("Bạn 1", LUC, w=2.0, h=1.05)
        b2 = o_ban("Bạn 2", XANH, w=2.0, h=1.05)
        b3 = o_ban("Bạn 3", VANG, w=2.0, h=1.05)
        ba_ban = VGroup(b1, b2, b3).arrange(RIGHT, buff=0.4).move_to(DOWN * 0.7)
        pt = tex(r"x_1 + x_2 + x_3 = 7 \quad (x_i \ge 1)", co=42, mau=TRANG).move_to(DOWN * 2.8)

        self.am("pop")
        self.play(
            LaggedStart(*[FadeIn(k, scale=0.7) for k in keo], lag_ratio=0.06),
            FadeIn(nhan_keo),
            run_time=0.65,
        )
        self.play(FadeIn(ba_ban, shift=UP * 0.2), Write(pt), run_time=0.65)

        self.den("s05")
        self.play(
            FadeOut(nhan_keo),
            keo.animate.move_to(UP * 2.1),
            ba_ban.animate.move_to(DOWN * 1.5),
            pt.animate.move_to(DOWN * 3.5),
            run_time=0.45,
        )

        self.den("s06")
        khe = khe_giua(keo, r=0.085, mau=XANH)
        nhan_khe = chu("6 khoảng trống", co=44, mau=XANH, dam=True).next_to(keo, UP, buff=0.7)
        self.am("tick")
        self.play(
            LaggedStart(*[FadeIn(c, scale=1.5) for c in khe], lag_ratio=0.08),
            FadeIn(nhan_khe, shift=UP * 0.15),
            run_time=0.65,
        )

        self.den("s07")
        v1 = vach_ngan(1.2, XANH).move_to(khe[1].get_center())
        v2 = vach_ngan(1.2, XANH).move_to(khe[4].get_center())
        self.am("bup")
        self.play(
            FadeIn(v1, shift=DOWN * 0.7),
            FadeIn(v2, shift=DOWN * 0.7),
            run_time=0.5,
        )

        self.den("s08")
        br1 = Brace(keo[0:2], DOWN, buff=0.22, color=LUC)
        br2 = Brace(keo[2:5], DOWN, buff=0.22, color=XANH)
        br3 = Brace(keo[5:7], DOWN, buff=0.22, color=VANG)
        n1 = chu("2", co=44, mau=LUC, dam=True).next_to(br1, DOWN, buff=0.12)
        n2 = chu("3", co=44, mau=XANH, dam=True).next_to(br2, DOWN, buff=0.12)
        n3 = chu("2", co=44, mau=VANG, dam=True).next_to(br3, DOWN, buff=0.12)
        pt_so = tex("2 + 3 + 2 = 7", co=52, mau=VANG).move_to(DOWN * 3.5)
        self.am("pop")
        self.play(
            FadeIn(VGroup(br1, br2, br3, n1, n2, n3)),
            ReplacementTransform(pt, pt_so),
            run_time=0.6,
        )

        self.den("s09")
        d_it = chu("Mỗi phần ít nhất 1 viên", co=42, mau=LUC, dam=True).move_to(DOWN * 4.8)
        self.play(Indicate(v1, color=VANG), Indicate(v2, color=VANG), FadeIn(d_it, shift=UP * 0.15), run_time=0.6)

        self.den("s10")
        # Dịch vách sang khe 0 và khe 3 -> 1, 3, 3
        br1_b = Brace(keo[0:1], DOWN, buff=0.22, color=LUC)
        br2_b = Brace(keo[1:4], DOWN, buff=0.22, color=XANH)
        br3_b = Brace(keo[4:7], DOWN, buff=0.22, color=VANG)
        n1_b = chu("1", co=44, mau=LUC, dam=True).next_to(br1_b, DOWN, buff=0.12)
        n2_b = chu("3", co=44, mau=XANH, dam=True).next_to(br2_b, DOWN, buff=0.12)
        n3_b = chu("3", co=44, mau=VANG, dam=True).next_to(br3_b, DOWN, buff=0.12)
        pt_b = tex("1 + 3 + 3 = 7", co=52, mau=VANG).move_to(DOWN * 3.5)
        self.am("vut")
        self.play(
            v1.animate.move_to(khe[0].get_center()),
            v2.animate.move_to(khe[3].get_center()),
            ReplacementTransform(VGroup(br1, br2, br3, n1, n2, n3), VGroup(br1_b, br2_b, br3_b, n1_b, n2_b, n3_b)),
            ReplacementTransform(pt_so, pt_b),
            run_time=0.65,
        )
        # Dịch tiếp sang khe 2 và khe 5 -> 3, 3, 1
        br1_c = Brace(keo[0:3], DOWN, buff=0.22, color=LUC)
        br2_c = Brace(keo[3:6], DOWN, buff=0.22, color=XANH)
        br3_c = Brace(keo[6:7], DOWN, buff=0.22, color=VANG)
        n1_c = chu("3", co=44, mau=LUC, dam=True).next_to(br1_c, DOWN, buff=0.12)
        n2_c = chu("3", co=44, mau=XANH, dam=True).next_to(br2_c, DOWN, buff=0.12)
        n3_c = chu("1", co=44, mau=VANG, dam=True).next_to(br3_c, DOWN, buff=0.12)
        pt_c = tex("3 + 3 + 1 = 7", co=52, mau=VANG).move_to(DOWN * 3.5)
        self.am("vut")
        self.play(
            v1.animate.move_to(khe[2].get_center()),
            v2.animate.move_to(khe[5].get_center()),
            ReplacementTransform(VGroup(br1_b, br2_b, br3_b, n1_b, n2_b, n3_b), VGroup(br1_c, br2_c, br3_c, n1_c, n2_c, n3_c)),
            ReplacementTransform(pt_b, pt_c),
            run_time=0.65,
        )

        self.den("s11")
        self.play(
            FadeOut(VGroup(br1_c, br2_c, br3_c, n1_c, n2_c, n3_c, ba_ban, pt_c, d_it)),
            khe[2].animate.set_color(VANG).scale(1.4),
            khe[5].animate.set_color(VANG).scale(1.4),
            run_time=0.45,
        )
        chon = chu("Chọn 2 trong 6 khoảng trống", co=46, mau=TRANG, dam=True).move_to(DOWN * 0.6)
        self.hien(chon, am="pop", run_time=0.4)

        self.den("s12")
        kq1 = tex(r"C_6^2 = 15", co=66, mau=VANG).next_to(chon, DOWN, buff=0.75)
        khung1 = SurroundingRectangle(kq1, color=VANG, buff=0.22, corner_radius=0.12)
        self.am("ding")
        self.play(Write(kq1), Create(khung1), run_time=0.7)

        self.den("s13")
        self.sang()
        k_trai = VGroup(*[vien_keo(VANG, r=0.24) for _ in range(3)]).arrange(RIGHT, buff=0.35)
        ba_cham = tex(r"\cdots", co=50, mau=VANG)
        k_phai = VGroup(*[vien_keo(VANG, r=0.24) for _ in range(2)]).arrange(RIGHT, buff=0.35)
        hang_n = VGroup(k_trai, ba_cham, k_phai).arrange(RIGHT, buff=0.4).move_to(UP * 3.1)
        br_n = Brace(hang_n, UP, buff=0.2, color=VANG)
        nhan_n = hang(tex("n", co=44, mau=VANG), chu("viên kẹo", co=40, mau=VANG)).next_to(br_n, UP, buff=0.15)
        pt_tq = VGroup(tex(r"x_1 + x_2 + \dots + x_k = n", co=46, mau=TRANG), tex(r"(x_i \ge 1)", co=40, mau=XAM)).arrange(DOWN, buff=0.2).move_to(UP * 1.0)
        self.am("pop")
        self.play(FadeIn(hang_n), FadeIn(br_n), FadeIn(nhan_n), Write(pt_tq), run_time=0.75)

        self.den("s14")
        dong_khe = hang(tex("n-1", co=44, mau=XANH), chu("khoảng trống", co=40, mau=XANH)).move_to(DOWN * 0.6)
        dong_vach = hang(tex("k-1", co=44, mau=LUC), chu("vách ngăn", co=40, mau=LUC)).next_to(dong_khe, DOWN, buff=0.45)
        ct_tq = tex(r"C_{n-1}^{k-1}", co=74, mau=VANG).next_to(dong_vach, DOWN, buff=0.85)
        khung_tq = SurroundingRectangle(ct_tq, color=VANG, buff=0.24, corner_radius=0.14)
        self.play(FadeIn(dong_khe, shift=UP * 0.15), FadeIn(dong_vach, shift=UP * 0.15), run_time=0.5)
        self.am("ding")
        self.play(Write(ct_tq), Create(khung_tq), run_time=0.65)

        self.den("s15")
        self.play(FadeOut(VGroup(hang_n, br_n, nhan_n, pt_tq, dong_khe, dong_vach)), run_time=0.35)
        self.play(VGroup(ct_tq, khung_tq).animate.move_to(UP * 4.1), run_time=0.4)

        k_giong = VGroup(*[vien_keo(VANG, r=0.24) for _ in range(3)]).arrange(RIGHT, buff=0.22)
        luu1 = hang(k_giong, chu("Kẹo giống hệt nhau", co=42, mau=VANG, dam=True), buff=0.3).move_to(UP * 0.4)

        n_khac = VGroup(
            Circle(radius=0.22, color=TRANG, fill_color=LUC, fill_opacity=0.9, stroke_width=2),
            Circle(radius=0.22, color=TRANG, fill_color=XANH, fill_opacity=0.9, stroke_width=2),
            Circle(radius=0.22, color=TRANG, fill_color=DO, fill_opacity=0.9, stroke_width=2),
        ).arrange(RIGHT, buff=0.22)
        luu2 = hang(n_khac, chu("Người nhận khác nhau", co=42, mau=TRANG, dam=True), buff=0.3).next_to(luu1, DOWN, buff=0.85)

        self.hien(luu1, am="pop", run_time=0.4)
        self.hien(luu2, am="pop", run_time=0.4)

    # ---------- Phần 2: Biến thể 1 — x_i >= 0 (s16 - s21) ----------
    def dang_bang_khong(self):
        self.den("s16")
        self.sang()

        keo = hang_keo(7, y=2.3, mau=VANG, r=0.26, dx=0.86)
        pt = tex("x_1 + x_2 + x_3 = 7", co=48, mau=TRANG).move_to(DOWN * 0.4)
        dk = tex(r"x_1, x_2, x_3 \ge 0", co=48, mau=DO).next_to(pt, DOWN, buff=0.55)
        self.am("pop")
        self.play(FadeIn(keo), Write(pt), Write(dk), run_time=0.7)
        self.play(Indicate(dk, color=VANG), run_time=0.4)

        self.den("s17")
        p_giua = (keo[2].get_center() + keo[3].get_center()) / 2
        v1 = vach_ngan(1.15, XANH).move_to(p_giua + LEFT * 0.08)
        v2 = vach_ngan(1.15, XANH).move_to(p_giua + RIGHT * 0.08)
        dau_x = Cross(VGroup(v1, v2), stroke_color=DO, stroke_width=6).scale(1.2)
        loi_dinh = chu("Hai vách dính nhau", co=42, mau=DO, dam=True).next_to(dk, DOWN, buff=0.7)
        self.am("bup")
        self.play(FadeIn(v1, shift=DOWN * 0.4), FadeIn(v2, shift=DOWN * 0.4), run_time=0.4)
        self.play(Create(dau_x), FadeIn(loi_dinh), run_time=0.45)

        self.den("s18")
        self.play(FadeOut(VGroup(v1, v2, dau_x, loi_dinh)), run_time=0.3)
        # Mượn 3 viên kẹo màu LUC nối vào thành hàng 10 viên
        keo_10_vi_tri = hang_keo(10, y=2.3, mau=VANG, r=0.23, dx=0.72)
        muon_3 = VGroup(*[vien_keo(LUC, r=0.23).move_to([4.8 + i * 0.6, 2.3, 0]) for i in range(3)])
        nhan_muon = chu("Mượn thêm 3 viên (mỗi bạn +1)", co=40, mau=LUC, dam=True).move_to(UP * 4.2)

        self.am("vut")
        self.play(
            *[keo[i].animate.scale(0.23 / 0.26).move_to(keo_10_vi_tri[i].get_center()) for i in range(7)],
            *[muon_3[j].animate.move_to(keo_10_vi_tri[7 + j].get_center()) for j in range(3)],
            FadeIn(nhan_muon, shift=UP * 0.15),
            run_time=0.75,
        )

        self.den("s19")
        pt_moi = tex("y_1 + y_2 + y_3 = 10", co=50, mau=VANG).move_to(DOWN * 0.4)
        dk_moi = tex(r"y_1, y_2, y_3 \ge 1", co=48, mau=LUC).next_to(pt_moi, DOWN, buff=0.55)
        self.am("ding")
        self.play(
            ReplacementTransform(pt, pt_moi),
            ReplacementTransform(dk, dk_moi),
            *[m[0].animate.set_fill(VANG, opacity=0.95) for m in muon_3],
            run_time=0.65,
        )

        self.den("s20")
        hang_10 = VGroup(*list(keo), *list(muon_3))
        khe9 = khe_giua(hang_10, r=0.07, mau=XANH)
        v1_b = vach_ngan(1.1, XANH).move_to(khe9[2].get_center())
        v2_b = vach_ngan(1.1, XANH).move_to(khe9[6].get_center())
        nhan_9 = chu("9 khoảng trống, đặt 2 vách", co=42, mau=XANH, dam=True).move_to(UP * 4.2)
        self.am("tick")
        self.play(
            ReplacementTransform(nhan_muon, nhan_9),
            LaggedStart(*[FadeIn(c) for c in khe9], lag_ratio=0.04),
            FadeIn(v1_b, shift=DOWN * 0.5),
            FadeIn(v2_b, shift=DOWN * 0.5),
            run_time=0.65,
        )

        self.den("s21")
        kq2 = tex(r"C_9^2 = 36", co=66, mau=VANG).next_to(dk_moi, DOWN, buff=0.8)
        khung2 = SurroundingRectangle(kq2, color=VANG, buff=0.22, corner_radius=0.12)
        self.am("ding")
        self.play(Write(kq2), Create(khung2), run_time=0.65)

    # ---------- Phần 3: Biến thể 2 — Cận dưới khác nhau (s22 - s30) ----------
    def dang_can_duoi(self):
        self.den("s22")
        self.sang()

        keo = hang_keo(10, y=3.3, mau=VANG, r=0.23, dx=0.72)
        dem_txt = chu("10 viên kẹo", co=44, mau=VANG, dam=True).move_to(UP * 4.7)
        b1 = o_ban("Bạn 1", LUC, w=2.05, h=1.05)
        b2 = o_ban("Bạn 2", XANH, w=2.05, h=1.05)
        b3 = o_ban("Bạn 3", VANG, w=2.05, h=1.05)
        ba_ban = VGroup(b1, b2, b3).arrange(RIGHT, buff=0.4).move_to(DOWN * 0.5)

        self.am("pop")
        self.play(FadeIn(keo), FadeIn(dem_txt), FadeIn(ba_ban, shift=UP * 0.2), run_time=0.65)

        self.den("s23")
        dk1 = tex(r"x_1 \ge 3", co=42, mau=LUC).next_to(b1[0], UP, buff=0.28)
        dk2 = tex(r"x_2 \ge 2", co=42, mau=XANH).next_to(b2[0], UP, buff=0.28)
        dk3 = tex(r"x_3 \ge 0", co=42, mau=DO).next_to(b3[0], UP, buff=0.28)
        self.am("tick")
        self.play(FadeIn(dk1), FadeIn(dk2), FadeIn(dk3), run_time=0.55)

        self.den("s24")
        muc_tieu = hang(chu("Chỉnh kẹo để tất cả đều", co=40), tex(r"\ge 1", co=46, mau=VANG)).move_to(DOWN * 2.8)
        self.hien(muc_tieu, am="pop", run_time=0.45)

        self.den("s25")
        # Phát trước 2 viên cho Bạn 1
        dk1_moi = tex(r"\ge 1", co=42, mau=LUC).next_to(b1[0], UP, buff=0.28)
        self.am("vut")
        self.play(
            keo[8].animate.move_to(b1[0].get_center() + LEFT * 0.32),
            keo[9].animate.move_to(b1[0].get_center() + RIGHT * 0.32),
            ReplacementTransform(dk1, dk1_moi),
            run_time=0.55,
        )

        self.den("s26")
        # Phát trước 1 viên cho Bạn 2
        dk2_moi = tex(r"\ge 1", co=42, mau=XANH).next_to(b2[0], UP, buff=0.28)
        self.am("vut")
        self.play(
            keo[7].animate.move_to(b2[0].get_center()),
            ReplacementTransform(dk2, dk2_moi),
            run_time=0.5,
        )

        self.den("s27")
        # Mượn thêm 1 viên cho Bạn 3
        keo_muon = vien_keo(LUC, r=0.23).move_to([4.6, 3.3, 0])
        dk3_moi = tex(r"\ge 1", co=42, mau=VANG).next_to(b3[0], UP, buff=0.28)
        self.am("pop")
        self.play(
            keo_muon.animate.move_to(keo[7 - 1].get_center() + RIGHT * 0.72),
            ReplacementTransform(dk3, dk3_moi),
            run_time=0.55,
        )

        self.den("s28")
        keo_8_dich = hang_keo(8, y=3.3, mau=VANG, r=0.25, dx=0.84)
        hang_8 = VGroup(*[keo[i] for i in range(7)], keo_muon)
        dem_8 = chu("Còn 8 viên để chia", co=44, mau=VANG, dam=True).move_to(UP * 4.7)
        tinh_8 = tex("10 - 2 - 1 + 1 = 8", co=50, mau=VANG).move_to(DOWN * 2.7)
        self.am("lach_cach")
        self.play(
            FadeOut(muc_tieu),
            ReplacementTransform(dem_txt, dem_8),
            *[hang_8[i].animate.scale(0.25 / 0.23).move_to(keo_8_dich[i].get_center()) for i in range(8)],
            keo_muon[0].animate.set_fill(VANG, opacity=0.95),
            Write(tinh_8),
            run_time=0.7,
        )

        self.den("s29")
        khe7 = khe_giua(hang_8, r=0.08, mau=XANH)
        v1 = vach_ngan(1.15, XANH).move_to(khe7[1].get_center())
        v2 = vach_ngan(1.15, XANH).move_to(khe7[4].get_center())
        self.am("tick")
        self.play(
            LaggedStart(*[FadeIn(c) for c in khe7], lag_ratio=0.05),
            FadeIn(v1, shift=DOWN * 0.5),
            FadeIn(v2, shift=DOWN * 0.5),
            run_time=0.6,
        )

        self.den("s30")
        kq3 = tex(r"C_7^2 = 21", co=66, mau=VANG).next_to(tinh_8, DOWN, buff=0.7)
        khung3 = SurroundingRectangle(kq3, color=VANG, buff=0.22, corner_radius=0.12)
        self.am("ding")
        self.play(Write(kq3), Create(khung3), run_time=0.65)

    # ---------- Phần 4: Biến thể 3 — Dấu <= (s31 - s36) ----------
    def dang_be_hon_bang(self):
        self.den("s31")
        self.sang()

        bpt = tex(r"x_1 + x_2 + x_3 \le 7", co=52, mau=VANG).move_to(UP * 4.4)
        dk = tex(r"x_1, x_2, x_3 \ge 1", co=40, mau=XAM).next_to(bpt, DOWN, buff=0.45)
        self.am("pop")
        self.play(Write(bpt), FadeIn(dk), run_time=0.65)
        self.play(Indicate(bpt, color=DO), run_time=0.4)

        self.den("s32")
        keo = hang_keo(7, y=1.3, mau=VANG, r=0.26, dx=0.86)
        nhan_du = chu("dư 2 viên", co=36, mau=XAM).next_to(keo[5:7], DOWN, buff=0.35)
        self.play(FadeIn(keo), run_time=0.4)
        self.play(
            keo[5].animate.shift(RIGHT * 0.35),
            keo[6].animate.shift(RIGHT * 0.35),
            FadeIn(nhan_du),
            run_time=0.5,
        )

        self.den("s33")
        hop_thua = DashedVMobject(
            RoundedRectangle(corner_radius=0.16, width=2.4, height=1.25, color=XANH, stroke_width=3.5),
            num_dashes=22,
        ).move_to(DOWN * 1.4)
        ten_hop = hang(chu("Hộp thừa", co=36, mau=XANH), tex("(x_4)", co=38, mau=XANH), buff=0.14).next_to(hop_thua, DOWN, buff=0.22)
        pt_4 = tex("x_1 + x_2 + x_3 + x_4 = 7", co=44, mau=TRANG).move_to(UP * 4.4)
        dk_4 = tex(r"x_1,x_2,x_3 \ge 1,\; x_4 \ge 0", co=38, mau=DO).next_to(pt_4, DOWN, buff=0.45)

        self.am("vut")
        self.play(
            FadeOut(nhan_du),
            Create(hop_thua),
            FadeIn(ten_hop),
            keo[5].animate.move_to(hop_thua.get_center() + LEFT * 0.36),
            keo[6].animate.move_to(hop_thua.get_center() + RIGHT * 0.36),
            ReplacementTransform(bpt, pt_4),
            ReplacementTransform(dk, dk_4),
            run_time=0.75,
        )

        self.den("s34")
        keo_muon = vien_keo(LUC, r=0.26).move_to([4.5, -1.4, 0])
        pt_8 = tex("x_1 + x_2 + x_3 + y_4 = 8", co=44, mau=VANG).move_to(UP * 4.4)
        dk_8 = tex(r"x_1,x_2,x_3,y_4 \ge 1", co=40, mau=LUC).next_to(pt_8, DOWN, buff=0.45)
        self.am("pop")
        self.play(
            keo_muon.animate.move_to(hop_thua.get_center() + UP * 0.32),
            ReplacementTransform(pt_4, pt_8),
            ReplacementTransform(dk_4, dk_8),
            run_time=0.65,
        )

        self.den("s35")
        keo_8_dich = hang_keo(8, y=0.8, mau=VANG, r=0.25, dx=0.84)
        tat_ca_8 = VGroup(*list(keo), keo_muon)
        self.am("vut")
        self.play(
            FadeOut(VGroup(hop_thua, ten_hop)),
            *[tat_ca_8[i].animate.scale(0.25 / 0.26).move_to(keo_8_dich[i].get_center()) for i in range(8)],
            keo_muon[0].animate.set_fill(VANG, opacity=0.95),
            run_time=0.65,
        )
        khe7 = khe_giua(tat_ca_8, r=0.08, mau=XANH)
        v1 = vach_ngan(1.15, XANH).move_to(khe7[1].get_center())
        v2 = vach_ngan(1.15, XANH).move_to(khe7[3].get_center())
        v3 = vach_ngan(1.15, XANH).move_to(khe7[5].get_center())
        self.am("tick")
        self.play(
            FadeIn(khe7),
            FadeIn(v1, shift=DOWN * 0.45),
            FadeIn(v2, shift=DOWN * 0.45),
            FadeIn(v3, shift=DOWN * 0.45),
            run_time=0.55,
        )

        self.den("s36")
        kq4 = tex(r"C_7^3 = 35", co=66, mau=VANG).move_to(DOWN * 2.5)
        khung4 = SurroundingRectangle(kq4, color=VANG, buff=0.22, corner_radius=0.12)
        self.am("ding")
        self.play(Write(kq4), Create(khung4), run_time=0.65)

    # ---------- Chốt & Câu hỏi kết (s37 - s40) ----------
    def ket(self):
        self.den("s37")
        self.sang()

        t1 = RoundedRectangle(corner_radius=0.14, width=2.2, height=1.0, color=XANH, fill_color=O_TOI, fill_opacity=0.9, stroke_width=2.5)
        g1 = VGroup(t1, tex(r"x_i \ge 0", co=36, mau=TRANG).move_to(t1))

        t2 = RoundedRectangle(corner_radius=0.14, width=2.2, height=1.0, color=LUC, fill_color=O_TOI, fill_opacity=0.9, stroke_width=2.5)
        g2 = VGroup(t2, tex(r"x_i \ge a_i", co=36, mau=TRANG).move_to(t2))

        t3 = RoundedRectangle(corner_radius=0.14, width=2.2, height=1.0, color=VANG, fill_color=O_TOI, fill_opacity=0.9, stroke_width=2.5)
        g3 = VGroup(t3, tex(r"\sum x_i \le n", co=34, mau=TRANG).move_to(t3))

        ba_the = VGroup(g1, g2, g3).arrange(RIGHT, buff=0.3).move_to(UP * 3.5)
        mui = Arrow(UP * 2.6, UP * 1.1, color=VANG, stroke_width=6, buff=0)
        keo = hang_keo(7, y=0.0, mau=VANG, r=0.25, dx=0.86)
        v1 = vach_ngan(1.1, XANH).move_to((keo[1].get_center() + keo[2].get_center()) / 2)
        v2 = vach_ngan(1.1, XANH).move_to((keo[4].get_center() + keo[5].get_center()) / 2)
        chot = chu("Chỉnh kẹo → Đặt vách ngăn", co=46, mau=VANG, dam=True).move_to(DOWN * 2.2)

        self.am("pop")
        self.play(FadeIn(ba_the, shift=DOWN * 0.2), run_time=0.5)
        self.am("vut")
        self.play(GrowArrow(mui), FadeIn(keo), FadeIn(v1), FadeIn(v2), run_time=0.6)
        self.hien(chot, am="ding", run_time=0.45)

        self.den("s38")
        self.sang()
        keo_hoi = hang_keo(10, y=3.9, mau=VANG, r=0.22, dx=0.70)
        de_hoi = khoi([
            "Chia 10 viên kẹo giống nhau",
            "cho 4 bạn, mỗi bạn ít nhất 2 viên.",
        ], co=44, mau=TRANG, dam=True).move_to(UP * 1.6)
        bon_o = VGroup(*[
            VGroup(
                RoundedRectangle(corner_radius=0.12, width=1.55, height=0.85, color=XANH, fill_color=O_TOI, fill_opacity=0.9, stroke_width=2.5),
                tex(r"\ge 2", co=38, mau=VANG),
            )
            for _ in range(4)
        ])
        for o in bon_o:
            o[1].move_to(o[0])
        bon_o.arrange(RIGHT, buff=0.28).move_to(DOWN * 0.6)

        self.am("bup")
        self.play(FadeIn(keo_hoi), FadeIn(de_hoi, shift=UP * 0.2), FadeIn(bon_o), run_time=0.65)

        self.den("s39")
        hoi = chu("Có bao nhiêu cách chia?", co=52, mau=VANG, dam=True).move_to(DOWN * 2.6)
        self.hien(hoi, am="pop", run_time=0.4)

        self.den("s40")
        self.hien(the("Cùng bình luận nhé!", VANG, co=52).move_to(DOWN * 4.5), am="ding", run_time=0.45)
