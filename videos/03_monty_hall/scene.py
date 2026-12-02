"""
HỌC TOÁN CÙNG KEN — Video 3: Xác suất có điều kiện (Monty Hall)

Một công cụ xuyên suốt: DIỆN TÍCH. Cả thế giới khả dĩ là một hình có diện tích 1;
thông tin mới làm thế giới co lại (giữ các mảnh phù hợp) rồi ta chia lại cho đủ 1.

Mọi cảnh được neo vào mốc thời gian tuyệt đối (giây) trong dict MOC, để lời thu
khớp với hình. Đổi nhịp thì sửa số ở đây, không sửa run_time rải rác.

Cách chạy:
    python tools/build.py videos/03_monty_hall            # nháp 540x960
    python tools/build.py videos/03_monty_hall --final    # bản đăng 1080x1920
"""

import json
import os
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))

from manim import *
from ken_style import *

NHAP = dat_khung()
AM = Path(__file__).resolve().parents[2] / "tools" / "am"   # hiệu ứng âm thanh tự tạo

HONG = "#FF8FB1"       # bé gái
DO = "#F07070"         # người dẫn lỡ để lộ xe
CANH_CUA = "#2B4A9B"   # cánh cửa đóng
TOI = "#0A1330"        # lòng khung cửa
O_TOI = "#1A2A5C"      # ô / mặt xúc xắc

# Khớp hình với giọng thu thật (nếu có file khop_giong.json và đặt KEN_GIONG=1)
KHOP = None
if os.environ.get("KEN_GIONG") == "1" and (Path(__file__).parent / "khop_giong.json").exists():
    KHOP = json.loads((Path(__file__).parent / "khop_giong.json").read_text(encoding="utf-8"))
TOC = 0.8  # giọng thật nhanh hơn kịch bản ~20%, hiệu ứng hình chạy nhanh theo


class DungRender(Exception):
    """Dừng dựng khi hết đoạn giọng đã thu."""


# Mốc đầu mỗi chương (giây, theo kịch bản)
CHUONG = [0, 22, 60, 92, 114, 156, 214, 236, 278, 316]


# =====================================================================
# Các hình dùng lại
# =====================================================================
def the_chu(noi_dung, mau_nen, mau_chu=NEN, co=40):
    t = chu(noi_dung, co=co, mau=mau_chu, dam=True)
    nen = RoundedRectangle(corner_radius=0.15, width=t.width + 0.5, height=t.height + 0.4,
                           fill_color=mau_nen, fill_opacity=1, stroke_width=0)
    return VGroup(nen, t.move_to(nen))


def tao_cua(so, the_sau="DÊ", rong=2.1, cao=3.1):
    khung = RoundedRectangle(corner_radius=0.12, width=rong, height=cao,
                             stroke_color=TRANG, stroke_width=3,
                             fill_color=TOI, fill_opacity=1)
    if the_sau == "XE":
        the_ = the_chu("XE", VANG, co=40)
    else:
        the_ = the_chu("DÊ", XAM, mau_chu=TRANG, co=40)
    the_.move_to(khung)
    canh = Rectangle(width=rong - 0.18, height=cao - 0.18, fill_color=CANH_CUA,
                     fill_opacity=1, stroke_width=0).move_to(khung)
    so_ = chu(str(so), co=72, dam=True).move_to(canh).shift(UP * 0.3)
    nam = Dot(canh.get_right() + LEFT * 0.25 + DOWN * 0.45, radius=0.08, color=VANG)
    so_.set_z_index(2)
    nam.set_z_index(2)
    g = VGroup(khung, the_, canh, so_, nam)
    g.khung, g.the_, g.canh, g.so_, g.nam = khung, the_, canh, so_, nam
    return g


def hang_cua(y=3.4, ti_le=1.0):
    cac = VGroup(*[tao_cua(i) for i in (1, 2, 3)]).arrange(RIGHT, buff=0.45)
    cac.scale(ti_le).move_to(UP * y)
    for c in cac:
        c.canh.save_state()
    return cac


def mo_cua(c, run_time=0.8):
    return AnimationGroup(
        c.canh.animate.stretch(0.05, 0, about_edge=LEFT),
        FadeOut(c.so_), FadeOut(c.nam), run_time=run_time)


def dong_cua(c, run_time=0.8):
    return AnimationGroup(Restore(c.canh), FadeIn(c.so_), FadeIn(c.nam), run_time=run_time)


def mat_xuc_xac(n, canh=1.05):
    o = RoundedRectangle(corner_radius=0.14, width=canh, height=canh,
                         fill_color=O_TOI, fill_opacity=1, stroke_color=TRANG, stroke_width=2.5)
    d = canh * 0.27
    vi_tri = {
        1: [(0, 0)], 2: [(-1, 1), (1, -1)], 3: [(-1, 1), (0, 0), (1, -1)],
        4: [(-1, 1), (1, 1), (-1, -1), (1, -1)],
        5: [(-1, 1), (1, 1), (0, 0), (-1, -1), (1, -1)],
        6: [(-1, 1), (1, 1), (-1, 0), (1, 0), (-1, -1), (1, -1)],
    }[n]
    cham = VGroup(*[Dot(o.get_center() + RIGHT * x * d + UP * y * d, radius=canh * 0.075, color=TRANG)
                    for x, y in vi_tri]).set_z_index(1)
    return VGroup(o, cham)


def be(gioi, r):
    mau = HONG if gioi == "G" else XANH
    tron = Circle(radius=r, fill_color=mau, fill_opacity=0.9, stroke_width=0)
    return VGroup(tron, chu(gioi, co=int(70 * r), mau=NEN, dam=True).move_to(tron)).set_z_index(1)


def o_hai_con(lon, nho, rong=3.2, cao=2.6):
    o = RoundedRectangle(corner_radius=0.12, width=rong, height=cao, fill_color=O_TOI,
                         fill_opacity=1, stroke_color=TRANG, stroke_width=2.5)
    a = be(lon, 0.64).move_to(o.get_center() + LEFT * 0.65 + UP * 0.25)
    b = be(nho, 0.47).move_to(o.get_center() + RIGHT * 0.8 + UP * 0.15)
    phan = MathTex(r"\frac{1}{4}", font_size=40, color=XAM).move_to(o.get_bottom() + UP * 0.38)
    g = VGroup(o, a, b, phan)
    g.o, g.phan, g.ten = o, phan, lon + nho
    return g


def hcn(x0, y0, x1, y1, **kw):
    r = Rectangle(width=x1 - x0, height=y1 - y0, **kw)
    return r.move_to([(x0 + x1) / 2, (y0 + y1) / 2, 0])


def manh(x0, y0, x1, y1, mau, nhan, co=30, do_mo=0.55):
    r = hcn(x0, y0, x1, y1, fill_color=mau, fill_opacity=do_mo, stroke_color=TRANG, stroke_width=2)
    t = chu(nhan, co=co, dam=True)
    if t.width > r.width - 0.15:
        t.scale_to_fit_width(r.width - 0.15)
    t.move_to(r).set_z_index(1)
    g = VGroup(r, t)
    g.r, g.t = r, t
    return g


def lam_mo(g):
    """Mảnh không hợp với điều quan sát được: tối đi."""
    return AnimationGroup(g.r.animate.set_fill(NEN, 0.85).set_stroke(XAM, 1),
                          g.t.animate.set_opacity(0.15))


# =====================================================================
# Scene
# =====================================================================
class MontyHall(KenScene):

    # ---------------- tiện ích thời gian và bố cục ----------------
    def doi_gio(self, t):
        """Đổi mốc theo kịch bản sang mốc theo giọng thu thật (nội suy tuyến tính)."""
        if not KHOP:
            return t
        xs, ys = zip(*KHOP["moc"])
        if t <= xs[-1]:
            return float(np.interp(t, xs, ys))
        return ys[-1] + (t - xs[-1]) * TOC

    def play(self, *args, **kwargs):
        # Scene.wait() cũng gọi play(Wait(...)): không được co thời gian chờ
        if KHOP and not all(isinstance(a, Wait) for a in args):
            kwargs["run_time"] = kwargs.get("run_time", 1.0) * TOC
        super().play(*args, **kwargs)

    def den(self, t):
        """Chờ tới mốc t (giây theo kịch bản, tuyệt đối)."""
        t = self.doi_gio(t)
        if KHOP and t >= KHOP["dung"]:
            con = KHOP["dung"] - self.renderer.time
            if con > 1 / 30:
                self.wait(con)
            raise DungRender
        dt = t - self.renderer.time
        if dt > 1 / 30:
            self.wait(dt)
        elif dt < -0.05:
            print(f"[tre nhip] mốc {t:.1f}s nhưng đã ở {self.renderer.time:.2f}s")

    def am(self, ten, tre=0.0):
        """Chèn hiệu ứng âm thanh tại thời điểm hiện tại (+ tre giây)."""
        duong = AM / f"{ten}.wav"
        if duong.exists():
            self.add_sound(str(duong), time_offset=tre)

    def tieu_de(self, noi_dung):
        """Sang chương mới: chỉ có tiếng lướt, không hiện chữ chương trên màn hình."""
        self.am("vut")
        return Wait()

    def don(self, run_time=0.6, giu=()):
        con_lai = [m for m in self.mobjects if m is not self.chip and m not in giu]
        if con_lai:
            self.play(*[FadeOut(m) for m in con_lai], run_time=run_time)

    def dong(self, noi_dung, y, co=40, mau=TRANG, dam=False):
        return chu(noi_dung, co=co, mau=mau, dam=dam).move_to(UP * y)

    # ---------------- dựng ----------------
    def construct(self):
        self.chip = None
        try:
            self.dung_cac_chuong()
        except DungRender:
            pass

    def dung_cac_chuong(self):
        self.chuong_0()
        self.chuong_1()
        self.chuong_2()
        self.chuong_3()
        self.chuong_4()
        self.chuong_5()
        self.chuong_6()
        self.chuong_7()
        self.chuong_8()

    # ================= 0. Câu đố (0–22) =================
    def chuong_0(self):
        cua = hang_cua()
        self.cua = cua
        vien = SurroundingRectangle(cua[0].khung, color=VANG, buff=0.08, stroke_width=7)
        nhan_chon = chu("bạn chọn", co=32, mau=VANG).next_to(cua[0], DOWN, buff=0.3)
        h1 = self.dong("Bạn chọn cửa 1.", -0.4)
        h2 = self.dong("Người dẫn mở cửa 3: DÊ.", -1.3)
        self.add(cua, vien, nhan_chon, h1, h2)
        self.am("cach", 0.2)
        self.play(mo_cua(cua[2]), run_time=0.8)
        self.den(3.6)
        hoi = self.dong("ĐỔI hay GIỮ?", -3.0, co=88, mau=VANG, dam=True)
        self.am("pop")
        self.play(FadeIn(hoi, scale=1.3), run_time=0.6)

        # Luật chơi
        self.den(6.3)
        self.play(FadeOut(VGroup(h1, h2, hoi, vien, nhan_chon)), dong_cua(cua[2]),
                  self.tieu_de("Luật chơi"), run_time=0.8)
        xe = the_chu("XE", VANG)
        de = the_chu("DÊ", XAM, mau_chu=TRANG)
        chu_thich = VGroup(
            VGroup(chu("1 cửa:", co=38), xe).arrange(RIGHT, buff=0.25),
            VGroup(chu("2 cửa:", co=38), de).arrange(RIGHT, buff=0.25),
        ).arrange(RIGHT, buff=0.8).move_to(UP * -0.5)
        self.play(FadeIn(chu_thich[0], shift=UP * 0.2), run_time=0.6)
        self.den(8.8)
        self.play(FadeIn(chu_thich[1], shift=UP * 0.2), run_time=0.6)

        self.den(11.0)
        self.play(Create(vien), FadeIn(nhan_chon), run_time=0.7)
        self.den(13.3)
        l1 = self.dong("Người dẫn BIẾT xe ở đâu", -2.1, mau=VANG)
        self.play(FadeIn(l1, shift=UP * 0.2), run_time=0.6)
        self.den(15.6)
        l2 = self.dong("và luôn mở một cửa DÊ bạn chưa chọn", -3.0, co=36)
        self.play(FadeIn(l2, shift=UP * 0.2), run_time=0.6)
        self.am("cach", 0.2)
        self.play(mo_cua(cua[2]), run_time=0.8)

        self.den(18.8)
        self.play(FadeOut(VGroup(l1, l2, chu_thich)), run_time=0.5)
        giu = the_chu("GIỮ cửa 1", XANH, co=36)
        doi = the_chu("ĐỔI sang 2", VANG, co=36)
        nut = VGroup(giu, doi).arrange(RIGHT, buff=0.7).move_to(UP * -1.4)
        self.play(FadeIn(nut, scale=0.9), run_time=0.5)
        for i, t in zip((3, 2, 1), (19.8, 20.6, 21.4)):
            self.den(t)
            so = chu(str(i), co=90, mau=TRANG, dam=True).move_to(UP * -3.4)
            self.add(so)
            self.am("tick")
            self.play(FadeOut(so, scale=1.6), run_time=0.55)
        self.den(CHUONG[1])
        self.nut = nut
        self.nhan_chon = nhan_chon

    # ================= 1. Trực giác 50–50 (22–60) =================
    def chuong_1(self):
        cua = self.cua
        p1 = chu("50%", co=50, mau=XANH, dam=True).next_to(cua[0], DOWN, buff=0.35)
        p2 = chu("50%", co=50, mau=XANH, dam=True).next_to(cua[1], DOWN, buff=0.35)
        self.play(FadeOut(self.nut), FadeOut(self.nhan_chon), VGroup(cua[2].khung, cua[2].the_, cua[2].canh).animate.set_opacity(0.3),
                  self.tieu_de("1/8 · Trực giác"), run_time=0.7)
        self.play(FadeIn(p1, shift=UP * 0.2), FadeIn(p2, shift=UP * 0.2), run_time=0.7)
        nam_muoi = self.dong("Còn 2 cửa → 50–50?", -2.4, co=54, dam=True)
        self.play(FadeIn(nam_muoi), run_time=0.6)

        # Tờ tạp chí 1990
        self.den(29.5)
        self.don()
        giay = RoundedRectangle(corner_radius=0.1, width=5.6, height=4.2, fill_color="#F2F2F2",
                                fill_opacity=1, stroke_width=0).move_to(UP * 3.6)
        dau_bao = Rectangle(width=5.6, height=0.8, fill_color="#D8D8D8", fill_opacity=1,
                            stroke_width=0).align_to(giay, UP)
        ten_bao = chu("TẠP CHÍ · 9/1990", co=32, mau=NEN, dam=True).move_to(dau_bao)
        dong_ke = VGroup(*[Rectangle(width=w, height=0.13, fill_color="#B9BECB", fill_opacity=1,
                                     stroke_width=0) for w in (4.6, 4.2, 4.6, 3.4)])
        dong_ke.arrange(DOWN, buff=0.28, aligned_edge=LEFT).move_to(giay).shift(DOWN * 0.75 + LEFT * 0.2)
        cau_hoi = chu("Đổi hay giữ?", co=40, mau=NEN, dam=True).next_to(dau_bao, DOWN, buff=0.3)
        bao = VGroup(giay, dau_bao, ten_bao, cau_hoi, dong_ke)
        self.play(FadeIn(bao, scale=0.85), run_time=0.9)
        self.den(33.5)
        dap = self.dong("Đáp án: nên ĐỔI — thắng 2/3", -1.4, co=42, mau=VANG, dam=True)
        self.play(FadeIn(dap, shift=UP * 0.2), run_time=0.7)

        # Mưa thư phản đối
        self.den(38.0)
        rng = np.random.default_rng(7)
        thu = VGroup()
        for _ in range(48):
            vo = Rectangle(width=0.72, height=0.46, fill_color=TRANG, fill_opacity=1,
                           stroke_color=XAM, stroke_width=1.5)
            v = VMobject(stroke_color=XAM, stroke_width=1.5).set_points_as_corners(
                [vo.get_corner(UL), vo.get_center() + DOWN * 0.04, vo.get_corner(UR)])
            mot = VGroup(vo, v).rotate(rng.uniform(-0.5, 0.5))
            mot.move_to([rng.uniform(-3.6, 3.6), rng.uniform(1.4, 6.0), 0])
            thu.add(mot)
        self.am("sot")
        self.play(LaggedStart(*[FadeIn(m, shift=DOWN * 0.6) for m in thu], lag_ratio=0.06),
                  run_time=3.0)
        self.den(41.0)
        n1 = self.dong("≈ 10 000 thư phản đối", -2.6, co=46, dam=True)
        self.am("pop")
        self.play(FadeIn(n1, shift=UP * 0.2), run_time=0.6)
        self.den(43.5)
        n2 = self.dong("gần 1 000 thư của tiến sĩ", -3.5, co=40, mau=XANH)
        self.play(FadeIn(n2, shift=UP * 0.2), run_time=0.6)

        # Erdős và máy tính
        self.den(47.0)
        self.don()
        ten = self.dong("Paul Erdős", 5.0, co=60, dam=True)
        mo_ta = chu("một trong những nhà toán học\ncông bố nhiều nhất lịch sử", co=34, mau=XAM).move_to(UP * 3.7)
        self.play(FadeIn(ten, shift=UP * 0.2), FadeIn(mo_ta), run_time=0.8)
        self.den(49.8)
        nhan_mp = self.dong("máy tính mô phỏng: ĐỔI cửa thắng", 2.4, co=34)
        khung = RoundedRectangle(corner_radius=0.1, width=6.4, height=0.6, stroke_color=TRANG,
                                 stroke_width=2).move_to(UP * 1.4)
        thanh = Rectangle(width=6.4 * 2 / 3, height=0.6, fill_color=VANG, fill_opacity=0.9,
                          stroke_width=0).align_to(khung, LEFT).move_to(khung, coor_mask=[0, 1, 0])
        ty_le = chu("≈ 2/3", co=40, mau=VANG, dam=True).next_to(khung, DOWN, buff=0.3)
        self.play(FadeIn(nhan_mp), Create(khung), run_time=0.6)
        self.play(GrowFromEdge(thanh, LEFT), run_time=1.4)
        self.am("ding")
        self.play(FadeIn(ty_le), run_time=0.4)
        tin = self.dong("…ông mới chịu tin.", -1.4, co=42)
        self.play(FadeIn(tin, shift=UP * 0.2), run_time=0.6)

        self.den(54.5)
        self.don()
        hoi = self.dong("50–50 sai ở đâu?", 3.6, co=64, dam=True)
        self.play(FadeIn(hoi, scale=1.2), run_time=0.7)
        self.den(57.0)
        ten_bai = VGroup(self.dong("XÁC SUẤT", 1.6, co=74, mau=VANG, dam=True),
                         self.dong("CÓ ĐIỀU KIỆN", 0.5, co=74, mau=VANG, dam=True))
        self.am("ding")
        self.play(FadeIn(ten_bai, shift=UP * 0.3), run_time=0.8)
        self.den(CHUONG[2])

    # ================= 2. Xúc xắc (60–92) =================
    def chuong_2(self):
        self.don(giu=())
        mat = VGroup(*[mat_xuc_xac(i) for i in range(1, 7)]).arrange(RIGHT, buff=0.18).move_to(UP * 3.6)
        self.play(self.tieu_de("2/8 · Thông tin làm thế giới co lại"),
                  LaggedStart(*[FadeIn(m, shift=DOWN * 0.3) for m in mat], lag_ratio=0.15),
                  run_time=1.4)
        self.den(62.5)
        phan6 = MathTex(r"\frac{1}{6}", font_size=56, color=VANG).next_to(mat[5], DOWN, buff=0.3)
        self.play(mat[5][0].animate.set_stroke(VANG, 6), FadeIn(phan6), run_time=0.7)
        cau = VGroup(chu("xác suất ra 6:", co=40), MathTex(r"\frac{1}{6}", font_size=64)).arrange(RIGHT, buff=0.25)
        cau.move_to(UP * 1.0)
        self.play(FadeIn(cau), run_time=0.5)

        self.den(68.6)
        nho = the_chu("Biết thêm: kết quả là số CHẴN", XANH, co=36).move_to(UP * -1.0)
        self.play(FadeIn(nho, shift=UP * 0.2), FadeOut(cau), run_time=0.7)

        self.den(71.0)
        le = VGroup(mat[0], mat[2], mat[4])
        self.am("bup")
        self.play(le.animate.shift(DOWN * 0.8).set_opacity(0), FadeOut(phan6), run_time=1.0)
        self.remove(le)
        chan = VGroup(mat[1], mat[3], mat[5])
        self.den(72.8)
        self.play(chan.animate.arrange(RIGHT, buff=0.45).scale(1.65).move_to(UP * 3.6), run_time=1.2)
        self.den(75.0)
        ba = VGroup(*[MathTex(r"\frac{1}{3}", font_size=54, color=XANH).next_to(m, DOWN, buff=0.3)
                      for m in chan])
        self.play(LaggedStart(*[FadeIn(b) for b in ba], lag_ratio=0.3), run_time=1.0)
        self.den(78.0)
        self.am("ding")
        self.play(ba[2].animate.set_color(VANG).scale(1.4), Indicate(mat[5], color=VANG), run_time=1.0)

        self.den(82.0)
        x1 = self.dong("Xúc xắc không đổi.", -2.4, co=44)
        self.play(FadeIn(x1, shift=UP * 0.2), run_time=0.6)
        self.den(84.0)
        x2 = self.dong("Hiểu biết của bạn đổi.", -3.3, co=44, mau=VANG, dam=True)
        self.play(FadeIn(x2, shift=UP * 0.2), run_time=0.6)
        self.den(87.0)
        tom = VGroup(chu("thông tin mới", co=38), chu("→ thế giới co lại", co=38, mau=XANH),
                     chu("→ đo lại trong thế giới mới", co=38, mau=VANG)).arrange(DOWN, buff=0.25)
        tom.move_to(UP * -2.9)
        self.play(FadeOut(VGroup(x1, x2, nho)), run_time=0.5)
        self.play(LaggedStart(*[FadeIn(t, shift=UP * 0.2) for t in tom], lag_ratio=0.5), run_time=1.6)
        self.den(CHUONG[3])

    # ================= 3. Công thức = chia diện tích (92–114) =================
    def chuong_3(self):
        self.don()
        U = hcn(-3.5, 1.0, 3.5, 5.6, stroke_color=TRANG, stroke_width=3)
        nhan_U = chu("mọi khả năng · diện tích 1", co=30, mau=XAM).next_to(U, UP, buff=0.2)
        A = hcn(-2.9, 1.5, 0.9, 5.1, stroke_color=TRANG, stroke_width=4)
        nhan_A = chu("A", co=50, dam=True).move_to([-2.1, 4.5, 0])
        B = hcn(-0.7, 1.3, 3.1, 4.5, fill_color=XANH, fill_opacity=0.35, stroke_color=XANH, stroke_width=4)
        nhan_B = chu("B", co=50, mau=XANH, dam=True).move_to([2.2, 2.0, 0])
        AB = hcn(-0.7, 1.5, 0.9, 4.5, fill_color=VANG, fill_opacity=0.75, stroke_width=0)
        self.play(self.tieu_de("3/8 · Công thức"), Create(U), FadeIn(nhan_U), run_time=0.9)
        self.den(93.6)
        self.play(Create(A), FadeIn(nhan_A), run_time=0.7)
        self.den(94.5)
        self.play(FadeIn(B), FadeIn(nhan_B), run_time=0.7)
        self.den(95.6)
        self.play(FadeIn(AB), run_time=0.6)
        ct = MathTex(r"P(A \mid B)", "=", r"\dfrac{P(A \cap B)}{P(B)}", font_size=66).move_to(UP * -1.1)
        self.den(96.8)
        self.play(Write(ct), run_time=1.4)

        self.den(104.0)
        v1 = self.dong("lấy B làm vũ trụ mới", -3.1, co=42, mau=XANH, dam=True)
        self.play(FadeIn(v1, shift=UP * 0.2), run_time=0.6)
        nhom_B = VGroup(B, AB, nhan_B)
        k = min(7.0 / B.width, 4.6 / B.height)
        self.am("vut")
        self.play(FadeOut(VGroup(U, nhan_U, A, nhan_A)),
                  nhom_B.animate.scale(k).move_to(UP * 3.3), run_time=1.6)
        nhan_AB = VGroup(chu("A", co=40, mau=NEN, dam=True), chu("trong B", co=40, mau=NEN, dam=True)).arrange(DOWN, buff=0.1)
        nhan_AB.scale_to_fit_width(min(nhan_AB.width, AB.width - 0.3)).move_to(AB).set_z_index(1)
        self.play(FadeIn(nhan_AB), run_time=0.5)

        self.den(106.8)
        v2 = self.dong("A chiếm bao nhiêu phần?", -3.1, co=42)
        self.play(FadeTransform(v1, v2), run_time=0.6)
        self.den(108.5)
        v3 = self.dong("Công thức = phép chia diện tích", -4.1, co=42, mau=VANG, dam=True)
        self.am("ding")
        self.play(FadeIn(v3, shift=UP * 0.2), Circumscribe(ct, color=VANG), run_time=1.2)
        self.den(CHUONG[4])

    # ================= 4. Hai đứa con (114–156) =================
    def chuong_4(self):
        self.don()
        hai = VGroup(be("?", 0.6), be("?", 0.45)).arrange(RIGHT, buff=0.4).move_to(UP * 3.8)
        for b in hai:
            b[0].set_fill(XAM)
        nhan = self.dong("Một gia đình có 2 con", 2.3, co=40)
        self.play(self.tieu_de("4/8 · Hai đứa con"), FadeIn(hai, scale=0.8), FadeIn(nhan), run_time=0.9)
        self.den(118.0)
        dk1 = the_chu("Biết: có ít nhất một bé GÁI", XANH, co=36).move_to(UP * -0.9)
        self.play(FadeIn(dk1, shift=UP * 0.2), run_time=0.6)
        self.den(122.5)
        hoi = VGroup(chu("cả hai đều là gái?", co=42),
                     chu("1/2 ?", co=42, mau=XAM)).arrange(RIGHT, buff=0.4).move_to(UP * -2.2)
        self.play(FadeIn(hoi), run_time=0.6)

        # Bốn ô đều nhau
        self.den(125.0)
        o = VGroup(o_hai_con("G", "G"), o_hai_con("G", "T"), o_hai_con("T", "G"), o_hai_con("T", "T"))
        o.arrange_in_grid(rows=2, cols=2, buff=0.25).move_to(UP * 3.0)
        dau = VGroup(chu("lớn", co=28, mau=XAM).move_to(o[0][1].get_center() + UP * 1.6),
                     chu("bé", co=28, mau=XAM).move_to(o[0][2].get_center() + UP * 1.6))
        self.play(FadeOut(VGroup(hai, nhan)), run_time=0.4)
        self.play(LaggedStart(*[FadeIn(x, scale=0.9) for x in o], lag_ratio=0.35), FadeIn(dau), run_time=2.4)
        self.play(LaggedStart(*[Indicate(x.o, color=TRANG, scale_factor=1.04) for x in o], lag_ratio=0.3),
                  run_time=1.6)

        self.den(130.5)
        gach = Cross(o[3], stroke_color=XAM, stroke_width=6)
        self.am("bup")
        self.play(o[3].animate.set_opacity(0.2), Create(gach), run_time=0.8)
        self.den(133.0)
        ba = MathTex(r"\frac{1}{3}", font_size=72, color=VANG)
        self.play(o[0].o.animate.set_stroke(VANG, 7),
                  *[x.phan.animate.set_opacity(0) for x in o[:3]], run_time=0.7)
        ba.move_to(o[0].phan)
        dap1 = VGroup(chu("cả hai gái:", co=42), MathTex(r"\frac{1}{3}", font_size=70, color=VANG))
        dap1.arrange(RIGHT, buff=0.3).move_to(UP * -2.2)
        self.am("ding")
        self.play(FadeTransform(hoi, dap1), run_time=0.7)
        self.den(135.5)
        khong = self.dong("không phải 1/2", -3.5, co=36, mau=XAM)
        self.play(FadeIn(khong), run_time=0.5)

        # Cách biết thứ hai
        self.den(138.0)
        dk2 = the_chu("Biết: đứa LỚN là gái", VANG, co=36).move_to(UP * -0.9)
        self.play(FadeOut(gach), o[3].animate.set_opacity(1), FadeOut(VGroup(dap1, khong)),
                  FadeTransform(dk1, dk2), o[0].o.animate.set_stroke(TRANG, 2.5), run_time=0.8)
        self.den(140.0)
        g1 = Cross(o[2], stroke_color=XAM, stroke_width=6)
        g2 = Cross(o[3], stroke_color=XAM, stroke_width=6)
        self.am("bup")
        self.play(o[2].animate.set_opacity(0.2), o[3].animate.set_opacity(0.2), Create(g1), Create(g2),
                  run_time=0.8)
        self.den(142.5)
        self.play(o[0].o.animate.set_stroke(VANG, 7), run_time=0.5)
        dap2 = VGroup(chu("cả hai gái:", co=42), MathTex(r"\frac{1}{2}", font_size=70, color=VANG))
        dap2.arrange(RIGHT, buff=0.3).move_to(UP * -2.2)
        self.am("ding")
        self.play(FadeIn(dap2), run_time=0.6)

        # So sánh
        self.den(145.5)
        bang = VGroup(
            VGroup(chu("ít nhất một gái", co=38), chu("→", co=38), MathTex(r"\frac13", font_size=60, color=VANG)),
            VGroup(chu("đứa lớn là gái", co=38), chu("→", co=38), MathTex(r"\frac12", font_size=60, color=VANG)),
        )
        for d in bang:
            d.arrange(RIGHT, buff=0.3)
        bang.arrange(DOWN, buff=0.35, aligned_edge=LEFT).move_to(UP * -2.3)
        self.play(FadeOut(VGroup(dap2, dk2)), run_time=0.4)
        self.play(FadeIn(bang[0], shift=UP * 0.2), run_time=0.5)
        self.play(FadeIn(bang[1], shift=UP * 0.2), run_time=0.5)
        self.den(149.0)
        y = self.dong("cùng “có con gái” — khác cách biết", -4.2, co=38, mau=VANG, dam=True)
        self.play(FadeIn(y, shift=UP * 0.2), run_time=0.6)
        self.den(152.5)
        khoa = self.dong("→ chìa khóa của Monty Hall", -4.2, co=40, mau=VANG, dam=True)
        self.play(FadeTransform(y, khoa), run_time=0.6)
        self.den(CHUONG[5])

    # ---------- mô hình diện tích của Monty Hall ----------
    def mo_hinh(self, tam, rong, cao, co=30):
        x0, x1 = tam[0] - rong / 2, tam[0] + rong / 2
        y0, y1 = tam[1] - cao / 2, tam[1] + cao / 2
        w = rong / 3
        cot = VGroup(*[hcn(x0 + i * w, y0, x0 + (i + 1) * w, y1, fill_color=O_TOI, fill_opacity=1,
                           stroke_color=TRANG, stroke_width=2) for i in range(3)])
        dau = VGroup(*[chu(f"xe ở {i + 1}", co=co, mau=TRANG).next_to(cot[i], UP, buff=0.15) for i in range(3)])
        return cot, dau, (x0, y0, x1, y1, w)

    # ================= 5. Monty Hall bằng diện tích (156–214) =================
    def chuong_5(self):
        self.don()
        r1 = self.dong("Người dẫn luôn mở 1 cửa DÊ", 4.0, co=42)
        r2 = self.dong("mà bạn chưa chọn.", 3.2, co=42)
        r3 = self.dong("Có 2 cửa dê → chọn ngẫu nhiên.", 2.0, co=40, mau=XANH)
        self.play(self.tieu_de("5/8 · Monty Hall bằng diện tích"), FadeIn(VGroup(r1, r2)), run_time=0.8)
        self.den(160.0)
        self.play(FadeIn(r3, shift=UP * 0.2), run_time=0.6)

        self.den(163.0)
        cot, dau, (x0, y0, x1, y1, w) = self.mo_hinh((0, 3.0), 7.2, 5.4, co=32)
        ba = VGroup(*[MathTex(r"\frac13", font_size=60).move_to(c) for c in cot])
        self.play(FadeOut(VGroup(r1, r2, r3)), run_time=0.4)
        self.play(LaggedStart(*[FadeIn(VGroup(c, d)) for c, d in zip(cot, dau)], lag_ratio=0.3), run_time=1.4)
        self.play(FadeIn(ba), run_time=0.6)

        self.den(169.0)
        chon = self.dong("Bạn chọn cửa 1", -0.7, co=42, mau=VANG, dam=True)
        self.play(FadeIn(chon), dau[0].animate.set_color(VANG), run_time=0.6)
        self.den(171.5)
        hoi = self.dong("Người dẫn sẽ mở cửa nào?", -1.7, co=40)
        self.play(FadeIn(hoi), run_time=0.5)

        ym = (y0 + y1) / 2
        # xe ở 1: tự do -> chia đôi
        self.den(174.0)
        p1a = manh(x0, ym, x0 + w, y1, XAM, "mở 2", co=32, do_mo=0.4)
        p1b = manh(x0, y0, x0 + w, ym, XANH, "mở 3", co=32)
        s1a = MathTex(r"\frac16", font_size=46).next_to(p1a.t, DOWN, buff=0.2)
        s1b = MathTex(r"\frac16", font_size=46).next_to(p1b.t, DOWN, buff=0.2)
        lydo = self.dong("xe ở 1 → tự do → chia đôi", -2.9, co=40, mau=XANH)
        self.play(FadeOut(ba[0]), FadeOut(cot[0]), FadeIn(p1a), FadeIn(p1b), FadeIn(lydo), run_time=1.0)
        self.play(FadeIn(s1a), FadeIn(s1b), run_time=0.5)

        self.den(181.0)
        p2 = manh(x0 + w, y0, x0 + 2 * w, y1, XANH, "mở 3", co=32)
        b2 = chu("bắt buộc", co=26, mau=TRANG).next_to(p2.t, DOWN, buff=0.15)
        lydo2 = self.dong("xe ở 2 → BẮT BUỘC mở 3", -2.9, co=40, mau=XANH)
        self.play(FadeOut(cot[1]), FadeIn(p2), FadeOut(ba[1]), FadeIn(b2), FadeTransform(lydo, lydo2),
                  run_time=0.9)
        self.den(185.0)
        p3 = manh(x0 + 2 * w, y0, x1, y1, XAM, "mở 2", co=32, do_mo=0.4)
        b3 = chu("bắt buộc", co=26, mau=TRANG).next_to(p3.t, DOWN, buff=0.15)
        lydo3 = self.dong("xe ở 3 → BẮT BUỘC mở 2", -2.9, co=40, mau=TRANG)
        self.play(FadeOut(cot[2]), FadeIn(p3), FadeOut(ba[2]), FadeIn(b3), FadeTransform(lydo2, lydo3),
                  run_time=0.9)

        # Quan sát: mở cửa 3
        self.den(189.0)
        thay = the_chu("Ta thấy: người dẫn mở cửa 3", VANG, co=36).move_to(UP * -0.7)
        self.play(FadeOut(VGroup(chon, hoi, lydo3)), FadeIn(thay, shift=UP * 0.2), run_time=0.7)
        self.den(190.8)
        self.am("bup")
        self.play(lam_mo(p1a), lam_mo(p3), s1a.animate.set_opacity(0.15), b3.animate.set_opacity(0.15),
                  run_time=1.0)
        self.den(193.0)
        s2 = MathTex(r"\frac26", font_size=46, color=VANG).next_to(p2.t, DOWN, buff=0.2)
        self.play(s1b.animate.set_color(VANG).scale(1.2), FadeTransform(b2, s2),
                  Indicate(p1b.r, color=VANG, scale_factor=1.02),
                  Indicate(p2.r, color=VANG, scale_factor=1.02), run_time=1.2)
        giu_lai = VGroup(chu("giữ lại:", co=40), MathTex(r"\frac16", font_size=60, color=VANG),
                         chu("và", co=40), MathTex(r"\frac26", font_size=60, color=VANG)).arrange(RIGHT, buff=0.3)
        giu_lai.move_to(UP * -2.0)
        self.play(FadeIn(giu_lai, shift=UP * 0.2), run_time=0.6)

        # Chia lại cho đủ 1
        self.den(201.5)
        thanh_y = -2.3
        a = hcn(-3.6, thanh_y - 0.6, -1.2, thanh_y + 0.6, fill_color=XANH, fill_opacity=0.55,
                stroke_color=TRANG, stroke_width=2)
        b = hcn(-1.2, thanh_y - 0.6, 3.6, thanh_y + 0.6, fill_color=VANG, fill_opacity=0.8,
                stroke_color=TRANG, stroke_width=2)
        self.play(FadeOut(giu_lai), run_time=0.4)
        self.am("vut")
        self.play(ReplacementTransform(p1b.r.copy(), a), ReplacementTransform(p2.r.copy(), b), run_time=1.4)
        na = chu("giữ: 1/3", co=34, dam=True).move_to(a)
        nb = chu("đổi: 2/3", co=40, mau=NEN, dam=True).move_to(b)
        self.play(FadeIn(na), FadeIn(nb), run_time=0.5)
        ct = MathTex(r"\dfrac{1/6}{1/6+2/6}", "=", r"\dfrac13", font_size=58).move_to(UP * -4.1)
        self.play(Write(ct), run_time=1.2)

        self.den(209.5)
        ket = self.dong("→ ĐỔI CỬA", -0.7, co=72, mau=VANG, dam=True)
        self.am("ding")
        self.play(FadeOut(thay), FadeIn(ket, scale=1.3), run_time=0.7)
        self.den(CHUONG[6])

    # ================= 6. Một trăm cánh cửa (214–236) =================
    def chuong_6(self):
        self.don()
        luoi = VGroup(*[Rectangle(width=0.5, height=0.6, fill_color=CANH_CUA, fill_opacity=1,
                                  stroke_color=TRANG, stroke_width=1.2) for _ in range(100)])
        luoi.arrange_in_grid(rows=10, cols=10, buff=(0.2, 0.08)).move_to(UP * 3.3)
        CHON, CON = 23, 76
        self.play(self.tieu_de("6/8 · Một trăm cánh cửa"),
                  LaggedStart(*[FadeIn(c) for c in luoi], lag_ratio=0.01), run_time=1.4)
        self.den(218.0)
        vien = SurroundingRectangle(luoi[CHON], color=VANG, buff=0.05, stroke_width=5)
        n1 = VGroup(chu("cửa bạn chọn:", co=40), MathTex(r"\frac{1}{100}", font_size=60, color=VANG))
        n1.arrange(RIGHT, buff=0.3).move_to(UP * -1.6)
        self.play(Create(vien), luoi[CHON].animate.set_fill(VANG, 0.9), FadeIn(n1), run_time=0.8)

        self.den(221.3)
        n2 = self.dong("Người dẫn mở 98 cửa DÊ", -2.9, co=40)
        self.play(FadeIn(n2), run_time=0.5)
        mo = [i for i in range(100) if i not in (CHON, CON)]
        self.am("lach_cach")
        self.play(LaggedStart(*[luoi[i].animate.set_fill(NEN, 1).set_stroke(XAM, 1) for i in mo],
                              lag_ratio=0.04), run_time=5.0)
        self.den(227.0)
        vien2 = SurroundingRectangle(luoi[CON], color=TRANG, buff=0.05, stroke_width=5)
        n3 = VGroup(chu("cửa còn lại:", co=40), MathTex(r"\frac{99}{100}", font_size=64, color=VANG))
        n3.arrange(RIGHT, buff=0.3).move_to(UP * -4.1)
        self.am("ding")
        self.play(Create(vien2), Flash(luoi[CON], color=VANG, line_length=0.3),
                  FadeIn(n3, shift=UP * 0.2), run_time=1.0)
        self.den(230.5)
        hoi = self.dong("Còn muốn giữ cửa cũ?", -1.6, co=46, mau=VANG, dam=True)
        self.play(FadeOut(n1), FadeOut(n2), run_time=0.4)
        self.play(FadeIn(hoi, scale=1.2), run_time=0.6)
        self.den(CHUONG[7])

    # ================= 7. Người dẫn không biết (236–278) =================
    def chuong_7(self):
        self.don()
        cua = hang_cua(y=3.8, ti_le=0.85)
        vien = SurroundingRectangle(cua[0].khung, color=VANG, buff=0.07, stroke_width=6)
        self.play(self.tieu_de("7/8 · Nếu người dẫn KHÔNG BIẾT?"), FadeIn(cua), Create(vien), run_time=0.9)
        self.den(239.5)
        l1 = self.dong("Người dẫn KHÔNG BIẾT xe ở đâu", 0.4, co=40, mau=VANG, dam=True)
        self.play(FadeIn(l1, shift=UP * 0.2), run_time=0.6)
        self.den(242.0)
        l2 = self.dong("mở bừa cửa 3… tình cờ ra DÊ", -0.6, co=40)
        self.am("cach", 0.2)
        self.play(FadeIn(l2), mo_cua(cua[2]), run_time=0.9)
        self.den(245.0)
        l3 = self.dong("Trên màn hình: giống hệt.", -1.8, co=40, mau=XANH)
        self.play(FadeIn(l3), run_time=0.5)

        # Hai mô hình chồng nhau
        self.den(247.0)
        self.don(run_time=0.5)
        R, H = 7.0, 2.4
        cot_t, dau_t, (x0, y0, x1, y1, w) = self.mo_hinh((0, 4.0), R, H, co=24)
        ym = (y0 + y1) / 2
        nhan_t = chu("Người dẫn BIẾT", co=34, mau=XANH, dam=True).move_to(UP * 6.25)
        T = VGroup(
            manh(x0, ym, x0 + w, y1, XAM, "mở 2", co=24, do_mo=0.4),
            manh(x0, y0, x0 + w, ym, XANH, "mở 3", co=24),
            manh(x0 + w, y0, x0 + 2 * w, y1, XANH, "mở 3", co=26),
            manh(x0 + 2 * w, y0, x1, y1, XAM, "mở 2", co=26, do_mo=0.4),
        )
        dy = -3.75
        nhan_d = chu("Người dẫn KHÔNG BIẾT", co=34, mau=VANG, dam=True).move_to(UP * 1.85)
        D = VGroup(
            manh(x0, ym + dy, x0 + w, y1 + dy, XAM, "mở 2", co=24, do_mo=0.4),
            manh(x0, y0 + dy, x0 + w, ym + dy, XANH, "mở 3", co=24),
            manh(x0 + w, y0 + dy, x0 + 2 * w, y1 + dy, XANH, "mở 3", co=26),
            manh(x0 + 2 * w, y0 + dy, x1, y1 + dy, XAM, "mở 2", co=26, do_mo=0.4),
        )
        self.play(FadeIn(VGroup(nhan_t, dau_t, T)), run_time=0.8)
        self.play(FadeIn(VGroup(nhan_d, D)), run_time=0.8)

        self.den(249.5)
        d2a = manh(x0 + w, ym + dy, x0 + 2 * w, y1 + dy, DO, "mở 2: lộ XE", co=22)
        d2b = manh(x0 + w, y0 + dy, x0 + 2 * w, ym + dy, XANH, "mở 3", co=24)
        d3a = manh(x0 + 2 * w, ym + dy, x1, y1 + dy, XAM, "mở 2", co=24, do_mo=0.4)
        d3b = manh(x0 + 2 * w, y0 + dy, x1, ym + dy, DO, "mở 3: lộ XE", co=22)
        ghi = self.dong("không bắt buộc nữa: có thể mở trúng XE", -1.6, co=34, mau=DO)
        self.play(FadeOut(D[2]), FadeOut(D[3]), FadeIn(VGroup(d2a, d2b, d3a, d3b)), FadeIn(ghi), run_time=1.0)

        self.den(254.0)
        thay = the_chu("Thấy: mở cửa 3, ra DÊ", VANG, co=34).move_to(UP * -1.6)
        self.play(FadeTransform(ghi, thay), run_time=0.6)
        self.den(255.5)
        self.am("bup")
        self.play(lam_mo(T[0]), lam_mo(T[3]), lam_mo(D[0]), lam_mo(d2a), lam_mo(d3a), lam_mo(d3b),
                  run_time=1.1)
        self.den(258.0)
        k1 = VGroup(chu("Biết:", co=38, mau=XANH, dam=True), chu("giữ 1/3 · đổi 2/3", co=38))
        k2 = VGroup(chu("Không biết:", co=38, mau=VANG, dam=True), chu("giữ 1/2 · đổi 1/2", co=38))
        for k in (k1, k2):
            k.arrange(RIGHT, buff=0.3)
        VGroup(k1, k2).arrange(DOWN, buff=0.35, aligned_edge=LEFT).move_to(UP * -3.0)
        self.am("pop")
        self.play(FadeIn(k1, shift=UP * 0.2), Indicate(T[1].r, color=VANG), Indicate(T[2].r, color=VANG),
                  run_time=1.0)
        self.den(260.5)
        self.am("pop")
        self.play(FadeIn(k2, shift=UP * 0.2), Indicate(D[1].r, color=VANG), Indicate(d2b.r, color=VANG),
                  run_time=1.0)
        self.den(264.0)
        hai = self.dong("Cùng một hình ảnh, hai đáp số.", -4.5, co=38, mau=VANG, dam=True)
        self.play(FadeIn(hai, shift=UP * 0.2), run_time=0.6)

        self.den(270.0)
        self.don(run_time=0.7)
        q1 = self.dong("Xác suất không nằm", 3.6, co=54, dam=True)
        q2 = self.dong("trong cánh cửa.", 2.7, co=54, dam=True)
        self.play(FadeIn(VGroup(q1, q2), shift=UP * 0.2), run_time=0.8)
        self.den(272.8)
        q3 = self.dong("Nó nằm trong", 1.0, co=54, mau=VANG, dam=True)
        q4 = self.dong("thông tin của bạn.", 0.1, co=54, mau=VANG, dam=True)
        self.am("ding")
        self.play(FadeIn(VGroup(q3, q4), shift=UP * 0.2), run_time=0.8)
        self.den(CHUONG[8])

    # ================= 8. Chốt ý (278–314) =================
    def chuong_8(self):
        self.don()
        y = [
            chu("1. Thông tin mới\n    làm thế giới co lại.", co=50),
            chu("2. Không chỉ co lại:\n    còn đổi trọng số.", co=50),
            chu("3. Luôn hỏi: thông tin\n    đến từ đâu?", co=50, mau=VANG, dam=True),
        ]
        VGroup(*y).arrange(DOWN, buff=0.8, aligned_edge=LEFT).move_to(UP * 2.8)
        self.play(self.tieu_de("8/8 · Tóm lại"), FadeIn(y[0], shift=UP * 0.2), run_time=0.7)
        self.den(282.5)
        self.am("pop")
        self.play(FadeIn(y[1], shift=UP * 0.2), run_time=0.6)
        self.den(287.5)
        self.am("pop")
        self.play(FadeIn(y[2], shift=UP * 0.2), run_time=0.6)

        self.den(293.0)
        self.don()
        the_ = RoundedRectangle(corner_radius=0.2, width=8.2, height=5.4, stroke_color=XANH,
                                stroke_width=3).move_to(UP * 3.4)
        dau = chu("Câu hỏi cho video sau", co=30, mau=XANH).next_to(the_, UP, buff=0.2)
        b = [
            chu("Bệnh hiếm: 1/1000 người mắc.", co=44),
            chu("Xét nghiệm đúng 99%.", co=44),
            chu("Bạn dương tính.", co=44),
            chu("Khả năng thật sự mắc bệnh?", co=44, mau=VANG, dam=True),
        ]
        VGroup(*b).arrange(DOWN, buff=0.45).move_to(the_)
        self.play(self.tieu_de("Câu hỏi tiếp theo"), Create(the_), FadeIn(dau), run_time=0.7)
        for vat, t in zip(b, (295.3, 298.2, 302.9, 304.0)):
            self.den(t)
            self.am("pop")
            self.play(FadeIn(vat, shift=UP * 0.2), run_time=0.6)
        hoi = chu("?", co=150, mau=VANG, dam=True).move_to(UP * -0.6)
        self.am("cao_trao", -1.3)
        self.play(FadeIn(hoi, scale=1.5), run_time=0.6)
        self.play(Indicate(hoi, color=VANG, scale_factor=1.2), run_time=1.0)

        self.den(307.0)
        sau = self.dong("Video sau mình giải thích.", -2.3, co=36, mau=XAM)
        self.play(FadeIn(sau), run_time=0.6)
        self.den(308.8)
        cta = self.dong("Lúc đầu bạn chọn ĐỔI hay GIỮ?", -3.4, co=42, mau=VANG, dam=True)
        cta2 = self.dong("Bình luận nhé!", -4.3, co=36)
        self.am("pop")
        self.play(FadeIn(cta, shift=UP * 0.2), run_time=0.6)
        self.den(312.7)
        self.play(FadeIn(cta2), run_time=0.5)
        self.den(CHUONG[9])
