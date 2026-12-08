"""Video 24: Thả bừa 2 quân Hậu lên bàn cờ vua 8x8 — xác suất chúng ăn nhau (4 vòng đồng tâm)."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
from ken_video import *     # noqa: E402,F403

TAM_BAN = UP * 2.25
O_SZ = 0.70
MAU_SANG = "#2A3E73"
MAU_TOI = "#16244C"
MAU_VONG = [XANH, LUC, VANG, DO]


def pos_o(r, c):
    """Tâm ô (r, c) với r=0..7 từ trên xuống, c=0..7 từ trái sang phải."""
    x = (c - 3.5) * O_SZ
    y = TAM_BAN[1] + (3.5 - r) * O_SZ
    return np.array([x, y, 0.0])


def chi_so_vong(r, c):
    """Vòng đồng tâm 0 (ngoài) .. 3 (tâm 4 ô)."""
    return min(r, 7 - r, c, 7 - c)


def tao_quan_hau(mau=VANG, scale=1.0):
    """Biểu tượng vương miện quân Hậu vẽ bằng hình học (không phụ thuộc font Unicode)."""
    pts = [
        [-0.22, -0.18, 0], [0.22, -0.18, 0],
        [0.26, 0.14, 0], [0.11, -0.02, 0],
        [0.0, 0.20, 0], [-0.11, -0.02, 0],
        [-0.26, 0.14, 0],
    ]
    vuong_mien = Polygon(*pts, color=NEN, fill_color=mau, fill_opacity=1, stroke_width=2)
    de = Rectangle(width=0.46, height=0.08, color=NEN, fill_color=mau, fill_opacity=1, stroke_width=1.5).move_to([0, -0.22, 0])
    chams = VGroup(
        Dot([-0.26, 0.17, 0], radius=0.04, color=mau),
        Dot([0.0, 0.23, 0], radius=0.045, color=mau),
        Dot([0.26, 0.17, 0], radius=0.04, color=mau),
    )
    return VGroup(vuong_mien, de, chams).scale(scale)


def tao_quan_tuong(mau=VANG, scale=1.0):
    """Biểu tượng quân Tượng vẽ bằng hình học."""
    than = Polygon([-0.18, -0.22, 0], [0.18, -0.22, 0], [0.10, 0.12, 0], [0.0, 0.24, 0], [-0.10, 0.12, 0],
                   color=NEN, fill_color=mau, fill_opacity=1, stroke_width=2)
    dau = Dot([0, 0.26, 0], radius=0.055, color=mau)
    gach = Line([-0.06, 0.08, 0], [0.09, -0.02, 0], color=NEN, stroke_width=2.5)
    return VGroup(than, dau, gach).scale(scale)


def o_khong_che(r0, c0):
    """Tập các ô (r, c) bị quân Hậu ở (r0, c0) khống chế."""
    kq = []
    for r in range(8):
        for c in range(8):
            if (r, c) == (r0, c0):
                continue
            if r == r0 or c == c0 or abs(r - r0) == abs(c - c0):
                kq.append((r, c))
    return kq


class HaiQuanHau(KenVideo):

    def mau_goc(self, r, c):
        return MAU_SANG if (r + c) % 2 == 0 else MAU_TOI

    def to_khong_che(self, r0, c0, giu_vong=False, run_time=0.4):
        kc = set(o_khong_che(r0, c0))
        anims = []
        for r in range(8):
            for c in range(8):
                sq = self.o[(r, c)]
                if (r, c) == (r0, c0):
                    anims.append(sq.animate.set_fill(VANG, opacity=0.38))
                elif (r, c) in kc:
                    is_cheo = (r != r0 and c != c0)
                    anims.append(sq.animate.set_fill(DO if is_cheo else XANH, opacity=0.72))
                else:
                    if giu_vong:
                        anims.append(sq.animate.set_fill(MAU_VONG[chi_so_vong(r, c)], opacity=0.18))
                    else:
                        anims.append(sq.animate.set_fill(self.mau_goc(r, c), opacity=1.0))
        self.play(*anims, run_time=run_time)

    def noi_dung(self):
        self.mo_dau()
        self.bon_vong_dong_tam()
        self.chia_doi_va_ket()

    # ---------- Mở đầu + Không gian mẫu + Đường chéo rối (s01 - s08) ----------
    def mo_dau(self):
        self.o = {}
        ban = VGroup()
        for r in range(8):
            for c in range(8):
                sq = Square(
                    side_length=O_SZ,
                    color=XAM,
                    fill_color=self.mau_goc(r, c),
                    fill_opacity=1.0,
                    stroke_width=1.0,
                    stroke_opacity=0.4,
                ).move_to(pos_o(r, c))
                self.o[(r, c)] = sq
                ban.add(sq)
        self.vien_ban = Square(side_length=O_SZ * 8, color=TRANG, stroke_width=3).move_to(TAM_BAN)
        self.ban = VGroup(ban, self.vien_ban)

        self.q1 = tao_quan_hau(VANG, 0.92).move_to(pos_o(1, 2))
        self.q2 = tao_quan_hau(VANG, 0.92).move_to(pos_o(5, 6))
        tia_an = Line(pos_o(1, 2), pos_o(5, 6), color=DO, stroke_width=5)

        self.am("pop")
        self.play(FadeIn(self.ban), run_time=0.5)
        self.am("bup")
        self.play(FadeIn(self.q1, shift=DOWN * 0.3), FadeIn(self.q2, shift=DOWN * 0.3), run_time=0.4)
        self.play(Create(tia_an), run_time=0.3)

        self.den("s02")
        self.play(FadeOut(tia_an), run_time=0.2)
        de_nho = chu("Bàn 8×8 — 2 quân Hậu giống nhau", co=42, mau=TRANG, dam=True).move_to(UP * 5.65)
        self.hien(de_nho, am="pop", run_time=0.35)

        self.den("s03")
        self.play(FadeOut(self.q2), self.q1.animate.move_to(pos_o(3, 3)), run_time=0.35)
        self.to_khong_che(3, 3, giu_vong=False, run_time=0.45)
        an_nhau = khoi(["Cùng hàng, cùng cột,", "hoặc cùng đường chéo"], co=42, mau=VANG).move_to(DOWN * 1.55)
        self.hien(an_nhau, am="pop", run_time=0.35)

        self.den("s04")
        doan = chu("Xác suất lớn hơn hay nhỏ hơn 1/2?", co=44, mau=TRANG, dam=True).next_to(an_nhau, DOWN, buff=0.45)
        self.hien(doan, am="pop", run_time=0.35)

        self.den("s05")
        self.play(
            FadeOut(VGroup(an_nhau, doan, self.q1)),
            *[self.o[(r, c)].animate.set_fill(self.mau_goc(r, c), opacity=1.0) for r in range(8) for c in range(8)],
            run_time=0.35,
        )
        kg = tex(r"n(\Omega) = C_{64}^2 = 2016", co=50, mau=VANG).move_to(DOWN * 1.65)
        self.am("ding")
        self.play(Write(kg), run_time=0.65)

        self.den("s06")
        self.play(FadeOut(kg), run_time=0.2)
        cheo_2 = Line(pos_o(0, 1), pos_o(1, 0), color=DO, stroke_width=6)
        cheo_8 = Line(pos_o(0, 0), pos_o(7, 7), color=DO, stroke_width=6)
        cheo_5 = Line(pos_o(0, 3), pos_o(4, 7), color=DO, stroke_width=6)
        self.am("vut")
        self.play(Create(cheo_2), Create(cheo_5), Create(cheo_8), run_time=0.55)

        self.den("s07")
        roi = khoi(["Đường chéo dài ngắn khác nhau", "(2 ô đến 8 ô) → cộng dễ sót!"], co=40, mau=DO).move_to(DOWN * 1.75)
        self.hien(roi, am="bup", run_time=0.35)

        self.den("s08")
        self.play(FadeOut(VGroup(cheo_2, cheo_5, cheo_8, roi, de_nho)), run_time=0.3)
        doi = chu("Đếm theo ô quân Hậu đứng!", co=46, mau=VANG, dam=True).move_to(UP * 5.65)
        self.hien(doi, am="ding", run_time=0.35)
        self.tieu = doi

    # ---------- 4 vòng đồng tâm (s09 - s19) ----------
    def bon_vong_dong_tam(self):
        self.den("s09")
        # Tô màu 4 vòng đồng tâm
        self.am("vut")
        self.play(
            *[self.o[(r, c)].animate.set_fill(MAU_VONG[chi_so_vong(r, c)], opacity=0.45)
              for r in range(8) for c in range(8)],
            run_time=0.65,
        )
        chu_v = chu("4 vòng vuông đồng tâm", co=44, mau=TRANG, dam=True).move_to(DOWN * 1.45)
        self.hien(chu_v, am="pop", run_time=0.3)

        self.den("s10")
        self.play(FadeOut(chu_v), run_time=0.2)
        self.q1.move_to(pos_o(0, 0))
        self.play(FadeIn(self.q1, scale=1.2), run_time=0.25)
        self.to_khong_che(0, 0, giu_vong=True, run_time=0.45)
        goc_txt = chu("7 ngang + 7 dọc + 7 chéo", co=42, mau=TRANG).move_to(DOWN * 1.35)
        self.hien(goc_txt, am="pop", run_time=0.35)

        self.den("s11")
        hai_mot = tex(r"7 + 7 + 7 = 21", co=52, mau=VANG).next_to(goc_txt, DOWN, buff=0.38)
        self.am("ding")
        self.play(Write(hai_mot), run_time=0.5)

        self.den("s12")
        self.play(FadeOut(VGroup(goc_txt, hai_mot)), self.q1.animate.move_to(pos_o(0, 2)), run_time=0.35)
        self.to_khong_che(0, 2, giu_vong=True, run_time=0.4)

        self.den("s13")
        self.play(self.q1.animate.move_to(pos_o(0, 4)), run_time=0.3)
        self.to_khong_che(0, 4, giu_vong=True, run_time=0.35)
        bu_nhau = khoi(["Tia chéo ngắn đi = tia kia dài thêm", "→ luôn đúng 21 ô!"], co=40, mau=LUC, dam=True).move_to(DOWN * 1.6)
        self.hien(bu_nhau, am="ding", run_time=0.35)

        self.den("s14")
        self.play(FadeOut(bu_nhau), run_time=0.2)
        v1 = hang(chu("Vòng 1:", co=40, mau=XANH, dam=True), tex(r"28 \times 21", co=44, mau=TRANG)).move_to(DOWN * 1.3)
        self.hien(v1, am="pop", run_time=0.35)

        self.den("s15")
        self.play(self.q1.animate.move_to(pos_o(1, 1)), run_time=0.35)

        self.den("s16")
        self.to_khong_che(1, 1, giu_vong=True, run_time=0.4)
        v2 = hang(chu("Vòng 2:", co=40, mau=LUC, dam=True), tex(r"20 \times 23", co=44, mau=TRANG)).next_to(v1, DOWN, buff=0.3)
        self.hien(v2, am="ding", run_time=0.35)

        self.den("s17")
        self.play(self.q1.animate.move_to(pos_o(2, 2)), run_time=0.25)
        self.to_khong_che(2, 2, giu_vong=True, run_time=0.3)
        v3 = hang(chu("Vòng 3:", co=40, mau=VANG, dam=True), tex(r"12 \times 25", co=44, mau=TRANG)).next_to(v2, DOWN, buff=0.3)
        self.play(FadeIn(v3), self.q1.animate.move_to(pos_o(3, 3)), run_time=0.3)
        self.to_khong_che(3, 3, giu_vong=True, run_time=0.3)
        v4 = hang(chu("Vòng 4:", co=40, mau=DO, dam=True), tex(r"4 \times 27", co=44, mau=TRANG)).next_to(v3, DOWN, buff=0.3)
        self.hien(v4, am="ding", run_time=0.3)

        self.den("s18")
        quy_luat = chu("Số ô giảm 8 — khống chế tăng 2", co=40, mau=VANG, dam=True).next_to(v4, DOWN, buff=0.38)
        self.hien(quy_luat, am="pop", run_time=0.35)

        self.den("s19")
        self.play(FadeOut(VGroup(v1, v2, v3, v4, quy_luat)), run_time=0.25)
        tong1 = VGroup(
            tex(r"28\cdot 21 + 20\cdot 23", co=44, mau=TRANG),
            tex(r"+ 12\cdot 25 + 4\cdot 27", co=44, mau=TRANG),
        ).arrange(DOWN, buff=0.25).move_to(DOWN * 1.75)
        tong2 = tex(r"= 1456", co=56, mau=VANG).next_to(tong1, DOWN, buff=0.35)
        self.am("ding")
        self.play(Write(tong1), run_time=0.65)
        self.play(Write(tong2), run_time=0.45)
        self.tong_nhom = VGroup(tong1, tong2)

    # ---------- Chia đôi + Đáp số + Kết (s20 - s26) ----------
    def chia_doi_va_ket(self):
        self.den("s20")
        khoan = chu("Khoan đã!", co=52, mau=DO, dam=True).next_to(self.tong_nhom, DOWN, buff=0.5)
        self.hien(khoan, am="bup", run_time=0.35)

        self.den("s21")
        self.play(
            FadeOut(VGroup(self.tong_nhom, khoan, self.tieu)),
            *[self.o[(r, c)].animate.set_fill(self.mau_goc(r, c), opacity=1.0) for r in range(8) for c in range(8)],
            self.q1.animate.move_to(pos_o(2, 2)),
            run_time=0.35,
        )
        self.q2.move_to(pos_o(5, 5))
        m1 = CurvedArrow(pos_o(2, 2) + RIGHT * 0.2, pos_o(5, 5) + UP * 0.2, angle=-0.35, color=DO, stroke_width=4)
        m2 = CurvedArrow(pos_o(5, 5) + LEFT * 0.2, pos_o(2, 2) + DOWN * 0.2, angle=-0.35, color=VANG, stroke_width=4)
        dem2 = khoi(["2 quân Hậu giống nhau", "→ mỗi cặp bị đếm 2 lần!"], co=42, mau=DO, dam=True).move_to(DOWN * 1.7)
        self.am("bup")
        self.play(FadeIn(self.q2), Create(m1), Create(m2), FadeIn(dem2), run_time=0.6)

        self.den("s22")
        chia2 = tex(r"\frac{1456}{2} = 728", co=54, mau=LUC).next_to(dem2, DOWN, buff=0.45)
        self.am("ding")
        self.play(Write(chia2), run_time=0.55)

        self.den("s23")
        self.sang()
        tieu = chu("Xác suất 2 quân Hậu ăn nhau", co=44, mau=XAM).move_to(UP * 5.2)
        kq = tex(r"P = \frac{728}{2016} = \frac{13}{36}", co=60, mau=VANG).next_to(tieu, DOWN, buff=0.85)
        self.hien(tieu, am="pop", run_time=0.3)
        self.am("cao_trao")
        self.play(Write(kq), run_time=0.75)
        khung_kq = SurroundingRectangle(kq, color=VANG, buff=0.25, corner_radius=0.12)
        self.am("ding")
        self.play(Create(khung_kq), run_time=0.35)

        self.den("s24")
        xap_xi = tex(r"\approx 0,36 \;\; (36\%)", co=52, mau=LUC).next_to(khung_kq, DOWN, buff=0.6)
        khung = Rectangle(width=6.8, height=0.8, color=XAM, stroke_width=3).next_to(xap_xi, DOWN, buff=0.7)
        thanh = Rectangle(
            width=0.01, height=0.8, color=VANG, fill_color=VANG, fill_opacity=0.9, stroke_width=0
        ).align_to(khung, LEFT).move_to(khung.get_left() + RIGHT * 0.005)
        vach = DashedLine(
            khung.get_left() + RIGHT * (6.8 / 3) + UP * 0.52,
            khung.get_left() + RIGHT * (6.8 / 3) + DOWN * 0.52,
            color=TRANG, stroke_width=3,
        )
        mot_ba = tex(r"\tfrac{1}{3}", co=40, mau=TRANG).next_to(vach, DOWN, buff=0.16)
        self.play(Write(xap_xi), Create(khung), Create(vach), FadeIn(mot_ba), run_time=0.55)
        self.add(thanh)
        self.play(thanh.animate.stretch_to_fit_width(6.8 * (13 / 36)).align_to(khung, LEFT), run_time=0.75)
        hon = chu("Hơn một phần ba một chút!", co=44, mau=VANG, dam=True).next_to(mot_ba, DOWN, buff=0.45).set_x(0)
        self.hien(hon, am="ding", run_time=0.35)

        self.den("s25")
        self.sang()
        # Minh họa nhanh 2 quân Tượng
        t1 = tao_quan_tuong(VANG, 1.45).move_to([-1.2, 3.6, 0])
        t2 = tao_quan_tuong(VANG, 1.45).move_to([1.2, 2.2, 0])
        cheo_t = DashedLine(t1.get_center(), t2.get_center(), color=DO, stroke_width=4)
        self.play(FadeIn(VGroup(t1, t2)), Create(cheo_t), run_time=0.5)
        hoi = khoi(
            ["Nếu đổi 2 quân Hậu thành", "2 quân Tượng trên bàn 8×8,", "xác suất ăn nhau là bao nhiêu?"],
            co=44, dam=True,
        ).next_to(VGroup(t1, t2), DOWN, buff=0.95)
        self.hien(hoi, am="bup", run_time=0.45)

        self.den("s26")
        self.hien(the("Bình luận nhé!", VANG, co=56).next_to(hoi, DOWN, buff=0.9), am="ding")
