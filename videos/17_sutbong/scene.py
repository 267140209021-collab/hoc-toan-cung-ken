"""Video: Góc sút bóng lớn nhất — cực trị lượng giác & đường tròn tiếp xúc."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
from ken_video import *     # noqa: E402,F403

# Tọa độ sân bóng (góc nhìn từ trên cao): H(0,0), A(9,0), B(16.32,0), M(0,x)
S = 0.22
X_H = -2.3
Y_B = 0.35
X_OPT = np.sqrt(146.88)      # ~12.1194 m


def p_san(u, v):
    return np.array([X_H + u * S, Y_B + v * S, 0.0])


def goc_alpha_deg(x):
    return np.degrees(np.arctan(16.32 / x) - np.arctan(9.0 / x))


def quat_goc(p_m, p_a, p_b, r=0.85, mau=VANG, op=0.42):
    ang_a = np.arctan2(p_a[1] - p_m[1], p_a[0] - p_m[0])
    ang_b = np.arctan2(p_b[1] - p_m[1], p_b[0] - p_m[0])
    d_ang = ang_b - ang_a
    sec = Sector(
        radius=r, start_angle=ang_a, angle=d_ang,
        fill_color=mau, fill_opacity=op, stroke_width=0,
    ).move_arc_center_to(p_m)
    arc = Arc(
        radius=r, start_angle=ang_a, angle=d_ang,
        color=mau, stroke_width=4,
    ).move_arc_center_to(p_m)
    return VGroup(sec, arc)


class GocSutLonNhat(KenVideo):

    def tao_san(self):
        """Nửa sân bóng góc nhìn từ trên cao đặt gọn nửa trên khung hình."""
        nen = Rectangle(
            width=7.1, height=5.45,
            fill_color="#133328", fill_opacity=0.92,
            stroke_color=TRANG, stroke_width=2.5, stroke_opacity=0.35,
        ).move_to([0.05, Y_B + 2.725, 0])

        bien_ngang = Line(
            [-3.5, Y_B, 0], [3.6, Y_B, 0],
            color=TRANG, stroke_width=3.5, stroke_opacity=0.85,
        )
        # Vòng cấm địa & khu vực 5m50 minh họa nhẹ
        tam_khung = (9.0 + 16.32) / 2.0
        vong_cam = Rectangle(
            width=4.1, height=1.75,
            stroke_color=TRANG, stroke_width=1.8, stroke_opacity=0.28,
        ).move_to([X_H + tam_khung * S, Y_B + 1.75 / 2, 0])
        khung_nho = Rectangle(
            width=2.3, height=0.68,
            stroke_color=TRANG, stroke_width=1.8, stroke_opacity=0.28,
        ).move_to([X_H + tam_khung * S, Y_B + 0.68 / 2, 0])

        # Khung thành AB
        pA, pB = p_san(9.0, 0), p_san(16.32, 0)
        khung_thanh = Line(pA, pB, color=XANH, stroke_width=8)
        luoi = Rectangle(
            width=(16.32 - 9.0) * S, height=0.22,
            fill_color=XANH, fill_opacity=0.22,
            stroke_color=XANH, stroke_width=2,
        ).move_to([(pA[0] + pB[0]) / 2, Y_B - 0.11, 0])
        cot_a = Dot(pA, radius=0.08, color=TRANG)
        cot_b = Dot(pB, radius=0.08, color=TRANG)

        # Đường chạy nét đứt vuông góc biên ngang
        duong_chay = DashedLine(
            p_san(0, 0), p_san(0, 24.5),
            color=TRANG, stroke_width=2.8, stroke_opacity=0.65,
        )
        return VGroup(nen, vong_cam, khung_nho, bien_ngang, luoi, khung_thanh, cot_a, cot_b, duong_chay)

    def noi_dung(self):
        san = self.tao_san()
        pH, pA, pB = p_san(0, 0), p_san(9.0, 0), p_san(16.32, 0)

        x_val = ValueTracker(18.0)
        mau_sut = {"c": VANG}

        cham_m = always_redraw(lambda: Dot(
            p_san(0, x_val.get_value()), radius=0.12, color=mau_sut["c"],
        ))
        nhan_m = always_redraw(lambda: chu(
            "M", co=34, mau=mau_sut["c"], dam=True,
        ).next_to(p_san(0, x_val.get_value()), UL, buff=0.1))
        tia_a = always_redraw(lambda: Line(
            p_san(0, x_val.get_value()), pA, color=mau_sut["c"], stroke_width=3.5,
        ))
        tia_b = always_redraw(lambda: Line(
            p_san(0, x_val.get_value()), pB, color=mau_sut["c"], stroke_width=3.5,
        ))
        quat_alpha = always_redraw(lambda: quat_goc(
            p_san(0, x_val.get_value()), pA, pB, r=0.88, mau=mau_sut["c"], op=0.4,
        ))

        bang_do = always_redraw(lambda: VGroup(
            chu(f"Cách biên: {so(x_val.get_value(), 1)} m", co=44, mau=TRANG),
            chu(f"Góc sút α ≈ {so(goc_alpha_deg(x_val.get_value()), 1)}°", co=52, mau=mau_sut["c"], dam=True),
        ).arrange(DOWN, buff=0.3).move_to(DOWN * 2.5))

        # ---------------------------------------------------------------- s01 - s03: hook chuyển động
        self.am("pop")
        self.play(FadeIn(san), FadeIn(VGroup(tia_a, tia_b, quat_alpha, cham_m, nhan_m, bang_do)), run_time=0.6)
        self.play(x_val.animate.set_value(8.5), run_time=1.3)

        self.den("s02")
        mau_sut["c"] = DO
        self.play(x_val.animate.set_value(2.0), run_time=1.0)

        self.den("s03")
        mau_sut["c"] = XANH
        self.play(x_val.animate.set_value(23.5), run_time=1.1)

        # ---------------------------------------------------------------- s04 - s06: dựng đề trên hình
        self.den("s04")
        mau_sut["c"] = VANG
        l_a = chu("A", co=32, mau=TRANG, dam=True).next_to(pA, DOWN, buff=0.22)
        l_b = chu("B", co=32, mau=TRANG, dam=True).next_to(pB, DOWN, buff=0.22)
        l_ab = chu("7,32 m", co=34, mau=XANH, dam=True).move_to([(pA[0] + pB[0]) / 2, Y_B - 0.72, 0])
        self.am("pop")
        self.play(
            x_val.animate.set_value(13.5),
            FadeIn(VGroup(l_a, l_b, l_ab)),
            run_time=0.75,
        )

        self.den("s05")
        l_h = chu("H", co=32, mau=TRANG, dam=True).next_to(pH, DOWN, buff=0.22)
        goc_vuong = RightAngle(
            Line(pH, p_san(0, 6)), Line(pH, pA),
            length=0.26, color=TRANG, stroke_width=2.8,
        )
        doan_ha = Line(pH, pA, color=XANH, stroke_width=6)
        l_ha = chu("9 m", co=34, mau=XANH, dam=True).move_to([(pH[0] + pA[0]) / 2, Y_B - 0.72, 0])
        doan_hm = always_redraw(lambda: Line(
            pH, p_san(0, x_val.get_value()), color=VANG, stroke_width=5,
        ))
        l_x = always_redraw(lambda: chu(
            "x", co=38, mau=VANG, dam=True,
        ).move_to([X_H - 0.42, (Y_B + p_san(0, x_val.get_value())[1]) / 2, 0]))
        self.am("pop")
        self.play(
            Create(goc_vuong), Create(doan_ha), Create(doan_hm),
            FadeIn(VGroup(l_h, l_ha, l_x)),
            run_time=0.65,
        )

        self.den("s06")
        self.play(FadeOut(bang_do), run_time=0.25)
        hoi_doan = chu("Đứng cách biên x = ? m", co=48, mau=VANG, dam=True).move_to(DOWN * 2.0)
        self.hien(hoi_doan, am="bup", run_time=0.35)
        self.play(x_val.animate.set_value(9.5), run_time=0.55)
        self.play(x_val.animate.set_value(15.0), run_time=0.55)

        # ---------------------------------------------------------------- s07: loại định lý cos
        self.den("s07")
        self.play(FadeOut(hoi_doan), run_time=0.2)
        cos_ct = khoi(["Định lý cô-sin:"], co=40, mau=XAM).move_to(DOWN * 1.65)
        can_ct = tex(
            r"MA=\sqrt{x^2+81}",
            co=46, mau=TRANG,
        )
        can_ct = VGroup(can_ct, tex(r"MB=\sqrt{x^2+16,32^2}", co=46, mau=TRANG)).arrange(DOWN, buff=0.2).next_to(cos_ct, DOWN, buff=0.35)
        self.play(FadeIn(cos_ct), Write(can_ct), run_time=0.7)
        self.den("s07", 0.65)
        gach_cos = Cross(VGroup(cos_ct, can_ct), stroke_color=DO, stroke_width=6)
        self.am("bup")
        self.play(Create(gach_cos), run_time=0.3)

        # ---------------------------------------------------------------- s08 - s11: tách 2 tam giác vuông
        self.den("s08")
        self.play(FadeOut(VGroup(cos_ct, can_ct, gach_cos)), run_time=0.25)
        self.play(Indicate(goc_vuong, color=VANG, scale_factor=1.5), Indicate(doan_hm, color=VANG), run_time=0.6)

        self.den("s09")
        pM_now = p_san(0, x_val.get_value())
        tg_hmb = Polygon(pH, pM_now, pB, fill_color=XANH, fill_opacity=0.22, stroke_width=0)
        tg_hma = Polygon(pH, pM_now, pA, fill_color=TRANG, fill_opacity=0.16, stroke_width=0)
        self.am("pop")
        self.play(FadeIn(tg_hmb), run_time=0.45)
        self.play(FadeIn(tg_hma), run_time=0.45)

        self.den("s10")
        ang_a = np.arctan2(pA[1] - pM_now[1], pA[0] - pM_now[0])
        ang_b = np.arctan2(pB[1] - pM_now[1], pB[0] - pM_now[0])
        cung_t1 = Arc(radius=0.52, start_angle=-PI / 2, angle=ang_a + PI / 2, color=LUC, stroke_width=4.5).move_arc_center_to(pM_now)
        cung_t2 = Arc(radius=1.18, start_angle=-PI / 2, angle=ang_b + PI / 2, color=XANH, stroke_width=4.5).move_arc_center_to(pM_now)
        pt_goc = MathTex(r"\alpha", r"=", r"\theta_2", r"-", r"\theta_1", font_size=54 * 1.9).move_to(DOWN * 2.15)
        pt_goc[0].set_color(VANG)
        pt_goc[2].set_color(XANH)
        pt_goc[4].set_color(LUC)
        self.am("ding")
        self.play(Create(cung_t2), Create(cung_t1), Write(pt_goc), run_time=0.7)

        self.den("s11")
        ngoac_hb = BraceBetweenPoints(
            [pH[0], Y_B - 0.96, 0], [pB[0], Y_B - 0.96, 0], DOWN, color=XANH,
        )
        l_hb = chu("16,32 m", co=34, mau=XANH, dam=True).next_to(ngoac_hb, DOWN, buff=0.06)
        tan_1 = tex(r"\tan\theta_1 = \frac{9}{x}", co=44, mau=LUC)
        tan_2 = tex(r"\tan\theta_2 = \frac{16,32}{x}", co=44, mau=XANH)
        hai_tan = hang(tan_1, tan_2, buff=0.65).next_to(pt_goc, DOWN, buff=0.55)
        self.play(
            FadeIn(VGroup(ngoac_hb, l_hb)),
            pt_goc.animate.shift(DOWN * 0.45),
            run_time=0.35,
        )
        hai_tan.next_to(pt_goc, DOWN, buff=0.5)
        self.am("pop")
        self.play(Write(tan_1), Write(tan_2), run_time=0.65)

        # ---------------------------------------------------------------- s12 - s14: công thức tan hiệu
        self.den("s12")
        pt_tan = tex(r"\tan\alpha = \tan(\theta_2 - \theta_1)", co=48, mau=VANG).move_to(pt_goc)
        self.play(ReplacementTransform(pt_goc, pt_tan), run_time=0.55)

        self.den("s13")
        ct_hieu = tex(
            r"\tan\alpha = \frac{\tan\theta_2 - \tan\theta_1}{1 + \tan\theta_2 \tan\theta_1}",
            co=44, mau=TRANG,
        ).move_to(DOWN * 2.55)
        self.play(ReplacementTransform(pt_tan, ct_hieu), run_time=0.6)

        self.den("s13", 0.55)
        ct_thay = tex(
            r"\tan\alpha = \frac{\frac{16,32}{x} - \frac{9}{x}}{1 + \frac{16,32}{x} \cdot \frac{9}{x}}",
            co=44, mau=TRANG,
        ).move_to(DOWN * 2.75)
        self.play(FadeOut(hai_tan), ReplacementTransform(ct_hieu, ct_thay), run_time=0.65)

        self.den("s14")
        ct_gon = tex(
            r"\tan\alpha = \frac{7,32}{x + \frac{146,88}{x}}",
            co=52, mau=VANG,
        ).move_to(DOWN * 2.95)
        self.am("ding")
        self.play(ReplacementTransform(ct_thay, ct_gon), run_time=0.7)

        # ---------------------------------------------------------------- s15 - s17: Cô-si & đáp số
        self.den("s15")
        mau_min = chu("tử không đổi → mẫu nhỏ nhất", co=42, mau=XANH, dam=True).next_to(ct_gon, DOWN, buff=0.45)
        self.hien(mau_min, am="pop", run_time=0.4)

        self.den("s16")
        self.play(FadeOut(mau_min), ct_gon.animate.move_to(DOWN * 2.25), run_time=0.3)
        cosi = VGroup(
            tex(r"x + \frac{146,88}{x} \ge 2\sqrt{x \cdot \frac{146,88}{x}}", co=46, mau=TRANG),
            tex(r"= 2\sqrt{146,88}", co=46, mau=TRANG),
        ).arrange(DOWN, buff=0.2).next_to(ct_gon, DOWN, buff=0.45)
        self.am("pop")
        self.play(Write(cosi), run_time=0.8)

        self.den("s17")
        self.play(FadeOut(VGroup(ct_gon, cosi)), run_time=0.25)
        dau_bang = tex(r"x^2 = 9 \cdot 16,32 = 146,88", co=48, mau=VANG).move_to(DOWN * 2.25)
        self.am("ding")
        self.play(Write(dau_bang), run_time=0.65)

        self.den("s17", 0.58)
        kq_nhom = hang(
            tex(r"x = \sqrt{146,88} \approx 12,1", co=48, mau=VANG),
            chu("m", co=46, mau=VANG, dam=True),
            buff=0.14,
        ).next_to(dau_bang, DOWN, buff=0.55)
        khung_kq = SurroundingRectangle(kq_nhom, color=VANG, buff=0.18, corner_radius=0.12, stroke_width=4)
        self.am("cao_trao")
        self.play(
            FadeOut(VGroup(tg_hmb, tg_hma, cung_t1, cung_t2)),
            x_val.animate.set_value(X_OPT),
            FadeIn(kq_nhom),
            Create(khung_kq),
            run_time=0.8,
        )

        # ---------------------------------------------------------------- s18 - s20: kiểm chứng đường tròn
        self.den("s18")
        he_thuc = tex(r"HM^2 = HA \cdot HB", co=56, mau=VANG).move_to(DOWN * 2.45)
        self.play(
            FadeOut(VGroup(kq_nhom, khung_kq)),
            ReplacementTransform(dau_bang, he_thuc),
            run_time=0.6,
        )
        self.play(
            Indicate(doan_hm, color=VANG),
            Indicate(doan_ha, color=XANH),
            run_time=0.55,
        )

        self.den("s19")
        tam_i = p_san((9.0 + 16.32) / 2.0, X_OPT)
        ban_kinh = ((9.0 + 16.32) / 2.0) * S
        duong_tron = Circle(radius=ban_kinh, color=LUC, stroke_width=4.5).move_to(tam_i)
        chu_tiep = chu("Tiếp điểm M → góc sút lớn nhất (16,8°)", co=44, mau=LUC, dam=True).next_to(he_thuc, DOWN, buff=0.55)
        self.am("ding")
        self.play(Create(duong_tron), run_time=0.9)
        self.play(Flash(p_san(0, X_OPT), color=VANG, line_length=0.28), FadeIn(chu_tiep), run_time=0.45)

        self.den("s20")
        self.play(FadeOut(VGroup(he_thuc, chu_tiep)), run_time=0.25)
        so_goc_sau = always_redraw(lambda: chu(
            f"Góc sút α ≈ {so(goc_alpha_deg(x_val.get_value()), 1)}°",
            co=52, mau=mau_sut["c"], dam=True,
        ).move_to(DOWN * 2.55))
        ngoai_txt = chu("Nằm ngoài đường tròn → góc nhỏ đi", co=42, mau=DO, dam=True).next_to(so_goc_sau, DOWN, buff=0.45)
        self.add(so_goc_sau)
        mau_sut["c"] = DO
        self.play(x_val.animate.set_value(18.5), FadeIn(ngoai_txt), run_time=0.85)
        self.play(x_val.animate.set_value(6.5), run_time=0.95)
        mau_sut["c"] = VANG
        self.play(x_val.animate.set_value(X_OPT), FadeOut(ngoai_txt), run_time=0.65)

        # ---------------------------------------------------------------- s21 - s22: câu hỏi biến thể
        self.den("s21")
        self.sang()
        # Hình minh họa nhỏ gọn cho biến thể 4 m
        y_k = 2.6
        b_ngang = Line([-3.2, y_k, 0], [3.2, y_k, 0], color=TRANG, stroke_width=3.5)
        d_chay = DashedLine([-1.8, y_k, 0], [-1.8, y_k + 2.4, 0], color=VANG, stroke_width=3)
        khung_k = Line([-0.2, y_k, 0], [2.4, y_k, 0], color=XANH, stroke_width=8)
        doan_4 = Line([-1.8, y_k, 0], [-0.2, y_k, 0], color=VANG, stroke_width=6)
        dot_m = Dot([-1.8, y_k + 1.8, 0], radius=0.11, color=VANG)
        t1 = Line(dot_m.get_center(), [-0.2, y_k, 0], color=VANG, stroke_width=3)
        t2 = Line(dot_m.get_center(), [2.4, y_k, 0], color=VANG, stroke_width=3)
        n_4 = chu("4 m", co=36, mau=VANG, dam=True).next_to(doan_4, DOWN, buff=0.2)
        n_732 = chu("7,32 m", co=36, mau=XANH, dam=True).next_to(khung_k, DOWN, buff=0.2)
        n_x = chu("x = ?", co=38, mau=VANG, dam=True).next_to(d_chay, LEFT, buff=0.2)
        hinh_ket = VGroup(b_ngang, d_chay, doan_4, khung_k, t1, t2, dot_m, n_4, n_732, n_x)

        hoi = khoi([
            "Chạy cách cột dọc 4 m thì",
            "đứng cách biên ngang bao nhiêu mét?",
        ], co=46, dam=True).move_to(DOWN * 0.55)
        self.play(FadeIn(hinh_ket), FadeIn(hoi, shift=UP * 0.2), run_time=0.6)

        self.den("s22")
        self.hien(the("Cùng bình luận nhé!", VANG, co=54).next_to(hoi, DOWN, buff=0.8), am="ding")
