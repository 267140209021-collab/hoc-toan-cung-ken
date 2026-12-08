"""Video 25: 3 cặp người yêu cũ ngồi hàng 6 ghế rạp phim — xác suất không cặp nào ngồi cạnh nhau."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
from ken_video import *     # noqa: E402,F403

Y_GHE = 2.45
X_GHE = [-3.0, -1.8, -0.6, 0.6, 1.8, 3.0]
MAU_CAP = [DO, VANG, XANH]
TEN_NGUOI = ["A1", "A2", "B1", "B2", "C1", "C2"]


def tao_ghe_rap(i):
    x = X_GHE[i]
    tua = RoundedRectangle(
        corner_radius=0.12, width=0.96, height=1.05,
        color=XAM, fill_color=O_TOI, fill_opacity=0.9, stroke_width=2.5,
    ).move_to([x, Y_GHE + 0.08, 0])
    tay_l = RoundedRectangle(corner_radius=0.04, width=0.12, height=0.65,
                             color=XAM, fill_color="#263560", fill_opacity=1, stroke_width=1.5).move_to([x - 0.48, Y_GHE - 0.12, 0])
    tay_r = tay_l.copy().move_to([x + 0.48, Y_GHE - 0.12, 0])
    so_g = chu(str(i + 1), co=26, mau=XAM).move_to([x, Y_GHE - 0.72, 0])
    return VGroup(tua, tay_l, tay_r, so_g)


def tao_nguoi(idx):
    mau = MAU_CAP[idx // 2]
    vong = Circle(radius=0.34, color=mau, fill_color=mau, fill_opacity=0.95, stroke_width=2.5)
    ten = chu(TEN_NGUOI[idx], co=28, mau=NEN, dam=True).move_to(vong)
    return VGroup(vong, ten)


def khung_buoc(i_trai, mau):
    """Khung khóa buộc 2 ghế kề (i_trai, i_trai + 1) thành một khối."""
    cx = (X_GHE[i_trai] + X_GHE[i_trai + 1]) / 2
    return RoundedRectangle(
        corner_radius=0.16, width=2.26, height=1.28,
        color=mau, fill_color=mau, fill_opacity=0.14, stroke_width=4.5,
    ).move_to([cx, Y_GHE + 0.08, 0])


class NguoiYeuCuRapPhim(KenVideo):

    def xep_ngoi(self, thu_tu, run_time=0.5):
        """thu_tu[pos] = chỉ số người (0..5) ngồi vào ghế pos."""
        anims = []
        for pos, idx in enumerate(thu_tu):
            anims.append(self.nguoi[idx].animate.move_to([X_GHE[pos], Y_GHE + 0.08, 0]))
        self.play(*anims, run_time=run_time)

    def noi_dung(self):
        self.mo_dau()
        self.sai_lam_bien_co_doi()
        self.nguyen_ly_bu_tru()
        self.ket_qua_va_ket()

    # ---------- Mở đầu + Không gian mẫu (s01 - s05) ----------
    def mo_dau(self):
        self.man_chieu = Arc(
            radius=7.5, start_angle=PI / 2 - 0.42, angle=0.84,
            color=XANH, stroke_width=6,
        ).move_to(UP * 4.95)
        self.nhan_man = chu("MÀN CHIẾU", co=30, mau=XAM).next_to(self.man_chieu, DOWN, buff=0.12)
        self.ghe = VGroup(*[tao_ghe_rap(i) for i in range(6)])
        self.nguoi = [tao_nguoi(i).move_to([X_GHE[i], Y_GHE - 1.65, 0]) for i in range(6)]

        self.am("pop")
        self.play(Create(self.man_chieu), FadeIn(self.nhan_man), run_time=0.4)
        self.play(
            LaggedStart(*[FadeIn(g, shift=UP * 0.2) for g in self.ghe], lag_ratio=0.06),
            FadeIn(VGroup(*self.nguoi), shift=UP * 0.2),
            run_time=0.6,
        )

        self.den("s02")
        self.am("vut")
        self.xep_ngoi([0, 2, 4, 1, 3, 5], run_time=0.55)

        self.den("s03")
        # Cho cặp A ngồi dính nhau tạo cảnh báo đỏ, rồi tách ra
        self.xep_ngoi([0, 1, 2, 4, 3, 5], run_time=0.4)
        set_do = Line([X_GHE[0], Y_GHE + 0.08, 0], [X_GHE[1], Y_GHE + 0.08, 0], color=TRANG, stroke_width=6)
        self.am("bup")
        self.play(Create(set_do), run_time=0.22)
        self.play(FadeOut(set_do), run_time=0.18)
        de = khoi(["P(không cặp nào", "ngồi cạnh nhau) = ?"], co=46, mau=VANG, dam=True).move_to(DOWN * 1.25)
        self.hien(de, am="pop", run_time=0.35)

        self.den("s04")
        doan = chu("Cơ hội thoát nạn: cao hay thấp?", co=42, mau=TRANG).next_to(de, DOWN, buff=0.45)
        self.hien(doan, am="pop", run_time=0.35)

        self.den("s05")
        self.play(FadeOut(VGroup(de, doan)), run_time=0.25)
        kg = tex(r"n(\Omega) = 6! = 720", co=52, mau=VANG).move_to(DOWN * 1.35)
        self.am("ding")
        self.play(Write(kg), run_time=0.6)
        self.kg = kg

    # ---------- Bẫy biến cố đối (720 - 720 = 0!) (s06 - s13) ----------
    def sai_lam_bien_co_doi(self):
        self.den("s06")
        self.play(FadeOut(self.kg), run_time=0.2)
        thu_doi = chu("Thử tính bằng biến cố đối:", co=44, mau=XANH, dam=True).move_to(DOWN * 1.15)
        self.hien(thu_doi, am="pop", run_time=0.35)

        self.den("s07")
        self.xep_ngoi([0, 1, 2, 3, 4, 5], run_time=0.4)
        self.kh1 = khung_buoc(0, DO)
        self.am("bup")
        self.play(Create(self.kh1), run_time=0.35)
        nam_pt = chu("Buộc 1 cặp → còn 5 phần tử", co=42, mau=TRANG).next_to(thu_doi, DOWN, buff=0.42)
        self.hien(nam_pt, am=None, run_time=0.3)

        self.den("s08")
        # Đổi chỗ A1 <-> A2 trong khung buộc
        self.play(
            self.nguoi[0].animate.move_to([X_GHE[1], Y_GHE + 0.08, 0]),
            self.nguoi[1].animate.move_to([X_GHE[0], Y_GHE + 0.08, 0]),
            run_time=0.4,
        )
        ct_1cap = tex(r"5! \cdot 2", co=50, mau=VANG).next_to(nam_pt, DOWN, buff=0.4)
        self.play(Write(ct_1cap), run_time=0.45)

        self.den("s09")
        ct_3cap = tex(r"3 \cdot 5! \cdot 2 = 720", co=50, mau=VANG).next_to(nam_pt, DOWN, buff=0.4)
        self.am("ding")
        self.play(ReplacementTransform(ct_1cap, ct_3cap), run_time=0.5)

        self.den("s10")
        self.play(FadeOut(VGroup(thu_doi, nam_pt)), ct_3cap.animate.move_to(DOWN * 1.1), run_time=0.25)
        vo_ly = tex(r"720 - 720 = 0\;?", co=56, mau=DO).next_to(ct_3cap, DOWN, buff=0.45)
        self.am("bup")
        self.play(Write(vo_ly), run_time=0.55)

        self.den("s11")
        # Xếp 1 cách hoàn toàn hợp lệ: A1 B1 C1 A2 B2 C2
        self.play(FadeOut(self.kh1), run_time=0.2)
        self.xep_ngoi([0, 2, 4, 1, 3, 5], run_time=0.45)
        gach = Cross(vo_ly, stroke_color=DO, stroke_width=6)
        ro_rang = khoi(["Vô lý! Vẫn có cách xếp", "không cặp nào cạnh nhau"], co=42, mau=LUC, dam=True).next_to(vo_ly, DOWN, buff=0.42)
        self.am("ding")
        self.play(Create(gach), FadeIn(ro_rang), run_time=0.45)

        self.den("s12")
        self.play(FadeOut(VGroup(ct_3cap, vo_ly, gach, ro_rang)), run_time=0.25)
        # 2 cặp dính nhau cùng lúc
        self.xep_ngoi([0, 1, 2, 3, 4, 5], run_time=0.4)
        self.kh1 = khung_buoc(0, DO)
        self.kh2 = khung_buoc(2, VANG)
        trung = khoi(["Lỗi: đã trừ trùng", "cách dính nhiều cặp!"], co=42, mau=DO, dam=True).move_to(DOWN * 1.35)
        self.am("bup")
        self.play(Create(self.kh1), Create(self.kh2), FadeIn(trung), run_time=0.5)

        self.den("s13")
        self.kh3 = khung_buoc(4, XANH)
        tru2 = chu("Dính 2 cặp → bị trừ 2 lần", co=40, mau=VANG).next_to(trung, DOWN, buff=0.42)
        tru3 = chu("Dính cả 3 cặp → bị trừ 3 lần", co=40, mau=XANH).next_to(tru2, DOWN, buff=0.32)
        self.play(Create(self.kh3), FadeIn(tru2), FadeIn(tru3), run_time=0.55)
        self.nhom_trung = VGroup(trung, tru2, tru3)

    # ---------- Nguyên lý bù trừ (s14 - s21) ----------
    def nguyen_ly_bu_tru(self):
        self.den("s14")
        self.play(FadeOut(VGroup(self.nhom_trung, self.kh1, self.kh2, self.kh3)), run_time=0.25)
        nl = the("Nguyên lý bù trừ", VANG, NEN, co=44).move_to(DOWN * 1.15)
        self.hien(nl, am="ding", run_time=0.4)

        self.den("s15")
        ct_bt = khoi(["Tổng − (dính 1 cặp)", "+ (dính 2 cặp) − (dính 3 cặp)"], co=42, mau=TRANG, dam=True).next_to(nl, DOWN, buff=0.45)
        self.hien(ct_bt, am="pop", run_time=0.4)

        # --- Dính 2 cặp ---
        self.den("s16")
        self.play(FadeOut(VGroup(nl, ct_bt)), run_time=0.2)
        self.kh1 = khung_buoc(0, DO)
        self.kh2 = khung_buoc(2, VANG)
        th2 = chu("Dính 2 cặp (cộng bù):", co=42, mau=LUC, dam=True).move_to(DOWN * 1.1)
        self.am("pop")
        self.play(Create(self.kh1), Create(self.kh2), FadeIn(th2), run_time=0.45)

        self.den("s17")
        self.play(
            self.nguoi[0].animate.move_to([X_GHE[1], Y_GHE + 0.08, 0]),
            self.nguoi[1].animate.move_to([X_GHE[0], Y_GHE + 0.08, 0]),
            self.nguoi[2].animate.move_to([X_GHE[3], Y_GHE + 0.08, 0]),
            self.nguoi[3].animate.move_to([X_GHE[2], Y_GHE + 0.08, 0]),
            run_time=0.4,
        )
        bu2_a = tex(r"4! \cdot 2^2", co=48, mau=TRANG).next_to(th2, DOWN, buff=0.4)
        self.play(Write(bu2_a), run_time=0.45)

        self.den("s18")
        bu2_b = tex(r"C_3^2 \cdot 4! \cdot 2^2 = 3 \cdot 24 \cdot 4 = 288", co=42, mau=LUC).next_to(th2, DOWN, buff=0.4)
        self.am("ding")
        self.play(ReplacementTransform(bu2_a, bu2_b), run_time=0.6)

        # --- Dính cả 3 cặp ---
        self.den("s19")
        self.kh3 = khung_buoc(4, XANH)
        th3 = chu("Dính cả 3 cặp (trừ lại):", co=42, mau=DO, dam=True).next_to(bu2_b, DOWN, buff=0.45)
        self.am("pop")
        self.play(Create(self.kh3), FadeIn(th3), run_time=0.45)

        self.den("s20")
        bu3 = tex(r"3! \cdot 2^3 = 6 \cdot 8 = 48", co=46, mau=DO).next_to(th3, DOWN, buff=0.35)
        self.am("ding")
        self.play(Write(bu3), run_time=0.55)

        self.den("s21")
        self.play(FadeOut(VGroup(th2, bu2_b, th3, bu3, self.kh1, self.kh2, self.kh3)), run_time=0.25)
        self.xep_ngoi([0, 2, 4, 1, 3, 5], run_time=0.4)
        ghep1 = tex(r"720 - 720 + 288 - 48", co=46, mau=TRANG).move_to(DOWN * 1.45)
        ghep2 = hang(
            tex("= 240", co=56, mau=LUC),
            chu("cách thoát nạn!", co=44, mau=LUC, dam=True),
        ).next_to(ghep1, DOWN, buff=0.45)
        self.am("ding")
        self.play(Write(ghep1), run_time=0.6)
        self.play(FadeIn(ghep2, shift=UP * 0.15), run_time=0.45)

    # ---------- Kết quả & Kết (s22 - s25) ----------
    def ket_qua_va_ket(self):
        self.den("s22")
        self.sang()
        tieu = khoi(["Xác suất không cặp nào", "ngồi cạnh nhau"], co=44, mau=XAM).move_to(UP * 5.05)
        kq = tex(r"P = \frac{240}{720} = \frac{1}{3}", co=64, mau=VANG).next_to(tieu, DOWN, buff=0.85)
        self.hien(tieu, am="pop", run_time=0.3)
        self.am("cao_trao")
        self.play(Write(kq), run_time=0.75)
        khung_kq = SurroundingRectangle(kq, color=VANG, buff=0.25, corner_radius=0.12)
        self.am("ding")
        self.play(Create(khung_kq), run_time=0.35)

        self.den("s23")
        # Thanh chia 3 phần đều nhau: 1/3 sáng xanh lá
        o_ba = VGroup(*[
            Rectangle(
                width=2.1, height=0.85,
                color=TRANG,
                fill_color=LUC if i == 0 else O_TOI,
                fill_opacity=0.9 if i == 0 else 0.7,
                stroke_width=3,
            )
            for i in range(3)
        ]).arrange(RIGHT, buff=0.12).next_to(khung_kq, DOWN, buff=0.9)
        ti_le = chu("≈ 33% — cứ 3 lần thì 1 lần thoát!", co=42, mau=LUC, dam=True).next_to(o_ba, DOWN, buff=0.55)
        self.am("ding")
        self.play(LaggedStart(*[FadeIn(o, scale=0.85) for o in o_ba], lag_ratio=0.12), run_time=0.55)
        self.hien(ti_le, am=None, run_time=0.35)

        self.den("s24")
        self.sang()
        # Minh họa 2 cặp ngồi 4 ghế
        bon_ghe = VGroup(*[
            RoundedRectangle(
                corner_radius=0.12, width=0.96, height=1.0,
                color=XAM, fill_color=O_TOI, fill_opacity=0.9, stroke_width=2.5,
            )
            for _ in range(4)
        ]).arrange(RIGHT, buff=0.28).move_to(UP * 3.45)
        bon_ng = VGroup(*[
            tao_nguoi(idx).move_to(bon_ghe[pos])
            for pos, idx in enumerate((0, 2, 1, 3))
        ])
        self.play(FadeIn(bon_ghe), FadeIn(bon_ng), run_time=0.5)
        hoi = khoi(
            ["Nếu chỉ có 2 cặp người yêu cũ", "ngồi vào hàng 4 ghế,", "xác suất không cặp nào kề nhau", "là bao nhiêu?"],
            co=44, dam=True,
        ).next_to(bon_ghe, DOWN, buff=0.75)
        self.hien(hoi, am="bup", run_time=0.45)

        self.den("s25")
        self.hien(the("Bình luận nhé!", VANG, co=56).next_to(hoi, DOWN, buff=0.85), am="ding")
