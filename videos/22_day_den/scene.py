"""Video 22: 20 cột đèn quanh sân khấu tròn — xác suất 2 dây đèn cắt nhau bằng 1/3."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
from ken_video import *     # noqa: E402,F403

TAM = UP * 2.15
R_SAN = 2.48


def pos_cot(i, n=20, tam=TAM, r=R_SAN):
    g = PI / 2 - i * TAU / n
    return tam + np.array([r * np.cos(g), r * np.sin(g), 0.0])


def giao_hai_day(p1, p2, p3, p4):
    """Giao điểm hai đoạn thẳng 2D (p1-p2) và (p3-p4)."""
    x1, y1 = p1[0], p1[1]
    x2, y2 = p2[0], p2[1]
    x3, y3 = p3[0], p3[1]
    x4, y4 = p4[0], p4[1]
    den = (x1 - x2) * (y3 - y4) - (y1 - y2) * (x3 - x4)
    if abs(den) < 1e-6:
        return (p1 + p2 + p3 + p4) / 4
    t = ((x1 - x3) * (y3 - y4) - (y1 - y3) * (x3 - x4)) / den
    return np.array([x1 + t * (x2 - x1), y1 + t * (y2 - y1), 0.0])


def tao_mini_cach(goc_4, cap_noi, cat=False, nhan="Cách 1"):
    """Vòng tròn nhỏ minh họa 1 trong 3 cách nối 4 cột đèn."""
    r = 0.72
    mau_vien = VANG if cat else XAM
    vong = Circle(radius=r, color=mau_vien, fill_color=O_TOI, fill_opacity=0.85, stroke_width=3 if cat else 2)
    pts = [np.array([r * np.cos(g), r * np.sin(g), 0.0]) for g in goc_4]
    mau_day = VANG if cat else XANH
    d1 = Line(pts[cap_noi[0][0]], pts[cap_noi[0][1]], color=mau_day, stroke_width=3.5)
    d2 = Line(pts[cap_noi[1][0]], pts[cap_noi[1][1]], color=mau_day, stroke_width=3.5)
    dots = VGroup(*[Dot(p, radius=0.075, color=VANG) for p in pts])
    nhom = VGroup(vong, d1, d2, dots)
    if cat:
        giao = Dot(giao_hai_day(pts[cap_noi[0][0]], pts[cap_noi[0][1]], pts[cap_noi[1][0]], pts[cap_noi[1][1]]),
                   radius=0.09, color=DO)
        nhom.add(giao)
    chu_n = chu(nhan, co=32, mau=VANG if cat else TRANG, dam=cat).next_to(vong, DOWN, buff=0.16)
    return VGroup(nhom, chu_n)


class DayDenSanKhau(KenVideo):

    def noi_dung(self):
        self.mo_dau()
        self.bon_cot_ba_cach()
        self.tong_quat_va_ket()

    # ---------- Mở đầu + Cách đếm rối (s01 - s07) ----------
    def mo_dau(self):
        self.vong = Circle(
            radius=R_SAN, color=XAM, fill_color=O_TOI, fill_opacity=0.45, stroke_width=3.5
        ).move_to(TAM)
        self.cot = [
            Dot(pos_cot(i), radius=0.11, color=XANH)
            for i in range(20)
        ]
        self.tieu = chu("20 cột đèn quanh sân khấu", co=44, mau=TRANG, dam=True).move_to(UP * 5.65)

        self.am("pop")
        self.play(Create(self.vong), FadeIn(self.tieu), run_time=0.45)
        self.play(LaggedStart(*[FadeIn(c, scale=0.5) for c in self.cot], lag_ratio=0.025), run_time=0.6)

        self.den("s02")
        day_a1 = Line(pos_cot(1), pos_cot(11), color=VANG, stroke_width=5)
        day_a2 = Line(pos_cot(5), pos_cot(16), color=VANG, stroke_width=5)
        giao0 = Dot(giao_hai_day(pos_cot(1), pos_cot(11), pos_cot(5), pos_cot(16)), radius=0.13, color=DO)
        self.am("vut")
        self.play(Create(day_a1), Create(day_a2), run_time=0.55)
        self.play(FadeIn(giao0, scale=1.6), run_time=0.25)

        self.den("s03")
        self.de = khoi(["P(2 dây cắt nhau) = ?"], co=48, mau=VANG, dam=True).move_to(DOWN * 1.65)
        self.hien(self.de, am="bup", run_time=0.4)

        self.den("s04")
        doan = chu("Lớn hơn hay nhỏ hơn 1/2?", co=44, mau=TRANG).next_to(self.de, DOWN, buff=0.5)
        self.hien(doan, am="pop", run_time=0.35)

        self.den("s05")
        self.play(FadeOut(VGroup(day_a1, day_a2, giao0, self.de, doan)), run_time=0.25)
        d_mep = Line(pos_cot(1), pos_cot(5), color=VANG, stroke_width=5)
        trai_mep = [self.cot[i].animate.set_color(LUC) for i in (2, 3, 4)]
        phai_mep = [self.cot[i].animate.set_color(DO) for i in range(6, 20)] + [self.cot[0].animate.set_color(DO)]
        chu_mep = chu("Chọn dây 1 → đếm 2 bên?", co=42, mau=TRANG).move_to(DOWN * 1.65)
        self.play(Create(d_mep), *trai_mep, *phai_mep, FadeIn(chu_mep), run_time=0.6)

        self.den("s06")
        d_tam = Line(pos_cot(0), pos_cot(10), color=VANG, stroke_width=5)
        trai_tam = [self.cot[i].animate.set_color(LUC) for i in range(1, 10)]
        phai_tam = [self.cot[i].animate.set_color(DO) for i in range(11, 20)]
        roi = khoi(["Vị trí đổi → số cách cắt đổi", "→ chia trường hợp rất rối!"], co=40, mau=DO, dam=True).next_to(chu_mep, DOWN, buff=0.45)
        self.am("bup")
        self.play(Transform(d_mep, d_tam), *trai_tam, *phai_tam, FadeIn(roi), run_time=0.65)

        self.den("s07")
        self.play(
            FadeOut(VGroup(d_mep, chu_mep, roi, self.tieu)),
            *[c.animate.set_color(XAM).set_opacity(0.4) for c in self.cot],
            run_time=0.4,
        )
        doi = chu("Đổi cách nhìn!", co=52, mau=VANG, dam=True).move_to(DOWN * 1.75)
        self.hien(doi, am="ding", run_time=0.35)
        self.doi = doi

    # ---------- Chọn sẵn 4 cột -> 3 cách nối, đúng 1 cách cắt (s08 - s17) ----------
    def bon_cot_ba_cach(self):
        self.den("s08")
        self.play(FadeOut(self.doi), run_time=0.2)
        bon_idx = [1, 6, 11, 16]
        self.vong_sang = VGroup(*[
            Circle(radius=0.2, color=VANG, fill_color=VANG, fill_opacity=0.95, stroke_width=2).move_to(pos_cot(i))
            for i in bon_idx
        ])
        chu_4 = chu("Chọn sẵn 4 cột đèn bất kỳ", co=46, mau=VANG, dam=True).move_to(UP * 5.65)
        self.am("ding")
        self.play(FadeIn(self.vong_sang, scale=1.4), FadeIn(chu_4), run_time=0.5)

        self.den("s09")
        hoi_4 = chu("Có mấy cách ghép thành 2 dây?", co=44, mau=TRANG).move_to(DOWN * 1.35)
        self.hien(hoi_4, am="pop", run_time=0.35)

        self.den("s10")
        self.play(FadeOut(hoi_4), run_time=0.2)
        g4 = [PI / 2 - i * TAU / 20 for i in bon_idx]
        p = [pos_cot(i) for i in bon_idx]

        self.den("s11")
        # Cách 1: (0-1) và (2-3) -> tách nhau
        c1_d = VGroup(Line(p[0], p[1], color=XANH, stroke_width=5.5), Line(p[2], p[3], color=XANH, stroke_width=5.5))
        mini1 = tao_mini_cach(g4, [(0, 1), (2, 3)], cat=False, nhan="Không cắt").move_to([-2.45, -2.55, 0])
        self.am("tick")
        self.play(Create(c1_d), FadeIn(mini1, shift=UP * 0.15), run_time=0.6)

        self.den("s12")
        # Cách 2: (1-2) và (3-0) -> tách nhau
        c2_d = VGroup(Line(p[1], p[2], color=XANH, stroke_width=5.5), Line(p[3], p[0], color=XANH, stroke_width=5.5))
        mini2 = tao_mini_cach(g4, [(1, 2), (3, 0)], cat=False, nhan="Không cắt").move_to([0.0, -2.55, 0])
        self.am("tick")
        self.play(Transform(c1_d, c2_d), FadeIn(mini2, shift=UP * 0.15), run_time=0.6)

        self.den("s13")
        # Cách 3: (0-2) và (1-3) -> cắt nhau!
        c3_d = VGroup(Line(p[0], p[2], color=VANG, stroke_width=6), Line(p[1], p[3], color=VANG, stroke_width=6))
        giao = Dot(giao_hai_day(p[0], p[2], p[1], p[3]), radius=0.16, color=DO)
        mini3 = tao_mini_cach(g4, [(0, 2), (1, 3)], cat=True, nhan="CẮT NHAU").move_to([2.45, -2.55, 0])
        self.am("ding")
        self.play(Transform(c1_d, c3_d), FadeIn(giao, scale=1.8), FadeIn(mini3, shift=UP * 0.15), run_time=0.65)

        self.den("s14")
        chot3 = hang(
            chu("3 cách nối — đúng 1 cách cắt →", co=38, mau=TRANG),
            tex(r"\frac{1}{3}", co=50, mau=VANG),
        ).move_to(DOWN * 4.55)
        self.hien(chot3, am="ding", run_time=0.4)

        self.den("s15")
        # Đổi sang 4 cột bất kỳ khác (lệch về một bên: 0, 2, 7, 17)
        bon_moi = [0, 2, 7, 17]
        pm = [pos_cot(i) for i in bon_moi]
        self.play(
            FadeOut(VGroup(c1_d, giao)),
            *[self.vong_sang[k].animate.move_to(pm[k]) for k in range(4)],
            run_time=0.55,
        )

        self.den("s16")
        dm1 = VGroup(Line(pm[0], pm[1], color=XANH, stroke_width=5), Line(pm[2], pm[3], color=XANH, stroke_width=5))
        dm2 = VGroup(Line(pm[1], pm[2], color=XANH, stroke_width=5), Line(pm[3], pm[0], color=XANH, stroke_width=5))
        dm3 = VGroup(Line(pm[0], pm[2], color=VANG, stroke_width=6), Line(pm[1], pm[3], color=VANG, stroke_width=6))
        giaom = Dot(giao_hai_day(pm[0], pm[2], pm[1], pm[3]), radius=0.15, color=DO)
        self.am("tick")
        self.play(Create(dm1), run_time=0.3)
        self.am("tick")
        self.play(Transform(dm1, dm2), run_time=0.3)
        self.am("ding")
        self.play(Transform(dm1, dm3), FadeIn(giaom, scale=1.5), run_time=0.35)

        self.den("s17")
        xong = chu("Thế là xong rồi đấy!", co=48, mau=LUC, dam=True).next_to(chot3, DOWN, buff=0.45)
        self.hien(xong, am="ding", run_time=0.35)

    # ---------- Tổng quát n = 100 + Kết (s18 - s23) ----------
    def tong_quat_va_ket(self):
        self.den("s18")
        self.sang()
        tieu = chu("Mọi bộ 4 cột đều cho cùng tỉ lệ", co=44, mau=XAM).move_to(UP * 5.2)
        kq = tex(r"P = \frac{1}{3}", co=80, mau=VANG).next_to(tieu, DOWN, buff=0.7)
        self.hien(tieu, am="pop", run_time=0.3)
        self.am("cao_trao")
        self.play(Write(kq), run_time=0.7)
        khung_kq = SurroundingRectangle(kq, color=VANG, buff=0.28, corner_radius=0.14)
        self.am("ding")
        self.play(Create(khung_kq), run_time=0.35)

        self.den("s19")
        tam_v = DOWN * 1.85
        vong_n = Circle(radius=1.9, color=XAM, stroke_width=3).move_to(tam_v)
        den20 = VGroup(*[Dot(pos_cot(i, 20, tam_v, 1.9), radius=0.075, color=XANH) for i in range(20)])
        den100 = VGroup(*[Dot(pos_cot(i, 100, tam_v, 1.9), radius=0.04, color=VANG) for i in range(100)])
        so_n = chu("20 cột → 100 cột", co=42, mau=VANG, dam=True).move_to(tam_v)
        self.play(Create(vong_n), FadeIn(den20), run_time=0.35)
        self.am("vut")
        self.play(FadeOut(den20), FadeIn(den100), FadeIn(so_n), run_time=0.6)

        self.den("s20")
        lac = chu("Số 20 chỉ để đánh lạc hướng!", co=42, mau=LUC, dam=True).next_to(vong_n, DOWN, buff=0.55)
        self.hien(lac, am="ding", run_time=0.4)

        self.den("s21")
        self.sang()
        tam_k = UP * 3.1
        vong_k = Circle(radius=1.75, color=XAM, fill_color=O_TOI, fill_opacity=0.45, stroke_width=3).move_to(tam_k)
        pts6 = [pos_cot(i, 6, tam_k, 1.75) for i in range(6)]
        dots6 = VGroup(*[Dot(pt, radius=0.11, color=VANG) for pt in pts6])
        ba_day = VGroup(
            Line(pts6[0], pts6[3], color=VANG, stroke_width=4.5),
            Line(pts6[1], pts6[4], color=XANH, stroke_width=4.5),
            Line(pts6[2], pts6[5], color=LUC, stroke_width=4.5),
        )
        self.am("vut")
        self.play(Create(vong_k), FadeIn(dots6), Create(ba_day), run_time=0.65)

        self.den("s22")
        hoi = khoi(
            ["Chọn 3 cặp cột rời nhau", "để căng 3 dây đèn thẳng.", "Xác suất cả 3 dây đôi một", "cắt nhau là bao nhiêu?"],
            co=44, dam=True,
        ).next_to(vong_k, DOWN, buff=0.65)
        self.hien(hoi, am="bup", run_time=0.45)

        self.den("s23")
        self.hien(the("Bình luận nhé!", VANG, co=56).next_to(hoi, DOWN, buff=0.85), am="ding")
