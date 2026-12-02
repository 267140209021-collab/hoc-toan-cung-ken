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
    def khoi(self, dong, co=46, mau=TRANG, dam=False, buff=0.22):
        """Nhiều dòng chữ, mỗi dòng một Text (giãn dòng đều, không bị dính)."""
        return VGroup(*[chu(d, co=co, mau=mau, dam=dam) for d in dong]).arrange(DOWN, buff=buff)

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
    DAY = -4.2      # đáy các cột tiền
    DV = 2.6        # 1 triệu = cao 2,6 đơn vị

    def cot(self, gia_tri, x, mau=XANH, rong=1.9):
        r = Rectangle(width=rong, height=self.DV * gia_tri, fill_color=mau, fill_opacity=0.9,
                      stroke_width=0)
        return r.move_to([x, self.DAY, 0], aligned_edge=DOWN)

    def nhan_cot(self, cot, chu_so, mau=TRANG):
        return chu(chu_so, co=46, mau=mau, dam=True).next_to(cot, UP, buff=0.2)

    def duoi_cot(self, cot, noi_dung):
        return chu(noi_dung, co=38, mau=XAM).next_to(cot, DOWN, buff=0.3)

    def g0_ngan_hang(self):
        tieu = self.khoi(["Gửi 1 triệu", "lãi 100% mỗi năm"], co=58, dam=True).move_to(UP * 5.6)
        day = Line([-4.0, self.DAY, 0], [4.0, self.DAY, 0], color=XAM, stroke_width=3)
        c0 = self.cot(1, -2.6)
        n0 = self.nhan_cot(c0, "1 triệu")
        d0 = self.duoi_cot(c0, "ban đầu")
        self.am("pop")
        self.play(FadeIn(tieu, shift=DOWN * 0.2), Create(day), GrowFromEdge(c0, DOWN), FadeIn(n0), FadeIn(d0),
                  run_time=0.8)

        self.den("s02")
        c1 = self.cot(2, 2.6, mau=VANG)
        n1 = self.nhan_cot(c1, "2 triệu", VANG)
        d1 = self.duoi_cot(c1, "cuối năm")
        self.am("tick")
        self.play(GrowFromEdge(c1, DOWN), FadeIn(n1), FadeIn(d1), run_time=0.7)

        self.den("s03")
        hoi = chu("Tính lãi 2 lần mỗi năm?", co=48, mau=XANH, dam=True).move_to(UP * 3.6)
        self.hien(hoi)

        self.den("s04")
        self.play(FadeOut(VGroup(c1, n1, d1)), run_time=0.3)
        ca = self.cot(1.5, 0, mau=XANH)
        na = self.nhan_cot(ca, "1,5 triệu")
        da = self.duoi_cot(ca, "nửa năm")
        self.am("tick")
        self.play(GrowFromEdge(ca, DOWN), FadeIn(na), FadeIn(da), run_time=0.6)

        self.den("s05")
        cb = self.cot(2.25, 2.6, mau=VANG)
        nb = self.nhan_cot(cb, "2,25 triệu", VANG)
        db = self.duoi_cot(cb, "cả năm")
        self.am("tick")
        self.play(GrowFromEdge(cb, DOWN), FadeIn(nb), FadeIn(db), run_time=0.8)

        self.den("s06")
        moc2 = DashedLine([-4.0, self.DAY + 2 * self.DV, 0], [4.0, self.DAY + 2 * self.DV, 0],
                          color=TRANG, dash_length=0.14, stroke_opacity=0.6)
        n2 = chu("mốc 2 triệu", co=32, mau=XAM).next_to(moc2, UP, buff=0.08).to_edge(LEFT, buff=0.5)
        hon = chu("Nhiều hơn!", co=52, mau=VANG, dam=True).move_to(UP * 2.4)
        self.am("ding")
        self.play(Create(moc2), FadeIn(n2), FadeIn(hon, scale=1.2), Indicate(nb, color=VANG, scale_factor=1.2),
                  run_time=0.6)

        self.den("s07")
        self.play(FadeOut(VGroup(tieu, hoi, day, c0, n0, d0, ca, na, da, cb, nb, db, moc2, n2, hon)),
                  run_time=0.4)
        cau = VGroup(*[chu(t, co=72, dam=True) for t in ["Mỗi tháng?", "Mỗi ngày?", "Mỗi giây?"]])
        cau.arrange(DOWN, buff=0.6).move_to(UP * 3.0)
        for i, c in enumerate(cau):
            self.den("s07", 0.08 + 0.18 * i)
            self.hien(c, run_time=0.35)
        self.den("s07", 0.7)
        vh = VGroup(chu("Giàu vô hạn?", co=64, mau=DO, dam=True)).move_to(DOWN * 1.4)
        self.hien(vh, am="bup")

        self.den("s08", 0.65)
        self.play(FadeOut(VGroup(cau, vh)), run_time=0.35)
        e = tex("e", co=260, mau=VANG).move_to(UP * 1.0)
        self.am("cao_trao")
        self.play(FadeIn(e, scale=0.6), run_time=0.8)

    # ================= 1. Bảng số =================
    def g1_bang_so(self):
        self.den("s09")
        self.sang()
        tieu = chu("Chia nhỏ kỳ tính lãi", co=56, dam=True).move_to(UP * 6.6)
        dong = [("Năm", "1", "2"), ("Nửa năm", "2", "2,25"), ("Quý", "4", "2,441"),
                ("Tháng", "12", "2,613"), ("Ngày", "365", "2,715"), ("Giây", "31 536 000", "2,71828")]
        X = [-2.75, 0.15, 2.85]
        dau = VGroup(chu("Kỳ", co=32, mau=XAM).move_to([X[0], 5.4, 0]),
                     chu("Số lần n", co=32, mau=XAM).move_to([X[1], 5.4, 0]),
                     chu("Cuối năm (tr)", co=32, mau=XAM).move_to([X[2], 5.4, 0]))
        hang = VGroup()
        for i, (ten, n, v) in enumerate(dong):
            h = VGroup(chu(ten, co=44), chu(n, co=36, mau=XAM), chu(v, co=48, dam=True))
            for k in range(3):
                h[k].move_to([X[k], 4.5 - 0.95 * i, 0])
            hang.add(h)
        self.play(FadeIn(tieu), FadeIn(dau), FadeIn(hang[0]), FadeIn(hang[1]), run_time=0.5)

        # Đồ thị điểm tiến dần tới e
        y0 = -6.2
        def y(v):
            return y0 + (v - 1.9) * 4.4
        truc = Line([-4.0, y0, 0], [4.0, y0, 0], color=XAM, stroke_width=2)
        diem = VGroup(*[Dot([-3.2 + 1.3 * i, y(float(d[2].replace(",", "."))), 0], radius=0.14, color=XANH)
                        for i, d in enumerate(dong)])
        self.play(Create(truc), FadeIn(diem[0]), FadeIn(diem[1]), run_time=0.4)
        for k, i in [("s10", 2), ("s11", 3), ("s12", 4), ("s13", 5)]:
            self.den(k, 0.15)
            self.am("tick")
            self.play(FadeIn(hang[i], shift=LEFT * 0.3), FadeIn(diem[i], scale=2), run_time=0.45)

        self.den("s14", 0.55)
        e_y = y(2.718281828)
        tran = DashedLine([-4.0, e_y, 0], [4.0, e_y, 0], color=VANG, dash_length=0.16)
        ne = chu("không vượt quá 2,71828…", co=36, mau=VANG).next_to(tran, UP, buff=0.15).to_edge(LEFT, buff=0.5)
        self.play(Create(tran), FadeIn(ne), run_time=0.7)

        self.den("s15")
        khung = SurroundingRectangle(hang[5][2], color=VANG, buff=0.14)
        bang = tex(r"= e", co=70, mau=VANG).next_to(khung, DOWN, buff=0.25).align_to(khung, RIGHT)
        self.am("ding")
        self.play(Create(khung), FadeIn(bang, scale=1.3), run_time=0.5)

    # ================= 2. Công thức =================
    def g2_cong_thuc(self):
        self.den("s16")
        self.sang()
        hoi = chu("Vì sao lại có giới hạn?", co=58, dam=True).move_to(UP * 6.2)
        self.hien(hoi, am=None)

        self.den("s17")
        y1 = chu("Chia năm thành n kỳ", co=48).move_to(UP * 4.6)
        y2 = VGroup(chu("mỗi kỳ lãi", co=48), tex(r"\frac{1}{n}", co=44, mau=XANH)).arrange(RIGHT, buff=0.3)
        y3 = VGroup(chu("nhập vốn", co=48), chu("n", co=52, mau=DO, dam=True), chu("lần", co=48)).arrange(RIGHT, buff=0.25)
        y2.move_to(UP * 3.3)
        y3.move_to(UP * 2.0)
        self.hien(y1, run_time=0.35)
        self.den("s17", 0.4)
        self.hien(y2, run_time=0.35)
        self.den("s17", 0.75)
        self.hien(y3, run_time=0.35)

        self.den("s18")
        ct = MathTex(r"\left(1+", r"\frac{1}{n}", r"\right)^{", r"n", r"}", font_size=170, color=TRANG)
        ct[1].set_color(XANH)
        ct[3].set_color(DO)
        ct.move_to(DOWN * 1.0)
        self.am("pop")
        self.play(Write(ct), run_time=0.9)

        self.den("s19")
        m1 = VGroup(Arrow(UP * 0.5, DOWN * 0.5, color=XANH, buff=0, stroke_width=6), chu("lãi mỗi kỳ nhỏ dần", co=42, mau=XANH))
        m1.arrange(RIGHT, buff=0.3).move_to(DOWN * 4.0)
        m2 = VGroup(Arrow(DOWN * 0.5, UP * 0.5, color=DO, buff=0, stroke_width=6), chu("số kỳ nhiều dần", co=42, mau=DO))
        m2.arrange(RIGHT, buff=0.3).move_to(DOWN * 5.3)
        m2.align_to(m1, LEFT)
        self.hien(m1, run_time=0.35)
        self.den("s19", 0.5)
        self.hien(m2, run_time=0.35)

        self.den("s20")
        gh = tex(r"\lim_{n\to\infty}\left(1+\frac{1}{n}\right)^{n} = e", co=62, mau=VANG).move_to(DOWN * 0.8)
        self.am("ding")
        self.play(FadeOut(VGroup(y1, y2, y3, m1, m2)), ReplacementTransform(ct, gh), run_time=0.9)
        khung = SurroundingRectangle(gh, color=VANG, buff=0.3, corner_radius=0.15)
        self.play(Create(khung), run_time=0.4)

    # ================= 3. Ý nghĩa =================
    def g3_y_nghia(self):
        self.den("s21")
        self.sang()
        hoi = VGroup(tex("e", co=110, mau=VANG), chu("là gì?", co=72, dam=True)).arrange(RIGHT, buff=0.35)
        hoi.move_to(UP * 6.0)
        self.hien(hoi)

        self.den("s22")
        y = VGroup(chu("Tăng trưởng LIÊN TỤC", co=54, mau=VANG, dam=True),
                   chu("mỗi khoảnh khắc tăng theo", co=44),
                   chu("đúng lượng đang có", co=44)).arrange(DOWN, buff=0.28).move_to(UP * 3.6)
        self.hien(y, am=None)

        self.den("s23")
        xich = VGroup(the("Tiền", XANH, co=44), chu("→", co=56), the("Lãi", VANG, co=44), chu("→", co=56),
                      the("Lãi của lãi", DO, co=44))
        xich.arrange(RIGHT, buff=0.22).move_to(UP * 0.9)
        if xich.width > 8.4:
            xich.scale_to_fit_width(8.4)
        self.am("tick")
        self.play(LaggedStart(*[FadeIn(x, shift=RIGHT * 0.2) for x in xich], lag_ratio=0.3), run_time=1.2)

        self.den("s24")
        def o(ten, mau, giam=False, x=0):
            ax = Axes(x_range=[0, 3, 1], y_range=[0, 3, 1], x_length=2.4, y_length=2.2,
                      tips=False, axis_config={"color": XAM, "stroke_width": 2})
            f = (lambda t: 2.6 * np.exp(-0.9 * t)) if giam else (lambda t: 0.15 * np.exp(1.0 * t))
            g = ax.plot(f, x_range=[0, 2.95], color=mau, stroke_width=5)
            t = chu(ten, co=38, mau=mau, dam=True).next_to(ax, DOWN, buff=0.25)
            return VGroup(ax, g, t).move_to([x, -2.6, 0])
        ba = VGroup(o("Vi khuẩn", LUC, x=-2.95), o("Dân số", XANH, x=0), o("Phóng xạ", DO, giam=True, x=2.95))
        for i, b in enumerate(ba):
            self.den("s24", 0.1 + 0.2 * i)
            self.am("pop")
            self.play(FadeIn(b[0]), Create(b[1]), FadeIn(b[2]), run_time=0.45)
        self.den("s24", 0.8)
        kl = VGroup(tex("e", co=60, mau=VANG), chu("ở khắp nơi", co=48, mau=VANG, dam=True)).arrange(RIGHT, buff=0.25)
        kl.move_to(DOWN * 5.6)
        self.hien(kl, am="ding")

    # ================= 4. Độ dốc =================
    def g4_do_doc(self):
        self.den("s25")
        self.sang()
        tieu = self.khoi(["Tính chất làm e", "đặc biệt nhất"], co=56, dam=True).move_to(UP * 6.0)
        self.hien(tieu, am=None)

        self.den("s26")
        ax = Axes(x_range=[-2.5, 1.6, 1], y_range=[0, 5, 1], x_length=8.0, y_length=6.8, tips=False,
                  axis_config={"color": XAM, "stroke_width": 2}).move_to(UP * 0.6)
        gr = ax.plot(np.exp, x_range=[-2.5, 1.6], color=VANG, stroke_width=6)
        ten = tex(r"y = e^{x}", co=50, mau=VANG).move_to(ax.c2p(-1.4, 4.2))
        self.play(FadeOut(tieu), FadeIn(ax), Create(gr), FadeIn(ten), run_time=0.9)

        x = ValueTracker(-1.5)
        def tiep():
            x0 = x.get_value()
            y0 = np.exp(x0)
            a, b = x0 - 0.8, x0 + 0.8
            return Line(ax.c2p(a, y0 + y0 * (a - x0)), ax.c2p(b, y0 + y0 * (b - x0)), color=XANH,
                        stroke_width=6)
        tt = always_redraw(tiep)
        dd = always_redraw(lambda: Dot(ax.c2p(x.get_value(), np.exp(x.get_value())), radius=0.13, color=TRANG))
        def so():
            v = np.exp(x.get_value())
            s_ = f"{v:.2f}".replace(".", ",")
            g = VGroup(VGroup(chu("chiều cao", co=46), chu(s_, co=50, dam=True)),
                       VGroup(chu("độ dốc", co=46, mau=XANH), chu(s_, co=50, mau=XANH, dam=True)))
            for h in g:
                h.arrange(RIGHT, buff=0.35)
            return g.arrange(DOWN, buff=0.3, aligned_edge=LEFT).move_to(DOWN * 4.4)
        bang = always_redraw(so)

        self.den("s27")
        self.play(FadeIn(tt), FadeIn(dd), FadeIn(bang), run_time=0.4)
        self.play(x.animate.set_value(-0.6), run_time=max(0.5, self.gio("s28") - self.renderer.time - 0.1),
                  rate_func=linear)

        self.den("s28")
        self.am("tick")
        self.play(x.animate.set_value(0.0), run_time=0.6)
        m1 = Dot(ax.c2p(0, 1), radius=0.14, color=VANG)
        self.add(m1)

        self.den("s29")
        self.am("tick")
        self.play(x.animate.set_value(np.log(2)), run_time=0.6)
        m2 = Dot(ax.c2p(np.log(2), 2), radius=0.14, color=VANG)
        self.add(m2)

        self.den("s30")
        dh = tex(r"\left(e^{x}\right)' = e^{x}", co=64, mau=VANG).move_to(UP * 6.4)
        self.am("ding")
        self.play(FadeIn(dh, scale=1.2), x.animate.set_value(1.1), run_time=1.0)

        self.den("s31")
        self.play(FadeOut(VGroup(ax, gr, ten, tt, dd, bang, m1, m2, dh)), run_time=0.4)
        self.remove(tt, dd, bang)
        def hang(nen, ti, mau, y):
            tren = VGroup(tex(nen, co=56, mau=mau), chu("độ dốc", co=46)).arrange(RIGHT, buff=0.35)
            duoi = VGroup(chu("≈", co=50), chu(ti, co=56, mau=mau, dam=True), chu("× chiều cao", co=46)).arrange(RIGHT, buff=0.25)
            return VGroup(tren, duoi).arrange(DOWN, buff=0.25, aligned_edge=LEFT).move_to(UP * y)
        h2 = hang(r"2^{x}", "0,69", XANH, 4.4)
        h3 = hang(r"3^{x}", "1,10", DO, 1.6)
        he = hang(r"e^{x}", "1", VANG, -1.4)
        self.hien(h2)
        self.den("s32")
        self.hien(h3)
        self.den("s33")
        self.hien(he, am="ding")
        khung = SurroundingRectangle(he, color=VANG, buff=0.3, corner_radius=0.12)
        self.play(Create(khung), run_time=0.4)

    # ================= 5. ln và quy tắc 70 =================
    def g5_ln(self):
        self.den("s34")
        self.sang()
        ln = tex(r"\ln x = \log_e x", co=76, mau=VANG).move_to(UP * 5.6)
        ten = chu("logarit tự nhiên", co=46, mau=VANG).next_to(ln, DOWN, buff=0.3)
        self.hien(VGroup(ln, ten))

        self.den("s35")
        y1 = VGroup(tex(r"\log", co=52), chu("đếm số lần nhân", co=44)).arrange(RIGHT, buff=0.35)
        y1.move_to(UP * 2.8)
        self.hien(y1, run_time=0.4)
        self.den("s36")
        y2 = VGroup(tex(r"\ln", co=52, mau=VANG),
                    self.khoi(["thời gian tăng trưởng liên tục", "để đạt tới số đó"], co=44, buff=0.15)).arrange(RIGHT, buff=0.35)
        y2.move_to(UP * 1.2)
        self.hien(y2, run_time=0.4)

        self.den("s37")
        l2 = tex(r"\ln 2 \approx 0{,}69", co=70, mau=VANG).move_to(DOWN * 1.2)
        self.hien(l2, am="ding")
        self.den("s38")
        g = self.khoi(["Lãi 100% tính liên tục", "gấp đôi sau ≈ 0,69 năm"], co=46, mau=XANH).move_to(DOWN * 3.4)
        self.hien(g)

        self.den("s39")
        self.don(0.4)
        q = chu("QUY TẮC 70", co=96, mau=VANG, dam=True).move_to(UP * 5.0)
        self.am("bup")
        self.play(FadeIn(q, scale=0.8), run_time=0.6)
        self.den("s40")
        ct = VGroup(chu("Gấp đôi sau ≈", co=50), tex(r"\frac{70}{r}", co=64, mau=VANG),
                    chu("năm", co=50)).arrange(RIGHT, buff=0.3).move_to(UP * 2.4)
        self.hien(ct)
        nguon = tex(r"70 \approx 100\cdot\ln 2", co=42, mau=XAM).next_to(ct, DOWN, buff=0.5)
        self.hien(nguon, am=None)
        self.den("s41")
        vd = self.khoi(["Lãi 7% mỗi năm", "≈ 10 năm gấp đôi"], co=56, mau=VANG, dam=True, buff=0.3).move_to(DOWN * 2.2)
        self.hien(vd, am="ding")

    # ================= 6. Kết =================
    def g6_ket(self):
        self.den("s42")
        self.sang()
        e = tex(r"e \approx 2{,}71828\ldots", co=84, mau=VANG).move_to(UP * 4.0)
        self.hien(e)
        self.den("s43")
        y = self.khoi(["tự xuất hiện mỗi khi", "tăng trưởng diễn ra liên tục"], co=50, dam=True).move_to(UP * 1.6)
        self.hien(y, am=None)

        self.den("s45")
        self.play(FadeOut(VGroup(e, y)), run_time=0.4)
        hoi = self.khoi(["Bạn chọn ngân hàng", "tính lãi theo năm", "hay liên tục?"], co=64, dam=True, buff=0.3).move_to(UP * 2.6)
        self.hien(hoi)

        self.den("s46")
        bl = the("Bình luận nhé!", VANG, co=56).move_to(DOWN * 1.4)
        self.hien(bl, am="ding")
