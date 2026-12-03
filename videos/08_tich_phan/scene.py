"""Video 8: Vì sao thể tích khối tròn xoay là π∫f²(x)dx — thái lát như cà rốt."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
from ken_video import *     # noqa: E402,F403

DET = 0.28          # độ dẹt của elip (lát cắt nhìn nghiêng)


def f(x):
    return 1.05 + 0.5 * np.sin(0.75 * x - 0.6)


def truc(y_tam=2.4, x_rg=(-0.4, 6.6), y_rg=(-2.2, 2.2), x_len=7.8):
    return Axes(x_range=[*x_rg, 1], y_range=[*y_rg, 1], x_length=x_len, y_length=4.6, tips=False,
                axis_config={"color": XAM, "stroke_width": 3, "include_ticks": False}).move_to(UP * y_tam)


def don_vi(ax):
    return ax.c2p(1, 0)[0] - ax.c2p(0, 0)[0], ax.c2p(0, 1)[1] - ax.c2p(0, 0)[1]


def khoi_xoay(ax, ham, a, b, mau=XANH, do=0.3, ham_trong=None):
    """Khối tròn xoay nhìn nghiêng: biên trên, biên dưới (đối xứng), hai elip ở hai đầu."""
    ux, uy = don_vi(ax)
    xs = np.linspace(a, b, 60)
    tren = [ax.c2p(x, ham(x)) for x in xs]
    duoi = [ax.c2p(x, -ham(x)) for x in xs]
    than = Polygon(*(tren + duoi[::-1]), stroke_width=0, fill_color=mau, fill_opacity=do)
    vien = VGroup(VMobject(color=TRANG, stroke_width=4).set_points_smoothly(tren),
                  VMobject(color=TRANG, stroke_width=4).set_points_smoothly(duoi))
    dau = VGroup(*[Ellipse(width=2 * ham(x) * uy * DET, height=2 * ham(x) * uy, color=TRANG, stroke_width=3)
                   .move_to(ax.c2p(x, 0)) for x in (a, b)])
    g = VGroup(than, vien, dau)
    if ham_trong is not None:
        g.add(VGroup(*[Ellipse(width=2 * ham_trong(x) * uy * DET, height=2 * ham_trong(x) * uy,
                               color=DO, stroke_width=3).move_to(ax.c2p(x, 0)) for x in (a, b)]))
    return g


def lat(ax, ham, x, mau=VANG, rong=5):
    ux, uy = don_vi(ax)
    return Ellipse(width=2 * ham(x) * uy * DET, height=2 * ham(x) * uy, color=mau,
                   stroke_width=rong, fill_color=mau, fill_opacity=0.35).move_to(ax.c2p(x, 0))


def dong_xu(ax, ham, a, b, n, mau=VANG):
    """n đồng xu (hình chữ nhật nhìn nghiêng) xấp xỉ khối."""
    ux, uy = don_vi(ax)
    dx = (b - a) / n
    g = VGroup()
    for i in range(n):
        x = a + (i + 0.5) * dx
        g.add(Rectangle(width=dx * ux, height=2 * ham(x) * uy, stroke_color=NEN, stroke_width=2,
                        fill_color=mau, fill_opacity=0.75).move_to(ax.c2p(x, 0)))
    return g


class TichPhan(KenVideo):

    def noi_dung(self):
        self.mo_dau()
        self.thai_lat()
        self.qua_cau()
        self.bay()
        self.ket()

    # ---------------------------------------------------------------- mở đầu
    def mo_dau(self):
        ct = tex(r"V=\pi\int_a^b f^2(x)\,dx", co=64).move_to(UP * 2.0)
        self.play(Write(ct), run_time=1.0)
        self.den("s01", 0.55)
        h1 = chu("Vì sao có π?", co=54, mau=VANG, dam=True).move_to(DOWN * 0.6)
        self.hien(h1, am="pop", run_time=0.3)
        self.den("s01", 0.75)
        h2 = chu("Vì sao bình phương?", co=54, mau=VANG, dam=True).move_to(DOWN * 1.8)
        self.hien(h2, am="pop", run_time=0.3)
        self.den("s02")
        self.play(FadeOut(VGroup(h1, h2)), run_time=0.4)

    # ---------------------------------------------------------------- thái lát
    def thai_lat(self):
        self.den("s03")
        self.sang()
        a, b = 0.4, 6.0
        ax = truc()
        do_thi = ax.plot(f, x_range=[a, b], color=TRANG, stroke_width=5)
        ten = tex("y=f(x)", co=38).move_to(ax.c2p(4.9, 2.0))
        mien = ax.get_area(do_thi, x_range=[a, b], color=XANH, opacity=0.45)
        ox = tex("x", co=36, mau=XAM).next_to(ax.c2p(6.6, 0), DOWN, buff=0.1)
        self.play(Create(ax), FadeIn(ox), run_time=0.4)
        self.play(Create(do_thi), FadeIn(ten), run_time=0.8)
        nhan_ab = VGroup(tex("a", co=38).next_to(ax.c2p(a, 0), DOWN + LEFT * 0.3, buff=0.1),
                         tex("b", co=38).next_to(ax.c2p(b, 0), DOWN + RIGHT * 0.3, buff=0.1))
        self.play(FadeIn(mien), FadeIn(nhan_ab), run_time=0.5)

        self.den("s03", 0.55)
        quay = ValueTracker(0.0)
        khoi_ = khoi_xoay(ax, f, a, b)

        def mien_quay():
            c = np.cos(quay.get_value())
            xs = np.linspace(a, b, 50)
            pts = [ax.c2p(x, 0) for x in xs[::-1]] + [ax.c2p(x, f(x) * c) for x in xs]
            return Polygon(*pts, stroke_width=0, fill_color=XANH, fill_opacity=0.5)
        mq = always_redraw(mien_quay)
        self.remove(mien)
        self.add(mq)
        self.am("vut")
        self.play(quay.animate.set_value(TAU), FadeIn(khoi_), FadeOut(do_thi), FadeOut(ten),
                  run_time=2.2, rate_func=smooth)
        self.remove(mq)

        self.den("s04")
        ten_k = chu("khối tròn xoay", co=46, mau=XANH, dam=True).move_to(UP * 5.6)
        self.hien(ten_k, am="pop", run_time=0.3)
        self.den("s04", 0.45)
        ca_rot = chu("thái như củ cà rốt", co=44).move_to(DOWN * 0.8)
        self.hien(ca_rot, am=None, run_time=0.3)
        cac_lat = VGroup(*[lat(ax, f, x, TRANG, 2).set_fill(opacity=0) for x in np.linspace(a + 0.4, b - 0.4, 12)])
        self.am("lach_cach")
        self.play(LaggedStart(*[Create(l) for l in cac_lat], lag_ratio=0.15), run_time=1.6)

        # Một lát cắt là hình tròn bán kính f(x)
        self.den("s05")
        x0 = 3.6
        self.play(FadeOut(cac_lat), FadeOut(ca_rot), run_time=0.3)
        mot = lat(ax, f, x0)
        nhan_x = tex("x", co=38, mau=VANG).next_to(ax.c2p(x0, -f(x0)), DOWN, buff=0.15)
        self.am("pop")
        self.play(FadeIn(mot), FadeIn(nhan_x), run_time=0.4)
        self.den("s05", 0.25)
        R = 1.25
        tron = Circle(radius=R, color=VANG, stroke_width=5, fill_color=VANG, fill_opacity=0.3).move_to(DOWN * 1.6)
        self.play(TransformFromCopy(mot, tron), run_time=0.7)
        nhan_tron = chu("hình tròn", co=40, mau=VANG).next_to(tron, LEFT, buff=0.3)
        self.hien(nhan_tron, am=None, run_time=0.3)
        self.den("s05", 0.6)
        bk = Line(tron.get_center(), tron.get_center() + UP * R, color=TRANG, stroke_width=5)
        bk_tren = Line(ax.c2p(x0, 0), ax.c2p(x0, f(x0)), color=TRANG, stroke_width=5)
        self.play(Create(bk), Create(bk_tren), run_time=0.5)
        nhan_bk = tex("f(x)", co=40).next_to(bk, RIGHT, buff=0.15)
        self.play(FadeIn(nhan_bk), run_time=0.3)

        self.den("s06")
        s = MathTex(r"S=\pi\,", r"f(x)", r"^2", font_size=60 * 1.9, color=TRANG).move_to(DOWN * 4.1)
        self.play(Write(s), run_time=0.9)
        self.den("s07")
        self.am("ding")
        self.play(s[0].animate.set_color(VANG), s[2].animate.set_color(VANG), run_time=0.3)
        self.play(Indicate(s[0][-1], color=VANG), Indicate(s[2], color=VANG), run_time=0.8)
        nguon = chu("từ diện tích hình tròn πR²", co=38, mau=XAM).move_to(DOWN * 5.0)
        self.hien(nguon, am=None, run_time=0.3)

        # Đồng xu
        self.den("s08")
        self.play(FadeOut(VGroup(tron, nhan_tron, bk, nhan_bk, nguon)), s.animate.move_to(DOWN * 4.4),
                  run_time=0.4)
        ux, uy = don_vi(ax)
        dx = 0.45
        xu = VGroup(
            Rectangle(width=dx * ux, height=2 * f(x0) * uy, stroke_width=0, fill_color=VANG, fill_opacity=0.5),
            Ellipse(width=2 * f(x0) * uy * DET, height=2 * f(x0) * uy, color=VANG, stroke_width=4,
                    fill_color=VANG, fill_opacity=0.6).shift(RIGHT * dx * ux / 2),
        ).move_to(ax.c2p(x0, 0))
        self.play(FadeOut(mot), FadeOut(bk_tren), FadeIn(xu), run_time=0.4)
        day = Brace(xu[0], DOWN, color=VANG, buff=0.08)
        day_t = tex(r"\Delta x", co=40, mau=VANG).next_to(day, DOWN, buff=0.08)
        self.play(FadeOut(nhan_x), GrowFromCenter(day), FadeIn(day_t), run_time=0.4)
        self.den("s08", 0.3)
        ten_xu = chu("≈ một đồng xu", co=44, mau=VANG, dam=True).move_to(DOWN * 1.3)
        self.hien(ten_xu, am="pop", run_time=0.3)
        self.den("s08", 0.75)
        dv = tex(r"\Delta V\approx\pi f^2(x)\,\Delta x", co=56, mau=VANG).move_to(DOWN * 4.4)
        self.play(ReplacementTransform(s, dv), run_time=0.6)

        self.den("s09")
        self.play(FadeOut(VGroup(xu, day, day_t, ten_xu)), run_time=0.3)
        xu8 = dong_xu(ax, f, a, b, 8)
        self.am("lach_cach")
        self.play(LaggedStart(*[FadeIn(r, shift=DOWN * 0.3) for r in xu8], lag_ratio=0.1), run_time=1.0)
        tong = tex(r"V\approx\sum \pi f^2(x_i)\,\Delta x", co=54).move_to(DOWN * 1.5)
        self.play(Write(tong), run_time=0.7)

        self.den("s10")
        xu20 = dong_xu(ax, f, a, b, 20)
        self.am("tick")
        self.play(ReplacementTransform(xu8, xu20), run_time=0.7)
        xu60 = dong_xu(ax, f, a, b, 60)
        self.am("tick")
        self.play(ReplacementTransform(xu20, xu60), run_time=0.7)

        self.den("s11")
        gh = tex(r"\Delta x\to 0", co=50, mau=XAM).move_to(DOWN * 0.4)
        self.hien(gh, am=None, run_time=0.3)
        self.den("s12")
        V = tex(r"V=\pi\int_a^b f^2(x)\,dx", co=64, mau=VANG).move_to(DOWN * 2.2)
        self.am("ding")
        self.play(FadeOut(xu60), ReplacementTransform(tong, V), FadeOut(gh), FadeOut(dv), run_time=0.9)
        khung = SurroundingRectangle(V, color=VANG, buff=0.22, corner_radius=0.1)
        self.play(Create(khung), run_time=0.4)

        self.den("s13")
        kh = chu("Không cần học thuộc", co=46, dam=True).move_to(UP * 5.6)
        self.play(FadeOut(ten_k), run_time=0.2)
        self.hien(kh, am="bup", run_time=0.3)
        self.den("s14")
        g1 = chu("diện tích 1 lát", co=38, mau=XANH).move_to([1.3, -4.1, 0])
        m1 = Arrow(g1.get_top(), V.get_center() + RIGHT * 0.6 + DOWN * 0.3, buff=0.12, color=XANH, stroke_width=4)
        self.hien(VGroup(g1, m1), am="pop", run_time=0.3)
        self.den("s14", 0.5)
        g2 = chu("cộng tất cả lát", co=38, mau=LUC).move_to([-2.2, -4.9, 0])
        m2 = Arrow(g2.get_top(), V.get_center() + LEFT * 0.9 + DOWN * 0.4, buff=0.12, color=LUC, stroke_width=4)
        self.hien(VGroup(g2, m2), am="pop", run_time=0.3)

    # ---------------------------------------------------------------- quả cầu
    def qua_cau(self):
        self.den("s15")
        self.sang()
        tieu = chu("Thử: thể tích quả cầu", co=52, dam=True).move_to(UP * 5.7)
        self.hien(tieu, am=None, run_time=0.3)
        ax = truc(y_tam=2.4, x_rg=(-2.6, 2.6), y_rg=(-2.2, 2.2), x_len=5.2 * 4.6 / 4.4)
        ux, uy = don_vi(ax)
        r = 1.9
        nua = ax.plot(lambda x: np.sqrt(max(r * r - x * x, 0)), x_range=[-r, r, 0.01], color=VANG, stroke_width=5)
        self.play(Create(ax), run_time=0.4)

        self.den("s16")
        self.play(Create(nua), run_time=0.7)
        cau = VGroup(Circle(radius=r * ux, color=TRANG, stroke_width=4, fill_color=XANH, fill_opacity=0.3),
                     DashedVMobject(Ellipse(width=2 * r * ux * DET, height=2 * r * ux, color=TRANG, stroke_width=2),
                                    num_dashes=24)).move_to(ax.c2p(0, 0))
        self.am("vut")
        self.play(FadeIn(cau, scale=0.3), run_time=0.9)

        self.den("s17")
        pt = tex(r"y=\sqrt{r^2-x^2}", co=56).move_to(DOWN * 1.4)
        self.play(Write(pt), run_time=0.8)
        self.den("s17", 0.7)
        khoang = tex(r"-r\le x\le r", co=44, mau=XAM).move_to(DOWN * 2.6)
        self.play(FadeIn(khoang), run_time=0.3)

        self.den("s18")
        pt2 = tex(r"y^2=r^2-x^2", co=56, mau=VANG).move_to(DOWN * 1.4)
        self.am("pop")
        self.play(ReplacementTransform(pt, pt2), run_time=0.6)

        self.den("s19")
        tp = tex(r"V=\pi\int_{-r}^{r}(r^2-x^2)\,dx", co=50).move_to(DOWN * 3.1)
        self.play(FadeOut(khoang), Write(tp), run_time=0.8)
        self.den("s19", 0.45)
        tp2 = tex(r"=\pi\left(2r^3-\tfrac{2}{3}r^3\right)", co=50).move_to(DOWN * 4.6)
        self.play(Write(tp2), run_time=0.7)

        self.den("s20")
        kq = tex(r"V=\tfrac{4}{3}\pi r^3", co=66, mau=VANG).move_to(DOWN * 3.4)
        self.am("ding")
        self.play(FadeOut(VGroup(tp, tp2)), FadeIn(kq, scale=1.2), run_time=0.5)
        self.play(Create(SurroundingRectangle(kq, color=VANG, buff=0.2, corner_radius=0.1)), run_time=0.4)
        lop9 = chu("đúng công thức lớp 9", co=40, mau=XAM).move_to(DOWN * 4.8)
        self.hien(lop9, am=None, run_time=0.3)

    # ---------------------------------------------------------------- bẫy
    def bay(self):
        self.den("s22")
        self.sang()
        bay = chu("BẪY hay gặp", co=60, mau=DO, dam=True).move_to(UP * 5.7)
        self.hien(bay, am="bup", run_time=0.3)

        self.den("s23")
        a, b = 0.4, 6.0
        ax = truc(y_tam=2.3)
        gf = lambda x: 1.55 + 0.35 * np.sin(0.8 * x)          # noqa: E731
        gg = lambda x: 0.6 + 0.15 * np.cos(0.9 * x)           # noqa: E731
        df = ax.plot(gf, x_range=[a, b], color=TRANG, stroke_width=4)
        dg = ax.plot(gg, x_range=[a, b], color=DO, stroke_width=4)
        mien = ax.get_area(df, x_range=[a, b], bounded_graph=dg, color=XANH, opacity=0.5)
        nhan = VGroup(tex("f", co=40).next_to(ax.c2p(b, gf(b)), RIGHT, buff=0.1),
                      tex("g", co=40, mau=DO).next_to(ax.c2p(b, gg(b)), RIGHT, buff=0.1))
        self.play(Create(ax), Create(df), Create(dg), FadeIn(nhan), run_time=0.8)
        self.play(FadeIn(mien), run_time=0.4)
        self.den("s23", 0.45)
        k = khoi_xoay(ax, gf, a, b, ham_trong=gg)
        self.am("vut")
        self.play(FadeIn(k), FadeOut(mien), run_time=0.8)
        self.den("s23", 0.7)
        ux, uy = don_vi(ax)
        x0 = 3.2
        vong = VGroup(
            lat(ax, gf, x0, VANG),
            Ellipse(width=2 * gg(x0) * uy * DET, height=2 * gg(x0) * uy, color=DO, stroke_width=4,
                    fill_color=NEN, fill_opacity=1).move_to(ax.c2p(x0, 0)))
        self.play(FadeIn(vong), run_time=0.3)
        RL, RN = 1.5, 0.6
        dem = VGroup(Circle(radius=RL, color=VANG, stroke_width=5, fill_color=VANG, fill_opacity=0.35),
                     Circle(radius=RN, color=DO, stroke_width=5, fill_color=NEN, fill_opacity=1)
                     ).move_to(DOWN * 1.9)
        self.play(TransformFromCopy(vong, dem), run_time=0.6)
        ten_dem = chu("vòng đệm", co=42, mau=VANG, dam=True).next_to(dem, LEFT, buff=0.25)
        self.hien(ten_dem, am="pop", run_time=0.3)

        self.den("s24")
        s = tex(r"S=\pi f^2-\pi g^2", co=56).move_to(DOWN * 4.3)
        self.play(Write(s), run_time=0.8)

        self.den("s25")
        self.play(FadeOut(VGroup(dem, ten_dem, vong)), run_time=0.3)
        dung = tex(r"V=\pi\int_a^b\left(f^2-g^2\right)dx", co=54, mau=LUC).move_to(DOWN * 1.4)
        self.am("ding")
        self.play(ReplacementTransform(s, dung), run_time=0.7)
        tick = chu("ĐÚNG", co=40, mau=LUC, dam=True).next_to(dung, UP, buff=0.2)
        self.hien(tick, am=None, run_time=0.2)

        self.den("s26")
        sai = tex(r"V=\pi\int_a^b(f-g)^2\,dx", co=54, mau=DO).move_to(DOWN * 3.9)
        self.play(Write(sai), run_time=0.8)
        self.den("s26", 0.75)
        gach = Cross(sai, stroke_color=DO, stroke_width=7)
        chu_sai = chu("SAI", co=40, mau=DO, dam=True).next_to(sai, DOWN, buff=0.2)
        self.am("bup")
        self.play(Create(gach), FadeIn(chu_sai), run_time=0.4)

        self.den("s28")
        self.sang()
        vd = khoi(["Thử: f = 2, g = 1", "trên đoạn [0; 1]"], co=54, dam=True).move_to(UP * 4.0)
        self.hien(vd)
        self.den("s28", 0.5)
        d = tex(r"\pi\int_0^1(4-1)\,dx=3\pi", co=56, mau=LUC).move_to(UP * 1.4)
        self.play(Write(d), run_time=0.7)
        self.den("s28", 0.8)
        s_ = tex(r"\pi\int_0^1(2-1)^2\,dx=\pi", co=56, mau=DO).move_to(DOWN * 1.2)
        self.play(Write(s_), run_time=0.6)

    # ---------------------------------------------------------------- kết
    def ket(self):
        self.den("s29")
        self.sang()
        hoi = khoi(["Quay quanh trục Ox", "miền giới hạn bởi"], co=52, dam=True).move_to(UP * 3.6)
        ct = VGroup(tex(r"y=\sqrt{x},\ y=0", co=56, mau=VANG),
                    tex(r"0\le x\le 4", co=56, mau=VANG)).arrange(DOWN, buff=0.3).move_to(UP * 1.2)
        h2 = chu("Thể tích bằng bao nhiêu?", co=52, dam=True).move_to(DOWN * 0.8)
        self.hien(hoi, am=None)
        self.play(Write(ct), run_time=0.8)
        self.hien(h2, am="bup")
        self.den("s30")
        self.hien(the("Bình luận đáp án nhé!", VANG, co=54).move_to(DOWN * 2.6), am="ding")
