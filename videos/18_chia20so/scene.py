"""Chọn 3 số từ 1 đến 20 sao cho hiệu hai số bất kỳ >= 3."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
from ken_video import *     # noqa: E402,F403

W_O = 0.68
H_O = 0.72
GX = 0.08
Y_HANG1 = 2.65
Y_HANG2 = 1.65


def vi_tri(idx):
    hang_i, cot_i = divmod(idx, 10)
    x = -3.42 + cot_i * (W_O + GX)
    y = Y_HANG1 if hang_i == 0 else Y_HANG2
    return np.array([x, y, 0.0])


def tao_o(n, mau_vien=XANH, mau_nen=O_TOI, mau_so=TRANG):
    khung = RoundedRectangle(
        corner_radius=0.08,
        width=W_O,
        height=H_O,
        color=mau_vien,
        fill_color=mau_nen,
        fill_opacity=0.95,
        stroke_width=2.5,
    )
    so_o = chu(str(n), co=30, mau=mau_so, dam=True).move_to(khung)
    return VGroup(khung, so_o)


def doi_mau(o, mau_vien=XANH, mau_nen=O_TOI, mau_so=TRANG):
    return [
        o[0].animate.set_stroke(color=mau_vien).set_fill(color=mau_nen, opacity=0.95),
        o[1].animate.set_color(mau_so),
    ]


class Chon3SoCachNhau(KenVideo):

    def noi_dung(self):
        self.mo_dau_va_kgm()
        self.rut_bon_o()
        self.tinh_ket_qua()
        self.ket()

    # ---------- Mở đầu + Không gian mẫu (s01 - s03) ----------
    def mo_dau_va_kgm(self):
        self.tieu = chu("Chọn 3 số từ 1 đến 20", co=52, mau=VANG, dam=True).move_to(UP * 5.6)
        self.o = [tao_o(i + 1).move_to(vi_tri(i)) for i in range(20)]
        self.day = VGroup(*self.o)

        self.hien(self.tieu, am="pop", run_time=0.4)
        self.play(
            LaggedStart(*[FadeIn(c, shift=UP * 0.15) for c in self.o], lag_ratio=0.03),
            run_time=0.7,
        )
        self.play(
            *[a for i in (1, 8, 16) for a in doi_mau(self.o[i], VANG, VANG, NEN)],
            run_time=0.35,
        )
        de = khoi(
            ["Hiệu hai số bất kỳ ≥ 3", "Tính xác suất P = ?"],
            co=46, mau=VANG, dam=True,
        ).next_to(self.day, DOWN, buff=0.95)
        self.hien(de, am="bup", run_time=0.4)

        self.den("s02")
        self.play(
            *[a for i in (1, 8, 16) for a in doi_mau(self.o[i])],
            *[a for i in (3, 4, 11) for a in doi_mau(self.o[i], DO, DO, NEN)],
            run_time=0.4,
        )
        roi = chu("Chia trường hợp → rất dễ rối", co=42, mau=DO).next_to(de, DOWN, buff=0.45)
        self.hien(roi, am="bup", run_time=0.35)

        self.den("s03")
        self.play(
            FadeOut(VGroup(de, roi)),
            *[a for i in (3, 4, 11) for a in doi_mau(self.o[i])],
            run_time=0.35,
        )
        kg_tieu = chu("Không gian mẫu:", co=44, mau=XAM).next_to(self.day, DOWN, buff=0.9)
        kg_ct = tex(r"n(\Omega) = C_{20}^3 = 1140", co=52, mau=VANG).next_to(kg_tieu, DOWN, buff=0.4)
        self.hien(kg_tieu, am="pop", run_time=0.3)
        self.am("ding")
        self.play(Write(kg_ct), run_time=0.7)
        self.kg_nhom = VGroup(kg_tieu, kg_ct)

    # ---------- Điều kiện + Rút 4 ô đỏ + Chiều ngược lại (s04 - s16) ----------
    def rut_bon_o(self):
        self.den("s04")
        tieu_moi = chu("Xét điều kiện cách nhau ≥ 3", co=46, mau=VANG, dam=True).move_to(UP * 5.6)
        self.play(FadeOut(self.kg_nhom), ReplacementTransform(self.tieu, tieu_moi), run_time=0.4)
        self.tieu = tieu_moi

        self.den("s05")
        # Chọn mẫu a = 3, b = 12, c = 18 (index 2, 11, 17)
        self.play(
            *[a for i in (2, 11, 17) for a in doi_mau(self.o[i], VANG, VANG, NEN)],
            run_time=0.4,
        )
        la = tex("a", co=42, mau=VANG).next_to(self.o[2], UP, buff=0.22)
        lb = tex("b", co=42, mau=VANG).next_to(self.o[11], DOWN, buff=0.22)
        lc = tex("c", co=42, mau=VANG).next_to(self.o[17], DOWN, buff=0.22)
        thu_tu = tex(r"1 \le a < b < c \le 20", co=46, mau=TRANG).next_to(self.day, DOWN, buff=1.15)
        self.am("pop")
        self.play(FadeIn(VGroup(la, lb, lc)), Write(thu_tu), run_time=0.55)

        self.den("s06")
        dk1 = tex(r"b - a \ge 3 \quad;\quad c - b \ge 3", co=46, mau=VANG).next_to(thu_tu, DOWN, buff=0.45)
        self.am("pop")
        self.play(Write(dk1), run_time=0.65)

        self.den("s07")
        dk2 = hang(
            tex(r"c - a \ge 6", co=44, mau=LUC),
            chu("(tự động thỏa)", co=40, mau=LUC),
        ).next_to(dk1, DOWN, buff=0.45)
        self.hien(dk2, am="ding", run_time=0.4)

        self.den("s08")
        self.play(FadeOut(VGroup(thu_tu, dk1, dk2)), run_time=0.25)
        self.am("bup")
        self.play(
            *[a for i in (3, 4) for a in doi_mau(self.o[i], DO, DO, NEN)],
            run_time=0.4,
        )
        chu_a = chu("2 ô ngay sau a phải trống", co=44, mau=DO).next_to(self.day, DOWN, buff=1.15)
        self.hien(chu_a, am=None, run_time=0.35)

        self.den("s09")
        self.am("bup")
        self.play(
            *[a for i in (12, 13) for a in doi_mau(self.o[i], DO, DO, NEN)],
            run_time=0.4,
        )
        chu_b = chu("2 ô ngay sau b cũng phải trống", co=44, mau=DO).next_to(chu_a, DOWN, buff=0.4)
        self.hien(chu_b, am=None, run_time=0.35)

        self.den("s10")
        self.play(FadeOut(VGroup(chu_a, chu_b, la, lb, lc)), run_time=0.25)
        rut = chu("Rút tạm 4 ô đỏ ra khỏi dãy", co=44, mau=VANG, dam=True).next_to(self.day, DOWN, buff=1.15)
        self.hien(rut, am="vut", run_time=0.35)
        bon_do = VGroup(self.o[3], self.o[4], self.o[12], self.o[13])
        self.play(FadeOut(bon_do, shift=UP * 0.35), run_time=0.55)

        self.den("s11")
        con_lai = [self.o[i] for i in range(20) if i not in (3, 4, 12, 13)]
        self.am("vut")
        self.play(
            *[con_lai[k].animate.move_to(vi_tri(k)) for k in range(16)],
            run_time=0.65,
        )
        con16 = hang(
            tex(r"20 - 4 = 16", co=52, mau=VANG),
            chu("ô", co=46, mau=VANG, dam=True),
        ).next_to(rut, DOWN, buff=0.45)
        self.hien(con16, am="ding", run_time=0.4)

        self.den("s12")
        # Đánh số lại 16 ô từ 1 đến 16 (3 ô vàng ở vị trí 2, 9, 13 -> số 3, 10, 14)
        doi_so = []
        for k in range(3, 16):
            mau_so = NEN if k in (9, 13) else TRANG
            moi = chu(str(k + 1), co=30, mau=mau_so, dam=True).move_to(con_lai[k][0])
            doi_so.append(Transform(con_lai[k][1], moi))
        self.play(*doi_so, run_time=0.45)

        la2 = tex("a", co=38, mau=VANG).next_to(con_lai[2], UP, buff=0.22)
        lb2 = tex("b-2", co=36, mau=VANG).next_to(con_lai[9], UP, buff=0.22).shift(LEFT * 0.2)
        lc2 = tex("c-4", co=36, mau=VANG).next_to(con_lai[13], DOWN, buff=0.22)
        vt_moi = tex(r"1 \le a < b - 2 < c - 4 \le 16", co=42, mau=LUC).next_to(con16, DOWN, buff=0.45)
        self.am("pop")
        self.play(FadeIn(VGroup(la2, lb2, lc2)), Write(vt_moi), run_time=0.55)

        self.den("s13")
        self.play(
            FadeOut(VGroup(rut, con16, vt_moi, la2, lb2, lc2)),
            *[a for i in (9, 13) for a in doi_mau(con_lai[i])],
            *[a for i in (3, 4) for a in doi_mau(con_lai[i], VANG, VANG, NEN)],
            run_time=0.45,
        )
        tu_do = khoi(
            ["Chọn 3 ô bất kỳ trong 16 ô", "đứng sát nhau cũng hợp lệ!"],
            co=44, mau=LUC, dam=True,
        ).next_to(self.day, DOWN, buff=1.0)
        self.hien(tu_do, am="ding", run_time=0.4)

        self.den("s14")
        self.play(FadeOut(tu_do), run_time=0.25)
        chen = chu("Nhét trả 2 ô đỏ sau ô 1 và ô 2", co=42, mau=DO).next_to(self.day, DOWN, buff=1.0)
        self.hien(chen, am="vut", run_time=0.35)

        # Mở rộng 16 ô -> 20 ô: giữ 0,1,2; chèn đỏ tại 3,4; đẩy 3->5; chèn đỏ tại 6,7; đẩy 4..15->8..19
        anh_xa = {0: 0, 1: 1, 2: 2, 3: 5}
        for k in range(4, 16):
            anh_xa[k] = k + 4
        do_moi = [
            tao_o(4, DO, DO, NEN).move_to(vi_tri(3)),
            tao_o(5, DO, DO, NEN).move_to(vi_tri(4)),
            tao_o(7, DO, DO, NEN).move_to(vi_tri(6)),
            tao_o(8, DO, DO, NEN).move_to(vi_tri(7)),
        ]
        self.play(
            *[con_lai[k].animate.move_to(vi_tri(anh_xa[k])) for k in range(3, 16)],
            *[FadeIn(d, shift=DOWN * 0.25) for d in do_moi],
            run_time=0.6,
        )
        cap_nhat_so = []
        for k in range(3, 16):
            so_moi = anh_xa[k] + 1
            mau_so = NEN if k in (3, 4) else TRANG
            moi = chu(str(so_moi), co=30, mau=mau_so, dam=True).move_to(con_lai[k][0])
            cap_nhat_so.append(Transform(con_lai[k][1], moi))
        self.play(*cap_nhat_so, run_time=0.35)

        self.den("s15")
        kc = tex(r"6 - 3 = 3 \quad;\quad 9 - 6 = 3", co=46, mau=LUC).next_to(chen, DOWN, buff=0.45)
        self.am("ding")
        self.play(Write(kc), run_time=0.55)

        self.den("s16")
        self.play(FadeOut(VGroup(chen, kc)), run_time=0.25)
        td1 = chu("3 số cách nhau ≥ 3 (trong 20)", co=42, mau=TRANG).next_to(self.day, DOWN, buff=0.85)
        mui = DoubleArrow(UP * 0.35, DOWN * 0.35, color=VANG, stroke_width=5, buff=0).next_to(td1, DOWN, buff=0.25)
        td2 = chu("3 số bất kỳ (trong 16)", co=44, mau=VANG, dam=True).next_to(mui, DOWN, buff=0.25)
        self.hien(td1, am="pop", run_time=0.35)
        self.play(GrowFromCenter(mui), FadeIn(td2, shift=UP * 0.15), run_time=0.45)

    # ---------- Kết quả & Tỉ lệ (s17 - s19) ----------
    def tinh_ket_qua(self):
        self.den("s17")
        self.sang()
        tieu = chu("Tính xác suất", co=52, mau=VANG, dam=True).move_to(UP * 5.6)
        self.hien(tieu, am="pop", run_time=0.35)

        na = tex(r"n(A) = C_{16}^3 = 560", co=54, mau=TRANG).next_to(tieu, DOWN, buff=0.85)
        no = tex(r"n(\Omega) = C_{20}^3 = 1140", co=46, mau=XAM).next_to(na, DOWN, buff=0.45)
        self.am("ding")
        self.play(Write(na), run_time=0.65)
        self.play(FadeIn(no, shift=UP * 0.15), run_time=0.35)

        self.den("s18")
        kq = tex(r"P = \frac{560}{1140} = \frac{28}{57} \approx 0,49", co=52, mau=VANG).next_to(no, DOWN, buff=0.75)
        self.am("cao_trao")
        self.play(Write(kq), run_time=0.85)
        khung_kq = SurroundingRectangle(kq, color=VANG, buff=0.22, corner_radius=0.12)
        self.am("ding")
        self.play(Create(khung_kq), run_time=0.35)

        self.den("s19")
        khung = Rectangle(width=6.6, height=0.75, color=XAM, stroke_width=3).next_to(khung_kq, DOWN, buff=0.85)
        thanh = Rectangle(
            width=0.01, height=0.75, color=VANG, fill_color=VANG, fill_opacity=0.9, stroke_width=0,
        ).align_to(khung, LEFT).move_to(khung.get_left() + RIGHT * 0.005)
        vach = DashedLine(
            khung.get_center() + UP * 0.5, khung.get_center() + DOWN * 0.5,
            color=TRANG, stroke_width=3,
        )
        nua = chu("50%", co=36, mau=TRANG).next_to(vach, DOWN, buff=0.18)
        self.play(Create(khung), Create(vach), FadeIn(nua), run_time=0.4)
        self.add(thanh)
        self.play(thanh.animate.stretch_to_fit_width(6.6 * (28 / 57)).align_to(khung, LEFT), run_time=0.8)
        gan = chu("49% — gần một nửa!", co=48, mau=VANG, dam=True).next_to(nua, DOWN, buff=0.5)
        self.hien(gan, am="ding", run_time=0.35)

    # ---------- Kết (s20 - s21) ----------
    def ket(self):
        self.den("s20")
        self.sang()
        hoi = khoi(
            [
                "Chọn 3 số từ 1 đến 20,",
                "nếu cách nhau ít nhất 4 đơn vị",
                "thì xác suất bằng bao nhiêu?",
            ],
            co=48, dam=True,
        ).move_to(UP * 2.1)
        self.hien(hoi, am="bup", run_time=0.45)

        self.den("s21")
        self.hien(the("Cùng bình luận nhé!", VANG, co=54).next_to(hoi, DOWN, buff=1.1), am="ding")
