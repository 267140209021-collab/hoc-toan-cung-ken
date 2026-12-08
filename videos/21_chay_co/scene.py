"""Video 21: Nam chạy trên đường bê tông (5 m/s) rồi rẽ qua bãi cỏ (3 m/s) — tìm điểm rẽ nhanh nhất."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
from ken_video import *     # noqa: E402,F403

X_A = -3.45
X_H = 2.55
Y_DUONG = 1.25
CAO_B = 2.42       # 40 m theo tỉ lệ với AH = 6.0 (100 m)
PT_A = np.array([X_A, Y_DUONG, 0.0])
PT_H = np.array([X_H, Y_DUONG, 0.0])
PT_B = np.array([X_H, Y_DUONG + CAO_B, 0.0])


def pt_m(hm_m):
    """Tọa độ điểm M khi HM = hm_m mét (0..100)."""
    return np.array([X_H - (hm_m / 100.0) * (X_H - X_A), Y_DUONG, 0.0])


def thoi_gian(hm_m):
    return (100.0 - hm_m) / 5.0 + np.hypot(hm_m, 40.0) / 3.0


class ChayQuaBaiCo(KenVideo):

    def noi_dung(self):
        self.dung_san_va_mo_dau()
        self.dat_an_va_dao_ham()
        self.tam_giac_345_va_ket()

    # ---------- Dựng sân trường + So sánh 3 đường chạy (s01 - s12) ----------
    def dung_san_va_mo_dau(self):
        self.co_nen = Rectangle(
            width=6.6, height=3.0,
            color=LUC, fill_color="#163D34", fill_opacity=0.85, stroke_width=2.5,
        ).move_to([-0.45, Y_DUONG + 1.5, 0.0])
        self.duong = Rectangle(
            width=6.6, height=0.52,
            color=XAM, fill_color="#3A4766", fill_opacity=0.95, stroke_width=2,
        ).move_to([-0.45, Y_DUONG - 0.26, 0.0])
        self.vach_duong = Line(PT_A, PT_H, color=TRANG, stroke_width=3.5)

        self.d_a = Dot(PT_A, radius=0.11, color=VANG)
        self.d_h = Dot(PT_H, radius=0.09, color=XAM)
        self.d_b = Dot(PT_B, radius=0.12, color=DO)
        self.l_a = tex("A", co=36, mau=VANG).next_to(self.d_a, DOWN, buff=0.18).shift(LEFT * 0.12)
        self.l_h = tex("H", co=36, mau=XAM).next_to(self.d_h, DR, buff=0.12)
        self.l_b = tex("B", co=40, mau=DO).next_to(self.d_b, UP, buff=0.18)
        self.nam = Dot(PT_A, radius=0.15, color=VANG)

        self.am("pop")
        self.play(FadeIn(self.co_nen), FadeIn(self.duong), Create(self.vach_duong), run_time=0.55)
        self.play(
            FadeIn(VGroup(self.d_a, self.d_h, self.d_b, self.l_a, self.l_h, self.l_b, self.nam)),
            run_time=0.45,
        )

        self.den("s02")
        thang = DashedLine(PT_A, PT_B, color=DO, stroke_width=4)
        self.play(Create(thang), run_time=0.45)
        chu_co = khoi(["Băng thẳng bãi cỏ:", "ngắn nhưng chậm"], co=44, mau=DO).move_to(DOWN * 1.55)
        self.hien(chu_co, am="pop", run_time=0.35)

        self.den("s03")
        self.play(FadeOut(VGroup(thang, chu_co)), run_time=0.2)
        vong = VGroup(Line(PT_A, PT_H, color=XANH, stroke_width=5), Line(PT_H, PT_B, color=XANH, stroke_width=5))
        self.play(Create(vong), run_time=0.5)
        chu_bt = khoi(["Chạy hết bê tông:", "nhanh nhưng vòng"], co=44, mau=XANH).move_to(DOWN * 1.55)
        self.hien(chu_bt, am="pop", run_time=0.35)

        self.den("s04")
        self.play(FadeOut(VGroup(vong, chu_bt)), run_time=0.2)
        # Thiết lập ValueTracker hm_val (0..100) TRƯỚC khi tạo hình always_redraw
        self.hm = ValueTracker(50.0)
        self.duong_am = always_redraw(lambda: Line(PT_A, pt_m(self.hm.get_value()), color=VANG, stroke_width=6))
        self.duong_mb = always_redraw(lambda: Line(pt_m(self.hm.get_value()), PT_B, color=VANG, stroke_width=6))
        self.dot_m = always_redraw(lambda: Dot(pt_m(self.hm.get_value()), radius=0.11, color=VANG))
        self.lab_m = always_redraw(lambda: chu("M", co=34, mau=VANG, dam=True).next_to(pt_m(self.hm.get_value()), UP, buff=0.22))
        self.add(self.duong_am, self.duong_mb, self.dot_m, self.lab_m)
        self.play(self.hm.animate.set_value(25.0), run_time=0.5)
        self.play(self.hm.animate.set_value(55.0), run_time=0.45)

        self.den("s05")
        self.l_100 = chu("100 m", co=38, mau=TRANG, dam=True).move_to([-0.45, Y_DUONG - 0.85, 0.0])
        self.hien(self.l_100, am="pop", run_time=0.35)

        self.den("s06")
        self.canh_bh = Line(PT_H, PT_B, color=TRANG, stroke_width=3)
        self.goc_v = RightAngle(Line(PT_H, PT_A), Line(PT_H, PT_B), length=0.3, color=TRANG, stroke_width=2.5)
        self.l_40 = chu("40 m", co=36, mau=TRANG, dam=True).next_to(self.canh_bh, RIGHT, buff=0.14)
        self.play(Create(self.canh_bh), Create(self.goc_v), FadeIn(self.l_40), run_time=0.5)

        self.den("s07")
        v_bt = chu("Bê tông: 5 m/s", co=40, mau=XANH, dam=True).move_to(DOWN * 1.45)
        self.hien(v_bt, am="pop", run_time=0.35)

        self.den("s08")
        v_co = chu("Bãi cỏ: 3 m/s", co=40, mau=LUC, dam=True).next_to(v_bt, DOWN, buff=0.38)
        self.hien(v_co, am="pop", run_time=0.35)

        # --- Đồng hồ chạy thử theo điểm M ---
        self.den("s09")
        self.play(FadeOut(VGroup(v_bt, v_co)), run_time=0.2)
        self.dong_ho = always_redraw(lambda: chu(
            f"t = {so(thoi_gian(self.hm.get_value()), 2)} giây",
            co=50,
            mau=LUC if abs(self.hm.get_value() - 30.0) < 4 else (DO if self.hm.get_value() > 95 else VANG),
            dam=True,
        ).move_to(DOWN * 1.7))
        self.add(self.dong_ho)
        self.am("tick")
        self.play(self.hm.animate.set_value(100.0), run_time=0.75)

        self.den("s10")
        self.am("tick")
        self.play(self.hm.animate.set_value(0.0), run_time=0.85)

        self.den("s11")
        self.am("ding")
        self.play(self.hm.animate.set_value(30.0), run_time=0.85)

        self.den("s12")
        doan = khoi(["Đoán thử: M cách A", "bao nhiêu mét là nhanh nhất?"], co=44, mau=VANG, dam=True).move_to(DOWN * 3.25)
        self.hien(doan, am="bup", run_time=0.4)
        self.doan = doan

    # ---------- Đặt ẩn x = HM và đạo hàm (s13 - s21) ----------
    def dat_an_va_dao_ham(self):
        self.den("s13")
        self.remove(self.dong_ho)
        self.play(FadeOut(VGroup(self.doan, self.l_100)), self.hm.animate.set_value(36.0), run_time=0.35)
        x_thu = tex("x", co=42, mau=XAM).move_to([(X_A + pt_m(36.0)[0]) / 2, Y_DUONG - 0.78, 0.0])
        self.play(FadeIn(x_thu), run_time=0.35)

        self.den("s14")
        hm_thu = tex("100-x", co=36, mau=DO).move_to([(pt_m(36.0)[0] + X_H) / 2, Y_DUONG - 0.78, 0.0])
        can_roi = tex(r"\sqrt{(100-x)^2 + 40^2}", co=44, mau=DO).move_to(DOWN * 1.9)
        self.am("bup")
        self.play(FadeIn(hm_thu), Write(can_roi), run_time=0.6)
        gach = Cross(can_roi, stroke_color=DO, stroke_width=5)
        self.play(Create(gach), run_time=0.25)

        self.den("s15")
        self.play(FadeOut(VGroup(x_thu, hm_thu, can_roi, gach)), run_time=0.25)
        self.nhan_x = tex("x", co=44, mau=VANG).move_to([(pt_m(36.0)[0] + X_H) / 2, Y_DUONG - 0.78, 0.0])
        dat_x = hang(chu("Đặt", co=42, mau=TRANG), tex("x = HM", co=46, mau=VANG)).move_to(DOWN * 1.45)
        self.am("ding")
        self.play(FadeIn(self.nhan_x), FadeIn(dat_x), run_time=0.45)

        self.den("s16")
        self.nhan_am = tex("100-x", co=38, mau=XANH).move_to([(X_A + pt_m(36.0)[0]) / 2, Y_DUONG - 0.78, 0.0])
        self.play(FadeIn(self.nhan_am), run_time=0.4)

        self.den("s17")
        self.tam_giac = Polygon(pt_m(36.0), PT_H, PT_B, color=VANG, fill_color=VANG, fill_opacity=0.2, stroke_width=3)
        self.play(FadeIn(self.tam_giac), run_time=0.45)

        self.den("s18")
        self.play(FadeOut(dat_x), run_time=0.2)
        self.ct_t = tex(r"t(x) = \frac{100-x}{5} + \frac{\sqrt{x^2 + 40^2}}{3}", co=44, mau=TRANG).move_to(DOWN * 1.2)
        self.am("pop")
        self.play(Write(self.ct_t), run_time=0.8)

        self.den("s19")
        gon = chu("Trong căn chỉ còn x² + 40²!", co=42, mau=LUC, dam=True).next_to(self.ct_t, DOWN, buff=0.45)
        self.hien(gon, am="ding", run_time=0.35)

        self.den("s20")
        self.play(FadeOut(gon), run_time=0.2)
        self.ct_dh = tex(r"t'(x) = -\frac{1}{5} + \frac{x}{3\sqrt{x^2 + 40^2}} = 0", co=40, mau=XANH).next_to(self.ct_t, DOWN, buff=0.4)
        self.play(Write(self.ct_dh), run_time=0.8)

        self.den("s21")
        self.play(FadeOut(self.ct_t), self.ct_dh.animate.move_to(DOWN * 1.2), run_time=0.3)
        self.ti_so = tex(r"\frac{x}{MB} = \frac{3}{5}", co=56, mau=VANG).next_to(self.ct_dh, DOWN, buff=0.5)
        self.am("ding")
        self.play(Write(self.ti_so), run_time=0.6)

    # ---------- Tam giác 3-4-5 + Chốt đáp số + Kết (s22 - s31) ----------
    def tam_giac_345_va_ket(self):
        self.den("s22")
        self.play(
            FadeOut(self.ct_dh),
            self.ti_so.animate.move_to(DOWN * 1.85),
            run_time=0.35,
        )
        khong_bp = chu("Không cần bình phương!", co=44, mau=LUC, dam=True).next_to(self.ti_so, DOWN, buff=0.45)
        self.hien(khong_bp, am="bup", run_time=0.35)

        self.den("s23")
        self.play(FadeOut(khong_bp), Indicate(self.tam_giac, color=VANG), run_time=0.45)

        self.den("s24")
        # Gắn tỉ lệ 3 - 4 - 5 lên tam giác vuông BHM
        p3 = chu("3 phần", co=32, mau=VANG, dam=True).next_to(self.nhan_x, DOWN, buff=0.14)
        p5 = chu("5 phần", co=32, mau=VANG, dam=True).move_to(
            (pt_m(36.0) + PT_B) / 2 + UL * 0.45
        )
        p4 = chu("4 phần", co=32, mau=LUC, dam=True).next_to(self.l_40, DOWN, buff=0.12)
        tg345 = chu("Tam giác vuông tỉ lệ 3 : 4 : 5", co=44, mau=VANG, dam=True).next_to(self.ti_so, DOWN, buff=0.45)
        self.am("ding")
        self.play(FadeIn(VGroup(p3, p4, p5, tg345)), run_time=0.55)

        self.den("s25")
        tim_x = hang(
            chu("40 m ↔ 4 phần ⇒", co=40, mau=TRANG),
            tex("x = 30", co=48, mau=LUC),
            chu("m", co=42, mau=LUC, dam=True),
        ).next_to(tg345, DOWN, buff=0.45)
        self.am("ding")
        self.play(FadeIn(tim_x, shift=UP * 0.15), run_time=0.45)

        self.den("s26")
        self.play(FadeOut(VGroup(self.ti_so, tg345, p3, p4, p5)), tim_x.animate.move_to(DOWN * 1.4), run_time=0.35)
        canh = chu("Khoan! Đề hỏi đoạn bê tông AM", co=42, mau=DO, dam=True).next_to(tim_x, DOWN, buff=0.45)
        self.hien(canh, am="bup", run_time=0.4)

        self.den("s27")
        self.play(
            FadeOut(VGroup(tim_x, canh, self.tam_giac, self.nhan_x, self.nhan_am)),
            self.hm.animate.set_value(30.0),
            run_time=0.45,
        )
        kq_am = hang(
            tex("AM = 100 - 30 = 70", co=52, mau=VANG),
            chu("m", co=46, mau=VANG, dam=True),
        ).move_to(DOWN * 1.85)
        self.am("cao_trao")
        self.play(FadeIn(kq_am, shift=UP * 0.15), run_time=0.5)
        khung_kq = SurroundingRectangle(kq_am, color=VANG, buff=0.22, corner_radius=0.12)
        self.am("ding")
        self.play(Create(khung_kq), run_time=0.35)

        self.den("s28")
        # Chấm Nam chạy thật theo đường tối ưu A -> M(70m) -> B
        kq_t = chu("Thời gian tối ưu ≈ 30,67 giây", co=44, mau=LUC, dam=True).next_to(khung_kq, DOWN, buff=0.55)
        self.play(self.nam.animate.move_to(pt_m(30.0)), FadeIn(kq_t), run_time=0.55)
        self.play(self.nam.animate.move_to(PT_B), run_time=0.6)

        self.den("s29")
        self.remove(self.duong_am, self.duong_mb, self.dot_m, self.lab_m)
        self.sang()
        # Hình biến thể AH = 20 m, BH = 40 m
        p_a2 = np.array([-1.1, 2.2, 0.0])
        p_h2 = np.array([1.1, 2.2, 0.0])
        p_b2 = np.array([1.1, 5.0, 0.0])
        hinh_kt = VGroup(
            Line(p_a2, p_h2, color=XANH, stroke_width=6),
            Line(p_h2, p_b2, color=TRANG, stroke_width=3),
            DashedLine(p_a2, p_b2, color=VANG, stroke_width=4),
            Dot(p_a2, color=VANG, radius=0.1),
            Dot(p_b2, color=DO, radius=0.1),
            chu("AH = 20 m", co=36, mau=VANG, dam=True).next_to(Line(p_a2, p_h2), DOWN, buff=0.22),
            chu("BH = 40 m", co=36, mau=TRANG).next_to(Line(p_h2, p_b2), RIGHT, buff=0.18),
        )
        self.play(FadeIn(hinh_kt), run_time=0.5)
        hoi1 = chu("Nếu AH chỉ dài 20 m,", co=48, dam=True).next_to(hinh_kt, DOWN, buff=0.8).set_x(0)
        self.hien(hoi1, am="bup", run_time=0.35)

        self.den("s30")
        hoi2 = khoi(["Nam cần chạy trên đường bê tông", "bao nhiêu mét?"], co=46, mau=VANG, dam=True).next_to(hoi1, DOWN, buff=0.35).set_x(0)
        self.hien(hoi2, am="pop", run_time=0.4)

        self.den("s31")
        self.hien(the("Bình luận nhé!", VANG, co=56).next_to(hoi2, DOWN, buff=0.85), am="ding")
