"""Video 10: 3 nam, 7 nữ (Hồng, Huệ, Lan đứng cạnh nhau), mỗi nam đứng giữa hai nữ."""
import sys
import random
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
from ken_video import *     # noqa: E402,F403

HONG = "#FF8FB8"
BK = 0.3


def nguoi(loai, ten=""):
    """loai: 'nam' | 'nu' | 'hhl' (Hồng/Huệ/Lan)."""
    mau = {"nam": XANH, "nu": HONG, "hhl": HONG}[loai]
    c = Circle(radius=BK, color=mau, fill_color=mau, fill_opacity=0.85, stroke_width=3)
    if loai == "hhl":
        c.set_stroke(VANG, width=6)
    g = VGroup(c)
    if ten:
        g.add(chu(ten, co=24, mau=VANG if loai == "hhl" else XAM).next_to(c, DOWN, buff=0.1))
    return g


def vi_tri_hang(n, y, buff=0.74):
    x0 = -(n - 1) * buff / 2
    return [np.array([x0 + i * buff, y, 0]) for i in range(n)]


class XepHang(KenVideo):

    def dat_hang(self, ds, y, buff=0.74, run_time=0.6, **kw):
        """Di chuyển danh sách người tới một hàng ngang (tâm hình tròn)."""
        pos = vi_tri_hang(len(ds), y, buff)
        return [p.animate.shift(pos[i] - p[0].get_center()) for i, p in enumerate(ds)]

    def noi_dung(self):
        random.seed(7)
        Y = 1.6
        nam = [nguoi("nam") for _ in range(3)]
        nu = [nguoi("nu") for _ in range(4)]
        hhl = [nguoi("hhl", t) for t in ("Hồng", "Huệ", "Lan")]
        moi = nam + nu + hhl

        # ---------------------------------------------------------------- đề
        tieu = khoi(["Đề khảo sát", "học sinh giỏi lớp 12"], co=46, dam=True).move_to(UP * 5.8)
        self.hien(tieu, am=None)
        self.den("s02")
        tron = moi[:]
        random.shuffle(tron)
        for p, v in zip(tron, vi_tri_hang(10, Y)):
            p.move_to(v + DOWN * 0.08)
        self.am("lach_cach")
        self.play(LaggedStart(*[FadeIn(p, shift=DOWN * 0.4) for p in tron], lag_ratio=0.08), run_time=1.2)
        chu_gt = VGroup(VGroup(nguoi("nam")[0].copy().scale(0.6), chu("3 nam", co=38)).arrange(RIGHT, buff=0.2),
                        VGroup(nguoi("nu")[0].copy().scale(0.6), chu("7 nữ", co=38)).arrange(RIGHT, buff=0.2)
                        ).arrange(RIGHT, buff=1.0).move_to(UP * 3.6)
        self.hien(chu_gt, am=None, run_time=0.4)

        self.den("s03")
        d1 = chu("mỗi nam đứng giữa hai nữ", co=44, mau=VANG, dam=True).move_to(DOWN * 0.6)
        d2 = khoi(["Hồng, Huệ, Lan", "đứng cạnh nhau"], co=44, mau=VANG, dam=True).move_to(DOWN * 2.2)
        self.hien(d1, am="pop", run_time=0.4)
        self.den("s03", 0.6)
        self.hien(d2, am="pop", run_time=0.4)

        self.den("s04")
        self.play(FadeOut(VGroup(d1, d2)), run_time=0.3)
        kg = tex(r"n(\Omega)=10!", co=58).move_to(DOWN * 1.0)
        self.play(Write(kg), run_time=0.6)
        dem = Integer(0, font_size=70, color=VANG, group_with_commas=False).move_to(DOWN * 2.6)
        self.add(dem)
        self.am("lach_cach")
        self.play(dem.animate.set_value(3628800), run_time=1.6)

        self.den("s05")
        self.play(FadeOut(VGroup(kg, dem)), run_time=0.3)
        hai = chu("2 điều kiện: làm cái nào trước?", co=44, dam=True).move_to(DOWN * 1.4)
        self.hien(hai, am="bup", run_time=0.4)

        # sai lầm: xếp nam trước
        self.den("s06")
        self.play(FadeOut(hai), run_time=0.2)
        for _ in range(3):
            random.shuffle(tron)
            self.am("tick")
            self.play(*self.dat_hang(tron, Y), run_time=0.35)
        roi = chu("Xếp nam trước: rối!", co=48, mau=DO, dam=True).move_to(DOWN * 1.4)
        gach = Cross(roi, stroke_color=DO, stroke_width=6)
        self.hien(roi, am="bup", run_time=0.3)
        self.play(Create(gach), run_time=0.3)

        # ---------------------------------------------------------------- xếp nữ trước
        self.den("s07")
        self.play(FadeOut(VGroup(roi, gach, chu_gt, tieu)), run_time=0.3)
        meo = chu("Xếp NỮ trước: bộ khung", co=52, mau=VANG, dam=True).move_to(UP * 5.7)
        self.hien(meo, am="ding", run_time=0.4)
        # nữ lên hàng trên, nam xuống dưới chờ
        hang_nu = nu[:2] + hhl + nu[2:]
        anims = self.dat_hang(hang_nu, Y, buff=0.9)
        anims += [p.animate.move_to(v) for p, v in zip(nam, vi_tri_hang(3, -3.6, 1.2))]
        self.play(*anims, run_time=0.8)

        # buộc khối
        self.den("s08")
        khoi_hhl = VGroup(*hhl)
        day = SurroundingRectangle(khoi_hhl, color=VANG, buff=0.12, corner_radius=0.2, stroke_width=5)
        self.am("cach")
        self.play(*[p.animate.shift(LEFT * 0.16 * (i - 1)) for i, p in enumerate(hhl)], run_time=0.4)
        day = SurroundingRectangle(khoi_hhl, color=VANG, buff=0.12, corner_radius=0.2, stroke_width=5)
        self.play(Create(day), run_time=0.5)
        self.khoi = VGroup(khoi_hhl, day)
        self.hhl = hhl

        self.den("s09")
        a, b, c = [p[0].get_center() for p in hhl]
        for thu_tu in ([1, 0, 2], [2, 1, 0], [0, 2, 1]):
            dich = [a, b, c]
            self.am("tick")
            self.play(*[hhl[i].animate.shift(dich[thu_tu[i]] - hhl[i][0].get_center()) for i in range(3)],
                      run_time=0.4)
        g6 = tex(r"3!=6", co=56, mau=VANG).move_to(DOWN * 0.6)
        self.play(Write(g6), run_time=0.4)

        self.den("s10")
        don_vi = [nu[0], nu[1], self.khoi, nu[2], nu[3]]
        so_dv = VGroup(*[Integer(i + 1, font_size=34, color=XAM) for i in range(5)])
        g120 = tex(r"5!=120", co=56, mau=VANG).move_to(DOWN * 1.8)
        for thu_tu in ([2, 0, 4, 1, 3], [0, 3, 2, 4, 1], [3, 0, 1, 2, 4]):
            ds = [don_vi[i] for i in thu_tu]
            self.am("tick")
            self.play(*self.dat_dv(ds, Y), run_time=0.45)
        self.don_vi = [don_vi[i] for i in [3, 0, 1, 2, 4]]   # thứ tự cuối cùng
        self.play(Write(g120), run_time=0.4)

        # ---------------------------------------------------------------- nam
        self.den("s11")
        self.play(FadeOut(VGroup(g6, g120)), run_time=0.3)
        self.play(*[p.animate.scale(1.15) for p in nam], run_time=0.3)
        self.play(*[p.animate.scale(1 / 1.15) for p in nam], run_time=0.3)

        self.den("s12")
        # thử đứng đầu hàng -> sai; hai nam cạnh nhau -> sai
        x_trai = min(m.get_left()[0] for m in self.don_vi) - 0.5
        self.play(nam[0].animate.move_to([x_trai, Y, 0]), run_time=0.4)
        x1 = Cross(nam[0], stroke_color=DO, stroke_width=6)
        self.am("bup")
        self.play(Create(x1), run_time=0.25)
        self.den("s12", 0.6)
        self.play(FadeOut(x1), nam[0].animate.move_to(vi_tri_hang(3, -3.6, 1.2)[0]), run_time=0.3)
        g1 = chu("không đứng ở hai đầu", co=40, mau=DO).move_to(DOWN * 0.7)
        g2 = chu("hai nam không đứng cạnh nhau", co=40, mau=DO).move_to(DOWN * 1.5)
        self.hien(g1, am=None, run_time=0.3)
        self.hien(g2, am=None, run_time=0.3)

        # khe
        self.den("s13")
        self.play(FadeOut(VGroup(g1, g2)), *self.dat_dv(self.don_vi, Y, buff=1.4), run_time=0.6)
        khe = VGroup()
        for i in range(4):
            x = (self.don_vi[i].get_right()[0] + self.don_vi[i + 1].get_left()[0]) / 2
            khe.add(RoundedRectangle(width=0.7, height=0.85, corner_radius=0.12, color=LUC,
                                     stroke_width=4).move_to([x, Y + 0.05, 0]))
        self.am("pop")
        self.play(LaggedStart(*[Create(k) for k in khe], lag_ratio=0.15), run_time=0.8)
        self.khe = khe
        self.den("s14")
        bon = chu("4 khe", co=54, mau=LUC, dam=True).move_to(DOWN * 0.8)
        self.hien(bon, am="ding", run_time=0.3)

        # bẫy: khe trong khối
        self.den("s15")
        self.play(FadeOut(bon), run_time=0.2)
        bay = chu("Bẫy!", co=64, mau=DO, dam=True).move_to(DOWN * 0.8)
        self.hien(bay, am="bup", run_time=0.3)
        self.den("s16")
        kh = self.khoi
        trong = [(hhl[i][0].get_center() + hhl[i + 1][0].get_center()) / 2 for i in range(2)]
        hoi = VGroup(*[chu("?", co=48, mau=DO, dam=True).move_to(p + UP * 0.75) for p in trong])
        self.play(FadeOut(bay), FadeIn(hoi), run_time=0.3)
        self.den("s17")
        self.play(nam[1].animate.move_to(trong[0] + UP * 1.3), run_time=0.4)
        xx = Cross(nam[1], stroke_color=DO, stroke_width=6)
        self.am("bup")
        self.play(Create(xx), run_time=0.25)
        self.den("s18")
        khoa = VGroup()
        for p in trong:
            than = RoundedRectangle(width=0.32, height=0.26, corner_radius=0.05, color=VANG,
                                    fill_color=VANG, fill_opacity=1).move_to(p + UP * 0.75)
            quai = Arc(radius=0.11, start_angle=0, angle=PI, color=VANG, stroke_width=5
                       ).move_to(than.get_top() + UP * 0.08)
            khoa.add(VGroup(than, quai))
        self.am("cach")
        self.play(FadeOut(hoi), FadeOut(xx), nam[1].animate.move_to(vi_tri_hang(3, -3.6, 1.2)[1]),
                  FadeIn(khoa, scale=1.5), run_time=0.5)
        kt = chu("khe trong khối đã bị khóa", co=42, mau=VANG).move_to(DOWN * 0.8)
        self.hien(kt, am=None, run_time=0.3)

        # chọn 3 khe có thứ tự
        self.den("s19")
        self.play(FadeOut(kt), run_time=0.2)
        chon = [0, 1, 3]
        for m, k in zip(nam, chon):
            self.am("pop")
            self.play(m.animate.move_to(self.khe[k].get_center()), run_time=0.4)
        a24 = tex(r"4\cdot3\cdot2=24", co=56, mau=VANG).move_to(DOWN * 0.8)
        self.play(Write(a24), run_time=0.5)

        self.den("s20")
        self.play(FadeOut(self.khe), FadeOut(khoa), run_time=0.3)
        tong = tex(r"6\cdot120\cdot24=17\,280", co=58).move_to(DOWN * 2.0)
        self.am("lach_cach")
        self.play(Write(tong), run_time=0.9)

        self.den("s21")
        kq = tex(r"P=\frac{17\,280}{10!}=\frac{1}{210}", co=66, mau=VANG).move_to(DOWN * 4.0)
        self.am("cao_trao")
        self.play(Write(kq), run_time=0.8)
        self.play(Create(SurroundingRectangle(kq, color=VANG, buff=0.2, corner_radius=0.1)), run_time=0.4)

        # ---------------------------------------------------------------- bài học
        self.den("s22")
        self.sang()
        b1 = VGroup(chu("Nhóm đứng cạnh nhau", co=44, dam=True),
                    chu("→ buộc thành một khối", co=44, mau=VANG)).arrange(DOWN, buff=0.25).move_to(UP * 3.4)
        self.hien(b1, am="pop")
        self.den("s23")
        b2 = VGroup(chu("Người đứng xen kẽ", co=44, dam=True),
                    chu("→ xếp khung, chèn vào khe", co=44, mau=VANG)).arrange(DOWN, buff=0.25).move_to(UP * 0.8)
        self.hien(b2, am="pop")
        self.den("s24")
        b3 = chu("Đúng thứ tự: hai điều kiện tự khớp", co=40, mau=XAM).move_to(DOWN * 1.4)
        self.hien(b3, am="ding")

        self.den("s25")
        self.sang()
        hoi = khoi(["Bỏ điều kiện Hồng, Huệ, Lan", "đứng cạnh nhau.", "Chỉ cần mỗi nam",
                    "đứng giữa hai nữ.", "Xác suất bằng bao nhiêu?"], co=48, dam=True).move_to(UP * 2.0)
        self.hien(hoi, am="bup")
        self.den("s26")
        self.hien(the("Bình luận nhé!", VANG, co=56).move_to(DOWN * 2.4), am="ding")

    def dat_dv(self, ds, y, buff=0.9):
        """Xếp các đơn vị (người hoặc khối) thành hàng; buff = khoảng cách tâm-tâm giữa hai người lẻ."""
        gap = buff - 2 * BK
        rong = [self.khoi.width if m is self.khoi else 2 * BK for m in ds]
        tong = sum(rong) + gap * (len(ds) - 1)
        x = -tong / 2
        anims = []
        for m, w in zip(ds, rong):
            tam = np.array([x + w / 2, y, 0])
            if m is self.khoi:
                hien_tai = np.array([self.khoi.get_center()[0], self.hhl[1][0].get_center()[1], 0])
            else:
                hien_tai = m[0].get_center()
            anims.append(m.animate.shift(tam - hien_tai))
            x += w + gap
        return anims
