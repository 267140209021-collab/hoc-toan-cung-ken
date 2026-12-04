"""Video 9: Bát giác đều gắn số — tam giác vuông và cấp số cộng (hai biến cố độc lập)."""
import sys
import random
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
from ken_video import *     # noqa: E402,F403

R = 3.0
O = UP * 1.3


def dinh(k, o=O, r=R):
    a = PI / 2 - k * PI / 4
    return o + r * np.array([np.cos(a), np.sin(a), 0])


def bat_giac(o=O, r=R):
    return Polygon(*[dinh(k, o, r) for k in range(8)], color=TRANG, stroke_width=4,
                   fill_color=XANH, fill_opacity=0.08)


def nhan_so(gan, o=O, r=R, co=46):
    """gan[k] = số gắn ở đỉnh k."""
    g = VGroup()
    for k in range(8):
        v = dinh(k, o, r)
        g.add(chu(str(gan[k]), co=co, mau=VANG, dam=True).move_to(o + (v - o) * 1.2))
    return g


def tam_giac(ks, mau=VANG, o=O, r=R, do=0.3):
    return Polygon(*[dinh(k, o, r) for k in ks], color=mau, stroke_width=5,
                   fill_color=mau, fill_opacity=do)


class BatGiac(KenVideo):

    def noi_dung(self):
        random.seed(3)
        # ---------------------------------------------------------------- đề
        tieu = khoi(["Đề thi thử", "Sở Cao Bằng"], co=50, dam=True).move_to(UP * 5.8)
        self.hien(tieu, am=None)
        hinh = bat_giac()
        diem = VGroup(*[Dot(dinh(k), radius=0.1, color=TRANG) for k in range(8)])

        self.den("s02")
        self.play(Create(hinh), FadeIn(diem), run_time=0.8)
        so = list(range(9, 17))
        random.shuffle(so)
        nhan = nhan_so(so)
        self.am("lach_cach")
        self.play(LaggedStart(*[FadeIn(n, scale=1.6) for n in nhan], lag_ratio=0.12), run_time=1.2)

        self.den("s03")
        tg = tam_giac([0, 3, 5], XANH)
        self.am("pop")
        self.play(Create(tg), run_time=0.6)

        self.den("s04")
        d1 = chu("1. tam giác vuông", co=48, mau=VANG, dam=True).move_to(DOWN * 3.0)
        d2 = chu("2. ba số lập cấp số cộng", co=48, mau=VANG, dam=True).move_to(DOWN * 3.9)
        self.hien(d1, am="pop", run_time=0.4)
        self.den("s04", 0.55)
        self.hien(d2, am="pop", run_time=0.4)
        hoi = tex(r"P=\frac{m}{n},\ m+n=\,?", co=52).move_to(DOWN * 5.3)
        self.play(Write(hoi), run_time=0.6)

        # ---------------------------------------------------------------- rối
        self.den("s05")
        for ks in ([1, 4, 6], [2, 3, 7], [0, 2, 5], [1, 5, 6]):
            random.shuffle(so)
            moi = nhan_so(so)
            self.am("tick")
            self.play(Transform(tg, tam_giac(ks, XANH)), Transform(nhan, moi), run_time=0.45)

        # ---------------------------------------------------------------- mấu chốt
        self.den("s06")
        self.play(FadeOut(VGroup(tieu, d1, d2, hoi)), run_time=0.3)
        cau = khoi(["Hình dạng tam giác", "có liên quan đến các số?"], co=46, dam=True).move_to(UP * 5.7)
        self.hien(cau, am="bup")
        self.den("s07")
        khong = chu("Không hề!", co=70, mau=DO, dam=True).move_to(DOWN * 3.4)
        self.hien(khong, am="bup", run_time=0.3)

        self.den("s08")
        self.play(FadeOut(khong), run_time=0.2)
        for _ in range(3):
            random.shuffle(so)
            self.am("tick")
            self.play(Transform(nhan, nhan_so(so)), run_time=0.4)
            self.wait(0.15)
        g = chu("tam giác giữ nguyên, số thay đổi", co=44, mau=XAM).move_to(DOWN * 3.4)
        self.hien(g, am=None, run_time=0.3)

        self.den("s09")
        self.play(FadeOut(g), run_time=0.2)
        tich = tex(r"P=P_1\cdot P_2", co=76, mau=VANG).move_to(DOWN * 3.9)
        self.am("ding")
        self.play(Write(tich), run_time=0.7)
        self.play(Create(SurroundingRectangle(tich, color=VANG, buff=0.2, corner_radius=0.1)), run_time=0.4)

        # ---------------------------------------------------------------- phần 1
        self.den("s10")
        self.sang()
        p1 = chu("Phần 1: Tam giác vuông", co=54, mau=VANG, dam=True).move_to(UP * 5.8)
        self.hien(p1, am=None)
        hinh = bat_giac()
        diem = VGroup(*[Dot(dinh(k), radius=0.1, color=TRANG) for k in range(8)])
        self.play(Create(hinh), FadeIn(diem), run_time=0.5)

        self.den("s11")
        tron = Circle(radius=R, color=XANH, stroke_width=3).move_to(O)
        self.play(Create(tron), run_time=0.7)
        self.den("s11", 0.45)
        vd = tam_giac([0, 4, 2], VANG)
        dk = Line(dinh(0), dinh(4), color=DO, stroke_width=6)
        goc = RightAngle(Line(dinh(2), dinh(0)), Line(dinh(2), dinh(4)), length=0.3, color=VANG,
                         quadrant=(1, 1))
        self.play(Create(vd), run_time=0.5)
        self.am("pop")
        self.play(Create(dk), Create(goc), run_time=0.5)
        ghi = khoi(["vuông khi có một cạnh", "là đường kính"], co=48).move_to(DOWN * 3.5)
        self.hien(ghi, am=None, run_time=0.4)

        self.den("s12")
        self.play(FadeOut(VGroup(vd, dk, goc, ghi)), run_time=0.3)
        mau4 = [VANG, LUC, XANH, DO]
        dks = VGroup(*[Line(dinh(k), dinh(k + 4), color=mau4[k], stroke_width=6) for k in range(4)])
        for d in dks:
            self.am("pop")
            self.play(Create(d), run_time=0.3)
        bon = chu("4 đường kính", co=54, mau=VANG, dam=True).move_to(DOWN * 3.4)
        self.hien(bon, am=None, run_time=0.3)

        self.den("s13")
        self.play(FadeOut(bon), dks[1:].animate.set_opacity(0.15), run_time=0.3)
        dem = Integer(0, font_size=150, color=VANG).move_to(DOWN * 3.3)
        nhan_dem = chu("tam giác vuông", co=46).next_to(dem, DOWN, buff=0.25)
        self.add(dem, nhan_dem)
        cac = VGroup()
        for j, k in enumerate([1, 2, 3, 5, 6, 7]):
            t = tam_giac([0, 4, k], VANG, do=0.12)
            cac.add(t)
            self.am("tick")
            self.play(FadeIn(t), dem.animate.set_value(j + 1), run_time=0.25)
        self.den("s14")
        self.play(FadeOut(cac), dks.animate.set_opacity(1), run_time=0.3)
        self.am("lach_cach")
        self.play(dem.animate.set_value(24), run_time=1.0)
        tong = tex(r"4\cdot 6=24", co=50).next_to(nhan_dem, DOWN, buff=0.3)
        self.play(Write(tong), run_time=0.5)
        self.den("s14", 0.6)
        n56 = VGroup(chu("trong tổng", co=40, mau=XAM), tex(r"C_8^3=56", co=44, mau=XAM)).arrange(RIGHT, buff=0.25).next_to(tong, DOWN, buff=0.3)
        self.play(FadeIn(n56), run_time=0.4)

        self.den("s15")
        p1v = tex(r"P_1=\frac{24}{56}=\frac{3}{7}", co=70, mau=VANG).move_to(DOWN * 4.0)
        self.play(FadeOut(VGroup(dem, nhan_dem, tong, n56)), run_time=0.25)
        self.am("ding")
        self.play(FadeIn(p1v, scale=1.2), run_time=0.5)

        # ---------------------------------------------------------------- phần 2
        self.den("s16")
        self.sang()
        p2 = chu("Phần 2: Cấp số cộng", co=54, mau=VANG, dam=True).move_to(UP * 5.8)
        self.hien(p2, am=None)

        self.den("s17")
        vd = tex(r"a,\ b,\ c\quad\Leftrightarrow\quad b=\frac{a+c}{2}", co=62).move_to(UP * 3.8)
        self.play(Write(vd), run_time=0.8)
        self.den("s17", 0.6)
        chan = chu("a + c phải chẵn", co=54, mau=VANG, dam=True).move_to(UP * 2.0)
        self.hien(chan, am="pop", run_time=0.3)

        self.den("s18")
        hang_c = VGroup(*[chu(str(n), co=64, dam=True) for n in (10, 12, 14, 16)]).arrange(RIGHT, buff=1.0)
        hang_l = VGroup(*[chu(str(n), co=64, dam=True) for n in (9, 11, 13, 15)]).arrange(RIGHT, buff=1.0)
        nc = chu("chẵn", co=46, mau=XANH)
        nl = chu("lẻ", co=46, mau=LUC)
        hang_c.move_to(DOWN * 0.2 + RIGHT * 0.6)
        hang_l.move_to(DOWN * 2.4 + RIGHT * 0.6)
        nc.next_to(hang_c, LEFT, buff=0.5)
        nl.next_to(hang_l, LEFT, buff=0.5)
        self.hien(VGroup(hang_c, nc), am="pop", run_time=0.4)
        self.hien(VGroup(hang_l, nl), am="pop", run_time=0.4)
        # ví dụ: 10 và 16 → 13 ở giữa
        cv = ArcBetweenPoints(hang_c[0].get_top() + UP * 0.1, hang_c[3].get_top() + UP * 0.1,
                              angle=-PI / 3, color=VANG, stroke_width=5)
        self.play(Create(cv), run_time=0.5)
        self.am("ding")
        self.play(hang_l[2].animate.set_color(VANG).scale(1.3), run_time=0.4)
        vd2 = tex(r"10,\ 13,\ 16", co=56, mau=VANG).move_to(DOWN * 4.3)
        self.play(Write(vd2), run_time=0.5)

        self.den("s19")
        self.play(FadeOut(VGroup(cv, vd2)), hang_l[2].animate.set_color(TRANG).scale(1 / 1.3), run_time=0.3)
        b4 = VGroup(chu("4 chẵn", co=44, mau=XANH), chu("4 lẻ", co=44, mau=LUC)).arrange(RIGHT, buff=1.0
                                                                                        ).move_to(DOWN * 4.0)
        self.hien(b4, am="pop", run_time=0.3)

        self.den("s20")
        dem = Integer(0, font_size=150, color=VANG).move_to(DOWN * 5.2)
        self.add(dem)
        cap = [(0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3)]
        for j, (a, b) in enumerate(cap):
            c = ArcBetweenPoints(hang_c[a].get_top() + UP * 0.1, hang_c[b].get_top() + UP * 0.1,
                                 angle=-PI / 3, color=XANH, stroke_width=3)
            self.am("tick")
            self.play(Create(c), dem.animate.set_value(j + 1), run_time=0.18)
        for j, (a, b) in enumerate(cap):
            c = ArcBetweenPoints(hang_l[a].get_bottom() + DOWN * 0.1, hang_l[b].get_bottom() + DOWN * 0.1,
                                 angle=PI / 3, color=LUC, stroke_width=3)
            self.am("tick")
            self.play(Create(c), dem.animate.set_value(7 + j), run_time=0.18)
        self.den("s20", 0.7)
        t12 = tex(r"6+6=12", co=56)
        self.play(FadeOut(b4), run_time=0.2)
        t12.move_to(DOWN * 4.0)
        self.play(Write(t12), run_time=0.5)

        self.den("s21")
        self.play(*[FadeOut(m) for m in self.mobjects if m is not p2], run_time=0.3)
        p2v = tex(r"P_2=\frac{12}{56}=\frac{3}{14}", co=72, mau=VANG).move_to(UP * 1.0)
        self.am("ding")
        self.play(FadeIn(p2v, scale=1.2), run_time=0.5)

        # ---------------------------------------------------------------- ghép
        self.den("s22")
        self.sang()
        kq = tex(r"P=\frac{3}{7}\cdot\frac{3}{14}=\frac{9}{98}", co=70).move_to(UP * 3.4)
        self.play(Write(kq), run_time=1.0)
        self.den("s23")
        mn = tex(r"m+n=107", co=86, mau=VANG).move_to(UP * 0.9)
        self.am("cao_trao")
        self.play(FadeIn(mn, scale=1.3), run_time=0.5)
        self.play(Create(SurroundingRectangle(mn, color=VANG, buff=0.25, corner_radius=0.12)), run_time=0.4)

        self.den("s24")
        bai = khoi(["Trước khi đếm, hỏi:", "các điều kiện có", "phụ thuộc nhau không?"], co=46,
                   dam=True).move_to(DOWN * 2.2)
        self.hien(bai, am="pop")
        self.den("s25")
        tach = chu("Độc lập → 1 bài to = 2 bài nhỏ", co=46, mau=VANG, dam=True).move_to(DOWN * 4.5)
        self.hien(tach, am="ding", run_time=0.4)

        # ---------------------------------------------------------------- câu hỏi
        self.den("s26")
        self.sang()
        o2 = UP * 2.4
        luc = Polygon(*[o2 + 2.8 * np.array([np.cos(PI / 2 - k * PI / 3), np.sin(PI / 2 - k * PI / 3), 0])
                        for k in range(6)], color=TRANG, stroke_width=4, fill_color=XANH, fill_opacity=0.1)
        self.play(Create(luc), run_time=0.6)
        hoi = khoi(["Chọn 3 đỉnh lục giác đều.", "Xác suất được", "tam giác vuông?"], co=50,
                   dam=True).move_to(DOWN * 2.4)
        self.hien(hoi, am="bup")
        self.den("s27")
        self.hien(the("Bình luận nhé!", VANG, co=56).move_to(DOWN * 4.9), am="ding")
