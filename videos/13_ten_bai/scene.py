"""Nắp cửa giếng trời Oxyz — giải gọn bằng 1 tam giác đều."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
from ken_video import *     # noqa: E402,F403

GOC_3D = np.array([0.30, 2.10, 0.0])
TI_LE_3D = 0.16


def p3(x, y, z):
    """Chiếu phối cảnh 2D cho hệ trục Oxyz (đơn vị đề-xi-mét)."""
    vx = np.array([0.80, -0.52, 0.0])
    vy = np.array([-0.92, -0.36, 0.0])
    vz = np.array([0.0, 1.0, 0.0])
    return GOC_3D + TI_LE_3D * (x * vx + y * vy + z * vz)


class NapCuaGiengTroi(KenVideo):

    def noi_dung(self):
        self.dung_hinh_3d()
        self.mo_dau()
        self.tim_b_d()
        self.tam_giac_deu()
        self.tinh_c_va_kq()
        self.ket()

    # ---------- Khởi tạo hình chiếu 3D nắp cửa ----------
    def dung_hinh_3d(self):
        xb = 13.5 * np.cos(PI / 6)
        zb = 13.5 * np.sin(PI / 6)

        self.A = p3(0, 0, 0)
        self.D = p3(0, 18, 0)
        self.B = p3(xb, 0, zb)
        self.C = p3(xb, 18, zb)
        self.M = p3(0, 0, 13.5)
        self.B0 = p3(13.5, 0, 0)
        self.C0 = p3(13.5, 18, 0)

        ax_x = Arrow(self.A, p3(17.5, 0, 0), buff=0, color=XAM, stroke_width=3, max_tip_length_to_length_ratio=0.08)
        ax_y = Arrow(self.A, p3(0, 21.5, 0), buff=0, color=XAM, stroke_width=3, max_tip_length_to_length_ratio=0.08)
        ax_z = Arrow(self.A, p3(0, 0, 16.5), buff=0, color=XAM, stroke_width=3, max_tip_length_to_length_ratio=0.08)

        lx = tex("x", co=34, mau=XAM).next_to(ax_x.get_end(), RIGHT, buff=0.1)
        ly = tex("y", co=34, mau=XAM).next_to(ax_y.get_end(), LEFT, buff=0.1)
        lz = tex("z", co=34, mau=XAM).next_to(ax_z.get_end(), RIGHT, buff=0.1)
        self.he_truc = VGroup(ax_x, ax_y, ax_z, lx, ly, lz)

        khung_san = Polygon(
            self.A, self.D, self.C0, self.B0,
            color=XAM, stroke_width=2, stroke_opacity=0.45,
            fill_color=O_TOI, fill_opacity=0.25,
        )
        self.nap_cua = Polygon(
            self.A, self.D, self.C, self.B,
            color=XANH, stroke_width=3.5,
            fill_color=XANH, fill_opacity=0.28,
        )
        self.day_cap = Line(self.C, self.M, color=VANG, stroke_width=4.5)
        self.doan_am = Line(self.A, self.M, color=TRANG, stroke_width=3.5)
        self.doan_ad = Line(self.A, self.D, color=XANH, stroke_width=4)
        self.doan_bc = Line(self.B, self.C, color=XANH, stroke_width=4)
        self.doan_mb = Line(self.M, self.B, color=VANG, stroke_width=4)

        diem = VGroup(
            Dot(self.A, color=TRANG, radius=0.07),
            Dot(self.B, color=TRANG, radius=0.07),
            Dot(self.C, color=VANG, radius=0.08),
            Dot(self.D, color=TRANG, radius=0.07),
            Dot(self.M, color=VANG, radius=0.08),
        )
        nhan = VGroup(
            tex("O", co=32, mau=TRANG).move_to(self.A + DOWN * 0.34 + RIGHT * 0.05),
            tex("B", co=32, mau=TRANG).next_to(self.B, UR, buff=0.08),
            tex("C", co=32, mau=VANG).next_to(self.C, DOWN, buff=0.14),
            tex("D", co=32, mau=TRANG).next_to(self.D, UL, buff=0.1),
            tex("M", co=32, mau=VANG).next_to(self.M, RIGHT, buff=0.12),
        )
        self.hinh_3d = VGroup(khung_san, self.he_truc, self.nap_cua, self.doan_am, self.day_cap, diem, nhan)

    # ---------- Mở đầu (s01 - s05) ----------
    def mo_dau(self):
        self.den("s01")
        self.tieu = chu("Nắp cửa giếng trời Oxyz", co=52, mau=VANG, dam=True).move_to(UP * 5.9)
        self.hien(self.tieu, am="pop", run_time=0.4)
        self.play(FadeIn(self.hinh_3d), run_time=0.7)

        ct_dai = tex(r"C(13,5\cos\alpha;\,18;\,13,5\sin\alpha)", co=38, mau=TRANG).move_to(DOWN * 1.6)
        self.play(Write(ct_dai), run_time=0.7)
        self.den("s01", 0.72)
        gach = Cross(ct_dai, stroke_color=DO, stroke_width=6)
        self.am("bup")
        self.play(Create(gach), run_time=0.3)

        self.den("s02")
        self.play(FadeOut(VGroup(ct_dai, gach)), run_time=0.25)
        the_deu = the("Đúng 1 tam giác đều!", VANG, co=46).move_to(DOWN * 1.8)
        self.hien(the_deu, am="ding", run_time=0.4)

        self.den("s03")
        self.play(FadeOut(the_deu), run_time=0.25)
        d1 = hang(chu("Nắp cửa:", co=40, mau=TRANG), tex(r"13,5 \times 18\;\mathrm{dm}", co=44, mau=VANG)).move_to(DOWN * 1.2)
        self.hien(d1, am="pop", run_time=0.4)

        self.den("s04")
        d2 = hang(chu("Dây cáp:", co=40, mau=TRANG), tex(r"CM=22,5,\; AM=13,5", co=40, mau=VANG)).next_to(d1, DOWN, buff=0.42)
        self.am("pop")
        self.play(Indicate(self.day_cap, color=VANG), FadeIn(d2, shift=UP * 0.15), run_time=0.55)

        self.den("s05")
        d3 = tex(r"x + by + cz + d = 0", co=46, mau=TRANG).next_to(d2, DOWN, buff=0.45)
        d4 = hang(chu("Tính:", co=40, mau=TRANG), tex(r"27b - 11c^2 - 26d", co=46, mau=VANG)).next_to(d3, DOWN, buff=0.42)
        self.play(Write(d3), run_time=0.55)
        self.hien(d4, am="ding", run_time=0.45)
        self.cu_mo_dau = VGroup(d1, d2, d3, d4)

    # ---------- Bước 1: Tìm nhanh b và d (s06 - s11) ----------
    def tim_b_d(self):
        self.den("s06")
        tieu_moi = chu("Bước 1: Tìm nhanh b và d", co=52, mau=VANG, dam=True).move_to(UP * 5.9)
        self.am("vut")
        self.play(FadeOut(self.cu_mo_dau), ReplacementTransform(self.tieu, tieu_moi), run_time=0.4)
        self.tieu = tieu_moi

        pt = MathTex("x", "+", "by", "+", "cz", "+", "d", "=", "0", font_size=48 * 1.9, color=TRANG).move_to(DOWN * 1.25)
        self.play(Write(pt), run_time=0.55)

        self.den("s07")
        self.doan_ad.set_color(VANG).set_stroke(width=5.5)
        d_oy = chu("Bản lề AD nằm trên trục Oy", co=42, mau=VANG, dam=True).next_to(pt, DOWN, buff=0.45)
        self.am("pop")
        self.play(Create(self.doan_ad), FadeIn(d_oy, shift=UP * 0.15), run_time=0.55)

        self.den("s08")
        gach_d = Cross(pt[6], stroke_color=DO, stroke_width=5)
        d_d = hang(chu("Qua gốc O:", co=42, mau=TRANG), tex("d = 0", co=46, mau=LUC)).next_to(d_oy, DOWN, buff=0.42)
        self.am("tick")
        self.play(Create(gach_d), FadeIn(d_d, shift=UP * 0.15), run_time=0.45)

        self.den("s09")
        gach_b = Cross(pt[2], stroke_color=DO, stroke_width=5)
        d_b = hang(chu("Chứa trục Oy:", co=42, mau=TRANG), tex("b = 0", co=46, mau=LUC)).next_to(d_d, DOWN, buff=0.42)
        self.am("tick")
        self.play(Create(gach_b), FadeIn(d_b, shift=UP * 0.15), run_time=0.45)

        self.den("s10")
        self.play(FadeOut(VGroup(pt, gach_d, gach_b, d_oy, d_d, d_b)), run_time=0.3)
        pt_gon = tex(r"x + cz = 0", co=62, mau=VANG).move_to(DOWN * 2.0)
        khung = SurroundingRectangle(pt_gon, color=VANG, buff=0.22, corner_radius=0.12)
        self.am("ding")
        self.play(Write(pt_gon), Create(khung), run_time=0.6)

        self.den("s11")
        chi_c = chu("Chỉ cần tìm đúng 1 số c!", co=46, mau=LUC, dam=True).next_to(khung, DOWN, buff=0.5)
        self.hien(chi_c, am="pop", run_time=0.4)
        self.cu_b1 = VGroup(pt_gon, khung, chi_c)

    # ---------- Bước 2: Tam giác vuông & tam giác đều (s12 - s20) ----------
    def tam_giac_deu(self):
        self.den("s12")
        tieu_moi = chu("Bước 2: Nhìn ra tam giác đều", co=50, mau=VANG, dam=True).move_to(UP * 5.9)
        self.am("vut")
        self.play(FadeOut(self.cu_b1), ReplacementTransform(self.tieu, tieu_moi), run_time=0.4)
        self.tieu = tieu_moi
        the_hh = the("Dùng quan hệ vuông góc!", XANH, co=44).move_to(DOWN * 1.8)
        self.hien(the_hh, am="bup", run_time=0.4)

        self.den("s13")
        self.play(FadeOut(the_hh), run_time=0.25)
        self.doan_ad.set_color(LUC)
        self.doan_bc.set_color(LUC).set_stroke(width=5.5)
        d_vg1 = tex(r"BC \parallel AD \perp (Oxz)", co=46, mau=TRANG).move_to(DOWN * 1.4)
        self.am("pop")
        self.play(Create(self.doan_bc), Write(d_vg1), run_time=0.6)

        self.den("s14")
        d_vg2 = tex(r"\Rightarrow BC \perp (Oxz) \Rightarrow BC \perp MB", co=42, mau=VANG).next_to(d_vg1, DOWN, buff=0.45)
        self.am("ding")
        self.play(Create(self.doan_mb), Write(d_vg2), run_time=0.65)

        self.den("s15")
        self.play(FadeOut(VGroup(d_vg1, d_vg2)), run_time=0.25)
        tg_mbc = Polygon(self.M, self.B, self.C, color=VANG, stroke_width=2.5, fill_color=VANG, fill_opacity=0.22)
        d_mbc = chu("Tam giác MBC vuông tại B", co=42, mau=VANG, dam=True).move_to(DOWN * 1.25)
        d_so = tex(r"MC = 22,5,\quad BC = 18", co=46, mau=TRANG).next_to(d_mbc, DOWN, buff=0.4)
        self.am("pop")
        self.play(FadeIn(tg_mbc), FadeIn(d_mbc), Write(d_so), run_time=0.6)

        self.den("s16")
        d_ti = tex(r"\frac{22,5}{18} = \frac{5}{4}", co=48, mau=VANG).next_to(d_so, DOWN, buff=0.42)
        d_py = chu("Bộ ba Pytago 3 – 4 – 5", co=42, mau=LUC, dam=True).next_to(d_ti, DOWN, buff=0.35)
        self.am("bup")
        self.play(Write(d_ti), FadeIn(d_py, shift=UP * 0.15), run_time=0.6)

        self.den("s17")
        d_mb = tex(r"\Rightarrow MB = 13,5\;\mathrm{dm}", co=50, mau=VANG).next_to(d_py, DOWN, buff=0.4)
        self.am("ding")
        self.play(Write(d_mb), run_time=0.55)

        # ---- Chuyển sang mặt phẳng 2D (Oxz) ----
        self.den("s18")
        self.sang()
        self.tieu = chu("Xét mặt phẳng (Oxz)", co=52, mau=VANG, dam=True).move_to(UP * 5.9)
        self.hien(self.tieu, am="pop", run_time=0.35)

        self.A2 = np.array([-2.2, 0.2, 0.0])
        L = 3.6
        self.M2 = self.A2 + UP * L
        self.B2 = self.A2 + np.array([L * np.cos(PI / 6), L * np.sin(PI / 6), 0.0])

        truc_x = Arrow(self.A2 + LEFT * 0.3, self.A2 + RIGHT * 4.9, buff=0, color=XAM, stroke_width=3, max_tip_length_to_length_ratio=0.05)
        truc_z = Arrow(self.A2 + DOWN * 0.3, self.A2 + UP * 4.4, buff=0, color=XAM, stroke_width=3, max_tip_length_to_length_ratio=0.05)
        nx = tex("x", co=36, mau=XAM).next_to(truc_x.get_end(), RIGHT, buff=0.1)
        nz = tex("z", co=36, mau=XAM).next_to(truc_z.get_end(), UP, buff=0.08)

        c_ma = Line(self.A2, self.M2, color=VANG, stroke_width=5)
        c_ab = Line(self.A2, self.B2, color=VANG, stroke_width=5)
        c_mb = Line(self.M2, self.B2, color=VANG, stroke_width=5)
        tg2 = Polygon(self.A2, self.M2, self.B2, stroke_width=0, fill_color=VANG, fill_opacity=0.16)

        d2_diem = VGroup(
            Dot(self.A2, color=TRANG, radius=0.08),
            Dot(self.M2, color=VANG, radius=0.08),
            Dot(self.B2, color=VANG, radius=0.08),
        )
        d2_nhan = VGroup(
            tex("A", co=36, mau=TRANG).next_to(self.A2, DL, buff=0.12),
            tex("M", co=36, mau=VANG).next_to(self.M2, UL, buff=0.12),
            tex("B", co=36, mau=VANG).next_to(self.B2, UR, buff=0.12),
        )
        self.play(Create(truc_x), Create(truc_z), FadeIn(nx), FadeIn(nz), run_time=0.45)
        self.play(FadeIn(tg2), Create(c_ma), Create(c_ab), Create(c_mb), FadeIn(d2_diem), FadeIn(d2_nhan), run_time=0.6)

        self.den("s19")
        s13 = so(13.5)
        l_ma = chu(s13, co=34, mau=VANG, dam=True).next_to(c_ma, LEFT, buff=0.16)
        l_mb = chu(s13, co=34, mau=VANG, dam=True).move_to((self.M2 + self.B2) / 2 + UR * 0.34)
        l_ab = chu(s13, co=34, mau=VANG, dam=True).move_to((self.A2 + self.B2) / 2 + DOWN * 0.42 + RIGHT * 0.22)
        d_ba = tex(r"MA = AB = MB = 13,5", co=48, mau=VANG).move_to(DOWN * 1.4)
        self.am("ding")
        self.play(FadeIn(VGroup(l_ma, l_mb, l_ab)), Write(d_ba), run_time=0.65)

        self.den("s20")
        goc_60 = Angle(Line(self.A2, self.B2), Line(self.A2, self.M2), radius=0.72, color=VANG, stroke_width=4)
        n_60 = tex(r"60^\circ", co=34, mau=VANG).move_to(self.A2 + np.array([0.62, 1.05, 0.0]))
        d_deu = hang(chu("Tam giác MAB đều", co=42, mau=LUC, dam=True), tex(r"\Rightarrow \widehat{MAB}=60^\circ", co=44, mau=VANG)).next_to(d_ba, DOWN, buff=0.45)
        self.am("ding")
        self.play(Create(goc_60), FadeIn(n_60), FadeIn(d_deu, shift=UP * 0.15), run_time=0.6)
        self.cu_b2 = VGroup(d_ba, d_deu)

    # ---------- Bước 3: Góc alpha, tìm c và đáp số (s21 - s26) ----------
    def tinh_c_va_kq(self):
        self.den("s21")
        goc_30 = Angle(Line(self.A2, self.A2 + RIGHT * 4), Line(self.A2, self.B2), radius=1.0, color=LUC, stroke_width=4)
        n_30 = tex(r"30^\circ", co=34, mau=LUC).move_to(self.A2 + np.array([1.45, 0.34, 0.0]))
        d_al = tex(r"\alpha = 90^\circ - 60^\circ = 30^\circ", co=50, mau=LUC).next_to(self.cu_b2, DOWN, buff=0.45)
        self.am("ding")
        self.play(Create(goc_30), FadeIn(n_30), Write(d_al), run_time=0.6)

        self.den("s22")
        tieu_moi = chu("Bước 3: Tìm c và đáp số", co=52, mau=VANG, dam=True).move_to(UP * 5.9)
        self.am("vut")
        self.play(FadeOut(VGroup(self.cu_b2, d_al)), ReplacementTransform(self.tieu, tieu_moi), run_time=0.4)
        self.tieu = tieu_moi

        bx = np.array([self.B2[0], self.A2[1], 0.0])
        bz = np.array([self.A2[0], self.B2[1], 0.0])
        net_x = DashedLine(self.B2, bx, color=XANH, stroke_width=3)
        net_z = DashedLine(self.B2, bz, color=XANH, stroke_width=3)
        dx = tex(r"x_B = 13,5\cos 30^\circ", co=46, mau=TRANG).move_to(DOWN * 1.25)
        dz = tex(r"z_B = 13,5\sin 30^\circ", co=46, mau=TRANG).next_to(dx, DOWN, buff=0.38)
        self.play(Create(net_x), Create(net_z), Write(dx), run_time=0.55)
        self.play(Write(dz), run_time=0.45)

        self.den("s23")
        d_thay = tex(r"\cos 30^\circ + c\sin 30^\circ = 0", co=46, mau=VANG).next_to(dz, DOWN, buff=0.45)
        self.am("pop")
        self.play(Write(d_thay), run_time=0.6)

        self.den("s24")
        d_c = tex(r"\frac{\sqrt{3}}{2} + \frac{c}{2} = 0 \Rightarrow c = -\sqrt{3}", co=44, mau=LUC).next_to(d_thay, DOWN, buff=0.45)
        self.am("ding")
        self.play(Write(d_c), run_time=0.65)

        self.den("s25")
        self.sang()
        t_kq = chu("Tính giá trị biểu thức", co=52, mau=VANG, dam=True).move_to(UP * 5.2)
        self.hien(t_kq, am="pop", run_time=0.35)
        du = tex(r"b = 0,\quad d = 0,\quad c^2 = 3", co=52, mau=TRANG).move_to(UP * 3.0)
        self.play(Write(du), run_time=0.6)

        self.den("s26")
        bt1 = tex(r"27b - 11c^2 - 26d", co=54, mau=TRANG).next_to(du, DOWN, buff=0.8)
        bt2 = tex(r"= 0 - 11 \cdot 3 - 0", co=54, mau=TRANG).next_to(bt1, DOWN, buff=0.5)
        kq = tex(r"= -33", co=72, mau=VANG).next_to(bt2, DOWN, buff=0.6)
        khung_kq = SurroundingRectangle(kq, color=VANG, buff=0.25, corner_radius=0.14)
        self.play(Write(bt1), run_time=0.45)
        self.play(Write(bt2), run_time=0.45)
        self.am("ding")
        self.play(Write(kq), Create(khung_kq), run_time=0.55)

    # ---------- Bài học & Kết (s27 - s30) ----------
    def ket(self):
        self.den("s27")
        self.sang()
        t_bh = chu("Bài học Oxyz thực tế", co=52, mau=VANG, dam=True).move_to(UP * 4.8)
        self.hien(t_bh, am="pop", run_time=0.35)
        b1 = khoi(["Đừng lao vào gắn tọa độ", "ngay từ bước đầu"], co=48, mau=DO, dam=True).move_to(UP * 2.0)
        self.hien(b1, am="bup", run_time=0.45)

        self.den("s28")
        b2 = khoi(["Tận dụng quan hệ vuông góc", "tìm độ dài & góc trước"], co=48, mau=LUC, dam=True).next_to(b1, DOWN, buff=0.8)
        b3 = chu("→ Phần tính toán nhẹ đi một nửa!", co=44, mau=VANG, dam=True).next_to(b2, DOWN, buff=0.7)
        self.hien(b2, am="pop", run_time=0.45)
        self.hien(b3, am="ding", run_time=0.45)

        self.den("s29")
        self.sang()
        hoi = khoi(["Nếu nắp cửa mở góc 45°", "so với mặt sàn thì"], co=52, dam=True).move_to(UP * 2.6)
        bt_hoi = tex(r"27b - 11c^2 - 26d = \,?", co=54, mau=VANG).next_to(hoi, DOWN, buff=0.7)
        self.hien(hoi, am="bup", run_time=0.45)
        self.play(Write(bt_hoi), run_time=0.55)

        self.den("s30")
        self.hien(the("Cùng bình luận nhé!", VANG, co=52).next_to(bt_hoi, DOWN, buff=1.1), am="ding")
