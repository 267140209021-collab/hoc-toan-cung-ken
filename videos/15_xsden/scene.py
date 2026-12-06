"""Video: Mạch điện 4 công tắc — xác suất có điều kiện K1 đóng khi đèn sáng."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
from ken_video import *     # noqa: E402,F403

Y_GIUA = 2.55
Y_TREN_M = 3.80
Y_DUOI_M = 1.30
X_NGUON = -3.60
X_TRAI = -2.65
X_PHAI = 1.85
X_DEN = 3.05

# Tọa độ 4 công tắc: (x_dau, x_cuoi, y, ten_latex)
CONG_TAC = [
    (-1.85, -0.85, Y_TREN_M, "K_1"),
    (0.05, 1.05, Y_TREN_M, "K_2"),
    (-1.85, -0.85, Y_DUOI_M, "K_3"),
    (0.05, 1.05, Y_DUOI_M, "K_4"),
]


class MachDienCongTac(KenVideo):

    def tao_mach(self):
        """Dựng sơ đồ mạch 2 nhánh song song và bóng đèn."""
        # Dây nguồn vào và dây ra đèn
        self.day_vao = Line([X_NGUON, Y_GIUA, 0], [X_TRAI, Y_GIUA, 0], color=XAM, stroke_width=5)
        self.day_ra = Line([X_PHAI, Y_GIUA, 0], [X_DEN - 0.45, Y_GIUA, 0], color=XAM, stroke_width=5)
        self.day_cuoi = Line([X_DEN + 0.45, Y_GIUA, 0], [3.75, Y_GIUA, 0], color=XAM, stroke_width=5)
        self.nut_trai = Dot([X_TRAI, Y_GIUA, 0], radius=0.08, color=TRANG)
        self.nut_phai = Dot([X_PHAI, Y_GIUA, 0], radius=0.08, color=TRANG)

        # Dây nhánh trên (3 đoạn quanh K1, K2)
        self.day_tren = VGroup(
            VMobject(color=XAM, stroke_width=5).set_points_as_corners([
                [X_TRAI, Y_GIUA, 0], [X_TRAI, Y_TREN_M, 0], [-1.85, Y_TREN_M, 0]
            ]),
            Line([-0.85, Y_TREN_M, 0], [0.05, Y_TREN_M, 0], color=XAM, stroke_width=5),
            VMobject(color=XAM, stroke_width=5).set_points_as_corners([
                [1.05, Y_TREN_M, 0], [X_PHAI, Y_TREN_M, 0], [X_PHAI, Y_GIUA, 0]
            ]),
        )

        # Dây nhánh dưới (3 đoạn quanh K3, K4)
        self.day_duoi = VGroup(
            VMobject(color=XAM, stroke_width=5).set_points_as_corners([
                [X_TRAI, Y_GIUA, 0], [X_TRAI, Y_DUOI_M, 0], [-1.85, Y_DUOI_M, 0]
            ]),
            Line([-0.85, Y_DUOI_M, 0], [0.05, Y_DUOI_M, 0], color=XAM, stroke_width=5),
            VMobject(color=XAM, stroke_width=5).set_points_as_corners([
                [1.05, Y_DUOI_M, 0], [X_PHAI, Y_DUOI_M, 0], [X_PHAI, Y_GIUA, 0]
            ]),
        )

        # 4 công tắc
        self.ct = []
        nhom_ct = VGroup()
        for x1, x2, y, ten in CONG_TAC:
            d1 = Dot([x1, y, 0], radius=0.08, color=TRANG)
            d2 = Dot([x2, y, 0], radius=0.08, color=TRANG)
            can = Line([x1, y, 0], [x2, y, 0], color=LUC, stroke_width=6)
            nhan = tex(ten, co=36, mau=TRANG).move_to([(x1 + x2) / 2, y - 0.45, 0])
            self.ct.append({"x1": x1, "x2": x2, "y": y, "d1": d1, "d2": d2, "can": can, "nhan": nhan})
            nhom_ct.add(d1, d2, can, nhan)

        # Bóng đèn
        tam_den = np.array([X_DEN, Y_GIUA, 0])
        self.bong = Circle(radius=0.45, color=TRANG, stroke_width=4, fill_color=O_TOI, fill_opacity=0.95).move_to(tam_den)
        cheo1 = Line(tam_den + UL * 0.24, tam_den + DR * 0.24, color=TRANG, stroke_width=3)
        cheo2 = Line(tam_den + UR * 0.24, tam_den + DL * 0.24, color=TRANG, stroke_width=3)
        self.ruot_den = VGroup(cheo1, cheo2)

        hao1 = Circle(radius=0.66, color=VANG, fill_color=VANG, fill_opacity=0.22, stroke_width=0).move_to(tam_den)
        hao2 = Circle(radius=0.88, color=VANG, fill_color=VANG, fill_opacity=0.10, stroke_width=0).move_to(tam_den)
        tia = VGroup(*[
            Line(
                tam_den + 0.56 * np.array([np.cos(g), np.sin(g), 0]),
                tam_den + 0.78 * np.array([np.cos(g), np.sin(g), 0]),
                color=VANG, stroke_width=3.5,
            )
            for g in np.linspace(0, TAU, 8, endpoint=False)
        ])
        self.sang_den = VGroup(hao2, hao1, tia).set_opacity(0)

        self.mach = VGroup(
            self.sang_den,
            self.day_vao, self.day_ra, self.day_cuoi,
            self.day_tren, self.day_duoi,
            self.nut_trai, self.nut_phai,
            nhom_ct,
            self.bong, self.ruot_den,
        )

    def dat_trang_thai(self, tt, run_time=0.45, mau_k1=None, mo_nhanh=None):
        """Chuyển trạng thái 4 công tắc (True=đóng, False=hở) và cập nhật màu dây + đèn."""
        tren_thong = tt[0] and tt[1]
        duoi_thong = tt[2] and tt[3]
        den_sang = tren_thong or duoi_thong

        anims = []
        for i, dong in enumerate(tt):
            c = self.ct[i]
            p1 = np.array([c["x1"], c["y"], 0])
            if dong:
                p2 = np.array([c["x2"], c["y"], 0])
                mau = LUC if ((i < 2 and tren_thong) or (i >= 2 and duoi_thong)) else TRANG
            else:
                goc = 0.54
                dai = c["x2"] - c["x1"]
                p2 = p1 + np.array([dai * np.cos(goc), dai * np.sin(goc), 0])
                mau = DO
            if i == 0 and mau_k1 is not None:
                mau = mau_k1
            anims.append(c["can"].animate.put_start_and_end_on(p1, p2).set_color(mau))

        mau_tren = LUC if tren_thong else (DO if mo_nhanh == "do_ca_hai" else XAM)
        mau_duoi = LUC if duoi_thong else (DO if mo_nhanh == "do_ca_hai" else XAM)
        mau_chung = LUC if den_sang else (DO if mo_nhanh == "do_ca_hai" else XAM)

        op_tren = 0.35 if mo_nhanh == "mo_tren" else 1.0
        op_duoi = 0.35 if mo_nhanh == "mo_duoi" else 1.0

        anims.extend([
            self.day_tren.animate.set_color(mau_tren).set_stroke(opacity=op_tren),
            self.day_duoi.animate.set_color(mau_duoi).set_stroke(opacity=op_duoi),
            self.day_vao.animate.set_color(mau_chung),
            self.day_ra.animate.set_color(mau_chung),
            self.day_cuoi.animate.set_color(mau_chung),
        ])

        if den_sang:
            anims.extend([
                self.bong.animate.set_fill(VANG, opacity=0.88).set_stroke(VANG),
                self.ruot_den.animate.set_color(NEN),
                self.sang_den.animate.set_opacity(1),
            ])
        else:
            anims.extend([
                self.bong.animate.set_fill(O_TOI, opacity=0.95).set_stroke(XAM),
                self.ruot_den.animate.set_color(XAM),
                self.sang_den.animate.set_opacity(0),
            ])

        self.play(*anims, run_time=run_time)

    def chay_dong_duoi(self, run_time=0.65):
        """Chấm sáng chạy dọc nhánh dưới vào bóng đèn."""
        duong = VMobject().set_points_as_corners([
            [X_NGUON, Y_GIUA, 0], [X_TRAI, Y_GIUA, 0], [X_TRAI, Y_DUOI_M, 0],
            [X_PHAI, Y_DUOI_M, 0], [X_PHAI, Y_GIUA, 0], [X_DEN - 0.45, Y_GIUA, 0],
        ])
        cham = Dot(radius=0.11, color=VANG).move_to([X_NGUON, Y_GIUA, 0])
        self.add(cham)
        self.play(MoveAlongPath(cham, duong), run_time=run_time, rate_func=linear)
        self.remove(cham)

    def noi_dung(self):
        self.tao_mach()

        # ---------- s01 - s05: Giới thiệu mạch và câu hỏi ----------
        self.den("s01")
        self.am("pop")
        self.play(FadeIn(self.mach, shift=UP * 0.2), run_time=0.55)
        self.dat_trang_thai((True, True, False, True), run_time=0.45)

        nhan_08 = VGroup(
            tex("0,8", co=34, mau=XANH).move_to([-1.35, Y_TREN_M + 0.72, 0]),
            tex("0,8", co=34, mau=XANH).move_to([0.55, Y_TREN_M + 0.72, 0]),
            tex("0,8", co=34, mau=XANH).move_to([-1.35, Y_DUOI_M + 0.72, 0]),
            tex("0,8", co=34, mau=XANH).move_to([0.55, Y_DUOI_M + 0.72, 0]),
        )
        self.den("s01", 0.55)
        self.play(FadeIn(nhan_08), run_time=0.4)

        self.den("s02")
        vong_k1 = Circle(radius=0.52, color=VANG, stroke_width=4.5).move_to([-1.35, Y_TREN_M, 0])
        hoi_tren = hang(
            chu("Đèn sáng →", co=44, mau=VANG, dam=True),
            tex(r"P(K_1 \mid M) = ?", co=48, mau=VANG),
        ).move_to(UP * 5.6)
        self.am("bup")
        self.play(Create(vong_k1), FadeIn(hoi_tren, shift=UP * 0.15), run_time=0.55)

        self.den("s03")
        thanh_doan = Line(LEFT * 2.6, RIGHT * 2.6, color=XAM, stroke_width=5).move_to(DOWN * 1.8)
        moc_trai = tex("0,8", co=44, mau=TRANG).next_to(thanh_doan.get_left(), DOWN, buff=0.35)
        moc_phai = tex("> 0,8", co=44, mau=VANG).next_to(thanh_doan.get_right(), DOWN, buff=0.35)
        kim = Triangle(color=VANG, fill_color=VANG, fill_opacity=1).scale(0.22).rotate(PI).next_to(thanh_doan.get_left(), UP, buff=0.12)
        doan_txt = chu("Bạn đoán thử?", co=46, dam=True).next_to(thanh_doan, UP, buff=0.75)
        nhom_doan = VGroup(doan_txt, thanh_doan, moc_trai, moc_phai, kim)
        self.play(FadeIn(nhom_doan), run_time=0.4)
        self.play(kim.animate.next_to(thanh_doan.get_right(), UP, buff=0.12), run_time=0.45)
        self.play(kim.animate.next_to(thanh_doan.get_center(), UP, buff=0.12), run_time=0.35)

        self.den("s04")
        self.play(FadeOut(nhom_doan), FadeOut(vong_k1), FadeOut(nhan_08), run_time=0.35)
        self.play(Indicate(self.day_tren, color=XANH), Indicate(self.day_duoi, color=XANH), run_time=0.45)

        self.den("s05")
        self.dat_trang_thai((True, True, False, False), run_time=0.4)
        self.dat_trang_thai((False, False, True, True), run_time=0.4)

        # ---------- s06 - s13: Tính P(M) bằng biến cố đối ----------
        self.den("s06")
        ct_dk = MathTex(r"P(K_1 \mid M)", r"=", r"\frac{P(K_1 \cap M)}{P(M)}", font_size=46 * 1.9, color=TRANG).scale_to_fit_width(7.6).move_to(UP * 5.4)
        gach_mau = Underline(ct_dk[2], color=VANG, stroke_width=4)
        self.am("pop")
        self.play(ReplacementTransform(hoi_tren, ct_dk), Create(gach_mau), run_time=0.55)

        self.den("s07")
        ba_kieu = chu("Trên thông | Dưới thông | Cả hai", co=38, mau=XAM).move_to(DOWN * 1.4)
        self.play(FadeIn(ba_kieu), run_time=0.25)
        self.dat_trang_thai((True, True, False, False), run_time=0.3)
        self.dat_trang_thai((False, False, True, True), run_time=0.3)
        self.dat_trang_thai((True, True, True, True), run_time=0.3)

        self.den("s08")
        self.play(FadeOut(ba_kieu), run_time=0.2)
        self.dat_trang_thai((False, True, True, False), run_time=0.4, mo_nhanh="do_ca_hai")
        tat_hoi = chu("Khi nào đèn tắt hẳn?", co=48, mau=DO, dam=True).move_to(DOWN * 1.3)
        self.hien(tat_hoi, am="pop", run_time=0.35)

        self.den("s09")
        tat_kq = chu("Cả 2 nhánh cùng bị ngắt", co=44, mau=DO).next_to(tat_hoi, DOWN, buff=0.45)
        self.hien(tat_kq, am="bup", run_time=0.35)

        self.den("s10")
        self.play(FadeOut(VGroup(tat_hoi, tat_kq)), run_time=0.25)
        self.dat_trang_thai((True, True, False, False), run_time=0.4)
        n1 = tex("0,8", co=34, mau=LUC).move_to([-1.35, Y_TREN_M + 0.45, 0])
        n2 = tex("0,8", co=34, mau=LUC).move_to([0.55, Y_TREN_M + 0.45, 0])
        eq_thong = hang(
            chu("1 nhánh thông:", co=40, mau=LUC),
            tex(r"0,8 \cdot 0,8 = 0,64", co=44, mau=LUC),
        ).move_to(DOWN * 1.1)
        self.play(FadeIn(n1), FadeIn(n2), run_time=0.3)
        self.am("tick")
        self.play(FadeIn(eq_thong, shift=UP * 0.15), run_time=0.5)

        self.den("s11")
        self.play(FadeOut(VGroup(n1, n2)), run_time=0.2)
        self.dat_trang_thai((False, True, False, True), run_time=0.35, mo_nhanh="do_ca_hai")
        eq_ngat = hang(
            chu("1 nhánh ngắt:", co=40, mau=DO),
            tex(r"1 - 0,64 = 0,36", co=44, mau=DO),
        ).next_to(eq_thong, DOWN, buff=0.45)
        tag_36_t = tex("0,36", co=34, mau=DO).move_to([-0.40, Y_TREN_M + 0.45, 0])
        tag_36_d = tex("0,36", co=34, mau=DO).move_to([-0.40, Y_DUOI_M + 0.45, 0])
        self.am("pop")
        self.play(FadeIn(eq_ngat, shift=UP * 0.15), FadeIn(tag_36_t), FadeIn(tag_36_d), run_time=0.5)

        self.den("s12")
        eq_tat = hang(
            chu("Cả 2 cùng tắt:", co=40, mau=DO),
            tex(r"0,36^2 = 0,1296", co=44, mau=DO),
        ).next_to(eq_ngat, DOWN, buff=0.45)
        self.am("tick")
        self.play(FadeIn(eq_tat, shift=UP * 0.15), run_time=0.5)

        self.den("s13")
        self.dat_trang_thai((True, True, False, True), run_time=0.35)
        eq_pm = tex(r"P(M) = 1 - 0,1296 = 0,8704", co=46, mau=VANG).next_to(eq_tat, DOWN, buff=0.5)
        self.am("ding")
        self.play(Write(eq_pm), run_time=0.65)

        # ---------- s14 - s21: Tính tử số qua biến cố đối (K1 hở, đèn sáng) ----------
        self.den("s14")
        pm_nho = tex(r"P(M) = 0,8704", co=40, mau=XAM).move_to(DOWN * 5.5)
        self.play(
            FadeOut(VGroup(eq_thong, eq_ngat, eq_tat, tag_36_t, tag_36_d, gach_mau)),
            ReplacementTransform(eq_pm, pm_nho),
            run_time=0.45,
        )
        can_tinh = hang(
            chu("Cần tính:", co=42, mau=TRANG),
            tex(r"P(K_1 \cap M)", co=48, mau=VANG),
        ).move_to(DOWN * 1.1)
        self.hien(can_tinh, am="pop", run_time=0.35)

        self.den("s15")
        hoi_nho = VGroup(
            chu("?", co=36, mau=VANG, dam=True).move_to([0.55, Y_TREN_M + 0.55, 0]),
            chu("?", co=36, mau=VANG, dam=True).move_to([-1.35, Y_DUOI_M + 0.55, 0]),
            chu("?", co=36, mau=VANG, dam=True).move_to([0.55, Y_DUOI_M + 0.55, 0]),
        )
        roi_txt = chu("Chia nhiều trường hợp: K2, K3, K4...", co=38, mau=XAM).next_to(can_tinh, DOWN, buff=0.45)
        self.play(FadeIn(hoi_nho), FadeIn(roi_txt), run_time=0.4)
        self.dat_trang_thai((True, False, True, True), run_time=0.35, mau_k1=VANG)

        self.den("s16")
        self.play(FadeOut(VGroup(hoi_nho, roi_txt)), run_time=0.2)
        self.dat_trang_thai((False, True, True, True), run_time=0.45, mau_k1=DO)
        hdr_nguoc = hang(
            chu("Xét ngược:", co=42, mau=DO, dam=True),
            tex(r"\overline{K_1} \cap M", co=48, mau=DO),
        ).move_to(DOWN * 1.1)
        self.am("bup")
        self.play(ReplacementTransform(can_tinh, hdr_nguoc), run_time=0.45)

        self.den("s17")
        # Câu ngắn: chỉ nhấn nhanh vào nhánh trên đang hở
        self.play(Indicate(self.ct[0]["can"], color=DO, scale_factor=1.25), run_time=0.4)

        self.den("s18")
        ghi_tren = chu("Nhánh trên ngắt hẳn, bỏ qua K2", co=40, mau=XAM).next_to(hdr_nguoc, DOWN, buff=0.45)
        self.play(FadeIn(ghi_tren), run_time=0.3)
        self.dat_trang_thai((False, False, True, True), run_time=0.3, mau_k1=DO, mo_nhanh="mo_tren")
        self.dat_trang_thai((False, True, True, True), run_time=0.3, mau_k1=DO, mo_nhanh="mo_tren")

        self.den("s19")
        ghi_duoi = chu("Bắt buộc nhánh dưới thông", co=42, mau=LUC, dam=True).next_to(ghi_tren, DOWN, buff=0.4)
        self.am("ding")
        self.play(FadeIn(ghi_duoi, shift=UP * 0.15), run_time=0.35)
        self.chay_dong_duoi(run_time=0.6)

        self.den("s20")
        self.play(FadeOut(VGroup(ghi_tren, ghi_duoi)), run_time=0.2)
        tag_02 = tex("0,2", co=34, mau=DO).move_to([-1.85, Y_TREN_M + 0.45, 0])
        tag_64 = tex("0,64", co=34, mau=LUC).move_to([-0.40, Y_DUOI_M + 0.48, 0])
        eq_tu = tex(r"P(\overline{K_1} \cap M) = 0,2 \cdot 0,64 = 0,128", co=50, mau=DO).next_to(hdr_nguoc, DOWN, buff=0.5)
        self.am("pop")
        self.play(FadeIn(tag_02), FadeIn(tag_64), Write(eq_tu), run_time=0.65)

        self.den("s21")
        self.play(FadeOut(pm_nho), run_time=0.2)
        eq_ho = tex(r"P(\overline{K_1} \mid M) = \frac{0,128}{0,8704} = \frac{5}{34}", co=44, mau=DO).next_to(eq_tu, DOWN, buff=0.55)
        self.am("tick")
        self.play(Write(eq_ho), run_time=0.7)

        # ---------- s22 - s24: Chốt đáp số và trực giác ----------
        self.den("s22")
        self.play(
            FadeOut(VGroup(hdr_nguoc, eq_tu, tag_02, tag_64)),
            eq_ho.animate.move_to(DOWN * 1.05),
            run_time=0.35,
        )
        self.dat_trang_thai((True, True, True, True), run_time=0.35, mau_k1=VANG)
        eq_kq = tex(r"P(K_1 \mid M) = 1 - \frac{5}{34} = \frac{29}{34}", co=46, mau=VANG).next_to(eq_ho, DOWN, buff=0.55)
        khung_kq = SurroundingRectangle(eq_kq, color=VANG, buff=0.2, corner_radius=0.12, stroke_width=4)
        self.am("ding")
        self.play(Write(eq_kq), run_time=0.6)
        self.play(Create(khung_kq), run_time=0.3)

        self.den("s23")
        xap_xi = tex(r"\approx 0,85 = 85\%", co=50, mau=VANG).next_to(khung_kq, DOWN, buff=0.4)
        nen_thanh = Rectangle(width=6.0, height=0.45, color=XAM, stroke_width=2.5).next_to(xap_xi, DOWN, buff=0.45)
        muc_80 = Rectangle(width=6.0 * 0.80, height=0.45, color=XANH, fill_color=XANH, fill_opacity=0.85, stroke_width=0).align_to(nen_thanh, LEFT).move_to(nen_thanh.get_left() + RIGHT * (6.0 * 0.40))
        vach_80 = DashedLine(
            nen_thanh.get_left() + RIGHT * (6.0 * 0.80) + UP * 0.35,
            nen_thanh.get_left() + RIGHT * (6.0 * 0.80) + DOWN * 0.35,
            color=TRANG, stroke_width=3,
        )
        self.am("cao_trao")
        self.play(Write(xap_xi), Create(nen_thanh), FadeIn(muc_80), Create(vach_80), run_time=0.55)
        self.play(
            muc_80.animate.stretch_to_fit_width(6.0 * 0.85).align_to(nen_thanh, LEFT).set_fill(VANG),
            run_time=0.55,
        )

        self.den("s24")
        tang_txt = chu("0,80 → 0,85", co=40, mau=VANG, dam=True).next_to(nen_thanh, RIGHT, buff=0.2)
        if tang_txt.get_right()[0] > 3.9:
            tang_txt.next_to(nen_thanh, DOWN, buff=0.2)
        self.play(
            FadeIn(tang_txt),
            Indicate(self.bong, color=VANG, scale_factor=1.15),
            Indicate(self.ct[0]["can"], color=VANG, scale_factor=1.2),
            run_time=0.6,
        )

        # ---------- s25 - s26: Câu hỏi biến thể & Kết ----------
        self.den("s25")
        self.play(
            FadeOut(VGroup(ct_dk, eq_ho, eq_kq, khung_kq, xap_xi, nen_thanh, muc_80, vach_80, tang_txt)),
            run_time=0.35,
        )
        # Bỏ hẳn K2, nối liền dây nhánh trên
        k2 = self.ct[1]
        day_noi_k2 = Line([k2["x1"], k2["y"], 0], [k2["x2"], k2["y"], 0], color=LUC, stroke_width=5)
        self.am("vut")
        self.play(
            FadeOut(VGroup(k2["d1"], k2["d2"], k2["can"], k2["nhan"])),
            Create(day_noi_k2),
            run_time=0.5,
        )
        hoi_ket = khoi([
            "Bỏ hẳn K2 đi",
            "(nhánh trên chỉ còn K1)",
            "Đáp số tăng hay giảm?",
        ], co=48, dam=True).move_to(DOWN * 1.9)
        self.hien(hoi_ket, am="bup", run_time=0.45)

        self.den("s26")
        self.hien(the("Cùng bình luận nhé!", VANG, co=52).move_to(DOWN * 4.6), am="ding", run_time=0.45)
