"""
HỌC TOÁN CÙNG KEN — Video 4: Bản chất của logarit

Một hình ảnh xuyên suốt: mỗi lần NHÂN với a là một BƯỚC trên trục.
log_a b = số bước đi từ 1 tới b. Mọi tính chất suy ra từ việc đếm bước.

Hình khớp theo giọng thu thật: moc.json cho thời điểm bắt đầu / kết thúc của
từng câu trong cau.txt (lấy từ bản phiên âm, xem tools/can_cau.py).
    self.den("s17")        -> chờ tới lúc bắt đầu câu 17
    self.den("s17", 0.5)   -> chờ tới giữa câu 17

Cách chạy:
    KEN_GIONG=1 python tools/build.py videos/04_logarit [--final]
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


class Logarit(KenScene):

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
        self.g0_giay()
        self.g1_phep_nguoc()
        self.g2_dem()
        self.g3_khong_nguyen()
        self.g4_tinh_chat()
        self.g5_doi_co_so()
        self.g6_ung_dung()
        self.g7_ket()
        self.wait(MOC["het"] - self.renderer.time)

    # ================= 0. Gấp giấy =================
    def chong_giay(self, n, day0=0.1):
        """Chồng giấy n lớp vẽ tượng trưng (cao tối đa ~2.2)."""
        lop = min(2 ** n, 16)
        cao = min(day0 * 2 ** n, 2.2)
        g = VGroup(*[Rectangle(width=3.2, height=cao / lop, stroke_color=XAM, stroke_width=1,
                               fill_color="#F2F2F2", fill_opacity=1) for _ in range(lop)])
        return g.arrange(UP, buff=0).move_to(UP * 2.0, aligned_edge=DOWN)

    def g0_giay(self):
        dem = VGroup(chu("Số lần gấp:", co=36, mau=XAM), chu("0", co=36, dam=True)).arrange(RIGHT)
        day = VGroup(chu("Độ dày:", co=36, mau=XAM), chu("0,1 mm", co=36, dam=True)).arrange(RIGHT)
        bang = VGroup(dem, day).arrange(DOWN, buff=0.3).move_to(UP * 0.6)
        giay = self.chong_giay(0)
        self.am("sot")
        self.play(FadeIn(giay, shift=DOWN * 0.3), FadeIn(bang), run_time=0.7)

        def gap(n, chu_day):
            moi = self.chong_giay(n)
            moi_dem = chu(str(n), co=36, dam=True, mau=VANG).move_to(dem[1], aligned_edge=LEFT)
            moi_day = chu(chu_day, co=36, dam=True, mau=VANG).move_to(day[1], aligned_edge=LEFT)
            self.am("lach_cach")
            self.play(Transform(giay, moi), Transform(dem[1], moi_dem),
                      Transform(day[1], moi_day), run_time=0.5)

        self.den("s02", 0.1)
        gap(1, "0,2 mm")
        self.den("s03", 0.1)
        gap(2, "0,4 mm")
        gap(3, "0,8 mm")

        # Câu hỏi: Trái Đất -> Mặt Trăng
        self.den("s04")
        self.play(FadeOut(giay), FadeOut(bang), run_time=0.4)
        dat = Circle(radius=0.9, fill_color="#3E7BEA", fill_opacity=1, stroke_width=0).move_to(DOWN * 3.2 + LEFT * 2.9)
        trang = Circle(radius=0.35, fill_color="#D9D9D9", fill_opacity=1, stroke_width=0).move_to(UP * 5.2 + LEFT * 2.9)
        ten_dat = chu("Trái Đất", co=30, mau=XAM).next_to(dat, DOWN, buff=0.2)
        ten_trang = chu("Mặt Trăng", co=30, mau=XAM).next_to(trang, UP, buff=0.2)
        cot = Rectangle(width=0.35, height=0.01, fill_color="#F2F2F2", fill_opacity=1,
                        stroke_width=0).move_to(dat.get_top(), aligned_edge=DOWN)
        self.play(FadeIn(dat), FadeIn(trang), FadeIn(ten_dat), FadeIn(ten_trang), run_time=0.6)
        hoi = chu("Gấp bao nhiêu lần\nđể chạm\nMặt Trăng?", co=46, dam=True).move_to(UP * 1.0)
        hoi.set_x(4.1 - hoi.width / 2)
        self.hien(hoi)
        self.add(cot)
        self.am("cao_trao")
        self.play(cot.animate.stretch_to_fit_height(trang.get_bottom()[1] - dat.get_top()[1])
                  .move_to(dat.get_top(), aligned_edge=DOWN),
                  rate_func=rate_functions.ease_in_expo, run_time=1.6)

        self.den("s05")
        so = chu("42", co=200, mau=VANG, dam=True).move_to(UP * 1.4 + RIGHT * 1.4)
        nhan = chu("lần", co=48, mau=VANG).next_to(so, DOWN, buff=0.1)
        self.am("ding")
        self.play(FadeOut(hoi), FadeIn(so, scale=1.4), FadeIn(nhan), run_time=0.6)

        self.den("s06", 0.35)
        ten = chu("LOGARIT", co=110, mau=VANG, dam=True).move_to(UP * 1.0)
        self.am("bup")
        self.play(FadeOut(VGroup(so, nhan, dat, trang, ten_dat, ten_trang, cot)),
                  FadeIn(ten, scale=0.8), run_time=0.7)

    # ================= 1. Phép toán ngược =================
    def g1_phep_nguoc(self):
        self.den("s07")
        self.sang()
        tieu = self.dong("Mỗi phép toán có phép ngược", 6.0, co=44, dam=True)
        self.hien(tieu, am=None)

        self.den("s08")
        r1 = VGroup(tex(r"3 + \,?\, = 8", co=44), chu("→  trừ", co=40, mau=XANH)).arrange(RIGHT, buff=0.5)
        r2 = VGroup(tex(r"3 \cdot \,?\, = 12", co=44), chu("→  chia", co=40, mau=XANH)).arrange(RIGHT, buff=0.5)
        r1.move_to(UP * 4.9)
        r2.move_to(UP * 3.9)
        self.hien(r1, run_time=0.4)
        self.den("s08", 0.5)
        self.hien(r2, run_time=0.4)

        # Lũy thừa: hai câu hỏi
        self.den("s09")
        lt = tex(r"2^{3} = 8", co=80).move_to(UP * 1.8)
        self.hien(lt, run_time=0.5)
        self.den("s09", 0.35)
        co_so = SurroundingRectangle(lt[0][0], color=XANH, buff=0.1)
        so_mu = SurroundingRectangle(lt[0][1], color=VANG, buff=0.08)
        n_cs = chu("cơ số", co=32, mau=XANH).next_to(co_so, DOWN, buff=0.2)
        n_sm = chu("số mũ", co=32, mau=VANG).next_to(so_mu, UP, buff=0.15)
        self.play(Create(co_so), FadeIn(n_cs), run_time=0.4)
        self.play(Create(so_mu), FadeIn(n_sm), run_time=0.4)

        self.den("s10")
        q1 = tex(r"?^{\,3} = 8", co=56, mau=XANH).move_to(LEFT * 2.2 + DOWN * 0.7)
        self.hien(q1)
        self.den("s11")
        a1 = VGroup(tex(r"\sqrt[3]{8} = 2", co=46, mau=XANH),
                    chu("căn bậc ba", co=32, mau=XANH)).arrange(DOWN, buff=0.25)
        a1.next_to(q1, DOWN, buff=0.4)
        self.hien(a1, am="ding")

        self.den("s12")
        q2 = tex(r"2^{\,?} = 8", co=56, mau=VANG).move_to(RIGHT * 2.2 + DOWN * 0.7)
        self.hien(q2)
        self.den("s13")
        n2 = chu("logarit", co=40, mau=VANG, dam=True).next_to(q2, DOWN, buff=0.55)
        self.hien(n2, am="ding")
        self.den("s14")
        dn = tex(r"\log_2 8 = 3", co=64, mau=VANG).move_to(DOWN * 4.3)
        khung = SurroundingRectangle(dn, color=VANG, buff=0.25, corner_radius=0.12)
        self.am("pop")
        self.play(TransformFromCopy(q2, dn), run_time=0.7)
        self.play(Create(khung), run_time=0.4)

    # ================= 2. Logarit là đếm =================
    def truc_buoc(self, so, y=1.0, x0=-3.6, buoc=1.44, co=36):
        """Các số đặt cách đều nhau: mỗi khoảng là một lần nhân."""
        diem = [np.array([x0 + i * buoc, y, 0]) for i in range(len(so))]
        nhan = VGroup(*[tex(s, co=co).move_to(p) for s, p in zip(so, diem)])
        return diem, nhan

    def g2_dem(self):
        self.den("s15")
        self.sang()
        tieu = self.dong("Logarit = ĐẾM", 5.6, co=72, mau=VANG, dam=True)
        self.hien(tieu, am="ding")

        self.den("s16")
        dn = VGroup(tex(r"\log_a b", co=60, mau=VANG),
                    chu("= số lần nhân với a\nđể đi từ 1 tới b", co=44)).arrange(DOWN, buff=0.3)
        dn.move_to(UP * 4.4)
        self.play(FadeOut(tieu), run_time=0.3)
        self.hien(dn, run_time=0.6)

        self.den("s17")
        diem, so = self.truc_buoc(["1", "2", "4", "8", "16", "32"], y=0.6)
        self.play(FadeIn(so[0], scale=1.3), run_time=0.3)
        dem = tex(r"0", co=70, mau=VANG).move_to(DOWN * 2.2)
        nhan_dem = chu("lần nhân", co=34, mau=XAM).next_to(dem, DOWN, buff=0.2)
        self.add(dem, nhan_dem)
        tong = self.gio("s17", 0.55) - self.renderer.time
        moi = max(0.3, tong / 5)
        for i in range(5):
            c = cung(diem[i], diem[i + 1], "×2")
            moi_dem = tex(str(i + 1), co=70, mau=VANG).move_to(dem)
            self.am("tick")
            self.play(Create(c[0]), FadeIn(c[1]), FadeIn(so[i + 1], scale=1.3),
                      Transform(dem, moi_dem), run_time=moi)
        self.den("s17", 0.65)
        kq = tex(r"\log_2 32 = 5", co=60, mau=VANG).move_to(DOWN * 4.4)
        self.hien(kq, am="ding")

        # Cơ số 10: đếm chữ số 0
        self.den("s18")
        self.play(*[FadeOut(m) for m in self.mobjects if m is not dn], run_time=0.4)
        hang = VGroup(tex("1", co=40), tex("10", co=40), tex("100", co=40), tex("1000", co=40)).arrange(RIGHT, buff=0.75).move_to(UP * 0.6)
        mui = VGroup(*[cung(hang[i].get_center(), hang[i + 1].get_center(), "×10")
                       for i in range(3)])
        self.play(LaggedStart(*[FadeIn(h, scale=1.2) for h in hang], lag_ratio=0.25),
                  LaggedStart(*[Create(m[0]) for m in mui], lag_ratio=0.25),
                  LaggedStart(*[FadeIn(m[1]) for m in mui], lag_ratio=0.25), run_time=1.0)
        self.den("s18", 0.45)
        khong = hang[3][0][1:]
        self.play(khong.animate.set_color(VANG).scale(1.25), run_time=0.4)
        k1 = tex(r"\log 1000 = 3", co=52, mau=VANG).move_to(DOWN * 1.6)
        self.hien(k1)
        self.den("s18", 0.75)
        k2 = tex(r"\log 1\,000\,000 = 6", co=52, mau=VANG).move_to(DOWN * 3.0)
        self.hien(k2)

        self.den("s19")
        y = self.dong("Logarit cho biết\nsố đó lớn cỡ nào", -4.4, co=44, mau=XANH)
        self.hien(y)

    # ================= 3. Số lần nhân không nguyên =================
    def g3_khong_nguyen(self):
        self.den("s20")
        self.sang()
        hoi = tex(r"\log_2 10 = \,?", co=64).move_to(UP * 5.0)
        self.hien(hoi)

        # Trục bước: vị trí = số lần nhân đôi
        truc = NumberLine(x_range=[0, 5, 1], length=7.2, include_numbers=False, color=TRANG,
                          stroke_width=3).move_to(UP * 1.0)
        nhan_tren = VGroup(*[tex(str(2 ** i), co=34).next_to(truc.n2p(i), UP, buff=0.25) for i in range(6)])
        nhan_duoi = VGroup(*[tex(str(i), co=28, mau=XAM).next_to(truc.n2p(i), DOWN, buff=0.25) for i in range(6)])
        chu_duoi = chu("số lần nhân đôi", co=34, mau=XAM).next_to(nhan_duoi, DOWN, buff=0.2)
        self.play(Create(truc), FadeIn(nhan_tren), FadeIn(nhan_duoi), FadeIn(chu_duoi), run_time=0.8)

        self.den("s21")
        o8 = SurroundingRectangle(VGroup(nhan_tren[3], nhan_duoi[3]), color=XANH, buff=0.12)
        self.play(Create(o8), run_time=0.4)
        self.den("s21", 0.6)
        o16 = SurroundingRectangle(VGroup(nhan_tren[4], nhan_duoi[4]), color=XANH, buff=0.12)
        self.play(Create(o16), run_time=0.4)

        self.den("s22")
        x = np.log2(10)
        kim = Triangle(color=VANG, fill_color=VANG, fill_opacity=1).scale(0.16).rotate(PI)
        kim.next_to(truc.n2p(3), UP, buff=0.05)
        so10 = tex("10", co=34, mau=VANG).next_to(kim, UP, buff=0.12)
        self.add(kim, so10)
        self.am("cao_trao")
        self.play(VGroup(kim, so10).animate.shift(RIGHT * (truc.n2p(x)[0] - truc.n2p(3)[0])),
                  FadeOut(nhan_tren[3]), FadeOut(nhan_tren[4]), run_time=1.0)
        gt = tex(r"\approx 3{,}32", co=36, mau=VANG).next_to(chu_duoi, DOWN, buff=0.35).set_x(truc.n2p(x)[0])
        self.play(FadeIn(gt), FadeIn(nhan_tren[3]), FadeIn(nhan_tren[4]), run_time=0.4)
        kq = tex(r"\log_2 10 \approx 3{,}32", co=64, mau=VANG).move_to(UP * 5.0)
        self.am("ding")
        self.play(Transform(hoi, kq), run_time=0.5)

        self.den("s23", 0.5)
        kt = tex(r"2^{3{,}32} \approx 10", co=56).move_to(DOWN * 3.0)
        self.hien(kt)

        self.den("s24")
        self.play(FadeOut(VGroup(o8, o16, kim, so10, gt, kt)), run_time=0.4)
        mu = VGroup(*[cung(truc.n2p(i), truc.n2p(i + 1), "×2", co=30, mau=XANH) for i in range(5)])
        mu.shift(UP * 0.75)
        self.play(LaggedStart(*[Create(m) for m in mu], lag_ratio=0.15), run_time=1.0)
        self.den("s24", 0.55)
        ten = self.dong("THANG LOGARIT", -2.9, co=62, mau=VANG, dam=True)
        y = self.dong("cách đều nhau = gấp đều nhau", -3.9, co=42)
        self.hien(ten, am="ding")
        self.hien(y, am=None)
        self.truc, self.nhan_tren, self.nhan_duoi = truc, nhan_tren, nhan_duoi

    # ================= 4. Tính chất =================
    def g4_tinh_chat(self):
        self.den("s25")
        self.sang()
        tieu = self.dong("Công thức tự hiện ra", 6.2, co=50, dam=True)
        self.hien(tieu, am=None)

        truc = NumberLine(x_range=[0, 5, 1], length=7.2, color=TRANG, stroke_width=3).move_to(UP * 3.0)
        so = VGroup(*[tex(str(2 ** i), co=32).next_to(truc.n2p(i), UP, buff=0.22) for i in range(6)])
        self.play(Create(truc), FadeIn(so), run_time=0.6)

        def thanh(a, b, mau, y=2.35):
            return Rectangle(width=truc.n2p(b)[0] - truc.n2p(a)[0], height=0.32, fill_color=mau,
                             fill_opacity=0.9, stroke_width=0).move_to(
                [(truc.n2p(a)[0] + truc.n2p(b)[0]) / 2, y, 0])

        self.den("s26")
        t8 = thanh(0, 3, XANH)
        n8 = chu("×8: 3 bước", co=32, mau=XANH).next_to(t8, DOWN, buff=0.12)
        self.am("tick")
        self.play(GrowFromEdge(t8, LEFT), FadeIn(n8), run_time=0.6)
        self.den("s26", 0.35)
        t4 = thanh(3, 5, VANG)
        n4 = chu("×4: 2 bước", co=32, mau=VANG).next_to(t4, DOWN, buff=0.12)
        self.am("tick")
        self.play(GrowFromEdge(t4, LEFT), FadeIn(n4), run_time=0.5)
        self.den("s26", 0.7)
        pt = tex(r"8 \cdot 4 = 32", co=46).move_to(UP * 1.0)
        self.hien(pt)

        self.den("s27")
        ct1 = tex(r"\log_a(xy) = \log_a x + \log_a y", co=44, mau=VANG).move_to(DOWN * 0.3)
        self.hien(ct1, am="ding")

        self.den("s28")
        ct2 = tex(r"\log_a \frac{x}{y} = \log_a x - \log_a y", co=44, mau=VANG).move_to(DOWN * 1.8)
        lui = Arrow(truc.n2p(5) + DOWN * 0.95, truc.n2p(3) + DOWN * 0.95, color=DO, buff=0,
                    stroke_width=5, max_tip_length_to_length_ratio=0.25)
        self.play(GrowArrow(lui), run_time=0.4)
        self.hien(ct2, am="ding")

        self.den("s29")
        ct3 = tex(r"\log_a x^{k} = k\,\log_a x", co=44, mau=VANG).move_to(DOWN * 3.3)
        self.hien(ct3, am="ding")

        self.den("s30")
        ct4 = tex(r"\log_a 1 = 0", co=44, mau=VANG).move_to(DOWN * 4.6)
        cham = Dot(truc.n2p(0), radius=0.14, color=VANG)
        self.play(FadeIn(cham, scale=2), run_time=0.3)
        self.hien(ct4, am="ding")

        # Điều kiện
        self.den("s31")
        self.don(0.4)
        tieu2 = self.dong("Điều kiện", 6.2, co=54, dam=True)
        self.hien(tieu2, am="vut")
        mot = VGroup(*[tex("1", co=44) for _ in range(4)]).arrange(RIGHT, buff=1.4).move_to(UP * 3.8)
        vong = VGroup(*[cung(mot[i].get_center(), mot[i + 1].get_center(), "×1", mau=DO) for i in range(3)])
        n1 = chu("nhân với 1: đứng yên mãi", co=38, mau=DO).next_to(mot, DOWN, buff=0.4)
        dk1 = tex(r"a \neq 1", co=50, mau=VANG).next_to(n1, DOWN, buff=0.3)
        self.play(FadeIn(mot[0]), run_time=0.3)
        for i in range(3):
            self.am("tick")
            self.play(Create(vong[i][0]), FadeIn(vong[i][1]), FadeIn(mot[i + 1]), run_time=0.35)
        self.play(FadeIn(n1), run_time=0.3)
        self.hien(dk1)

        self.den("s32")
        am_so = VGroup(*[tex(s, co=48, mau=m) for s, m in
                         zip(["1", "-2", "4", "-8", "16", "-32"], [TRANG, DO, TRANG, DO, TRANG, DO])])
        for x in am_so:
            x.scale(0.75)
        am_so.arrange(RIGHT, buff=0.45).move_to(UP * 0.4)
        n2 = chu("nhân với −2: dấu đổi liên tục", co=38, mau=DO).next_to(am_so, DOWN, buff=0.35)
        self.am("tick")
        self.play(LaggedStart(*[FadeIn(s, shift=UP * (0.3 if i % 2 else -0.3)) for i, s in enumerate(am_so)],
                              lag_ratio=0.2), FadeIn(n2), run_time=1.0)
        dk2 = tex(r"a > 0", co=50, mau=VANG).next_to(n2, DOWN, buff=0.3)
        self.hien(dk2)

        self.den("s33")
        n3 = chu("số dương nhân mãi vẫn dương", co=38, mau=LUC).move_to(DOWN * 3.2)
        dk3 = tex(r"b > 0", co=50, mau=VANG).next_to(n3, DOWN, buff=0.3)
        self.hien(n3, am=None)
        self.hien(dk3)

    # ================= 5. Đổi cơ số =================
    def g5_doi_co_so(self):
        self.den("s34")
        self.sang()
        tieu = self.dong("Đổi cơ số = đổi đơn vị bước", 6.0, co=46, dam=True)
        self.hien(tieu, am=None)

        x0, x1 = -3.7, 3.7
        dai = x1 - x0
        y2, y8 = 3.2, 1.2
        t2 = Line([x0, y2, 0], [x1, y2, 0], color=XANH, stroke_width=3)
        t8 = Line([x0, y8, 0], [x1, y8, 0], color=VANG, stroke_width=3)
        v2 = VGroup(*[Line([x0 + dai * i / 12, y2 - 0.12, 0], [x0 + dai * i / 12, y2 + 0.12, 0],
                           color=XANH, stroke_width=3) for i in range(13)])
        v8 = VGroup(*[Line([x0 + dai * i / 4, y8 - 0.2, 0], [x0 + dai * i / 4, y8 + 0.2, 0],
                           color=VANG, stroke_width=4) for i in range(5)])
        n2 = chu("bước ×2", co=34, mau=XANH).next_to(t2, UP, buff=0.3).align_to(t2, LEFT)
        n8 = chu("bước ×8", co=34, mau=VANG).next_to(t8, DOWN, buff=0.3).align_to(t8, LEFT)
        self.play(Create(t2), Create(v2), FadeIn(n2), run_time=0.6)

        self.den("s35")
        self.play(Create(t8), Create(v8), FadeIn(n8), run_time=0.6)
        ngoac = BraceBetweenPoints([x0, y2 - 0.25, 0], [x0 + dai / 4, y2 - 0.25, 0], DOWN, color=TRANG)
        bang = chu("1 bước ×8 = 3 bước ×2", co=38, dam=True).move_to(UP * 2.2)
        self.play(GrowFromCenter(ngoac), run_time=0.4)
        self.hien(bang)

        self.den("s36")
        dich = tex("4096", co=34, mau=TRANG).move_to([x1 - 0.5, 4.1, 0])
        diem = Dot([x1, y2, 0], color=TRANG, radius=0.1)
        diem2 = Dot([x1, y8, 0], color=TRANG, radius=0.1)
        self.play(FadeIn(dich), FadeIn(diem), FadeIn(diem2), run_time=0.4)
        self.den("s36", 0.3)
        d8 = tex(r"\log_8 4096 = 4", co=46, mau=VANG).move_to(DOWN * 0.5)
        self.am("tick")
        self.play(LaggedStart(*[Indicate(v, color=WHITE, scale_factor=1.6) for v in v8[1:]], lag_ratio=0.3),
                  run_time=0.9)
        self.hien(d8)
        self.den("s36", 0.65)
        d2 = tex(r"\log_2 4096 = 12", co=46, mau=XANH).move_to(DOWN * 1.8)
        self.am("tick")
        self.play(LaggedStart(*[Indicate(v, color=WHITE, scale_factor=1.6) for v in v2[1:]], lag_ratio=0.12),
                  run_time=0.9)
        self.hien(d2)

        self.den("s37")
        ct = tex(r"\log_2 b = \log_8 b \cdot \log_2 8", co=46, mau=VANG).move_to(DOWN * 3.3)
        vd = chu("như đổi mét sang xăng-ti-mét", co=38, mau=XAM).next_to(ct, DOWN, buff=0.35)
        self.hien(ct, am="ding")
        self.hien(vd, am=None)

    # ================= 6. Ứng dụng =================
    def g6_ung_dung(self):
        self.den("s38")
        self.sang()
        nam = chu("1614", co=110, mau=VANG, dam=True).move_to(UP * 5.0)
        ten = chu("John Napier công bố bảng logarit", co=38).next_to(nam, DOWN, buff=0.25)
        so_bang = VGroup(*[Rectangle(width=4.2, height=0.16, fill_color=XAM, fill_opacity=0.6, stroke_width=0)
                           for _ in range(5)]).arrange(DOWN, buff=0.14)
        sach = VGroup(RoundedRectangle(corner_radius=0.08, width=4.8, height=1.6, fill_color="#F2F2F2",
                                       fill_opacity=1, stroke_width=0), so_bang)
        so_bang.move_to(sach[0])
        sach.next_to(ten, DOWN, buff=0.4)
        self.hien(nam, am="bup")
        self.hien(VGroup(ten, sach), am=None)

        self.den("s39")
        b1 = tex(r"128 \times 512", co=46).move_to(UP * 1.0)
        self.hien(b1)
        self.den("s39", 0.3)
        b2 = tex(r"7 + 9 = 16", co=46, mau=XANH).move_to(DOWN * 0.4)
        g2 = chu("tra log cơ số 2, cộng lại", co=32, mau=XANH).next_to(b2, DOWN, buff=0.25)
        self.hien(VGroup(b2, g2))
        self.den("s39", 0.75)
        b3 = tex(r"2^{16} = 65\,536", co=46, mau=VANG).move_to(DOWN * 2.2)
        g3 = chu("tra ngược", co=32, mau=VANG).next_to(b3, DOWN, buff=0.25)
        self.hien(VGroup(b3, g3), am="ding")

        self.den("s40")
        kh = VGroup(chu("NHÂN", co=58, dam=True), chu("→", co=58), chu("CỘNG", co=58, mau=VANG, dam=True))
        kh.arrange(RIGHT, buff=0.4).move_to(DOWN * 4.0)
        self.hien(kh, am="vut")

        # Richter
        self.den("s41")
        self.don(0.4)
        tieu = self.dong("Độ Richter", 6.0, co=54, dam=True)
        self.hien(tieu, am=None)

        def song(bien_do, y, mau):
            return FunctionGraph(lambda x: bien_do * np.sin(5 * x) * np.exp(-0.08 * x * x),
                                 x_range=[-3.8, 3.8], color=mau, stroke_width=3).move_to(UP * y)

        s6 = song(0.16, 3.4, XANH)
        n6 = chu("6 độ", co=36, mau=XANH).next_to(s6, LEFT, buff=0.1).shift(UP * 0.6 + RIGHT * 0.8)
        self.play(Create(s6), FadeIn(n6), run_time=0.6)
        self.den("s41", 0.4)
        s7 = song(1.6, 0.2, VANG)
        n7 = chu("7 độ", co=36, mau=VANG).move_to(UP * 2.2 + LEFT * 3.0)
        self.am("cao_trao")
        self.play(Create(s7), FadeIn(n7), run_time=0.8)
        bd = chu("biên độ sóng × 10", co=44, dam=True).move_to(DOWN * 2.6)
        self.hien(bd)
        self.den("s41", 0.75)
        nl = chu("năng lượng ≈ × 32", co=44, mau=VANG, dam=True).move_to(DOWN * 3.7)
        self.hien(nl, am="ding")

    # ================= 7. Kết =================
    def g7_ket(self):
        self.den("s42")
        self.sang()
        giay = Rectangle(width=3.2, height=0.06, fill_color="#F2F2F2", fill_opacity=1,
                         stroke_width=0).move_to(UP * 5.4)
        self.play(FadeIn(giay, shift=DOWN * 0.3), run_time=0.4)

        self.den("s43")
        ti = tex(r"\frac{384\,400\ \text{km}}{0{,}1\ \text{mm}} \approx 3{,}8\cdot 10^{12}", co=46).move_to(UP * 3.6)
        self.hien(ti)

        self.den("s44")
        hoi = tex(r"2^{\,n} \approx 3{,}8\cdot 10^{12}", co=46, mau=XANH).move_to(UP * 1.7)
        self.hien(hoi)

        self.den("s45")
        lg = tex(r"n = \log_2\!\left(3{,}8\cdot 10^{12}\right) \approx 41{,}8", co=44, mau=VANG).move_to(UP * 0.1)
        self.hien(lg, am="tick")

        self.den("s46")
        so = VGroup(chu("42", co=170, mau=VANG, dam=True), chu("lần gấp", co=46, mau=VANG))
        so.arrange(DOWN, buff=0.1).move_to(DOWN * 2.5)
        self.am("cao_trao")
        self.play(FadeIn(so, scale=1.4), run_time=0.6)
        self.am("ding", 0.5)

        self.den("s47")
        self.play(FadeOut(VGroup(giay, ti, hoi, lg)), so.animate.move_to(UP * 4.4), run_time=0.6)
        y = VGroup(self.dong("Logarit biến số khổng lồ", 1.6, co=50, dam=True),
                   self.dong("thành số ta đếm được", 0.6, co=50, mau=VANG, dam=True))
        self.hien(y, am=None)

        self.den("s48")
        sau = VGroup(chu("Video sau:", co=40, mau=XAM), tex(r"e \approx 2{,}718", co=56, mau=XANH))
        sau.arrange(DOWN, buff=0.2).move_to(DOWN * 1.6)
        self.hien(sau)

        self.den("s49")
        self.play(FadeOut(VGroup(y, sau, so)), run_time=0.4)
        hoi = self.dong("Ngoài đời thật,\nbạn gấp được mấy lần?", 2.0, co=56, dam=True)
        self.hien(hoi)

        self.den("s50")
        bl = the("Bình luận nhé!", VANG, co=48).move_to(DOWN * 0.6)
        self.hien(bl, am="ding")
