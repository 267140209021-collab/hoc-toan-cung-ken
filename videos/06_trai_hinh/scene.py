"""Video 6: Trải phẳng hình trụ, hình nón và vì sao mặt cầu là 4πr²."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
from ken_video import *     # noqa: E402,F403


# ------------------------------------------------------------ hình trụ trải ra
R_TRU, H_TRU = 0.95, 2.6
TAM_TRU = np.array([0, 1.2, 0])   # điểm giữa đáy (mặt trước)
NGHIENG = 0.30                    # độ dẹt khi nhìn từ trên xuống


def diem_tru(s, z, t):
    """Điểm trên mặt trụ ở độ dài cung s (s = 0 là mặt trước), độ cao z, khi đã trải t (0..1)."""
    k = (1 - t) / R_TRU
    if k < 1e-4:
        x, y = s, 0.0
    else:
        x, y = np.sin(k * s) / k, (1 - np.cos(k * s)) / k
    return TAM_TRU + np.array([x, z + y * NGHIENG, 0]), y


def ve_tru(t, nhan_vang=0.0):
    n = 44
    ds = np.linspace(-PI * R_TRU, PI * R_TRU, n + 1)
    dai = []
    for a, b in zip(ds[:-1], ds[1:]):
        p1, y1 = diem_tru(a, 0, t)
        p2, y2 = diem_tru(b, 0, t)
        p3, _ = diem_tru(b, H_TRU, t)
        p4, _ = diem_tru(a, H_TRU, t)
        sau = (y1 + y2) / 2
        do = 0.75 - 0.45 * min(1, sau / (2 * R_TRU + 1e-9)) if t < 1 else 0.75
        dai.append((sau, Polygon(p1, p2, p3, p4, stroke_width=0, fill_color=XANH, fill_opacity=do)))
    dai.sort(key=lambda u: -u[0])
    g = VGroup(*[m for _, m in dai])
    bien_duoi = VMobject(color=TRANG, stroke_width=3).set_points_as_corners(
        [diem_tru(s, 0, t)[0] for s in ds])
    bien_tren = VMobject(color=TRANG, stroke_width=3).set_points_as_corners(
        [diem_tru(s, H_TRU, t)[0] for s in ds])
    cat1 = Line(diem_tru(-PI * R_TRU, 0, t)[0], diem_tru(-PI * R_TRU, H_TRU, t)[0], color=DO, stroke_width=5)
    cat2 = Line(diem_tru(PI * R_TRU, 0, t)[0], diem_tru(PI * R_TRU, H_TRU, t)[0], color=DO, stroke_width=5)
    g.add(bien_duoi, bien_tren, cat1, cat2)
    if t < 0.02:   # nắp trên
        g.add(Ellipse(width=2 * R_TRU, height=2 * R_TRU * NGHIENG, color=TRANG, stroke_width=3,
                      fill_color=XANH, fill_opacity=0.35)
              .move_to(TAM_TRU + UP * (H_TRU + R_TRU * NGHIENG)))
    return g


# ------------------------------------------------------------ hình nón và hình quạt
L_NON = 2.1                       # đường sinh của hình nón vẽ ở trên
DINH_NON = np.array([0, 5.4, 0])
L_QUAT = 2.5
TAM_QUAT = np.array([0, 0.3, 0])


def ve_non(q, mau_vanh=TRANG):
    r = q * L_NON
    h = np.sqrt(max(L_NON ** 2 - r ** 2, 0.01))
    day = DINH_NON + DOWN * h
    e = Ellipse(width=2 * r, height=2 * r * 0.3, color=mau_vanh, stroke_width=4).move_to(day)
    than = Polygon(DINH_NON, day + LEFT * r, day + RIGHT * r, stroke_width=0,
                   fill_color=XANH, fill_opacity=0.45)
    canh = VGroup(Line(DINH_NON, day + LEFT * r, color=TRANG, stroke_width=3),
                  Line(DINH_NON, day + RIGHT * r, color=TRANG, stroke_width=3))
    return VGroup(than, e, canh)


def ve_quat(q, mau_cung=TRANG):
    goc = TAU * q
    bat_dau = -PI / 2 - goc / 2
    quat = Sector(radius=L_QUAT, angle=goc, start_angle=bat_dau, arc_center=TAM_QUAT,
                  fill_color=XANH, fill_opacity=0.45, stroke_width=0)
    cung_ = Arc(radius=L_QUAT, angle=goc, start_angle=bat_dau, arc_center=TAM_QUAT,
                color=mau_cung, stroke_width=5)
    b1 = Line(TAM_QUAT, TAM_QUAT + L_QUAT * np.array([np.cos(bat_dau), np.sin(bat_dau), 0]),
              color=TRANG, stroke_width=3)
    b2 = Line(TAM_QUAT, TAM_QUAT + L_QUAT * np.array([np.cos(bat_dau + goc), np.sin(bat_dau + goc), 0]),
              color=TRANG, stroke_width=3)
    return VGroup(quat, cung_, b1, b2)


class TraiHinh(KenVideo):

    def noi_dung(self):
        self.tru()
        self.non()
        self.cau()
        self.archimedes()
        self.ket()

    # ---------------------------------------------------------------- trụ
    def tru(self):
        hoi = khoi(["Cắt dọc lon nước,", "trải ra được hình gì?"], co=52, dam=True).move_to(UP * 5.6)
        self.hien(hoi, am=None)
        t = ValueTracker(0.0)
        hinh = always_redraw(lambda: ve_tru(t.get_value()))
        self.play(FadeIn(hinh), run_time=0.5)

        self.den("s02")
        self.am("sot")
        self.play(t.animate.set_value(1.0), run_time=1.3, rate_func=smooth)
        self.play(FadeOut(hoi), run_time=0.2)
        dap = chu("Hình chữ nhật!", co=58, mau=VANG, dam=True).move_to(UP * 5.6)
        self.hien(dap, am="ding", run_time=0.3)

        self.den("s03")
        hcn = Rectangle(width=TAU * R_TRU, height=H_TRU).move_to(TAM_TRU + UP * H_TRU / 2)
        cao = Brace(hcn, LEFT, color=TRANG)
        cao_t = tex("h", co=46).next_to(cao, LEFT, buff=0.12)
        self.play(GrowFromCenter(cao), FadeIn(cao_t), run_time=0.5)
        self.den("s03", 0.45)
        day = Brace(hcn, DOWN, color=VANG)
        vong = Circle(radius=R_TRU, color=VANG, stroke_width=4).move_to(DOWN * 2.6)
        vong_t = chu("vòng đáy", co=36, mau=VANG).next_to(vong, DOWN, buff=0.2)
        self.hien(VGroup(vong, vong_t), am="pop", run_time=0.4)
        self.play(GrowFromCenter(day), run_time=0.4)
        day_t = tex(r"2\pi r", co=46, mau=VANG).next_to(day, DOWN, buff=0.12)
        self.play(FadeOut(VGroup(vong, vong_t)), Write(day_t), run_time=0.6)

        self.den("s04")
        ct = tex(r"S_{xq}=2\pi r\cdot h", co=62, mau=VANG).move_to(DOWN * 3.4)
        self.am("ding")
        self.play(Write(ct), run_time=0.8)
        self.play(Create(SurroundingRectangle(ct, color=VANG, buff=0.2, corner_radius=0.1)), run_time=0.4)
        self.den("s04", 0.6)
        ghi = chu("= bóc nhãn lon", co=42, mau=XAM).move_to(DOWN * 4.7)
        self.hien(ghi, am=None)

    # ---------------------------------------------------------------- nón
    def non(self):
        self.den("s05")
        self.sang()
        q = ValueTracker(0.4)
        non = always_redraw(lambda: ve_non(q.get_value()))
        self.play(FadeIn(non), run_time=0.4)
        ten = chu("Hình nón", co=50, dam=True).move_to([-2.6, 5.9, 0])
        self.hien(ten, am="pop", run_time=0.3)

        self.den("s06")
        cat = DashedLine(DINH_NON, DINH_NON + DOWN * np.sqrt(L_NON ** 2 - (0.4 * L_NON) ** 2),
                         color=DO, stroke_width=5)
        self.play(Create(cat), run_time=0.5)
        self.den("s06", 0.35)
        sai = VGroup(Triangle(color=XAM, stroke_width=4).scale(0.7),
                     chu("tam giác?", co=38, mau=XAM)).arrange(DOWN, buff=0.2).move_to([2.4, 0.6, 0])
        gach = Cross(sai, stroke_color=DO, stroke_width=6)
        self.hien(sai, am=None, run_time=0.3)
        self.play(Create(gach), run_time=0.3)
        self.am("bup")
        self.den("s06", 0.7)
        quat = always_redraw(lambda: ve_quat(q.get_value()))
        self.play(FadeOut(VGroup(sai, gach)), FadeIn(quat, scale=0.6), FadeOut(cat), run_time=0.6)
        nhan = chu("hình quạt", co=44, mau=VANG, dam=True).move_to(DOWN * 2.9)
        self.hien(nhan, am="ding", run_time=0.3)

        self.den("s07")
        self.play(FadeOut(nhan), run_time=0.2)
        b = TAM_QUAT + L_QUAT * np.array([np.cos(-PI / 2 - 0.4 * PI), np.sin(-PI / 2 - 0.4 * PI), 0])
        l_q = tex("l", co=48, mau=VANG).move_to((TAM_QUAT + b) / 2 + UP * 0.35 + LEFT * 0.1)
        l_n = tex("l", co=44, mau=VANG).move_to(DINH_NON + DOWN * 0.9 + RIGHT * 0.75)
        self.am("pop")
        self.play(FadeIn(l_q), FadeIn(l_n), run_time=0.4)
        self.den("s07", 0.5)
        bk = chu("bán kính quạt = đường sinh", co=40).move_to(DOWN * 2.9)
        self.hien(bk, am=None, run_time=0.3)

        self.den("s08")
        self.remove(quat, non)
        quat = always_redraw(lambda: ve_quat(q.get_value(), VANG))
        non = always_redraw(lambda: ve_non(q.get_value(), VANG))
        self.add(non, quat)
        self.am("pop")
        cung_t = tex(r"2\pi r", co=46, mau=VANG).move_to(TAM_QUAT + DOWN * (L_QUAT + 0.45))
        self.play(FadeOut(bk), FadeIn(cung_t), run_time=0.4)
        self.play(Indicate(cung_t, color=VANG), run_time=0.6)

        self.den("s09")
        ct1 = tex(r"S=\tfrac12\cdot l\cdot 2\pi r", co=54).move_to(DOWN * 3.7)
        self.play(Write(ct1), run_time=0.9)
        self.den("s10")
        ct2 = tex(r"S_{xq}=\pi r l", co=64, mau=VANG).move_to(DOWN * 3.7)
        self.am("ding")
        self.play(ReplacementTransform(ct1, ct2), run_time=0.6)
        khung = SurroundingRectangle(ct2, color=VANG, buff=0.2, corner_radius=0.1)
        self.play(Create(khung), run_time=0.4)

        self.den("s11")
        self.play(FadeOut(VGroup(ct2, khung, cung_t, l_q, l_n)), run_time=0.3)
        hoi = chu("Mở rộng bao nhiêu độ?", co=46, dam=True).move_to(DOWN * 3.1)
        self.hien(hoi, am="pop", run_time=0.3)
        self.den("s12")
        self.play(FadeOut(hoi), run_time=0.2)
        a1 = tex(r"\frac{\alpha}{360^\circ}=\frac{2\pi r}{2\pi l}", co=48).move_to(DOWN * 3.2)
        self.play(Write(a1), run_time=0.8)
        self.den("s12", 0.7)
        a2 = tex(r"\alpha=360^\circ\cdot\frac{r}{l}", co=56, mau=VANG).move_to(DOWN * 3.2)
        self.am("ding")
        self.play(ReplacementTransform(a1, a2), run_time=0.5)

        self.den("s13")
        self.play(a2.animate.scale(0.75).move_to(DOWN * 4.6), run_time=0.3)
        self.play(q.animate.set_value(0.5), run_time=0.8)
        vd = chu("r = l/2  →  nửa hình tròn", co=42, mau=VANG).move_to(DOWN * 3.2)
        self.hien(vd, am="pop", run_time=0.3)
        self.den("s14")
        self.play(FadeOut(vd), q.animate.set_value(0.2), run_time=1.0)
        nhon = chu("nón nhọn → quạt hẹp", co=42).move_to(DOWN * 3.2)
        self.hien(nhon, am="pop", run_time=0.3)
        self.den("s15")
        self.play(FadeOut(nhon), q.animate.set_value(0.88), run_time=1.0)
        bet = chu("nón bẹt → gần kín vòng", co=42).move_to(DOWN * 3.2)
        self.hien(bet, am="pop", run_time=0.3)

    # ---------------------------------------------------------------- cầu
    def cau(self):
        self.den("s16")
        self.sang()
        cau = VGroup(Circle(radius=1.7, color=TRANG, stroke_width=4, fill_color=XANH, fill_opacity=0.3),
                     DashedVMobject(Ellipse(width=3.4, height=0.8, color=TRANG, stroke_width=2), num_dashes=30),
                     Ellipse(width=1.1, height=3.4, color=TRANG, stroke_width=2, stroke_opacity=0.6)
                     ).move_to(UP * 3.3)
        self.hien(cau, am="pop")
        hoi = chu("Mặt cầu thì sao?", co=50, dam=True).move_to(UP * 0.9)
        self.hien(hoi, am=None, run_time=0.3)

        self.den("s17")
        self.play(FadeOut(hoi), run_time=0.2)
        khong = khoi(["Không thể", "trải phẳng!"], co=60, mau=DO, dam=True).move_to(UP * 0.4)
        self.hien(khong, am="bup")
        self.den("s18")
        nhan = chu("phải kéo giãn hoặc làm nhăn", co=40, mau=XAM).move_to(DOWN * 1.4)
        self.hien(nhan, am=None)

        self.den("s19")
        self.play(FadeOut(nhan), khong.animate.scale(0.6).move_to(UP * 0.9), run_time=0.4)
        mui = VGroup()
        for i in range(8):
            ys = np.linspace(-1.3, 1.3, 25)
            w = 0.46 * np.cos(ys / 1.3 * PI / 2)
            pts = [[w[j], ys[j], 0] for j in range(25)] + [[-w[j], ys[j], 0] for j in range(24, -1, -1)]
            mui.add(Polygon(*pts, color=VANG, stroke_width=2, fill_color=VANG, fill_opacity=0.55))
        mui.arrange(RIGHT, buff=0.0).move_to(DOWN * 2.2)
        self.am("sot")
        self.play(LaggedStart(*[FadeIn(m, shift=UP * 0.3) for m in mui], lag_ratio=0.12), run_time=1.0)
        ho = chu("vỏ cam ép phẳng: luôn hở", co=40, mau=VANG).move_to(DOWN * 4.2)
        self.hien(ho, am=None, run_time=0.3)

        self.den("s20")
        self.sang()
        ban_do = Rectangle(width=7.4, height=5.6, color=TRANG, stroke_width=3,
                           fill_color=XANH, fill_opacity=0.12).move_to(UP * 1.6)
        vi = VGroup()
        for lat in (-60, -40, -20, 0, 20, 40, 60):
            y = np.log(np.tan(PI / 4 + np.radians(lat) / 2))
            vi.add(Line([-3.7, 1.6 + y * 1.4, 0], [3.7, 1.6 + y * 1.4, 0], color=XAM, stroke_width=1.5))
        y60 = 1.6 + np.log(np.tan(PI / 4 + np.radians(60) / 2)) * 1.4
        tron1 = Circle(radius=0.3, color=LUC, fill_color=LUC, fill_opacity=0.6).move_to([-1.6, 1.6, 0])
        tron2 = Circle(radius=0.6, color=DO, fill_color=DO, fill_opacity=0.6).move_to([1.6, y60 - 0.2, 0])
        self.play(Create(ban_do), Create(vi), run_time=0.6)
        self.hien(VGroup(tron1, tron2), am="pop", run_time=0.4)
        g1 = khoi(["Ngoài đời: bằng nhau", "Trên bản đồ: gần cực to gấp đôi"], co=38).move_to(DOWN * 2.6)
        self.hien(g1, am=None, run_time=0.4)

    # ---------------------------------------------------------------- Archimedes
    def archimedes(self):
        self.den("s21")
        self.sang()
        ct = tex(r"4\pi r^2", co=80, mau=VANG).move_to(UP * 2.2)
        self.play(Write(ct), run_time=0.6)
        hoi = chu("từ đâu ra?", co=56, dam=True).move_to(UP * 0.4)
        self.hien(hoi, am="bup", run_time=0.3)

        self.den("s22")
        ten = khoi(["Archimedes", "hơn 2000 năm trước"], co=46, mau=XAM).move_to(DOWN * 2.0)
        self.hien(ten, am="pop")

        self.den("s23")
        self.sang()
        R = 1.8
        O = UP * 1.6
        cau = Circle(radius=R, color=TRANG, stroke_width=4, fill_color=XANH, fill_opacity=0.25).move_to(O)
        tru = VGroup(Line(O + [-R, -R, 0], O + [-R, R, 0]), Line(O + [R, -R, 0], O + [R, R, 0]),
                     Ellipse(width=2 * R, height=0.6).move_to(O + UP * R),
                     Ellipse(width=2 * R, height=0.6).move_to(O + DOWN * R)).set_color(VANG).set_stroke(width=4)
        self.hien(cau, am="pop", run_time=0.4)
        self.play(Create(tru), run_time=0.8)
        ngoac = Brace(Line(O + [R, -R, 0], O + [R, R, 0]), RIGHT, color=VANG, buff=0.12)
        hai_r = tex("2r", co=44, mau=VANG).next_to(ngoac, RIGHT, buff=0.1)
        self.play(GrowFromCenter(ngoac), FadeIn(hai_r), run_time=0.4)
        self.cau_O, self.R = O, R

        self.den("s24")
        mui = VGroup()
        for z in (-1.5, -1.0, 1.0, 1.5):
            x = np.sqrt(R ** 2 - z ** 2)
            for d in (-1, 1):
                mui.add(Arrow(O + [d * x, z, 0], O + [d * R, z, 0], buff=0, color=TRANG,
                              stroke_width=4, max_tip_length_to_length_ratio=0.5))
        self.am("vut")
        self.play(LaggedStart(*[GrowArrow(m) for m in mui], lag_ratio=0.06), run_time=1.0)
        self.play(FadeOut(mui), run_time=0.3)

        self.den("s25")
        z1, z2 = -0.25, 0.25
        dai1 = self.dai(z1, z2, LUC)
        self.am("pop")
        self.play(Create(dai1), run_time=0.5)
        g1 = chu("gần xích đạo: gần như giữ nguyên", co=38, mau=LUC).move_to(DOWN * 1.9)
        self.hien(g1, am=None, run_time=0.3)

        self.den("s26")
        dai2 = self.dai(1.25, 1.65, DO)
        self.am("pop")
        self.play(Create(dai2), run_time=0.5)
        g2 = chu("gần cực: vòng nhỏ lại (co ngang)", co=38, mau=DO).move_to(DOWN * 2.8)
        self.hien(g2, am=None, run_time=0.3)
        self.den("s26", 0.45)
        g3 = chu("nhưng dải nghiêng, dài ra (giãn dọc)", co=38, mau=DO).move_to(DOWN * 3.6)
        self.hien(g3, am=None, run_time=0.3)
        self.den("s26", 0.8)
        g4 = chu("→ bù trừ vừa đúng", co=44, mau=VANG, dam=True).move_to(DOWN * 4.5)
        self.hien(g4, am="ding", run_time=0.3)

        self.den("s27")
        self.play(FadeOut(VGroup(g1, g2, g3, g4)), run_time=0.3)
        bang = khoi(["Diện tích mặt cầu", "= diện tích xung quanh trụ"], co=44, dam=True).move_to(DOWN * 2.2)
        self.hien(bang, am="bup")

        self.den("s28")
        ct = tex(r"2\pi r\cdot 2r=4\pi r^2", co=60, mau=VANG).move_to(DOWN * 4.1)
        self.am("ding")
        self.play(Write(ct), run_time=0.8)
        self.play(Create(SurroundingRectangle(ct, color=VANG, buff=0.2, corner_radius=0.1)), run_time=0.4)

    def dai(self, z1, z2, mau):
        """Một dải trên mặt cầu (cung trên đường tròn) và dải tương ứng trên mặt trụ."""
        O, R = self.cau_O, self.R
        a1, a2 = np.arcsin(z1 / R), np.arcsin(z2 / R)
        g = VGroup()
        for d in (1, -1):
            g.add(Arc(radius=R, start_angle=a1 if d == 1 else PI - a2, angle=a2 - a1,
                      arc_center=O, color=mau, stroke_width=10))
            g.add(Line(O + [d * R, z1, 0], O + [d * R, z2, 0], color=mau, stroke_width=10))
            for z in (z1, z2):
                g.add(DashedLine(O + [d * np.sqrt(R ** 2 - z ** 2), z, 0], O + [d * R, z, 0],
                                 color=mau, stroke_width=2, dash_length=0.08))
        return g

    # ---------------------------------------------------------------- kết
    def ket(self):
        self.den("s29")
        self.sang()
        hang = VGroup()
        for ten, ct, cach in (("Trụ", r"2\pi r h", "trải ra"), ("Nón", r"\pi r l", "trải ra"),
                              ("Cầu", r"4\pi r^2", "chiếu về trụ")):
            h = VGroup(chu(ten, co=50, dam=True), tex(ct, co=56, mau=VANG),
                       chu(cach, co=34, mau=XAM)).arrange(RIGHT, buff=0.5)
            hang.add(h)
        hang.arrange(DOWN, buff=0.8, aligned_edge=LEFT).move_to(UP * 2.2)
        for h in hang:
            self.hien(h, am="pop", run_time=0.35)
            self.wait(0.5)
        y = chu("cùng một ý tưởng", co=46, mau=VANG, dam=True).move_to(DOWN * 1.2)
        self.hien(y, am="ding", run_time=0.3)

        self.den("s30")
        self.sang()
        hoi = khoi(["Nón có r = 4 cm, l = 6 cm.", "Trải ra, hình quạt", "có góc bao nhiêu độ?"],
                   co=52, dam=True).move_to(UP * 2.6)
        self.hien(hoi)
        self.den("s31")
        self.hien(the("Bình luận nhé!", VANG, co=56).move_to(DOWN * 0.6), am="ding")
