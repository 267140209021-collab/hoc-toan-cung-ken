"""Video: Tốc độ dâng nước trong bể hình nón ngược (đạo hàm hàm hợp)."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
from ken_video import *     # noqa: E402,F403

Y_DAY = 0.2
TY_LE = 1.1                 # 1 m thực tế = 1,1 đơn vị Manim
H_BE = 4.0 * TY_LE          # 4,4
R_BE = 2.0 * TY_LE          # 2,2
Y_MIENG = Y_DAY + H_BE      # 4,6
MAU_MAT = "#9BB8FF"


def mtex(*parts, co=50, mau=TRANG):
    """MathTex nhiều mảnh (dùng cho TransformMatchingTex), giữ chuẩn cỡ chữ và dấu phẩy Việt."""
    ds = [re.sub(r"(?<=\d),(?=\d)", "{,}", p) for p in parts]
    t = MathTex(*ds, font_size=co * 1.9, color=mau)
    if t.width > 7.6:
        t.scale_to_fit_width(7.6)
    return t


def toa_do_nuoc(h):
    """Trả về (y mặt nước, bán kính mặt nước) ứng với chiều cao h (m)."""
    h_cl = max(0.18, min(3.95, h))
    return Y_DAY + TY_LE * h_cl, 0.5 * TY_LE * h_cl


class BeNonNuoc(KenVideo):

    def _tao_be(self):
        """Khung bể nón ngược và vòi nước ở trên."""
        trai = Line([-R_BE, Y_MIENG, 0], [0, Y_DAY, 0], color=TRANG, stroke_width=4.5)
        phai = Line([R_BE, Y_MIENG, 0], [0, Y_DAY, 0], color=TRANG, stroke_width=4.5)
        mieng = Ellipse(width=2 * R_BE, height=0.42, color=TRANG, stroke_width=4).move_to([0, Y_MIENG, 0])
        voi = RoundedRectangle(corner_radius=0.06, width=0.5, height=0.35, color=XAM,
                               fill_color=XAM, fill_opacity=0.9, stroke_width=2).move_to([0, 5.75, 0])
        self.be = VGroup(trai, phai, mieng, voi)

    def _tao_nuoc(self, h_tr, mau_mat_tr):
        """Khối nước, mặt thoáng elip và dòng nước chảy tự cập nhật theo h_tr."""
        def ve_khoi():
            yw, rw = toa_do_nuoc(h_tr.get_value())
            return Polygon(
                [0, Y_DAY, 0], [-rw, yw, 0], [rw, yw, 0],
                color=XANH, fill_color=XANH, fill_opacity=0.5, stroke_width=0,
            )

        def ve_mat():
            yw, rw = toa_do_nuoc(h_tr.get_value())
            co_v = mau_mat_tr.get_value() > 0.5
            mau_vien = LUC if mau_mat_tr.get_value() > 1.5 else (VANG if co_v else MAU_MAT)
            mau_to = LUC if mau_mat_tr.get_value() > 1.5 else (VANG if co_v else MAU_MAT)
            do_dam = 0.72 if mau_mat_tr.get_value() > 0.5 else 0.82
            return Ellipse(
                width=2 * rw, height=max(0.08, 0.24 * rw),
                color=mau_vien, fill_color=mau_to, fill_opacity=do_dam,
                stroke_width=3.5 if co_v else 2.2,
            ).move_to([0, yw, 0])

        def ve_dong():
            yw, _ = toa_do_nuoc(h_tr.get_value())
            return Line([0, 5.56, 0], [0, yw, 0], color=MAU_MAT, stroke_width=6)

        self.khoi_nuoc = always_redraw(ve_khoi)
        self.mat_nuoc = always_redraw(ve_mat)
        self.dong_nuoc = always_redraw(ve_dong)

    def _tao_thanh_toc_do(self, h_tr, y_tam=-3.35):
        """Thanh đo tốc độ dâng h'(t) thay đổi trực tiếp theo chiều cao h."""
        khung = Rectangle(width=6.2, height=0.42, color=XAM, stroke_width=3).move_to([0, y_tam, 0])

        def ve_thanh():
            h = max(0.35, h_tr.get_value())
            v = 2.0 / (PI * h * h)
            ti_le = min(1.0, max(0.03, v / 2.2))
            w = 6.2 * ti_le
            return Rectangle(
                width=w, height=0.42, color=VANG, fill_color=VANG, fill_opacity=0.92, stroke_width=0,
            ).move_to([khung.get_left()[0] + w / 2, y_tam, 0])

        def ve_nhan():
            h = max(0.35, h_tr.get_value())
            v = 2.0 / (PI * h * h)
            return chu(f"Tốc độ dâng h'(t): {so(v, 2)} m/phút", co=38, mau=VANG, dam=True).move_to([0, y_tam + 0.62, 0])

        return VGroup(khung), always_redraw(ve_thanh), always_redraw(ve_nhan)

    def noi_dung(self):
        self.h_tr = ValueTracker(0.45)
        self.mau_mat = ValueTracker(0.0)      # 0: xanh, 1: vàng, 2: lục
        self._tao_be()
        self._tao_nuoc(self.h_tr, self.mau_mat)

        self.mo_dau()
        self.dung_de()
        self.lap_cong_thuc()
        self.dao_ham_ham_hop()
        self.ban_chat_mat_thoang()
        self.thay_so_ket()

    # ---------- s01 - s03: Hook chuyển động ngay khung đầu ----------
    def mo_dau(self):
        khung_q = Rectangle(width=6.2, height=0.42, color=XAM, stroke_width=3).move_to([0, -1.65, 0])
        thanh_q = Rectangle(width=3.1, height=0.42, color=XANH, fill_color=XANH, fill_opacity=0.9,
                            stroke_width=0).move_to([khung_q.get_left()[0] + 1.55, -1.65, 0])
        nhan_q = chu("Lưu lượng bơm Q = 0,5 m³/phút", co=38, mau=XANH, dam=True).move_to([0, -1.03, 0])
        self.nhom_q = VGroup(khung_q, thanh_q, nhan_q)

        khung_v, thanh_v, nhan_v = self._tao_thanh_toc_do(self.h_tr, y_tam=-3.35)
        self.nhom_v = VGroup(khung_v, thanh_v, nhan_v)

        self.am("pop")
        self.play(
            FadeIn(self.be), FadeIn(self.khoi_nuoc), FadeIn(self.mat_nuoc), FadeIn(self.dong_nuoc),
            FadeIn(self.nhom_q), FadeIn(khung_v), FadeIn(thanh_v), FadeIn(nhan_v),
            run_time=0.6,
        )
        self.play(self.h_tr.animate.set_value(0.9), run_time=0.9)

        self.den("s02")
        self.h_tr.set_value(0.38)
        self.play(self.h_tr.animate.set_value(1.25), rate_func=rush_from, run_time=1.3)

        self.den("s03")
        self.play(self.h_tr.animate.set_value(3.65), rate_func=rush_from, run_time=1.8)
        self.play(Indicate(thanh_q, color=TRANG), run_time=0.4)

    # ---------- s04 - s07: Dựng đề trực tiếp trên bể ----------
    def dung_de(self):
        self.den("s04")
        self.play(FadeOut(self.nhom_q), FadeOut(self.nhom_v), self.h_tr.animate.set_value(0.7), run_time=0.5)

        doan_r = Line([0, Y_MIENG, 0], [R_BE, Y_MIENG, 0], color=TRANG, stroke_width=4)
        nhan_r = chu("R = 2 m", co=36, mau=TRANG, dam=True).move_to([1.1, Y_MIENG + 0.55, 0])
        duong_h = DashedLine([-2.55, Y_DAY, 0], [-2.55, Y_MIENG, 0], color=XAM, stroke_width=3)
        gach_tren = Line([-2.72, Y_MIENG, 0], [-2.38, Y_MIENG, 0], color=XAM, stroke_width=3)
        gach_duoi = Line([-2.72, Y_DAY, 0], [-2.38, Y_DAY, 0], color=XAM, stroke_width=3)
        nhan_h = chu("H = 4 m", co=36, mau=TRANG, dam=True).move_to([-3.05, (Y_DAY + Y_MIENG) / 2, 0])
        self.nhom_kt = VGroup(doan_r, nhan_r, duong_h, gach_tren, gach_duoi, nhan_h)
        self.am("pop")
        self.play(FadeIn(self.nhom_kt), run_time=0.6)

        self.den("s05")
        self.nhan_q_voi = chu("Q = 0,5 m³/phút", co=36, mau=XANH, dam=True).move_to([-2.0, 5.6, 0])
        self.hien(self.nhan_q_voi, am="pop", run_time=0.45)

        self.den("s06")
        self.mau_mat.set_value(1.0)
        self.play(self.h_tr.animate.set_value(1.0), run_time=0.6)
        yw1, rw1 = toa_do_nuoc(1.0)
        vach_1 = DashedLine([rw1, yw1, 0], [1.65, yw1, 0], color=VANG, stroke_width=3)
        self.nhan_h1 = chu("h = 1 m", co=36, mau=VANG, dam=True).move_to([2.55, yw1, 0])
        self.vach_1 = vach_1
        mui_len = Arrow([0, yw1, 0], [0, yw1 + 1.05, 0], buff=0, color=VANG, stroke_width=5,
                        max_tip_length_to_length_ratio=0.22)
        hoi_v = tex(r"h'(t) = ?", co=42, mau=VANG).move_to([2.45, yw1 + 1.05, 0])
        self.nhom_hoi_de = VGroup(mui_len, hoi_v)
        self.am("bup")
        self.play(Create(vach_1), FadeIn(self.nhan_h1), GrowArrow(mui_len), Write(hoi_v), run_time=0.65)

        self.den("s07")
        the_lon = the("> 0,5", VANG, co=44).move_to([-1.65, -2.0, 0])
        the_nho = the("< 0,5", XANH, co=44).move_to([1.65, -2.0, 0])
        hoi_doan = chu("Tốc độ lúc h = 1 m?", co=44, dam=True).move_to([0, -1.0, 0])
        self.nhom_doan = VGroup(hoi_doan, the_lon, the_nho)
        self.am("pop")
        self.play(FadeIn(self.nhom_doan, shift=UP * 0.2), run_time=0.45)
        self.play(Indicate(the_lon, scale_factor=1.08), Indicate(the_nho, scale_factor=1.08), run_time=0.6)

    # ---------- s08 - s12: Công thức thể tích & tam giác đồng dạng ----------
    def lap_cong_thuc(self):
        self.den("s08")
        self.mau_mat.set_value(0.0)
        self.play(
            FadeOut(self.nhom_doan), FadeOut(self.nhom_hoi_de), FadeOut(self.vach_1), FadeOut(self.nhan_h1),
            self.h_tr.animate.set_value(2.2),
            run_time=0.55,
        )
        yw, rw = toa_do_nuoc(2.2)
        doan_rn = Line([0, yw, 0], [rw, yw, 0], color=XANH, stroke_width=4.5)
        self.lbl_r = tex("r", co=42, mau=XANH).move_to([rw / 2, yw + 0.38, 0])
        doan_hn = Line([0, Y_DAY, 0], [0, yw, 0], color=VANG, stroke_width=4.5)
        self.lbl_h = tex("h", co=42, mau=VANG).move_to([-0.38, (Y_DAY + yw) / 2, 0])
        self.nhom_rh = VGroup(doan_rn, self.lbl_r, doan_hn, self.lbl_h)
        self.am("pop")
        self.play(Create(doan_rn), Create(doan_hn), FadeIn(self.lbl_r), FadeIn(self.lbl_h), run_time=0.55)

        self.den("s09")
        self.ct_v = mtex(r"V", r"=", r"\frac{1}{3}\pi", r"r", r"^2", r"h", co=52).move_to([0, -1.25, 0])
        self.ct_v[3].set_color(XANH)
        self.ct_v[5].set_color(VANG)
        self.play(
            Write(self.ct_v[0:3]),
            TransformFromCopy(self.lbl_r, self.ct_v[3]),
            Write(self.ct_v[4]),
            TransformFromCopy(self.lbl_h, self.ct_v[5]),
            run_time=0.75,
        )
        self.play(Indicate(self.ct_v[3], color=XANH), Indicate(self.ct_v[5], color=VANG), run_time=0.45)

        self.den("s10")
        tg_lon = Polygon([0, Y_DAY, 0], [0, Y_MIENG, 0], [R_BE, Y_MIENG, 0],
                         color=TRANG, stroke_width=5, fill_opacity=0)
        tg_nho = Polygon([0, Y_DAY, 0], [0, yw, 0], [rw, yw, 0],
                         color=VANG, stroke_width=5, fill_color=VANG, fill_opacity=0.22)
        self.nhom_tg = VGroup(tg_lon, tg_nho)
        self.am("bup")
        self.play(Create(tg_lon), FadeIn(tg_nho), run_time=0.6)

        self.den("s11")
        ti_so = mtex(r"\frac{r}{h}", r"=", r"\frac{2}{4}", co=50).next_to(self.ct_v, DOWN, buff=0.6)
        self.play(Write(ti_so), run_time=0.55)
        self.rut_r = mtex(r"r", r"=", r"\frac{h}{2}", co=52, mau=LUC).move_to(ti_so)
        self.am("ding")
        self.play(TransformMatchingTex(ti_so, self.rut_r), run_time=0.5)

        self.den("s12")
        ct_v2 = mtex(r"V", r"=", r"\frac{1}{3}\pi", r"\left(\frac{h}{2}\right)", r"^2", r"h", co=48).move_to(self.ct_v)
        ct_v2[3].set_color(LUC)
        self.play(TransformMatchingTex(self.ct_v, ct_v2), run_time=0.55)
        self.ct_v = mtex(r"V", r"=", r"\frac{\pi}{12}", r"h^3", co=54, mau=VANG).move_to(ct_v2)
        self.am("ding")
        self.play(
            TransformMatchingTex(ct_v2, self.ct_v),
            FadeOut(self.nhom_tg), FadeOut(self.rut_r), FadeOut(self.nhom_rh),
            run_time=0.55,
        )

    # ---------- s13 - s17: Bẫy thay số sớm & đạo hàm hàm hợp (đọc nhanh -> run_time gọn) ----------
    def dao_ham_ham_hop(self):
        self.den("s13")
        sai = tex(r"h = 1 \Rightarrow V = \frac{\pi}{12}", co=46, mau=XAM).next_to(self.ct_v, DOWN, buff=0.6)
        self.play(Write(sai), run_time=0.45)

        self.den("s14")
        sai2 = tex(r"V = \frac{\pi}{12} \Rightarrow V' = 0", co=46, mau=DO).move_to(sai)
        self.play(ReplacementTransform(sai, sai2), run_time=0.35)
        gach = Cross(sai2, stroke_color=DO, stroke_width=6)
        self.am("bup")
        self.play(Create(gach), run_time=0.3)

        self.den("s15")
        self.play(FadeOut(VGroup(sai2, gach)), self.h_tr.animate.set_value(2.7), run_time=0.4)
        ct_vt = mtex(r"V(t)", r"=", r"\frac{\pi}{12}", r"[h(t)]^3", co=50, mau=TRANG).move_to(self.ct_v)
        self.play(TransformMatchingTex(self.ct_v, ct_vt), run_time=0.4)
        self.ct_v = ct_vt

        self.den("s16")
        dh1 = mtex(r"V'(t)", r"=", r"\frac{\pi}{12}\cdot 3h^2", r"\cdot", r"h'(t)", co=44).next_to(self.ct_v, DOWN, buff=0.55)
        self.play(Write(dh1), run_time=0.45)
        self.dh = mtex(r"V'(t)", r"=", r"\frac{\pi}{4}h^2", r"\cdot", r"h'(t)", co=50).move_to(dh1)
        self.dh[4].set_color(VANG)
        self.play(TransformMatchingTex(dh1, self.dh), run_time=0.4)

        self.den("s17")
        self.nhac_hop = chu("đạo hàm hàm hợp", co=38, mau=VANG, dam=True).next_to(self.dh, DOWN, buff=0.45)
        self.am("bup")
        self.play(Indicate(self.dh[4], color=VANG, scale_factor=1.2), FadeIn(self.nhac_hop, shift=UP * 0.15), run_time=0.45)

    # ---------- s18 - s22: Bản chất trực quan S(h) ----------
    def ban_chat_mat_thoang(self):
        self.den("s18")
        self.play(
            FadeOut(self.ct_v), FadeOut(self.nhac_hop),
            self.dh.animate.move_to([0, -1.15, 0]),
            run_time=0.45,
        )
        self.play(self.dh[2].animate.set_color(LUC), Indicate(self.dh[2], color=LUC, scale_factor=1.18), run_time=0.5)

        self.den("s19")
        self.mau_mat.set_value(2.0)
        self.play(self.h_tr.animate.set_value(1.8), run_time=0.55)
        yw, rw = toa_do_nuoc(1.8)
        doan_rm = Line([0, yw, 0], [rw, yw, 0], color=TRANG, stroke_width=4)
        lbl_rm = tex(r"r = \frac{h}{2}", co=38, mau=LUC).move_to([rw + 1.15, yw, 0])
        self.nhom_mat = VGroup(doan_rm, lbl_rm)
        self.am("pop")
        self.play(Create(doan_rm), FadeIn(lbl_rm), run_time=0.45)

        self.den("s20")
        self.ct_s = mtex(r"S(h)", r"=", r"\pi r^2", r"=", r"\frac{\pi}{4}h^2", co=46, mau=LUC).next_to(self.dh, DOWN, buff=0.6)
        self.am("ding")
        self.play(Write(self.ct_s), run_time=0.65)

        self.den("s21")
        ct_q = mtex(r"Q", r"=", r"S(h)", r"\cdot", r"h'(t)", co=50).move_to(self.ct_s)
        ct_q[0].set_color(XANH)
        ct_q[2].set_color(LUC)
        ct_q[4].set_color(VANG)
        self.play(TransformMatchingTex(self.ct_s, ct_q), run_time=0.5)
        self.ct_tyle = mtex(r"h'(t)", r"=", r"\frac{Q}{S(h)}", co=54, mau=VANG).move_to(ct_q)
        self.am("ding")
        self.play(TransformMatchingTex(ct_q, self.ct_tyle), run_time=0.5)

        self.den("s22")
        self.play(FadeOut(self.nhom_mat), run_time=0.25)
        self.h_tr.set_value(0.65)
        self.play(self.ct_tyle.animate.shift(UP * 0.9), run_time=0.25)
        khung_v2, thanh_v2, nhan_v2 = self._tao_thanh_toc_do(self.h_tr, y_tam=-5.2)
        self.nhom_v2 = VGroup(khung_v2, thanh_v2, nhan_v2)
        # thanh/nhãn tự vẽ lại theo h nên thêm thẳng, chỉ hiện dần khung
        self.add(thanh_v2, nhan_v2)
        self.play(FadeIn(khung_v2), run_time=0.35)
        self.play(self.h_tr.animate.set_value(3.5), rate_func=rush_from, run_time=1.8)

    # ---------- s23 - s26: Thay số, đáp số & câu hỏi biến thể ----------
    def thay_so_ket(self):
        self.den("s23")
        self.mau_mat.set_value(1.0)
        self.play(
            FadeOut(self.ct_tyle), FadeOut(self.nhom_v2),
            self.h_tr.animate.set_value(1.0),
            run_time=0.55,
        )
        yw1, rw1 = toa_do_nuoc(1.0)
        vach_1 = DashedLine([rw1, yw1, 0], [1.65, yw1, 0], color=VANG, stroke_width=3)
        nhan_h1 = chu("h = 1 m", co=36, mau=VANG, dam=True).move_to([2.55, yw1, 0])
        self.thay = mtex(r"0,5", r"=", r"\frac{\pi}{4}", r"\cdot", r"1^2", r"\cdot", r"h'(t)", co=48).next_to(self.dh, DOWN, buff=0.6)
        self.thay[0].set_color(XANH)
        self.thay[4].set_color(VANG)
        self.thay[6].set_color(VANG)
        self.am("pop")
        self.play(Create(vach_1), FadeIn(nhan_h1), Write(self.thay), run_time=0.65)

        self.den("s24")
        kq_tex = tex(r"h'(t) = \frac{2}{\pi} \approx 0,64", co=52, mau=VANG)
        kq_dv = chu("m/phút", co=44, mau=VANG, dam=True)
        kq = hang(kq_tex, kq_dv, buff=0.2).next_to(self.thay, DOWN, buff=0.65)
        khung_kq = SurroundingRectangle(kq, color=VANG, buff=0.22, corner_radius=0.12, stroke_width=4)
        mui_kq = Arrow([0, yw1, 0], [0, yw1 + 1.05, 0], buff=0, color=VANG, stroke_width=5,
                       max_tip_length_to_length_ratio=0.22)
        nhan_kq_be = chu("0,64 m/phút", co=36, mau=VANG, dam=True).move_to([2.55, yw1 + 1.05, 0])
        self.am("ding")
        self.play(Write(kq_tex), FadeIn(kq_dv), Create(khung_kq), GrowArrow(mui_kq), FadeIn(nhan_kq_be), run_time=0.75)

        self.den("s25")
        self.play(
            FadeOut(VGroup(self.dh, self.thay, kq, khung_kq, mui_kq, nhan_kq_be, vach_1, nhan_h1)),
            self.h_tr.animate.set_value(2.0),
            run_time=0.65,
        )
        yw2, rw2 = toa_do_nuoc(2.0)
        vach_2 = DashedLine([rw2, yw2, 0], [2.1, yw2, 0], color=VANG, stroke_width=3)
        nhan_h2 = chu("h = 2 m", co=36, mau=VANG, dam=True).move_to([2.95, yw2, 0])
        hoi_ket = khoi([
            "Mực nước cao 2 m (gấp đôi)",
            "tốc độ dâng giảm mấy lần?",
        ], co=48, dam=True).move_to([0, -1.75, 0])
        self.am("bup")
        self.play(Create(vach_2), FadeIn(nhan_h2), FadeIn(hoi_ket, shift=UP * 0.2), run_time=0.6)

        self.den("s26")
        self.hien(the("Cùng bình luận nhé!", VANG, co=52).move_to([0, -3.85, 0]), am="ding", run_time=0.45)
