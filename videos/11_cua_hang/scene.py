"""Video 11: 5 khách vào 5 cửa hàng — xác suất có cửa hàng đón nhiều hơn 2 khách."""
import sys
import random
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
from ken_video import *     # noqa: E402,F403

Y_CH = 2.0                     # tâm cửa hàng
X_CH = [-3.36, -1.68, 0.0, 1.68, 3.36]
MAU_K = [VANG, LUC, XANH, DO, "#C59BFF"]
TEN_K = "ABCDE"
Y_CHO = -0.9                   # hàng khách chờ


def cua_hang(i):
    x = X_CH[i]
    than = Rectangle(width=1.45, height=1.4, color=TRANG, stroke_width=3, fill_color=NEN,
                     fill_opacity=1).move_to([x, Y_CH, 0])
    mai = Polygon([x - 0.82, Y_CH + 0.7, 0], [x + 0.82, Y_CH + 0.7, 0], [x, Y_CH + 1.3, 0],
                  color=TRANG, stroke_width=3, fill_color=XAM, fill_opacity=0.5)
    so = chu(str(i + 1), co=34, mau=XAM).move_to([x, Y_CH - 1.05, 0])
    return VGroup(than, mai, so)


def khach(j):
    c = Circle(radius=0.2, color=MAU_K[j], fill_color=MAU_K[j], fill_opacity=0.9, stroke_width=2)
    return VGroup(c, chu(TEN_K[j], co=24, mau=NEN, dam=True).move_to(c))


def cho_ngoi(i, k):
    """Vị trí thứ k (0..4) bên trong cửa hàng i."""
    dx = [-0.42, 0.0, 0.42, -0.21, 0.21][k]
    dy = [0.3, 0.3, 0.3, -0.3, -0.3][k]
    return np.array([X_CH[i] + dx, Y_CH + dy, 0])


def hang_cho(j):
    return np.array([-2.8 + 1.4 * j, Y_CHO, 0])


class CuaHang(KenVideo):

    def vao(self, phan_bo, run_time=0.6):
        """phan_bo[j] = cửa hàng của khách j."""
        dem = [0] * 5
        anims = []
        for j, i in enumerate(phan_bo):
            anims.append(self.k[j].animate.move_to(cho_ngoi(i, dem[i])))
            dem[i] += 1
        self.play(*anims, run_time=run_time)

    def ve_cho(self, run_time=0.4):
        self.play(*[self.k[j].animate.move_to(hang_cho(j)) for j in range(5)], run_time=run_time)

    def noi_dung(self):
        random.seed(11)
        ch = VGroup(*[cua_hang(i) for i in range(5)])
        self.k = [khach(j).move_to(hang_cho(j)) for j in range(5)]
        K = VGroup(*self.k)

        # ---------------------------------------------------------------- đề
        self.am("pop")
        self.play(LaggedStart(*[FadeIn(c, shift=UP * 0.3) for c in ch], lag_ratio=0.12), run_time=0.9)
        nh = chu("5 cửa hàng", co=52, dam=True).move_to(UP * 5.2)
        self.hien(nh, am=None, run_time=0.3)
        self.den("s02")
        self.play(FadeIn(K, shift=UP * 0.3), run_time=0.4)
        for pb in ([0, 2, 2, 4, 1], [3, 3, 3, 0, 1]):
            self.am("vut")
            self.vao(pb, 0.6)
            self.wait(0.2)
            self.ve_cho(0.35)

        self.den("s03")
        self.play(FadeOut(nh), run_time=0.2)
        de = khoi(["P(có cửa hàng đón", "nhiều hơn 2 khách) = ?"], co=50, mau=VANG, dam=True).move_to(UP * 5.2)
        self.hien(de, am="bup")
        self.vao([1, 1, 1, 4, 0], 0.6)
        self.play(Indicate(ch[1], color=DO), run_time=0.6)

        self.den("s04")
        ng = khoi(["Đề đội tuyển HSG", "cụm liên trường Bắc Ninh"], co=42, mau=XAM).move_to(DOWN * 2.6)
        self.hien(ng, am=None, run_time=0.3)

        self.den("s05")
        self.play(FadeOut(ng), run_time=0.2)
        doan = chu("Đoán thử: cao hay thấp?", co=54, dam=True).move_to(DOWN * 2.4)
        self.hien(doan, am=None, run_time=0.3)
        vong = Circle(radius=0.7, color=VANG, stroke_width=6).move_to(DOWN * 4.2)
        self.play(Create(vong), run_time=0.2)
        so = None
        for n in (3, 2, 1):
            moi = chu(str(n), co=70, mau=VANG, dam=True).move_to(vong)
            self.am("tick")
            if so is None:
                self.add(moi)
            else:
                self.remove(so)
                self.add(moi)
            so = moi
            self.wait(0.55)
        self.play(FadeOut(VGroup(vong, so, doan)), run_time=0.2)

        # ---------------------------------------------------------------- không gian mẫu
        self.den("s06")
        self.ve_cho(0.4)
        kg = chu("Không gian mẫu", co=54, dam=True).move_to(DOWN * 2.4)
        self.hien(kg, am=None, run_time=0.3)
        self.den("s07")
        mui = VGroup(*[Arrow(hang_cho(0) + UP * 0.25, [X_CH[i], Y_CH - 0.65, 0], buff=0.05,
                             color=MAU_K[0], stroke_width=3, max_tip_length_to_length_ratio=0.08)
                       for i in range(5)])
        self.am("vut")
        self.play(LaggedStart(*[GrowArrow(m) for m in mui], lag_ratio=0.1), run_time=0.7)
        nam = chu("mỗi khách: 5 lựa chọn", co=46).move_to(DOWN * 3.4)
        self.hien(nam, am=None, run_time=0.3)
        self.den("s07", 0.6)
        ct = tex(r"5\cdot5\cdot5\cdot5\cdot5=5^5=3125", co=54, mau=VANG).move_to(DOWN * 4.6)
        self.am("ding")
        self.play(FadeOut(mui), Write(ct), run_time=0.8)

        # ---------------------------------------------------------------- khách khác nhau
        self.den("s08")
        self.play(FadeOut(VGroup(kg, nam)), ct.animate.scale(0.8).move_to(DOWN * 5.6), run_time=0.4)
        kh = chu("Khách là người khác nhau", co=52, dam=True).move_to(DOWN * 2.6)
        self.hien(kh, am=None, run_time=0.3)
        self.den("s09")
        self.play(self.k[0].animate.move_to(cho_ngoi(0, 0)), self.k[1].animate.move_to(cho_ngoi(1, 0)),
                  run_time=0.5)
        self.wait(0.4)
        self.am("vut")
        self.play(self.k[0].animate.move_to(cho_ngoi(1, 0)), self.k[1].animate.move_to(cho_ngoi(0, 0)),
                  run_time=0.6)
        khac = chu("2 cách khác nhau", co=50, mau=VANG, dam=True).move_to(DOWN * 3.6)
        self.hien(khac, am="ding", run_time=0.3)

        self.den("s10")
        self.play(FadeOut(VGroup(kh, khac)), run_time=0.2)
        self.ve_cho(0.3)
        sai = khoi(["Chỉ đếm số khách", "mỗi cửa hàng: (3, 1, 1, 0, 0)"], co=46).move_to(DOWN * 2.9)
        self.hien(sai, am=None, run_time=0.3)
        self.den("s10", 0.6)
        x = Cross(sai, stroke_color=DO, stroke_width=6)
        self.am("bup")
        self.play(Create(x), run_time=0.3)

        # ---------------------------------------------------------------- nhận xét then chốt
        self.den("s11")
        self.play(FadeOut(VGroup(sai, x, ct)), run_time=0.2)
        bd = chu("\"Ít nhất\" → biến cố đối?", co=52).move_to(DOWN * 2.6)
        self.hien(bd, am="pop", run_time=0.3)
        self.den("s12")
        tt = chu("Tính trực tiếp nhanh hơn!", co=54, mau=VANG, dam=True).move_to(DOWN * 3.7)
        self.hien(tt, am="bup", run_time=0.3)

        self.den("s13")
        self.play(FadeOut(VGroup(bd, tt)), run_time=0.2)
        ba = VGroup(chu("nhiều hơn 2 khách", co=52), chu("= từ 3 khách trở lên", co=52, mau=VANG, dam=True)
                    ).arrange(DOWN, buff=0.3).move_to(DOWN * 3.0)
        self.hien(ba, am="pop", run_time=0.3)

        self.den("s14")
        self.play(FadeOut(ba), run_time=0.2)
        self.vao([0, 0, 0, 3, 3], 0.6)
        thieu = Circle(radius=0.2, color=MAU_K[4], stroke_width=4).set_stroke(opacity=0.8)
        thieu = DashedVMobject(thieu, num_dashes=10).move_to(cho_ngoi(3, 2))
        hoi = chu("?", co=36, mau=DO, dam=True).move_to(thieu)
        self.play(Create(thieu), FadeIn(hoi), run_time=0.4)
        bt = tex(r"3+3=6>5", co=64, mau=DO).move_to(DOWN * 3.0)
        self.am("bup")
        self.play(Write(bt), run_time=0.5)

        self.den("s15")
        self.play(FadeOut(VGroup(thieu, hoi, bt)), run_time=0.2)
        mot = khoi(["Chỉ có đúng 1 cửa hàng đông", "→ chia trường hợp, cộng lại"], co=48, mau=VANG,
                   dam=True).move_to(DOWN * 3.0)
        self.hien(mot, am="ding", run_time=0.4)

        # ---------------------------------------------------------------- trường hợp
        self.den("s16")
        self.play(FadeOut(VGroup(mot, de)), run_time=0.2)
        self.ve_cho(0.3)
        th1 = chu("TH1: đúng 3 khách", co=56, mau=VANG, dam=True).move_to(UP * 5.2)
        self.hien(th1, am="pop", run_time=0.3)
        self.vao([2, 2, 2, 0, 4], 0.6)
        self.den("s17")
        f1 = MathTex(r"5", r"\cdot", r"C_5^3", r"\cdot", r"4^2", font_size=60 * 1.9, color=TRANG).move_to(DOWN * 2.4)
        self.play(Write(f1[0]), Indicate(ch[2], color=VANG), run_time=0.5)
        self.den("s17", 0.35)
        self.play(Write(f1[1:3]), *[Indicate(self.k[j], color=TRANG) for j in range(3)], run_time=0.5)
        self.den("s17", 0.7)
        self.play(Write(f1[3:]), *[Indicate(self.k[j], color=TRANG) for j in (3, 4)], run_time=0.5)
        self.den("s18")
        r1 = tex(r"=800", co=60, mau=VANG).next_to(f1, RIGHT, buff=0.2)
        self.am("ding")
        self.play(Write(r1), run_time=0.4)
        g1 = VGroup(f1, r1)

        self.den("s19")
        self.play(g1.animate.scale(0.62).move_to(DOWN * 4.6), FadeOut(th1), run_time=0.4)
        self.ve_cho(0.3)
        th2 = chu("TH2: đúng 4 khách", co=56, mau=VANG, dam=True).move_to(UP * 5.2)
        self.hien(th2, am="pop", run_time=0.3)
        self.vao([3, 3, 3, 3, 1], 0.6)
        self.den("s20")
        f2 = tex(r"5\cdot C_5^4\cdot4", co=60).move_to(DOWN * 2.4)
        self.play(Write(f2), run_time=0.8)
        self.den("s21")
        r2 = tex(r"=100", co=60, mau=VANG).next_to(f2, RIGHT, buff=0.2)
        self.am("ding")
        self.play(Write(r2), run_time=0.4)
        g2 = VGroup(f2, r2)

        self.den("s22")
        self.play(g2.animate.scale(0.62).move_to(DOWN * 5.5), FadeOut(th2), run_time=0.4)
        self.ve_cho(0.3)
        th3 = chu("TH3: cả 5 khách", co=56, mau=VANG, dam=True).move_to(UP * 5.2)
        self.hien(th3, am="pop", run_time=0.3)
        self.vao([4, 4, 4, 4, 4], 0.6)
        g3 = tex(r"5", co=70, mau=VANG).move_to(DOWN * 2.4)
        self.am("ding")
        self.play(Write(g3), run_time=0.3)

        self.den("s23")
        self.play(FadeOut(th3), run_time=0.2)
        tong = tex(r"800+100+5=905", co=64).move_to(DOWN * 2.6)
        self.am("lach_cach")
        self.play(FadeOut(VGroup(g1, g2)), ReplacementTransform(g3, tong), run_time=0.7)

        self.den("s24")
        self.play(FadeOut(ch), FadeOut(K), tong.animate.move_to(UP * 3.8), run_time=0.4)
        kq = tex(r"P=\frac{905}{3125}=\frac{181}{625}\approx 29\%", co=62, mau=VANG).move_to(UP * 1.4)
        self.am("cao_trao")
        self.play(Write(kq), run_time=0.9)
        self.play(Create(SurroundingRectangle(kq, color=VANG, buff=0.2, corner_radius=0.1)), run_time=0.4)

        self.den("s25")
        khung = Rectangle(width=7.0, height=0.8, color=XAM, stroke_width=3).move_to(DOWN * 1.3)
        thanh = Rectangle(width=0.01, height=0.8, color=VANG, fill_color=VANG, fill_opacity=0.9,
                          stroke_width=0).align_to(khung, LEFT).move_to(khung.get_left() + RIGHT * 0.005)
        vach = DashedLine(khung.get_left() + RIGHT * 7 / 3 + UP * 0.5, khung.get_left() + RIGHT * 7 / 3 + DOWN * 0.5,
                          color=TRANG, stroke_width=3)
        mot_ba = tex(r"\tfrac13", co=46).next_to(vach, DOWN, buff=0.1)
        self.play(Create(khung), Create(vach), FadeIn(mot_ba), run_time=0.4)
        self.add(thanh)
        self.play(thanh.animate.stretch_to_fit_width(7.0 * 0.2896).align_to(khung, LEFT), run_time=1.0)
        gan = chu("gần một phần ba!", co=56, mau=VANG, dam=True).move_to(DOWN * 3.6)
        self.hien(gan, am="ding", run_time=0.3)

        # ---------------------------------------------------------------- bài học
        self.den("s26")
        self.sang()
        b1 = khoi(["Biến cố đối", "không phải lúc nào cũng nhanh"], co=54, dam=True).move_to(UP * 2.8)
        self.hien(b1, am="pop")
        self.den("s27")
        b2 = khoi(["Các trường hợp", "có chồng lên nhau không?"], co=52, mau=VANG).move_to(UP * 0.2)
        self.hien(b2, am="pop")
        self.den("s28")
        b3 = khoi(["Không chồng lên nhau", "→ chia trường hợp rồi cộng"], co=48, mau=XAM).move_to(DOWN * 2.4)
        self.hien(b3, am="ding")

        self.den("s29")
        self.sang()
        hoi = khoi(["5 khách, 5 cửa hàng.", "Xác suất mỗi cửa hàng", "đón đúng 1 khách?"], co=56,
                   dam=True).move_to(UP * 1.8)
        self.hien(hoi, am="bup")
        self.den("s30")
        self.hien(the("Bình luận nhé!", VANG, co=56).move_to(DOWN * 1.2), am="ding")
