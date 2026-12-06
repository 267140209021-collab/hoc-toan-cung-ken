"""Video 12: Diện tích hình phẳng — 4 mô hình thực tế hay gặp."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
from ken_video import *     # noqa: E402,F403


class DienTich4MoHinh(KenVideo):

    def noi_dung(self):
        self.mo_dau()
        self.mo_hinh_1()
        self.mo_hinh_2()
        self.mo_hinh_3()
        self.mo_hinh_4()
        self.ket()

    # ---------- Mở đầu (s01 - s03) ----------
    def mo_dau(self):
        tieu = khoi(["Bài diện tích thực tế", "không cho sẵn phương trình"], co=52, dam=True).move_to(UP * 4.9)
        self.hien(tieu, am="pop", run_time=0.5)

        self.den("s02")
        ax1 = Axes(x_range=[-2, 2, 2], y_range=[0, 2, 2], x_length=2.1, y_length=1.6, tips=False)
        cong = VGroup(
            ax1.plot(lambda x: 1.8 - 0.45 * x**2, x_range=[-2, 2], color=XANH, stroke_width=4.5),
            Line(ax1.c2p(-2, 0), ax1.c2p(2, 0), color=XANH, stroke_width=3.5),
        )
        h1 = VGroup(cong, chu("Cổng", co=36, mau=TRANG).next_to(cong, DOWN, buff=0.22))

        vuong = Square(side_length=1.7, color=TRANG, stroke_width=3)
        canh = VGroup(*[
            Ellipse(width=1.08, height=0.38, color=VANG, fill_color=VANG, fill_opacity=0.5,
                    stroke_width=2).rotate(g).move_to(vuong.get_center() + 0.42 * np.array([np.cos(g), np.sin(g), 0]))
            for g in (PI / 4, 3 * PI / 4, 5 * PI / 4, 7 * PI / 4)
        ])
        h2 = VGroup(VGroup(vuong, canh), chu("Logo", co=36, mau=TRANG).next_to(vuong, DOWN, buff=0.22))

        elip = Ellipse(width=2.2, height=1.45, color=LUC, fill_color=LUC, fill_opacity=0.35, stroke_width=4.5)
        h3 = VGroup(elip, chu("Vườn", co=36, mau=TRANG).next_to(elip, DOWN, buff=0.22))

        ba_hinh = VGroup(h1, h2, h3).arrange(RIGHT, buff=0.45).move_to(UP * 1.8)
        self.play(LaggedStart(*[FadeIn(h, shift=UP * 0.25) for h in ba_hinh], lag_ratio=0.18), run_time=0.8)

        mui = Arrow(ORIGIN, DOWN * 1.15, color=VANG, stroke_width=6, buff=0).next_to(ba_hinh, DOWN, buff=0.35)
        tp = tex(r"\int_a^b f(x)\,dx", co=56, mau=VANG).next_to(mui, DOWN, buff=0.3)
        self.am("vut")
        self.play(GrowArrow(mui), Write(tp), run_time=0.7)

        self.den("s03")
        bon = khoi(["4 mô hình hay gặp", "mỗi mô hình 1 kỹ năng"], co=50, mau=VANG, dam=True).next_to(tp, DOWN, buff=0.6)
        self.hien(bon, am="ding", run_time=0.45)

    # ---------- Mô hình 1: Cổng parabol có cửa (s04 - s14) ----------
    def mo_hinh_1(self):
        self.den("s04")
        self.sang()
        tieu = chu("Mô hình 1: Cổng parabol", co=52, mau=VANG, dam=True).move_to(UP * 5.9)
        self.hien(tieu, am="pop", run_time=0.4)

        ax = Axes(
            x_range=[-4.8, 4.8, 2], y_range=[0, 6.8, 2],
            x_length=6.8, y_length=4.6, tips=False,
            axis_config={"color": XAM, "stroke_width": 2.5},
        ).move_to(UP * 2.1)
        f = lambda x: 6 - (3 / 8) * x**2

        self.den("s05")
        parabol = ax.plot(f, x_range=[-4, 4], color=XANH, stroke_width=5)
        chan = Line(ax.c2p(-4, 0), ax.c2p(4, 0), color=XANH, stroke_width=4)
        rong = chu("8 m", co=38, mau=TRANG).next_to(chan, DOWN, buff=0.18)
        cao_line = DashedLine(ax.c2p(0, 0), ax.c2p(0, 6), color=XAM, stroke_width=2.5)
        cao = chu("6 m", co=36, mau=TRANG).next_to(ax.c2p(0, 5.2), RIGHT, buff=0.14)
        self.play(Create(parabol), Create(chan), run_time=0.7)
        self.play(Create(cao_line), FadeIn(rong), FadeIn(cao), run_time=0.4)

        self.den("s06")
        cua = Polygon(
            ax.c2p(-2, 0), ax.c2p(2, 0), ax.c2p(2, 4.5), ax.c2p(-2, 4.5),
            color=TRANG, fill_color=O_TOI, fill_opacity=0.85, stroke_width=3.5,
        )
        rong_cua = chu("4 m", co=36, mau=VANG, dam=True).move_to(ax.c2p(0, 1.1))
        gia = chu("Trang trí: 200 nghìn/m²", co=44, mau=XAM).move_to(DOWN * 1.8)
        self.am("pop")
        self.play(FadeIn(cua), FadeIn(rong_cua), FadeIn(gia), run_time=0.6)

        self.den("s07")
        kn1 = the("Kỹ năng 1: Tự đặt hệ trục", XANH, co=42).next_to(gia, DOWN, buff=0.65)
        self.hien(kn1, am="bup", run_time=0.4)

        self.den("s08")
        self.play(FadeOut(VGroup(rong, cao, cao_line, gia, kn1)), run_time=0.3)
        nhan_x = tex("x", co=36, mau=XAM).next_to(ax.x_axis.get_end(), RIGHT, buff=0.08)
        nhan_y = tex("y", co=36, mau=XAM).next_to(ax.y_axis.get_end(), RIGHT, buff=0.12)
        goc = tex("O", co=34, mau=XAM).next_to(ax.c2p(0, 0), DL, buff=0.08)
        self.am("vut")
        self.play(Create(ax), FadeIn(nhan_x), FadeIn(nhan_y), FadeIn(goc), run_time=0.6)

        self.den("s09")
        pt = tex(r"y = 6 - ax^2", co=54, mau=TRANG).move_to(DOWN * 1.7)
        self.play(Write(pt), run_time=0.6)

        self.den("s10")
        d4 = Dot(ax.c2p(4, 0), color=VANG, radius=0.09)
        l4 = tex("(4;0)", co=34, mau=VANG).next_to(d4, UR, buff=0.06)
        tim_a = tex(r"(4;0) \Rightarrow a = \frac{3}{8}", co=50, mau=VANG).next_to(pt, DOWN, buff=0.55)
        self.am("ding")
        self.play(FadeIn(d4), FadeIn(l4), Write(tim_a), run_time=0.7)

        self.den("s11")
        self.play(FadeOut(VGroup(pt, tim_a)), run_time=0.25)
        mien_cong = ax.get_area(parabol, x_range=[-4, 4], color=XANH, opacity=0.35)
        nhan_cong = chu("Diện tích cổng:", co=40, mau=TRANG).move_to(DOWN * 1.15)
        s_cong = tex(r"\int_{-4}^{4}\left(6-\frac{3}{8}x^2\right)dx = 32", co=42, mau=VANG).next_to(nhan_cong, DOWN, buff=0.22)
        self.am("ding")
        self.play(FadeIn(mien_cong), FadeIn(nhan_cong), Write(s_cong), run_time=0.8)

        self.den("s12")
        d2 = Dot(ax.c2p(2, 4.5), color=LUC, radius=0.09)
        net_x = DashedLine(ax.c2p(2, 0), ax.c2p(2, 4.5), color=LUC, stroke_width=2.5)
        y2 = tex(r"x=2 \Rightarrow y(2)=4{,}5", co=46, mau=LUC).next_to(s_cong, DOWN, buff=0.35)
        self.play(FadeIn(d2), Create(net_x), Write(y2), run_time=0.6)

        self.den("s13")
        cua_to = cua.copy().set_fill(DO, opacity=0.45)
        s_cua = VGroup(
            chu("Cửa:", co=42, mau=TRANG),
            tex(r"4 \cdot 4{,}5 = 18", co=46, mau=DO),
        ).arrange(RIGHT, buff=0.2).next_to(y2, DOWN, buff=0.35)
        self.am("pop")
        self.play(FadeIn(cua_to), FadeIn(s_cua[0]), Write(s_cua[1]), run_time=0.6)

        self.den("s14")
        self.play(FadeOut(VGroup(nhan_cong, s_cong, y2, s_cua)), run_time=0.25)
        mien_trai = ax.get_area(parabol, x_range=[-4, -2], color=VANG, opacity=0.65)
        mien_phai = ax.get_area(parabol, x_range=[2, 4], color=VANG, opacity=0.65)
        mien_tren = ax.get_area(
            parabol, x_range=[-2, 2],
            bounded_graph=ax.plot(lambda x: 4.5, x_range=[-2, 2]),
            color=VANG, opacity=0.65,
        )
        con_lai = chu("Trang trí: 32 − 18 = 14 m²", co=48, mau=VANG, dam=True).move_to(DOWN * 2.0)
        chi_phi = chu("Chi phí: 2 800 000 đ", co=52, mau=LUC, dam=True).next_to(con_lai, DOWN, buff=0.65)
        self.am("ding")
        self.play(FadeIn(VGroup(mien_trai, mien_phai, mien_tren)), FadeIn(con_lai), run_time=0.6)
        self.hien(chi_phi, am="ding", run_time=0.4)

    # ---------- Mô hình 2: Hoa văn 4 cánh (s15 - s22) ----------
    def mo_hinh_2(self):
        self.den("s15")
        self.sang()
        tieu = chu("Mô hình 2: Hoa văn 4 cánh", co=52, mau=VANG, dam=True).move_to(UP * 5.9)
        self.hien(tieu, am="pop", run_time=0.4)

        ax = Axes(
            x_range=[-2.35, 2.35, 1], y_range=[-2.35, 2.35, 1],
            x_length=5.8, y_length=5.8, tips=False,
            axis_config={"color": XAM, "stroke_width": 2.5},
        ).move_to(UP * 2.2)
        vuong = Polygon(
            ax.c2p(-2, -2), ax.c2p(2, -2), ax.c2p(2, 2), ax.c2p(-2, 2),
            color=TRANG, stroke_width=3.5,
        )

        g_duoi = ax.plot(lambda x: x**2 / 2, x_range=[0, 2], color=XANH, stroke_width=3.5)
        g_tren = ax.plot(lambda x: np.sqrt(2 * x), x_range=[0, 2], color=XANH, stroke_width=3.5)
        canh_1 = ax.get_area(g_tren, x_range=[0, 2], bounded_graph=g_duoi, color=XANH, opacity=0.55)
        canh_2 = canh_1.copy().rotate(PI / 2, about_point=ax.c2p(0, 0))
        canh_3 = canh_1.copy().rotate(PI, about_point=ax.c2p(0, 0))
        canh_4 = canh_1.copy().rotate(3 * PI / 2, about_point=ax.c2p(0, 0))
        bon_canh = VGroup(canh_1, canh_2, canh_3, canh_4)

        hv_txt = chu("Hình vuông cạnh 4", co=42, mau=XAM).move_to(DOWN * 1.15)
        self.play(Create(vuong), FadeIn(bon_canh), FadeIn(hv_txt), run_time=0.7)

        self.den("s16")
        hai_pb = tex(r"y = \frac{x^2}{2},\quad x = \frac{y^2}{2}", co=46, mau=TRANG).next_to(hv_txt, DOWN, buff=0.45)
        self.play(Write(hai_pb), run_time=0.6)

        self.den("s17")
        kn2 = the("Kỹ năng 2: Dùng đối xứng", XANH, co=42).next_to(hai_pb, DOWN, buff=0.5)
        self.hien(kn2, am="bup", run_time=0.4)

        self.den("s18")
        self.play(FadeOut(VGroup(hv_txt, kn2)), run_time=0.25)
        self.am("vut")
        self.play(
            Create(ax),
            canh_2.animate.set_fill(opacity=0.12),
            canh_3.animate.set_fill(opacity=0.12),
            canh_4.animate.set_fill(opacity=0.12),
            canh_1.animate.set_fill(VANG, opacity=0.65),
            run_time=0.7,
        )

        self.den("s19")
        d0 = Dot(ax.c2p(0, 0), color=TRANG, radius=0.08)
        d22 = Dot(ax.c2p(2, 2), color=VANG, radius=0.09)
        l0 = tex("(0;0)", co=32, mau=TRANG).next_to(d0, DL, buff=0.08)
        l22 = tex("(2;2)", co=34, mau=VANG).next_to(d22, UR, buff=0.06)
        self.am("pop")
        self.play(FadeIn(VGroup(d0, d22, l0, l22)), run_time=0.5)

        self.den("s20")
        self.play(FadeOut(hai_pb), run_time=0.2)
        c_tren = ax.plot(lambda x: np.sqrt(2 * x), x_range=[0, 2], color=VANG, stroke_width=5)
        c_duoi = ax.plot(lambda x: x**2 / 2, x_range=[0, 2], color=LUC, stroke_width=5)
        t_tren = VGroup(chu("Trên:", co=40, mau=VANG), tex(r"y = \sqrt{2x}", co=44, mau=VANG)).arrange(RIGHT, buff=0.2).move_to(DOWN * 1.25)
        t_duoi = VGroup(chu("Dưới:", co=40, mau=LUC), tex(r"y = \frac{x^2}{2}", co=42, mau=LUC)).arrange(RIGHT, buff=0.2).next_to(t_tren, DOWN, buff=0.35)
        self.play(Create(c_tren), FadeIn(t_tren), run_time=0.5)
        self.play(Create(c_duoi), FadeIn(t_duoi), run_time=0.5)

        self.den("s21")
        s1 = tex(r"\int_0^2\left(\sqrt{2x} - \frac{x^2}{2}\right)dx = \frac{4}{3}", co=40, mau=VANG).next_to(t_duoi, DOWN, buff=0.35)
        self.am("ding")
        self.play(Write(s1), run_time=0.8)

        self.den("s22")
        self.play(
            FadeOut(VGroup(t_tren, t_duoi, s1)),
            canh_2.animate.set_fill(VANG, opacity=0.6),
            canh_3.animate.set_fill(VANG, opacity=0.6),
            canh_4.animate.set_fill(VANG, opacity=0.6),
            run_time=0.5,
        )
        s_bon = tex(r"4 \cdot \frac{4}{3} = \frac{16}{3} = \frac{1}{3} \cdot 16", co=46, mau=VANG).move_to(DOWN * 1.9)
        self.am("ding")
        self.play(Write(s_bon), run_time=0.6)

        khung = Rectangle(width=6.6, height=0.75, color=TRANG, stroke_width=3, stroke_opacity=0.8).next_to(s_bon, DOWN, buff=0.55)
        thanh = Rectangle(width=6.6 / 3, height=0.75, color=VANG, fill_color=VANG, fill_opacity=0.9, stroke_width=0).move_to(khung).align_to(khung, LEFT)
        ti_le = chu("đúng 1/3 hình vuông", co=44, mau=VANG, dam=True).next_to(khung, DOWN, buff=0.45)
        self.play(Create(khung), FadeIn(thanh), FadeIn(ti_le), run_time=0.6)

    # ---------- Mô hình 3: Vườn elip (s23 - s29) ----------
    def mo_hinh_3(self):
        self.den("s23")
        self.sang()
        tieu = chu("Mô hình 3: Vườn elip", co=52, mau=VANG, dam=True).move_to(UP * 5.9)
        self.hien(tieu, am="pop", run_time=0.4)

        ax = Axes(
            x_range=[-8.6, 8.6, 4], y_range=[-5.6, 5.6, 5],
            x_length=7.0, y_length=4.5, tips=False,
            axis_config={"color": XAM, "stroke_width": 2.5},
        ).move_to(UP * 2.4)
        f_elip = lambda x: 5 * np.sqrt(max(0.0, 1 - x**2 / 64))
        nua_tren = ax.plot(f_elip, x_range=[-8, 8], color=XANH, stroke_width=4.5)
        nua_duoi = ax.plot(lambda x: -f_elip(x), x_range=[-8, 8], color=XANH, stroke_width=4.5)
        elip = VGroup(nua_tren, nua_duoi)

        l_lon = chu("16 m", co=36, mau=TRANG).next_to(ax.c2p(0, -5), DOWN, buff=0.16)
        l_nho = chu("10 m", co=36, mau=TRANG).next_to(ax.c2p(0, 2.4), RIGHT, buff=0.16)
        self.play(Create(ax), Create(elip), FadeIn(l_lon), FadeIn(l_nho), run_time=0.8)

        self.den("s24")
        dai_tren = ax.get_area(nua_tren, x_range=[-4, 4], color=LUC, opacity=0.45)
        dai_duoi = ax.get_area(nua_duoi, x_range=[-4, 4], color=LUC, opacity=0.45)
        rong_8 = chu("8 m", co=36, mau=VANG, dam=True).move_to(ax.c2p(0, -1.8))
        gia = chu("Giá: 100 nghìn/m²", co=44, mau=XAM).move_to(DOWN * 1.4)
        self.am("pop")
        self.play(FadeIn(VGroup(dai_tren, dai_duoi, rong_8, gia)), run_time=0.6)

        self.den("s25")
        kn3 = the("Kỹ năng 3: Phương trình elip, rút y", XANH, co=38).next_to(gia, DOWN, buff=0.6)
        self.hien(kn3, am="bup", run_time=0.4)

        self.den("s26")
        self.play(FadeOut(VGroup(l_lon, l_nho, gia, kn3)), run_time=0.25)
        pt_elip = tex(r"\frac{x^2}{64} + \frac{y^2}{25} = 1", co=46, mau=TRANG).move_to(DOWN * 1.25)
        self.play(Write(pt_elip), run_time=0.7)

        self.den("s27")
        rut_y = tex(r"y = 5\sqrt{1 - \frac{x^2}{64}}", co=44, mau=VANG).next_to(pt_elip, DOWN, buff=0.65)
        self.am("ding")
        self.play(nua_tren.animate.set_color(VANG), Write(rut_y), run_time=0.7)

        self.den("s28")
        self.play(FadeOut(VGroup(pt_elip, rut_y)), run_time=0.25)
        l_am4 = tex("-4", co=34, mau=VANG).next_to(ax.c2p(-4, 0), DL, buff=0.08)
        l_duong4 = tex("4", co=34, mau=VANG).next_to(ax.c2p(4, 0), DR, buff=0.08)
        s_elip_1 = tex(r"S = 2\int_{-4}^{4} 5\sqrt{1-\frac{x^2}{64}}\,dx", co=44, mau=VANG).move_to(DOWN * 1.4)
        s_elip_2 = VGroup(
            tex(r"\approx 76{,}53", co=50, mau=VANG),
            chu("m²", co=46, mau=VANG, dam=True),
        ).arrange(RIGHT, buff=0.18).next_to(s_elip_1, DOWN, buff=0.45)
        self.am("ding")
        self.play(FadeIn(l_am4), FadeIn(l_duong4), Write(s_elip_1), run_time=0.7)
        self.play(Write(s_elip_2[0]), FadeIn(s_elip_2[1]), run_time=0.4)

        self.den("s29")
        chi_phi = chu("Chi phí ≈ 7 653 000 đ", co=50, mau=LUC, dam=True).next_to(s_elip_2, DOWN, buff=0.6)
        self.hien(chi_phi, am="ding", run_time=0.45)

    # ---------- Mô hình 4: Đường thẳng chia đôi diện tích (s30 - s36) ----------
    def mo_hinh_4(self):
        self.den("s30")
        self.sang()
        tieu = chu("Mô hình 4: Tìm tham số", co=52, mau=VANG, dam=True).move_to(UP * 5.9)
        self.hien(tieu, am="pop", run_time=0.4)

        ax = Axes(
            x_range=[-2.3, 2.3, 1], y_range=[0, 4.6, 1],
            x_length=5.6, y_length=4.5, tips=False,
            axis_config={"color": XAM, "stroke_width": 2.5},
        ).move_to(UP * 2.4)

        self.den("s31")
        pb = ax.plot(lambda x: x**2, x_range=[-2.05, 2.05], color=XANH, stroke_width=4.5)
        y4 = ax.plot(lambda x: 4, x_range=[-2.05, 2.05], color=TRANG, stroke_width=3.5)
        mien = ax.get_area(y4, x_range=[-2, 2], bounded_graph=pb, color=XANH, opacity=0.3)
        l_y4 = tex("y=4", co=36, mau=TRANG).next_to(ax.c2p(-1.2, 4.0), UP, buff=0.15)
        l_pb = tex("y=x^2", co=36, mau=XANH).next_to(ax.c2p(1.85, 4.0), UP, buff=0.15)
        self.play(Create(ax), Create(pb), Create(y4), FadeIn(mien), FadeIn(l_pb), FadeIn(l_y4), run_time=0.8)

        self.den("s32")
        m_val = ValueTracker(1.4)
        duong_m = always_redraw(lambda: Line(
            ax.c2p(-2.05, m_val.get_value()), ax.c2p(2.05, m_val.get_value()),
            color=VANG, stroke_width=4.5,
        ))
        nhan_m = always_redraw(lambda: chu(
            f"y = {m_val.get_value():.1f}".replace(".", ","), co=34, mau=VANG, dam=True
        ).next_to(ax.c2p(2.05, m_val.get_value()), RIGHT, buff=0.1))
        mien_duoi = always_redraw(lambda: ax.get_area(
            ax.plot(lambda x: m_val.get_value(), x_range=[-np.sqrt(m_val.get_value()), np.sqrt(m_val.get_value())]),
            x_range=[-np.sqrt(m_val.get_value()), np.sqrt(m_val.get_value())],
            bounded_graph=pb, color=VANG, opacity=0.55,
        ))
        self.play(FadeIn(mien_duoi), Create(duong_m), FadeIn(nhan_m), run_time=0.4)
        self.play(m_val.animate.set_value(3.2), run_time=0.7)
        self.play(m_val.animate.set_value(2.0), run_time=0.5)

        self.den("s33")
        kn4 = the("Kỹ năng 4: Đặt ẩn, lập phương trình", XANH, co=38).move_to(DOWN * 1.8)
        self.hien(kn4, am="bup", run_time=0.4)

        self.den("s34")
        self.play(FadeOut(kn4), run_time=0.25)
        s_tong = tex(r"S = \frac{32}{3}", co=42, mau=TRANG).move_to(DOWN * 1.0)
        self.am("pop")
        self.play(Write(s_tong), run_time=0.5)

        self.den("s35")
        s_duoi_1 = tex(r"S_1 = \int_{-\sqrt{m}}^{\sqrt{m}}(m - x^2)\,dx", co=38, mau=VANG).next_to(s_tong, DOWN, buff=0.4)
        s_duoi_2 = tex(r"= \frac{4}{3}m^{3/2}", co=42, mau=VANG).next_to(s_duoi_1, DOWN, buff=0.4)
        self.play(Write(s_duoi_1), run_time=0.6)
        self.play(Write(s_duoi_2), run_time=0.4)

        self.den("s36")
        self.play(FadeOut(VGroup(s_tong, s_duoi_1, s_duoi_2)), run_time=0.25)
        m_dung = 16 ** (1 / 3)
        giai_1 = tex(r"\frac{4}{3}m^{3/2} = \frac{16}{3} \Rightarrow m^{3/2} = 4", co=44, mau=VANG).move_to(DOWN * 1.6)
        giai_2 = tex(r"m = \sqrt[3]{16} \approx 2{,}52", co=50, mau=LUC).next_to(giai_1, DOWN, buff=0.65)
        self.am("ding")
        self.play(m_val.animate.set_value(m_dung), Write(giai_1), run_time=0.7)
        self.play(Write(giai_2), run_time=0.5)

    # ---------- Kết (s37 - s39) ----------
    def ket(self):
        self.den("s37")
        self.sang()
        tieu = chu("4 bước làm bài diện tích", co=52, mau=VANG, dam=True).move_to(UP * 4.5)
        self.hien(tieu, am="pop", run_time=0.4)

        buoc = [
            "1. Đặt hệ trục cho đối xứng",
            "2. Lập phương trình các đường",
            "3. Xác định trên/dưới và cận",
            "4. Tính tích phân",
        ]
        ys = [2.0, 0.2, -1.6, -3.4]
        for idx, (nd, y) in enumerate(zip(buoc, ys)):
            if idx > 0:
                self.den("s37", 0.22 * idx)
            dong = chu(nd, co=44, mau=TRANG if idx < 3 else VANG, dam=(idx == 3)).move_to(UP * y)
            self.hien(dong, am="tick" if idx < 3 else "ding", run_time=0.35)

        self.den("s38")
        self.sang()
        hoi = khoi([
            "Cổng rộng 8 m, cao 6 m.",
            "Nếu cửa rộng 6 m thì",
            "diện tích trang trí là bao nhiêu?",
        ], co=50, dam=True).move_to(UP * 1.8)
        self.hien(hoi, am="bup", run_time=0.5)

        self.den("s39")
        self.hien(the("Bình luận nhé!", VANG, co=56).move_to(DOWN * 1.8), am="ding")