"""Video không lời: tiếp tuyến trượt trên đồ thị, độ dốc từng điểm tự vẽ ra đồ thị đạo hàm."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
from ken_video import *     # noqa: E402,F403


def so(x):
    s = f"{x:+.2f}".replace(".", ",").replace("-", "−")
    return "0,00" if s in ("+0,00", "−0,00") else s


class DaoHamTuVe(KenKhongLoi):

    # ---------- một lượt: đồ thị trên, độ dốc vẽ ở dưới ----------
    def dung_truc(self, x_rg, y_tren, y_duoi):
        tren = Axes(x_range=x_rg, y_range=y_tren, x_length=7.6, y_length=4.0, tips=False,
                    axis_config={"color": XAM, "stroke_width": 3}).move_to(UP * 2.5)
        duoi = Axes(x_range=x_rg, y_range=y_duoi, x_length=7.6, y_length=4.0, tips=False,
                    axis_config={"color": XAM, "stroke_width": 3}).move_to(DOWN * 3.0)
        # đặt hai trục Oy thẳng hàng theo cùng một x
        duoi.shift(RIGHT * (tren.c2p(0, 0)[0] - duoi.c2p(0, 0)[0]))
        return tren, duoi

    def luot(self, f, df, tren, duoi, x0, x_dung, x1, toc=1.0):
        """Cho tiếp tuyến trượt từ x0 tới x1, dừng ở các điểm trong x_dung (độ dốc = 0)."""
        x = ValueTracker(x0)

        def tiep_tuyen():
            a = x.get_value()
            p = tren.c2p(a, f(a))
            d = tren.c2p(a + 1, f(a) + df(a)) - p
            d = d / np.linalg.norm(d)
            return Line(p - d * 1.1, p + d * 1.1, color=VANG, stroke_width=5)

        tt = always_redraw(tiep_tuyen)
        cham_tren = always_redraw(lambda: Dot(tren.c2p(x.get_value(), f(x.get_value())),
                                              radius=0.1, color=VANG))
        cham_duoi = always_redraw(lambda: Dot(duoi.c2p(x.get_value(), df(x.get_value())),
                                              radius=0.11, color=VANG))
        noi = always_redraw(lambda: DashedLine(
            tren.c2p(x.get_value(), f(x.get_value())),
            duoi.c2p(x.get_value(), df(x.get_value())),
            color=XAM, stroke_width=2, dash_length=0.12))
        giua = (x0 + x1) / 2
        nhan = always_redraw(lambda: chu("dốc " + so(df(x.get_value())), co=36, mau=VANG)
                             .next_to(duoi.c2p(x.get_value(), df(x.get_value())),
                                      UP + (RIGHT if x.get_value() < giua else LEFT), buff=0.12))
        vet = TracedPath(cham_duoi.get_center, stroke_color=VANG, stroke_width=6)
        self.add(noi, vet)
        self.am("pop")
        self.play(FadeIn(tt), FadeIn(cham_tren), FadeIn(cham_duoi), FadeIn(nhan), run_time=0.4)

        moc = list(x_dung) + [x1]
        for i, dich in enumerate(moc):
            quang = abs(dich - x.get_value())
            self.play(x.animate.set_value(dich), run_time=quang / toc, rate_func=linear)
            if i < len(x_dung):
                self.am("tick")
                vong = Circle(radius=0.32, color=VANG, stroke_width=5).move_to(tren.c2p(dich, f(dich)))
                self.play(Create(vong), run_time=0.25)
                self.play(FadeOut(vong), run_time=0.45)
        return VGroup(tt, cham_tren, cham_duoi, noi, nhan, vet)

    def noi_dung(self):
        # ---------- Lượt 1: f(x) = x³/3 − x ----------
        tieu = khoi(["Ghi lại độ dốc", "tại từng điểm"], co=50, dam=True).move_to(UP * 5.7)
        self.hien(tieu, am=None)
        f = lambda t: t ** 3 / 3 - t            # noqa: E731
        df = lambda t: t ** 2 - 1               # noqa: E731
        tren, duoi = self.dung_truc([-2.2, 2.2, 1], [-1.6, 1.6, 1], [-1.4, 3.9, 1])
        do_thi = tren.plot(f, x_range=[-2.2, 2.2], color=TRANG, stroke_width=5)
        ten = tex(r"y=\tfrac{x^3}{3}-x", co=36, mau=TRANG).move_to(tren.c2p(-1.25, 1.45))
        self.play(Create(tren), Create(duoi), run_time=0.6)
        self.play(Create(do_thi), FadeIn(ten), run_time=0.9)
        cu = self.luot(f, df, tren, duoi, -2.2, [-1, 1], 2.2, toc=0.75)

        # độ dốc = 0 ở đúng đỉnh và đáy
        self.play(FadeOut(tieu, shift=UP * 0.2), run_time=0.3)
        tieu = khoi(["Dốc = 0", "đúng ở đỉnh và đáy"], co=50, mau=VANG, dam=True).move_to(UP * 5.7)
        self.hien(tieu, am="ding")
        diem0 = VGroup(*[Dot(duoi.c2p(a, 0), radius=0.13, color=VANG) for a in (-1, 1)])
        cuc = VGroup(*[Dot(tren.c2p(a, f(a)), radius=0.13, color=VANG) for a in (-1, 1)])
        self.play(FadeIn(diem0, scale=2), FadeIn(cuc, scale=2), run_time=0.5)
        self.cho(1.8)

        self.play(FadeOut(tieu, shift=UP * 0.2), run_time=0.3)
        tieu = khoi(["Đồ thị vừa vẽ ra", "chính là đạo hàm"], co=50, dam=True).move_to(UP * 5.7)
        self.hien(tieu, am=None)
        dh = tex(r"y'=x^2-1", co=40, mau=VANG).move_to(duoi.c2p(0, 2.9)).add_background_rectangle(color=NEN, opacity=1, buff=0.08)
        self.am("bup")
        self.play(Write(dh), run_time=0.7)
        self.cho(2.2)

        # ---------- Lượt 2: sin x, đố trước ----------
        self.sang()
        tren, duoi = self.dung_truc([0, 2 * PI, PI / 2], [-1.4, 1.4, 1], [-1.4, 1.4, 1])
        do_thi = tren.plot(np.sin, x_range=[0, 2 * PI], color=TRANG, stroke_width=5)
        ten = tex(r"y=\sin x", co=38).move_to(tren.c2p(4.9, 1.15))
        self.play(Create(tren), Create(duoi), run_time=0.5)
        self.play(Create(do_thi), FadeIn(ten), run_time=0.8)
        hoi = khoi(["Đố: đồ thị bên dưới", "sẽ là gì?"], co=50, dam=True).move_to(UP * 5.7)
        self.hien(hoi, am="bup")
        self.dem_nguoc(4, vi_tri=duoi.c2p(PI, 0))
        cu = self.luot(np.sin, np.cos, tren, duoi, 0, [PI / 2, 3 * PI / 2], 2 * PI, toc=1.5)

        cos_ = duoi.plot(np.cos, x_range=[0, 2 * PI], color=XANH, stroke_width=4)
        cos_ = DashedVMobject(cos_, num_dashes=40)
        self.play(FadeOut(hoi, shift=UP * 0.2), run_time=0.3)
        dap = tex(r"(\sin x)'=\cos x", co=56, mau=VANG).move_to(UP * 5.7)
        self.am("ding")
        self.play(Write(dap), Create(cos_), run_time=1.0)
        self.cho(2.6)

        self.ket_hoi(["Còn đồ thị", "của hàm này thì sao?"], r"y=e^x")
