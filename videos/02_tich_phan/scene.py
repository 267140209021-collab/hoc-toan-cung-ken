"""
HỌC TOÁN CÙNG KEN — Video 2: Bản chất của tích phân

Mạch ý tưởng (song song với video 1 về đạo hàm):
    Video 1: phóng to đủ gần  -> đường cong thành đường thẳng -> độ dốc.
    Video 2: chia đủ nhỏ      -> hình cong thành các cột chữ nhật -> tổng.
Cùng một tư tưởng: thay cái khó bằng cái dễ, rồi cho cái dễ tiến tới vô hạn.

Điểm "aha": dấu ∫ là chữ S kéo dài, viết tắt của chữ "tổng"; còn f(x)·dx
chính là diện tích một cột — chiều cao nhân bề rộng.

Cách chạy (từ thư mục gốc của kho):
    python tools/build.py videos/02_tich_phan            # nháp 540x960
    python tools/build.py videos/02_tich_phan --final    # bản đăng 1080x1920
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))

from manim import *
from ken_style import *          # màu, phông, KenScene, chu(), so_vn()

NHAP = dat_khung()


# =====================================================================
# 1. NỘI DUNG TOÁN
# =====================================================================
def f(x):
    return x ** 2


def tong_riemann(n):
    """Tổng các cột lấy mép phải, cho f(x) = x² trên [0; 1]."""
    return (1 + 1 / n) * (2 + 1 / n) / 6


CAC_MOC = [4, 10, 50, 200]        # số cột ở từng bước chia nhỏ

# Thời lượng từng cảnh (giây) — tổng đúng 60s
T = {"c1": 5, "c2": 6, "c3": 9, "c4": 12, "c5": 8, "c6": 10, "c7": 5, "c8": 5}


# =====================================================================
# 2. SCENE CHÍNH
# =====================================================================
class TichPhanBanChat(KenScene):

    def construct(self):
        # ---------- Hệ trục, đồ thị, vùng cần tính ----------
        truc = Axes(
            x_range=[0, 1.22, 0.5],
            y_range=[0, 1.22, 0.5],
            x_length=6.2,
            y_length=6.2,
            axis_config={"color": XAM, "stroke_width": 3, "include_ticks": False},
            tips=True,
        ).move_to(TANG_TREN)

        nhan_1x = MathTex("1", color=XAM, font_size=36).next_to(truc.c2p(1, 0), DOWN, buff=0.22)
        nhan_1y = MathTex("1", color=XAM, font_size=36).next_to(truc.c2p(0, 1), LEFT, buff=0.22)

        do_thi = truc.plot(f, x_range=[0, 1.09, 0.004], color=TRANG, stroke_width=5)
        nhan_f = MathTex("y = x^2", color=TRANG, font_size=46).move_to(truc.c2p(0.34, 1.02))

        def vung_duoi(x0, x1, mau=TRANG, do_mo=0.20, so_diem=160):
            diem = [truc.c2p(x0, 0)]
            diem += [truc.c2p(x0 + (x1 - x0) * i / so_diem,
                              f(x0 + (x1 - x0) * i / so_diem)) for i in range(so_diem + 1)]
            diem += [truc.c2p(x1, 0)]
            return Polygon(*diem, stroke_width=0, fill_color=mau, fill_opacity=do_mo)

        def cot_chu_nhat(n):
            """n cột chữ nhật lấy chiều cao ở mép phải của mỗi cột."""
            vien = 2.2 if n <= 10 else (0.7 if n <= 50 else 0.0)
            nhom = VGroup()
            dx = 1.0 / n
            for i in range(n):
                x_phai = (i + 1) * dx
                duoi_trai = truc.c2p(i * dx, 0)
                tren_phai = truc.c2p(x_phai, f(x_phai))
                cao = tren_phai[1] - duoi_trai[1]
                if cao < 1e-3:                      # cột đầu tiên mỏng như tờ giấy
                    continue
                o = Rectangle(
                    width=tren_phai[0] - duoi_trai[0], height=cao,
                    fill_color=XANH, fill_opacity=0.45,
                    stroke_color=TRANG, stroke_width=vien,
                )
                o.move_to((duoi_trai + tren_phai) / 2)
                nhom.add(o)
            return nhom

        vung = vung_duoi(0, 1)

        # =================================================================
        # CẢNH 1 (0–5s): khung hình đầu đã có hình — "diện tích bằng bao nhiêu?"
        # =================================================================
        self.add(truc, nhan_1x, nhan_1y, vung, do_thi, nhan_f)

        dau_hoi = chu("?", co=92, mau=VANG, dam=True).move_to(truc.c2p(0.78, 0.26))
        self.add(dau_hoi)

        hook = chu("Diện tích hình này bằng bao nhiêu?", co=44, dam=True)
        hook.move_to(TANG_DUOI + UP * 0.6)
        self.play(FadeIn(hook, shift=UP * 0.2), run_time=0.7)
        self.play(Indicate(vung, color=VANG, scale_factor=1.03), run_time=1.0)
        self.wait(T["c1"] - 0.7 - 1.0)

        # =================================================================
        # CẢNH 2 (5–11s): chữ nhật thì dễ, hình cong thì không có công thức
        # =================================================================
        dong1 = chu("Chữ nhật thì dễ: dài × rộng.", co=42).move_to(TANG_DUOI + UP * 0.6)
        dong2 = chu("Hình cong: không có công thức.", co=42, mau=VANG)
        dong2.move_to(TANG_DUOI + DOWN * 0.2)

        self.play(FadeOut(hook), FadeIn(dong1, shift=UP * 0.2), run_time=0.8)
        self.wait(2.0)
        self.play(FadeIn(dong2, shift=UP * 0.2), run_time=0.8)
        self.wait(T["c2"] - 0.8 - 2.0 - 0.8)

        # =================================================================
        # CẢNH 3 (11–20s): lấp hình cong bằng 4 cột chữ nhật
        # =================================================================
        self.play(FadeOut(VGroup(dong1, dong2, dau_hoi)), run_time=0.6)

        cot = cot_chu_nhat(CAC_MOC[0])
        self.play(LaggedStart(*[GrowFromEdge(o, DOWN) for o in cot],
                              lag_ratio=0.25), run_time=1.6)

        ct_cot = chu("mỗi cột = cao × rộng", co=42).move_to(TANG_DUOI + UP * 0.5)
        self.play(FadeIn(ct_cot, shift=UP * 0.2),
                  cot[2].animate.set_fill(VANG, opacity=0.85), run_time=0.6)
        self.play(cot[2].animate.set_fill(XANH, opacity=0.45), run_time=0.6)

        tong_4 = VGroup(
            chu("tổng = ", co=42),
            chu(so_vn(tong_riemann(CAC_MOC[0])), co=50, mau=VANG, dam=True),
        ).arrange(RIGHT, buff=0.22).move_to(TANG_DUOI + DOWN * 0.6)
        self.play(FadeIn(tong_4, shift=UP * 0.2), run_time=0.8)

        thua = chu("thừa — vì cột nhô lên trên đường cong", co=34, mau=XAM)
        thua.move_to(TANG_DUOI + DOWN * 1.6)
        self.play(FadeIn(thua), run_time=0.6)
        self.wait(T["c3"] - 0.6 - 1.6 - 1.2 - 0.8 - 0.6)

        # =================================================================
        # CẢNH 4 (20–32s): chia nhỏ dần — phần thừa teo đi, tổng tiến về 1/3
        # =================================================================
        self.play(FadeOut(VGroup(ct_cot, tong_4, thua)), run_time=0.5)

        y0 = TANG_DUOI + UP * 1.35
        cot_trai, cot_phai = LEFT * 1.6, RIGHT * 1.6
        tieu_de = VGroup(
            chu("số cột", co=36, mau=XAM).move_to(y0 + cot_trai),
            chu("tổng", co=36, mau=XAM).move_to(y0 + cot_phai),
        )
        gach = Line(y0 + LEFT * 2.9 + DOWN * 0.4, y0 + RIGHT * 2.9 + DOWN * 0.4,
                    color=XAM, stroke_width=2)

        def dong_bang(i):
            y = y0 + DOWN * (0.95 + 0.70 * i)
            mau = VANG if i == len(CAC_MOC) - 1 else TRANG
            return VGroup(
                chu(str(CAC_MOC[i]), co=44, mau=XANH).move_to(y + cot_trai),
                chu(so_vn(tong_riemann(CAC_MOC[i])), co=44, mau=mau, dam=True)
                .move_to(y + cot_phai),
            )

        cac_dong = [dong_bang(i) for i in range(len(CAC_MOC))]
        self.play(FadeIn(tieu_de), Create(gach),
                  FadeIn(cac_dong[0], shift=UP * 0.2), run_time=0.8)

        for i in range(1, len(CAC_MOC)):
            cot_moi = cot_chu_nhat(CAC_MOC[i])
            self.play(FadeOut(cot), FadeIn(cot_moi), run_time=0.7)
            cot = cot_moi
            self.play(FadeIn(cac_dong[i], shift=UP * 0.2), run_time=0.5)
            self.wait(1.9)

        self.wait(T["c4"] - 0.5 - 0.8 - 3 * (0.7 + 0.5 + 1.9))

        # =================================================================
        # CẢNH 5 (32–40s): con số đó là 1/3 — và người ta viết gọn thành ∫
        # =================================================================
        bang = VGroup(tieu_de, gach, *cac_dong)
        self.play(FadeOut(bang), FadeOut(cot), run_time=0.8)

        ket_qua = MathTex(r"\frac{1}{3}", font_size=120, color=VANG)
        ket_qua.move_to(TANG_DUOI + UP * 0.3)
        self.ting()
        self.play(FadeIn(ket_qua, scale=1.4), run_time=1.0)
        self.wait(1.4)

        bieu_thuc = MathTex(r"\int_0^1", "x^2", r"\,dx", "=", r"\frac{1}{3}", font_size=68)
        bieu_thuc.move_to(TANG_DUOI + UP * 0.3)
        bieu_thuc[4].set_color(VANG)
        self.play(FadeOut(ket_qua, scale=0.5), FadeIn(bieu_thuc, shift=UP * 0.25),
                  run_time=1.0)
        self.wait(T["c5"] - 0.8 - 1.0 - 1.4 - 1.0)

        # =================================================================
        # CẢNH 6 (40–50s): đọc ký hiệu — ∫ là tổng, x² là cao, dx là rộng
        # =================================================================
        x_cot = 0.70
        be_rong = ValueTracker(0.13)

        def lam_cot(b):
            duoi_trai = truc.c2p(x_cot, 0)
            tren_phai = truc.c2p(x_cot + b, f(x_cot + b))
            return Rectangle(
                width=tren_phai[0] - duoi_trai[0], height=tren_phai[1] - duoi_trai[1],
                fill_color=XANH, fill_opacity=0.55, stroke_color=TRANG, stroke_width=2,
            ).move_to((duoi_trai + tren_phai) / 2)

        def lam_vach_rong(b):
            return Line(truc.c2p(x_cot, -0.06), truc.c2p(x_cot + b, -0.06),
                        color=VANG, stroke_width=8)

        cot_echo = cot_chu_nhat(24).set_opacity(0.3)
        cot_mau = lam_cot(be_rong.get_value())
        vach_cao = Line(truc.c2p(x_cot + be_rong.get_value(), 0),
                        truc.c2p(x_cot + be_rong.get_value(), f(x_cot + be_rong.get_value())),
                        color=VANG, stroke_width=8)
        vach_rong = lam_vach_rong(be_rong.get_value())

        vi_tri_chu_thich = TANG_DUOI + DOWN * 1.3
        chu_thich = [
            chu("chữ S kéo dài — nghĩa là tổng", co=38),
            chu("chiều cao mỗi cột", co=38),
            chu("bề rộng, bé đến vô cùng", co=38),
        ]
        for c in chu_thich:
            c.move_to(vi_tri_chu_thich)

        def to_mau(sang):
            return [bieu_thuc[i].animate.set_color(VANG if i == sang else XAM)
                    for i in range(len(bieu_thuc))]

        # nhịp 1: dấu ∫ — nhiều cột mảnh hiện mờ phía trên để nhắc "cộng dồn"
        self.play(*to_mau(0), FadeIn(chu_thich[0], shift=UP * 0.2),
                  FadeIn(cot_echo), run_time=0.8)
        self.wait(2.2)
        # nhịp 2: x² là chiều cao của một cột
        self.play(*to_mau(1), FadeOut(chu_thich[0]), FadeIn(chu_thich[1], shift=UP * 0.2),
                  FadeOut(cot_echo), FadeIn(cot_mau), Create(vach_cao), run_time=0.8)
        self.wait(2.2)
        # nhịp 3: dx là bề rộng — cho cột hẹp dần
        self.play(*to_mau(2), FadeOut(chu_thich[1]), FadeIn(chu_thich[2], shift=UP * 0.2),
                  FadeOut(vach_cao), FadeIn(vach_rong), run_time=0.8)
        cot_mau.add_updater(lambda m: m.become(lam_cot(be_rong.get_value())))
        vach_rong.add_updater(lambda m: m.become(lam_vach_rong(be_rong.get_value())))
        self.play(be_rong.animate.set_value(0.03), run_time=1.2)
        self.bo_ghim(cot_mau, vach_rong)
        self.wait(1.3)

        # =================================================================
        # CẢNH 7 (50–55s): chốt lại bản chất
        # =================================================================
        self.play(FadeOut(VGroup(bieu_thuc, chu_thich[2], cot_mau, vach_rong)),
                  run_time=0.7)
        chot = chu("Không phải công thức để thuộc.\nNó là phép cộng vô số mẩu nhỏ.",
                   co=40, dam=True).move_to(TANG_DUOI + UP * 0.2)
        self.play(FadeIn(chot, shift=UP * 0.2), run_time=0.8)
        self.wait(T["c7"] - 0.7 - 0.8)

        # =================================================================
        # CẢNH 8 (55–60s): quy luật 1/2, 1/3, … và câu hỏi mở
        # =================================================================
        mau_hinh = VGroup(
            MathTex(r"\int_0^1 x\,dx", "=", r"\frac{1}{2}", font_size=62),
            MathTex(r"\int_0^1 x^2\,dx", "=", r"\frac{1}{3}", font_size=62),
            MathTex(r"\int_0^1 x^3\,dx", "=", "?", font_size=62),
        ).arrange(DOWN, buff=0.5, aligned_edge=LEFT).move_to(UP * 1.0)
        mau_hinh[2][2].set_color(VANG).scale(1.5)

        cta = chu("Bình luận đáp án nhé!", co=36, mau=XAM)
        cta.next_to(mau_hinh, DOWN, buff=0.6)

        hinh_ve = VGroup(truc, nhan_1x, nhan_1y, vung, do_thi, nhan_f)
        self.play(FadeOut(chot), FadeOut(hinh_ve),
                  FadeIn(mau_hinh[0], shift=UP * 0.2), run_time=0.7)
        self.play(FadeIn(mau_hinh[1], shift=UP * 0.2), run_time=0.5)
        self.play(FadeIn(mau_hinh[2], shift=UP * 0.2), FadeIn(cta), run_time=0.5)
        self.wait(1.0)
        self.play(Indicate(mau_hinh[2][2], color=VANG, scale_factor=1.5), run_time=1.0)
        self.wait(T["c8"] - 0.7 - 0.5 - 0.5 - 1.0 - 1.0)
