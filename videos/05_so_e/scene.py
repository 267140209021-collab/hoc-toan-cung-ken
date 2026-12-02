"""
HỌC TOÁN CÙNG KEN — Video 5: Số e từ đâu ra?

Mạch: lãi kép chia nhỏ kỳ -> (1 + 1/n)^n tiến tới e -> e là tăng trưởng liên tục
-> độ dốc của e^x bằng chính chiều cao -> ln và quy tắc 70.

Hình khớp giọng thu thật qua moc.json (tools/can_cau.py), giống video 4.
"""

import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))

from manim import *
from ken_style import *

NHAP = dat_khung()
AM = Path(__file__).resolve().parents[2] / "tools" / "am"
MOC = json.loads((Path(__file__).parent / "moc.json").read_text(encoding="utf-8"))

DO = "#F07070"
LUC = "#6FD39A"
O_TOI = "#1A2A5C"


def tex(s, co=60, mau=TRANG):
    # MathTex trông nhỏ hơn Text cùng cỡ khoảng 2 lần -> nhân 1,9; không vượt lề
    t = MathTex(s, font_size=co * 1.9, color=mau)
    if t.width > 7.8:
        t.scale_to_fit_width(7.8)
    return t


def the(noi_dung, mau_nen, mau_chu=NEN, co=36):
    t = chu(noi_dung, co=co, mau=mau_chu, dam=True)
    nen = RoundedRectangle(corner_radius=0.15, width=t.width + 0.5, height=t.height + 0.35,
                           fill_color=mau_nen, fill_opacity=1, stroke_width=0)
    return VGroup(nen, t.move_to(nen))


def cung(a, b, nhan, mau=VANG, cao=0.55, co=34):
    """Mũi tên cong 'x a' nối hai điểm trên trục."""
    m = CurvedArrow(a + UP * 0.5, b + UP * 0.5, angle=-PI / 2.2, color=mau,
                    stroke_width=4, tip_length=0.18)
    t = chu(nhan, co=co, mau=mau, dam=True).next_to(m, UP, buff=0.05)
    return VGroup(m, t)


class SoE(KenScene):

    # ---------------- thời gian ----------------
    def gio(self, k, phan=0.0):
        bd, kt = MOC["cau"][k]
        return bd + phan * (kt - bd)

    def den(self, k, phan=0.0):
        t = self.gio(k, phan) if isinstance(k, str) else k
        dt = t - self.renderer.time
        if dt > 1 / 30:
            self.wait(dt)
        elif dt < -0.05:
            print(f"[tre nhip] {k} {phan}: mốc {t:.1f}s nhưng đã ở {self.renderer.time:.2f}s")

    def am(self, ten, tre=0.0):
        duong = AM / f"{ten}.wav"
        if duong.exists():
            self.add_sound(str(duong), time_offset=tre)

    def don(self, run_time=0.5):
        if self.mobjects:
            self.play(*[FadeOut(m) for m in self.mobjects], run_time=run_time)

    def sang(self):
        """Sang chương: xoá màn hình kèm tiếng lướt."""
        self.am("vut")
        self.don(0.45)

    def dong(self, noi_dung, y, co=42, mau=TRANG, dam=False):
        return chu(noi_dung, co=co, mau=mau, dam=dam).move_to(UP * y)

    def hien(self, mob, am="pop", run_time=0.5, **kw):
        if am:
            self.am(am)
        self.play(FadeIn(mob, shift=UP * 0.2, **kw), run_time=run_time)
        return mob

    # ---------------- dựng ----------------
    def construct(self):
        self.g0_ngan_hang()
        self.g1_bang_so()
        self.g2_cong_thuc()
        self.g3_y_nghia()
        self.g4_do_doc()
        self.g5_ln()
        self.g6_ket()
        self.wait(max(0.1, MOC["het"] - self.renderer.time))

    # ================= 0. Ngân hàng =================
    def cot(self, gia_tri, x, mau=XANH, day=1.3):
        """Cột tiền: 1 triệu = cao 1,6 đơn vị, đáy ở y = -2."""
        r = Rectangle(width=day, height=1.6 * gia_tri, fill_color=mau, fill_opacity=0.85,
                      stroke_width=0)
        return r.move_to([x, -2, 0], aligned_edge=DOWN)

    def nhan_cot(self, cot, chu_so, mau=TRANG):
        return chu(chu_so, co=36, mau=mau, dam=True).next_to(cot, UP, buff=0.18)

    def g0_ngan_hang(self):
        tieu = self.dong("Gửi 1 triệu, lãi 100%/năm", 5.4, co=46, dam=True)
        day = Line([-3.8, -2, 0], [3.8, -2, 0], color=XAM, stroke_width=3)
        c0 = self.cot(1, -2.2)
        n0 = self.nhan_cot(c0, "1 triệu")
        self.am("pop")
        self.play(FadeIn(tieu, shift=DOWN * 0.2), Create(day), GrowFromEdge(c0, DOWN), FadeIn(n0),
                  run_time=0.8)

        self.den("s02")
        c1 = self.cot(2, 2.2, mau=VANG)
        n1 = self.nhan_cot(c1, "2 triệu", VANG)
        g1 = chu("lãi 1 lần/năm", co=30, mau=XAM).next_to(c1, DOWN, buff=0.25)
        self.am("tick")
        self.play(GrowFromEdge(c1, DOWN), FadeIn(n1), FadeIn(g1), run_time=0.7)

        self.den("s03")
        hoi = self.dong("Tính lãi 2 lần mỗi năm?", 4.3, co=42, mau=XANH)
        self.hien(hoi)

        self.den("s04")
        self.play(FadeOut(VGroup(c1, n1, g1)), run_time=0.3)
        ca = self.cot(1.5, 0, mau=XANH)
        na = self.nhan_cot(ca, "1,5 triệu")
        ga = chu("sau nửa năm: +50%", co=30, mau=XAM).next_to(ca, DOWN, buff=0.25)
        self.am("tick")
        self.play(GrowFromEdge(ca, DOWN), FadeIn(na), FadeIn(ga), run_time=0.6)

        self.den("s05")
        cb = self.cot(2.25, 2.4, mau=VANG)
        nb = self.nhan_cot(cb, "2,25 triệu", VANG)
        gb = chu("cả năm", co=30, mau=XAM).next_to(cb, DOWN, buff=0.25)
        mt = Arrow(ca.get_right() + UP * 0.5, cb.get_left() + UP * 0.5, color=TRANG, buff=0.1,
                   stroke_width=4)
        nm = chu("+50%", co=28, mau=TRANG).next_to(mt, UP, buff=0.08)
        self.am("tick")
        self.play(GrowArrow(mt), FadeIn(nm), GrowFromEdge(cb, DOWN), FadeIn(nb), FadeIn(gb),
                  run_time=0.8)

        self.den("s06")
        moc2 = DashedLine([-3.6, -2 + 3.2, 0], [3.6, -2 + 3.2, 0], color=XAM, dash_length=0.12)
        n2 = chu("2 triệu", co=26, mau=XAM).next_to(moc2, LEFT, buff=0.1).shift(RIGHT * 1.3 + UP * 0.25)
        self.am("ding")
        self.play(Create(moc2), FadeIn(n2), Indicate(nb, color=VANG, scale_factor=1.25), run_time=0.6)

        self.den("s07")
        self.play(FadeOut(VGroup(tieu, hoi, day, c0, n0, ca, na, ga, cb, nb, gb, mt, nm, moc2, n2)),
                  run_time=0.4)
        cau = VGroup(*[chu(t, co=54, dam=True) for t in ["Mỗi tháng?", "Mỗi ngày?", "Mỗi giây?"]])
        cau.arrange(DOWN, buff=0.45).move_to(UP * 2.4)
        for i, c in enumerate(cau):
            self.den("s07", 0.08 + 0.18 * i)
            self.hien(c, run_time=0.35)
        self.den("s07", 0.7)
        vh = tex(r"\to\ \infty\ ?", co=70, mau=DO).move_to(DOWN * 0.9)
        self.hien(vh, am="bup")

        self.den("s08", 0.65)
        self.play(FadeOut(VGroup(cau, vh)), run_time=0.35)
        e = tex("e", co=200, mau=VANG).move_to(UP * 0.8)
        self.am("cao_trao")
        self.play(FadeIn(e, scale=0.6), run_time=0.8)

    # ================= 1. Bảng số =================
    def g1_bang_so(self):
        self.den("s09")
        self.sang()
        tieu = self.dong("Chia nhỏ kỳ tính lãi", 6.0, co=46, dam=True)
        self.hien(tieu, am=None)
        dong = [("Năm", "1", "2"), ("Nửa năm", "2", "2,25"), ("Quý", "4", "2,441"),
                ("Tháng", "12", "2,613"), ("Ngày", "365", "2,715"), ("Giây", "31\\,536\\,000", "2,71828")]
        hang = VGroup()
        for i, (ten, n, v) in enumerate(dong):
            h = VGroup(chu(ten, co=36), tex(n, co=30, mau=XAM), chu(v + " tr", co=40, dam=True))
            h[0].move_to([-2.9, 0, 0])
            h[1].move_to([0.0, 0, 0])
            h[2].move_to([2.8, 0, 0])
            h.move_to(UP * (4.6 - 0.85 * i), coor_mask=[0, 1, 0])
            hang.add(h)
        dau = VGroup(chu("Kỳ", co=28, mau=XAM).move_to([-2.9, 5.35, 0]),
                     chu("Số lần n", co=28, mau=XAM).move_to([0.0, 5.35, 0]),
                     chu("Cuối năm có", co=28, mau=XAM).move_to([2.8, 5.35, 0]))
        self.play(FadeOut(tieu), FadeIn(dau), FadeIn(hang[0]), FadeIn(hang[1]), run_time=0.5)

        # Đồ thị điểm tiến dần tới e
        truc = Line([-3.6, -4.6, 0], [3.6, -4.6, 0], color=XAM, stroke_width=2)
        def y(v):
            return -4.6 + (v - 1.8) * 4.2
        diem = VGroup(*[Dot([-3.0 + 1.2 * i, y(float(d[2].replace(",", "."))), 0], radius=0.11, color=XANH)
                        for i, d in enumerate(dong)])
        self.play(Create(truc), FadeIn(diem[0]), FadeIn(diem[1]), run_time=0.4)
        for k, i in [("s10", 2), ("s11", 3), ("s12", 4), ("s13", 5)]:
            self.den(k, 0.15)
            self.am("tick")
            self.play(FadeIn(hang[i], shift=LEFT * 0.3), FadeIn(diem[i], scale=2), run_time=0.45)

        self.den("s14", 0.55)
        e_y = y(2.718281828)
        tran = DashedLine([-3.6, e_y, 0], [3.6, e_y, 0], color=VANG, dash_length=0.14)
        ne = tex(r"2{,}71828\ldots", co=30, mau=VANG).next_to(tran, UP, buff=0.12).to_edge(LEFT, buff=0.6)
        self.play(Create(tran), FadeIn(ne), run_time=0.7)

        self.den("s15")
        khung = SurroundingRectangle(hang[5][2], color=VANG, buff=0.12)
        bang = tex(r"= e", co=60, mau=VANG).next_to(ne, RIGHT, buff=0.3)
        self.am("ding")
        self.play(Create(khung), FadeIn(bang, scale=1.3), run_time=0.5)

    # ================= 2. Công thức =================
    def g2_cong_thuc(self):
        self.den("s16")
        self.sang()
        hoi = self.dong("Vì sao lại có giới hạn?", 5.4, co=48, dam=True)
        self.hien(hoi, am=None)

        self.den("s17")
        y1 = chu("Chia năm thành n kỳ", co=38).move_to(UP * 3.8)
        y2 = VGroup(chu("mỗi kỳ lãi", co=38), tex(r"\tfrac{1}{n}", co=44, mau=XANH)).arrange(RIGHT, buff=0.25)
        y3 = VGroup(chu("nhập vốn", co=38), tex("n", co=44, mau=DO), chu("lần", co=38)).arrange(RIGHT, buff=0.2)
        y2.move_to(UP * 2.8)
        y3.move_to(UP * 1.8)
        self.hien(y1, run_time=0.35)
        self.den("s17", 0.4)
        self.hien(y2, run_time=0.35)
        self.den("s17", 0.75)
        self.hien(y3, run_time=0.35)

        self.den("s18")
        ct = MathTex(r"\left(1+", r"\frac{1}{n}", r"\right)^{", r"n", r"}", font_size=150, color=TRANG)
        ct[1].set_color(XANH)
        ct[3].set_color(DO)
        ct.move_to(DOWN * 0.6)
        self.am("pop")
        self.play(Write(ct), run_time=0.9)

        self.den("s19")
        m1 = VGroup(Arrow(UP * 0.4, DOWN * 0.4, color=XANH, buff=0), chu("lãi mỗi kỳ nhỏ dần", co=32, mau=XANH))
        m1.arrange(RIGHT, buff=0.2).move_to(DOWN * 3.0 + LEFT * 0.0)
        m2 = VGroup(Arrow(DOWN * 0.4, UP * 0.4, color=DO, buff=0), chu("số kỳ nhiều dần", co=32, mau=DO))
        m2.arrange(RIGHT, buff=0.2).move_to(DOWN * 4.0)
        self.hien(m1, run_time=0.35)
        self.den("s19", 0.5)
        self.hien(m2, run_time=0.35)

        self.den("s20")
        gh = tex(r"\lim_{n\to\infty}\left(1+\frac{1}{n}\right)^{n} = e", co=58, mau=VANG).move_to(DOWN * 0.6)
        self.am("ding")
        self.play(FadeOut(VGroup(y1, y2, y3, m1, m2)), ReplacementTransform(ct, gh), run_time=0.9)
        khung = SurroundingRectangle(gh, color=VANG, buff=0.3, corner_radius=0.15)
        self.play(Create(khung), run_time=0.4)

    # ================= 3. Ý nghĩa =================
    def g3_y_nghia(self):
        self.den("s21")
        self.sang()
        hoi = VGroup(tex("e", co=90, mau=VANG), chu("là gì?", co=60, dam=True)).arrange(RIGHT, buff=0.3)
        hoi.move_to(UP * 5.0)
        self.hien(hoi)

        self.den("s22")
        y = chu("Tăng trưởng LIÊN TỤC:\nmỗi khoảnh khắc tăng\ntheo đúng lượng đang có", co=40,
                dam=True).move_to(UP * 2.6)
        self.hien(y, am=None)

        self.den("s23")
        xich = VGroup(the("Tiền", XANH), chu("→", co=48), the("Lãi", VANG), chu("→", co=48),
                      the("Lãi của lãi", DO))
        xich.arrange(RIGHT, buff=0.25).move_to(DOWN * 0.3)
        self.am("tick")
        self.play(LaggedStart(*[FadeIn(x, shift=RIGHT * 0.2) for x in xich], lag_ratio=0.3), run_time=1.2)

        self.den("s24")
        def o(ten, mau, giam=False, x=0):
            ax = Axes(x_range=[0, 3, 1], y_range=[0, 3, 1], x_length=2.2, y_length=1.8,
                      tips=False, axis_config={"color": XAM, "stroke_width": 2})
            f = (lambda t: 2.6 * np.exp(-0.9 * t)) if giam else (lambda t: 0.15 * np.exp(1.0 * t))
            g = ax.plot(f, x_range=[0, 2.95], color=mau, stroke_width=4)
            t = chu(ten, co=30, mau=mau, dam=True).next_to(ax, DOWN, buff=0.2)
            return VGroup(ax, g, t).move_to([x, -3.6, 0])
        ba = VGroup(o("Vi khuẩn", LUC, x=-2.9), o("Dân số", XANH, x=0), o("Phóng xạ", DO, giam=True, x=2.9))
        for i, b in enumerate(ba):
            self.den("s24", 0.1 + 0.2 * i)
            self.am("pop")
            self.play(FadeIn(b[0]), Create(b[1]), FadeIn(b[2]), run_time=0.45)
        self.den("s24", 0.8)
        kl = VGroup(tex("e", co=50, mau=VANG), chu("ở khắp nơi", co=36, mau=VANG, dam=True)).arrange(RIGHT, buff=0.2)
        kl.move_to(DOWN * 6.0)
        self.hien(kl, am="ding")

    # ================= 4. Độ dốc =================
    def g4_do_doc(self):
        self.den("s25")
        self.sang()
        tieu = self.dong("Tính chất đặc biệt nhất", 6.0, co=46, dam=True)
        self.hien(tieu, am=None)

        self.den("s26")
        ax = Axes(x_range=[-2.5, 1.6, 1], y_range=[0, 5, 1], x_length=7.4, y_length=6.2, tips=False,
                  axis_config={"color": XAM, "stroke_width": 2}).move_to(UP * 1.4)
        gr = ax.plot(np.exp, x_range=[-2.5, 1.6], color=VANG, stroke_width=5)
        ten = tex(r"y = e^{x}", co=44, mau=VANG).next_to(ax.c2p(1.45, 4.3), LEFT, buff=0.25)
        self.play(FadeIn(ax), Create(gr), FadeIn(ten), run_time=0.9)

        x = ValueTracker(-1.5)
        def tiep():
            x0 = x.get_value()
            y0 = np.exp(x0)
            a, b = x0 - 0.9, x0 + 0.9
            return Line(ax.c2p(a, y0 + y0 * (a - x0)), ax.c2p(b, y0 + y0 * (b - x0)), color=XANH,
                        stroke_width=5)
        tt = always_redraw(tiep)
        dd = always_redraw(lambda: Dot(ax.c2p(x.get_value(), np.exp(x.get_value())), radius=0.11, color=TRANG))
        def so():
            v = np.exp(x.get_value())
            g = VGroup(VGroup(chu("chiều cao", co=32, mau=TRANG), chu(f"{v:.2f}".replace(".", ","), co=38, dam=True)),
                       VGroup(chu("độ dốc", co=32, mau=XANH), chu(f"{v:.2f}".replace(".", ","), co=38, mau=XANH, dam=True)))
            for h in g:
                h.arrange(RIGHT, buff=0.3)
            return g.arrange(DOWN, buff=0.25, aligned_edge=LEFT).move_to(DOWN * 3.6)
        bang = always_redraw(so)

        self.den("s27")
        self.play(FadeIn(tt), FadeIn(dd), FadeIn(bang), run_time=0.4)
        self.play(x.animate.set_value(-0.6), run_time=max(0.5, self.gio("s28") - self.renderer.time - 0.1),
                  rate_func=linear)

        self.den("s28")
        self.am("tick")
        self.play(x.animate.set_value(0.0), run_time=0.6)
        m1 = Dot(ax.c2p(0, 1), radius=0.12, color=VANG)
        self.add(m1)

        self.den("s29")
        self.am("tick")
        self.play(x.animate.set_value(np.log(2)), run_time=0.6)
        m2 = Dot(ax.c2p(np.log(2), 2), radius=0.12, color=VANG)
        self.add(m2)

        self.den("s30")
        dh = tex(r"\left(e^{x}\right)' = e^{x}", co=60, mau=VANG).move_to(DOWN * 5.6)
        self.am("ding")
        self.play(FadeIn(dh, scale=1.2), x.animate.set_value(1.1), run_time=1.0)

        self.den("s31")
        self.play(FadeOut(VGroup(ax, gr, ten, tt, dd, bang, m1, m2, dh)), run_time=0.4)
        self.remove(tt, dd, bang)
        def hang(nen, ti, mau, y):
            g = VGroup(tex(nen, co=46, mau=mau), chu("độ dốc ≈", co=34), tex(ti, co=46, mau=mau),
                       chu("× chiều cao", co=34))
            return g.arrange(RIGHT, buff=0.25).move_to(UP * y)
        h2 = hang(r"2^{x}", r"0{,}69", XANH, 3.4)
        h3 = hang(r"3^{x}", r"1{,}10", DO, 1.8)
        he = hang(r"e^{x}", r"1", VANG, 0.2)
        self.hien(h2)
        self.den("s32")
        self.hien(h3)
        self.den("s33")
        self.hien(he, am="ding")
        khung = SurroundingRectangle(he, color=VANG, buff=0.25, corner_radius=0.12)
        self.play(Create(khung), run_time=0.4)

    # ================= 5. ln và quy tắc 70 =================
    def g5_ln(self):
        self.den("s34")
        self.sang()
        ln = tex(r"\ln x = \log_e x", co=70, mau=VANG).move_to(UP * 5.0)
        ten = chu("logarit tự nhiên", co=36, mau=VANG).next_to(ln, DOWN, buff=0.25)
        self.hien(VGroup(ln, ten))

        self.den("s35")
        y1 = VGroup(tex(r"\log", co=44), chu(": đếm số lần nhân", co=36)).arrange(RIGHT, buff=0.2)
        y1.move_to(UP * 2.6)
        self.hien(y1, run_time=0.4)
        self.den("s36")
        y2 = VGroup(tex(r"\ln", co=44, mau=VANG), chu(": thời gian tăng trưởng\nliên tục để đạt tới số đó", co=36)).arrange(RIGHT, buff=0.2)
        y2.move_to(UP * 1.3)
        self.hien(y2, run_time=0.4)

        self.den("s37")
        l2 = tex(r"\ln 2 \approx 0{,}69", co=60, mau=VANG).move_to(DOWN * 0.6)
        self.hien(l2, am="ding")
        self.den("s38")
        g = chu("Lãi 100% tính liên tục:\ngấp đôi sau ≈ 0,69 năm", co=36, mau=XANH).move_to(DOWN * 2.3)
        self.hien(g)

        self.den("s39")
        self.don(0.4)
        q = chu("QUY TẮC 70", co=80, mau=VANG, dam=True).move_to(UP * 4.0)
        self.am("bup")
        self.play(FadeIn(q, scale=0.8), run_time=0.6)
        self.den("s40")
        ct = VGroup(chu("Thời gian gấp đôi ≈", co=40), tex(r"\frac{70}{r}", co=60, mau=VANG),
                    chu("năm", co=40)).arrange(RIGHT, buff=0.25).move_to(UP * 1.6)
        self.hien(ct)
        nguon = tex(r"70 \approx 100\cdot\ln 2", co=36, mau=XAM).next_to(ct, DOWN, buff=0.4)
        self.hien(nguon, am=None)
        self.den("s41")
        vd = VGroup(chu("r = 7%", co=44, mau=XANH, dam=True), chu("→", co=44),
                    chu("≈ 10 năm gấp đôi", co=44, mau=VANG, dam=True)).arrange(RIGHT, buff=0.3).move_to(DOWN * 1.8)
        self.hien(vd, am="ding")

    # ================= 6. Kết =================
    def g6_ket(self):
        self.den("s42")
        self.sang()
        e = tex(r"e \approx 2{,}71828\ldots", co=80, mau=VANG).move_to(UP * 3.6)
        self.hien(e)
        self.den("s43")
        y = chu("tự xuất hiện mỗi khi\ntăng trưởng diễn ra liên tục", co=42, dam=True).move_to(UP * 1.6)
        self.hien(y, am=None)

        self.den("s45")
        self.play(FadeOut(VGroup(e, y)), run_time=0.4)
        hoi = chu("Bạn chọn ngân hàng\ntính lãi theo năm\nhay liên tục?", co=54, dam=True).move_to(UP * 2.4)
        self.hien(hoi)

        self.den("s46")
        bl = the("Bình luận nhé!", VANG, co=48).move_to(DOWN * 0.8)
        self.hien(bl, am="ding")
