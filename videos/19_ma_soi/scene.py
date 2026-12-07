"""Video 19: Ma Sói 12 người ngồi bàn tròn, chia 3 Sói — xác suất không có 2 Sói ngồi cạnh nhau."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
from ken_video import *     # noqa: E402,F403

TAM = UP * 2.15
R_BAN = 1.65
R_GHE = 2.48


def goc_ghe(i):
    """Góc của ghế i (0..11) đi theo chiều kim đồng hồ từ đỉnh 12 giờ."""
    return PI / 2 - i * TAU / 12


def pos_ghe(i, r=R_GHE):
    g = goc_ghe(i)
    return TAM + np.array([r * np.cos(g), r * np.sin(g), 0.0])


def tao_ghe(i):
    c = Circle(
        radius=0.33,
        color=XANH,
        fill_color=O_TOI,
        fill_opacity=0.95,
        stroke_width=3,
    ).move_to(pos_ghe(i))
    so_g = chu(str(i + 1), co=28, mau=TRANG, dam=True).move_to(c)
    return VGroup(c, so_g)


def doi_ghe(g, mau_vien, mau_nen, nhan=None, mau_chu=TRANG):
    anims = [g[0].animate.set_stroke(color=mau_vien).set_fill(color=mau_nen, opacity=0.95)]
    if nhan is not None:
        moi = chu(nhan, co=28, mau=mau_chu, dam=True).move_to(g[0])
        anims.append(Transform(g[1], moi))
    else:
        anims.append(g[1].animate.set_color(mau_chu))
    return anims


def cung_nhom(indices, mau=VANG, r=R_GHE + 0.48):
    """Cung tròn ôm quanh các ghế liên tiếp (theo chiều kim đồng hồ)."""
    g0 = goc_ghe(indices[0]) + TAU / 24
    goc_quet = -len(indices) * TAU / 12
    return Arc(
        radius=r,
        start_angle=g0,
        angle=goc_quet,
        arc_center=TAM,
        color=mau,
        stroke_width=6,
    )


class MaSoiBanTron(KenVideo):

    def reset_ghe(self, run_time=0.3):
        anims = []
        for i, g in enumerate(self.ghe):
            anims.extend(doi_ghe(g, XANH, O_TOI, str(i + 1), TRANG))
        self.play(*anims, run_time=run_time)

    def to_soi(self, ds_soi, mau=DO, run_time=0.4):
        anims = []
        for i, g in enumerate(self.ghe):
            if i in ds_soi:
                anims.extend(doi_ghe(g, mau, mau, "S", NEN))
            else:
                anims.extend(doi_ghe(g, XANH, O_TOI, str(i + 1), TRANG))
        self.play(*anims, run_time=run_time)

    def noi_dung(self):
        self.mo_dau()
        self.dem_nguoc()
        self.tinh_ket_qua()
        self.ket()

    # ---------- Mở đầu + Đề bài (s01 - s06) ----------
    def mo_dau(self):
        self.ban = Circle(
            radius=R_BAN, color=XAM, fill_color=O_TOI, fill_opacity=0.6, stroke_width=4
        ).move_to(TAM)
        self.ten_ban = chu("12 người", co=40, mau=XAM, dam=True).move_to(TAM)
        self.ghe = [tao_ghe(i) for i in range(12)]
        self.nhom_ban = VGroup(self.ban, self.ten_ban, *self.ghe)

        self.am("pop")
        self.play(Create(self.ban), FadeIn(self.ten_ban), run_time=0.5)
        self.play(
            LaggedStart(*[FadeIn(g, scale=0.6) for g in self.ghe], lag_ratio=0.04),
            run_time=0.6,
        )

        self.den("s02")
        bai = VGroup(*[
            RoundedRectangle(
                corner_radius=0.08, width=0.44, height=0.6,
                color=DO, fill_color=DO, fill_opacity=0.95, stroke_width=2,
            ).move_to(TAM)
            for _ in range(3)
        ])
        self.am("vut")
        self.play(FadeIn(bai, scale=0.5), run_time=0.25)
        self.play(
            bai[0].animate.move_to(pos_ghe(0)),
            bai[1].animate.move_to(pos_ghe(4)),
            bai[2].animate.move_to(pos_ghe(8)),
            run_time=0.55,
        )
        self.play(
            FadeOut(bai),
            *[a for i in (0, 4, 8) for a in doi_ghe(self.ghe[i], DO, DO, "S", NEN)],
            run_time=0.35,
        )

        self.den("s03")
        self.de = khoi(
            ["Không có 2 Sói ngồi cạnh nhau", "Xác suất P = ?"],
            co=44, mau=VANG, dam=True,
        ).move_to(DOWN * 2.1)
        self.hien(self.de, am="bup", run_time=0.4)
        self.to_soi((0, 1, 7), mau=DO, run_time=0.35)
        canh_bao = Line(pos_ghe(0), pos_ghe(1), color=VANG, stroke_width=7)
        self.play(Create(canh_bao), run_time=0.25)
        self.play(FadeOut(canh_bao), run_time=0.2)

        self.den("s04")
        doan = khoi(["Đoán thử:", "trên hay dưới 50%?"], co=44, mau=TRANG).next_to(self.de, DOWN, buff=0.55)
        self.hien(doan, am="pop", run_time=0.35)

        self.den("s05")
        self.play(FadeOut(VGroup(self.de, doan)), run_time=0.25)
        self.reset_ghe(0.25)
        kg_t = chu("Chọn 3 trong 12 người:", co=42, mau=XAM).move_to(DOWN * 1.9)
        self.kg_ct = tex(r"n(\Omega) = C_{12}^3 = 220", co=52, mau=VANG).next_to(kg_t, DOWN, buff=0.4)
        self.hien(kg_t, am="pop", run_time=0.3)
        self.am("ding")
        self.play(Write(self.kg_ct), run_time=0.6)

        self.den("s06")
        self.play(FadeOut(VGroup(kg_t, self.kg_ct)), run_time=0.25)
        self.to_soi((0, 3, 7), mau=LUC, run_time=0.3)
        self.to_soi((1, 5, 9), mau=LUC, run_time=0.3)
        roi = khoi(["Đếm thẳng các cách tách rời", "→ dễ sót, dễ lặp"], co=44, mau=DO).move_to(DOWN * 2.2)
        self.hien(roi, am="bup", run_time=0.35)
        self.roi = roi

    # ---------- Biến cố đối: 2 tình huống (s07 - s19) ----------
    def dem_nguoc(self):
        self.den("s07")
        self.play(FadeOut(self.roi), run_time=0.2)
        self.to_soi((0, 1, 6), mau=DO, run_time=0.35)
        dn = khoi(["Đếm ngược lại:", "có ít nhất 2 Sói cạnh nhau"], co=44, mau=VANG, dam=True).move_to(DOWN * 2.15)
        self.hien(dn, am="pop", run_time=0.35)

        self.den("s08")
        hai_th = chu("Chỉ có đúng 2 tình huống", co=46, mau=TRANG, dam=True).next_to(dn, DOWN, buff=0.5)
        self.hien(hai_th, am="bup", run_time=0.35)

        # --- TH1: 3 Sói dính liền ---
        self.den("s09")
        self.play(FadeOut(VGroup(dn, hai_th)), run_time=0.2)
        th1_t = chu("TH1: Cả 3 Sói dính liền", co=46, mau=VANG, dam=True).move_to(UP * 5.75)
        self.hien(th1_t, am="pop", run_time=0.3)
        self.to_soi((0, 1, 2), mau=DO, run_time=0.35)
        cum3 = cung_nhom([0, 1, 2], mau=VANG)
        self.play(Create(cum3), run_time=0.35)

        self.den("s10")
        for k in (1, 2, 4, 7):
            self.am("tick")
            self.play(
                Rotate(cum3, angle=-TAU / 12 * (1 if k <= 2 else (2 if k == 4 else 3)), about_point=TAM),
                *[a for i in range(12) for a in doi_ghe(
                    self.ghe[i],
                    DO if i in (k % 12, (k + 1) % 12, (k + 2) % 12) else XANH,
                    DO if i in (k % 12, (k + 1) % 12, (k + 2) % 12) else O_TOI,
                    "S" if i in (k % 12, (k + 1) % 12, (k + 2) % 12) else str(i + 1),
                    NEN if i in (k % 12, (k + 1) % 12, (k + 2) % 12) else TRANG,
                )],
                run_time=0.32,
            )

        self.den("s11")
        cham12 = VGroup(*[Dot(pos_ghe(i, R_GHE + 0.48), radius=0.08, color=VANG) for i in range(12)])
        kq1 = hang(
            chu("TH1:", co=44, mau=TRANG),
            tex("12", co=52, mau=VANG),
            chu("vị trí", co=44, mau=VANG, dam=True),
        ).move_to(DOWN * 2.15)
        self.am("ding")
        self.play(FadeOut(cum3), FadeIn(cham12), FadeIn(kq1), run_time=0.5)

        # --- TH2: Đúng 2 Sói kề + 1 Sói tách ---
        self.den("s12")
        self.play(FadeOut(VGroup(th1_t, cham12)), kq1.animate.move_to(DOWN * 5.2), run_time=0.35)
        th2_t = chu("TH2: 2 Sói kề + 1 Sói tách", co=44, mau=VANG, dam=True).move_to(UP * 5.75)
        self.hien(th2_t, am="pop", run_time=0.3)
        self.to_soi((0, 1, 6), mau=DO, run_time=0.35)
        cap2 = cung_nhom([0, 1], mau=VANG)
        self.play(Create(cap2), run_time=0.3)

        self.den("s13")
        for k in (1, 2, 0):
            self.am("tick")
            self.play(
                Transform(cap2, cung_nhom([k, (k + 1) % 12], mau=VANG)),
                *[a for i in range(12) for a in doi_ghe(
                    self.ghe[i],
                    DO if i in (k, (k + 1) % 12) else XANH,
                    DO if i in (k, (k + 1) % 12) else O_TOI,
                    "S" if i in (k, (k + 1) % 12) else str(i + 1),
                    NEN if i in (k, (k + 1) % 12) else TRANG,
                )],
                run_time=0.28,
            )
        buoc_cap = hang(
            chu("Chọn cặp kề:", co=42, mau=TRANG),
            tex("12", co=48, mau=VANG),
            chu("cách", co=42, mau=TRANG),
        ).move_to(DOWN * 1.9)
        self.hien(buoc_cap, am="pop", run_time=0.35)

        self.den("s14")
        hoi_s3 = chu("Sói thứ 3 ngồi ghế nào?", co=42, mau=XANH, dam=True).next_to(buoc_cap, DOWN, buff=0.4)
        self.hien(hoi_s3, am="pop", run_time=0.3)

        self.den("s15")
        cam_anims = []
        for idx in (11, 2):
            cam_anims.extend(doi_ghe(self.ghe[idx], XAM, "#263354", "X", DO))
        self.am("bup")
        self.play(*cam_anims, run_time=0.45)

        self.den("s16")
        self.play(FadeOut(hoi_s3), run_time=0.2)
        trong_anims = []
        for idx in range(3, 11):
            trong_anims.extend(doi_ghe(self.ghe[idx], LUC, LUC, str(idx + 1), NEN))
        self.am("ding")
        self.play(*trong_anims, run_time=0.45)
        con8 = hang(
            chu("Còn trống:", co=42, mau=TRANG),
            tex("12 - 2 - 2 = 8", co=46, mau=LUC),
            chu("ghế", co=42, mau=LUC, dam=True),
        ).next_to(buoc_cap, DOWN, buff=0.4)
        self.hien(con8, am=None, run_time=0.35)

        self.den("s17")
        kq2 = hang(
            chu("TH2:", co=44, mau=TRANG),
            tex(r"12 \cdot 8 = 96", co=48, mau=VANG),
            chu("cách", co=42, mau=TRANG),
        ).next_to(con8, DOWN, buff=0.4)
        self.am("ding")
        self.play(FadeIn(kq2, shift=UP * 0.15), run_time=0.45)

        self.den("s18")
        self.play(FadeOut(VGroup(th2_t, cap2, buoc_cap, con8, kq1, kq2)), run_time=0.3)
        loai = hang(
            chu("Bị loại:", co=44, mau=DO, dam=True),
            tex(r"12 + 96 = 108", co=50, mau=DO),
        ).move_to(DOWN * 2.0)
        self.am("bup")
        self.play(FadeIn(loai[0]), Write(loai[1]), run_time=0.6)

        self.den("s19")
        self.to_soi((0, 4, 8), mau=LUC, run_time=0.4)
        hop_le = hang(
            chu("Hợp lệ:", co=44, mau=LUC, dam=True),
            tex(r"220 - 108 = 112", co=50, mau=LUC),
        ).next_to(loai, DOWN, buff=0.5)
        self.am("ding")
        self.play(FadeIn(hop_le[0]), Write(hop_le[1]), run_time=0.6)

    # ---------- Kết quả & Tỉ lệ (s20 - s22) ----------
    def tinh_ket_qua(self):
        self.den("s20")
        self.sang()
        tieu = chu("Xác suất không có 2 Sói kề nhau", co=44, mau=XAM).move_to(UP * 5.2)
        kq = tex(r"P = \frac{112}{220} = \frac{28}{55}", co=60, mau=VANG).next_to(tieu, DOWN, buff=0.9)
        self.hien(tieu, am="pop", run_time=0.3)
        self.am("cao_trao")
        self.play(Write(kq), run_time=0.8)
        khung_kq = SurroundingRectangle(kq, color=VANG, buff=0.25, corner_radius=0.12)
        self.am("ding")
        self.play(Create(khung_kq), run_time=0.35)

        self.den("s21")
        xap_xi = tex(r"\approx 0,51 \;\; (51\%)", co=54, mau=LUC).next_to(khung_kq, DOWN, buff=0.65)
        self.am("ding")
        self.play(Write(xap_xi), run_time=0.55)

        self.den("s22")
        khung = Rectangle(width=6.8, height=0.8, color=XAM, stroke_width=3).next_to(xap_xi, DOWN, buff=0.85)
        thanh = Rectangle(
            width=0.01, height=0.8, color=VANG, fill_color=VANG, fill_opacity=0.9, stroke_width=0
        ).align_to(khung, LEFT).move_to(khung.get_left() + RIGHT * 0.005)
        vach = DashedLine(
            khung.get_center() + UP * 0.52, khung.get_center() + DOWN * 0.52,
            color=TRANG, stroke_width=3,
        )
        nua = chu("50%", co=36, mau=TRANG).next_to(vach, DOWN, buff=0.18)
        self.play(Create(khung), Create(vach), FadeIn(nua), run_time=0.35)
        self.add(thanh)
        self.play(thanh.animate.stretch_to_fit_width(6.8 * (28 / 55)).align_to(khung, LEFT), run_time=0.8)
        nhan = chu("Hơn một nửa số ván!", co=48, mau=VANG, dam=True).next_to(nua, DOWN, buff=0.55)
        self.hien(nhan, am="ding", run_time=0.35)

    # ---------- Kết (s23 - s24) ----------
    def ket(self):
        self.den("s23")
        self.sang()
        # Minh họa nhanh bàn 10 người phía trên
        tam_k = UP * 3.4
        ban_k = Circle(radius=1.05, color=XAM, fill_color=O_TOI, fill_opacity=0.6, stroke_width=3).move_to(tam_k)
        ghe_k = VGroup(*[
            Dot(
                tam_k + 1.55 * np.array([np.cos(PI / 2 - i * TAU / 10), np.sin(PI / 2 - i * TAU / 10), 0]),
                radius=0.17,
                color=DO if i in (0, 3, 7) else XANH,
            )
            for i in range(10)
        ])
        self.play(Create(ban_k), FadeIn(ghe_k), run_time=0.45)
        hoi = khoi(
            ["Bàn chỉ còn 10 người,", "vẫn chia 3 lá bài Sói.", "Xác suất còn bao nhiêu?"],
            co=48, dam=True,
        ).next_to(ghe_k, DOWN, buff=0.85)
        self.hien(hoi, am="bup", run_time=0.45)

        self.den("s24")
        self.hien(the("Bình luận nhé!", VANG, co=56).next_to(hoi, DOWN, buff=0.95), am="ding")
