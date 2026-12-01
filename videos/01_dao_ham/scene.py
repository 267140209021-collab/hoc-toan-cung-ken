"""
HỌC TOÁN CÙNG KEN — Video 1: Bản chất của đạo hàm
Ý tưởng: phóng to đường cong đủ nhiều thì nó thành đường thẳng;
đạo hàm tại một điểm = độ dốc của đường thẳng đó.

Cách chạy (trong thư mục chứa file này):
    Bản nháp nhanh :  manim -p dao_ham_ban_chat.py DaoHamBanChat
    Bản cuối       :  đổi XEM_NHAP = False ở dưới, rồi chạy lại lệnh trên

Yêu cầu: Manim Community (0.18 trở lên), LaTeX (MiKTeX) cho công thức,
font có dấu tiếng Việt (mặc định dùng "Segoe UI" có sẵn trên Windows).
"""

import os
from manim import *

# =====================================================================
# 1. CẤU HÌNH — chỉnh ở đây
# =====================================================================
XEM_NHAP = os.environ.get("KEN_QUALITY", "draft") != "final"   # draft: 540x960 xem thử | final: 1080x1920 bản đăng

if XEM_NHAP:
    config.pixel_width, config.pixel_height = 540, 960
else:
    config.pixel_width, config.pixel_height = 1080, 1920
config.frame_rate = 30
config.frame_width = 9      # khung dọc 9:16
config.frame_height = 16

# Bộ màu B của kênh
NEN = "#0F1B3D"             # nền xanh đêm
TRANG = "#FFFFFF"           # màu chính: đồ thị, trục, chữ
XANH = "#7FA2FF"            # màu thứ hai: cát tuyến, tam giác Δx Δy
VANG = "#FFC83D"            # màu nhấn: điểm chính, tiếp tuyến, kết quả
XAM = "#6B7A99"             # chi tiết phụ
config.background_color = NEN
config.tex_template = TexTemplate(
    preamble=r"\usepackage[english]{babel}" "\n"
             r"\usepackage{amsmath}" "\n"
             r"\usepackage{amssymb}"
)

FONT = "Be Vietnam Pro"     # tự cài trong tools/setup_env.sh (có dấu tiếng Việt)
TING = os.path.join(os.path.dirname(os.path.abspath(__file__)), "ting.wav")  # âm "ting" (không có thì bỏ qua)

# Thời lượng từng cảnh (giây) — chỉnh cho khớp lời đọc đã thu
T = {
    "c1": 4, "c2": 6, "c3": 6, "c4": 6,
    "c5": 12, "c6": 10, "c7": 8, "c8": 8,
}

# Vị trí các tầng trên màn hình dọc (trục y: trên +8, dưới -8)
TANG_TREN = UP * 3.3        # tâm vùng đồ thị
TANG_DUOI = DOWN * 2.4      # tâm vùng chữ, công thức
# Vùng dưới y = -5 thường bị chú thích và nút Facebook che: không đặt nội dung ở đó


def f(x):
    return x ** 2


def so_vn(x, le=2):
    """Viết số theo kiểu Việt Nam: 2.5 -> '2,5'."""
    s = f"{x:.{le}f}".rstrip("0").rstrip(".")
    return s.replace(".", ",")


CHIEU_RONG_CHU_TOI_DA = 7.4   # khung rộng 9 -> chừa lề ~0.8 mỗi bên


def chu(noi_dung, co=44, mau=TRANG, dam=False):
    t = Text(noi_dung, font=FONT, font_size=co, color=mau,
             weight=BOLD if dam else NORMAL)
    if t.width > CHIEU_RONG_CHU_TOI_DA:
        t.scale_to_fit_width(CHIEU_RONG_CHU_TOI_DA)
    return t


# =====================================================================
# 2. SCENE CHÍNH
# =====================================================================
class DaoHamBanChat(MovingCameraScene):

    # ---------- công cụ giữ chữ đứng yên khi camera phóng to ----------
    def ti_le(self):
        """Tỉ lệ khung camera hiện tại so với khung gốc (1 = chưa phóng)."""
        return self.camera.frame.width / config.frame_width

    def dat_len_man_hinh(self, mob, goc):
        """Đặt mob vào đúng vị trí 'goc' trên màn hình, theo khung camera hiện tại."""
        k = self.ti_le()
        return mob.become(goc.copy().scale(k, about_point=ORIGIN)
                          .shift(self.camera.frame.get_center()))

    def ghim(self, mob):
        """Ghim mob cố định trên màn hình (không bị phóng to theo camera)."""
        goc = mob.copy()
        # chuyển 'goc' về toạ độ màn hình (khi đang ở khung gốc thì giữ nguyên)
        k = self.ti_le()
        goc.shift(-self.camera.frame.get_center()).scale(1 / k, about_point=ORIGIN)
        mob.add_updater(lambda m: self.dat_len_man_hinh(m, goc))
        return mob

    def bo_ghim(self, *mobs):
        for m in mobs:
            m.clear_updaters()

    def ting(self):
        if os.path.exists(TING):
            self.add_sound(TING)

    # ------------------------------------------------------------------
    def construct(self):
        khung = self.camera.frame
        khung.save_state()

        # ---------- Hệ trục và đồ thị ----------
        truc = Axes(
            x_range=[-0.5, 2.5, 1],
            y_range=[-0.5, 6.5, 1],
            x_length=7.4,
            y_length=6.6,
            axis_config={"color": XAM, "stroke_width": 3, "font_size": 26},
            x_axis_config={"numbers_to_include": [1, 2]},
            y_axis_config={"numbers_to_include": [1, 2, 3, 4, 5, 6]},
            tips=True,
        ).move_to(TANG_TREN)

        # bước lấy mẫu rất nhỏ để khi phóng to 50 lần đường cong vẫn mịn
        do_thi = truc.plot(f, x_range=[-0.3, 2.45, 0.001], color=TRANG, stroke_width=5)
        nhan_do_thi = MathTex("y = x^2", color=TRANG, font_size=46)
        nhan_do_thi.next_to(truc.c2p(2.3, 5.29), LEFT, buff=0.4)   # vùng trống phía trên parabol

        # Khi camera phóng to, nét vẽ cũng phình theo -> bù lại để nét luôn mảnh như cũ
        do_thi.add_updater(lambda m: m.set_stroke(width=5 * self.ti_le()))

        # Trục và nhãn mờ dần khi phóng to (nếu không, vạch trục và số sẽ to khổng lồ)
        def mo_dan(m):
            m.set_opacity(float(np.clip((self.ti_le() - 0.25) / 0.55, 0, 1)))

        truc.add_updater(mo_dan)
        nhan_do_thi.add_updater(mo_dan)

        # Điểm chính P chạy theo x_p (ban đầu x = 1); kích thước không đổi khi phóng to
        x_p = ValueTracker(1)

        def diem_P():
            return truc.c2p(x_p.get_value(), f(x_p.get_value()))

        cham_P = always_redraw(lambda: VGroup(
            Dot(diem_P(), radius=0.22 * self.ti_le(), color=VANG, fill_opacity=0.25),
            Dot(diem_P(), radius=0.11 * self.ti_le(), color=VANG),
        ))

        # =================================================================
        # CẢNH 1 (0–4s): khung hình đầu đã có đồ thị + điểm, bắt đầu phóng to
        # =================================================================
        self.add(truc, do_thi, nhan_do_thi, cham_P)   # khung đầu tiên đã có hình

        hook1 = chu("Phóng to một đường cong…", co=46, dam=True).move_to(TANG_DUOI + UP * 0.4)
        self.play(FadeIn(hook1, shift=UP * 0.2), run_time=0.6)
        self.ghim(hook1)

        # phóng nhẹ (x3) trong phần còn lại của cảnh 1
        self.play(khung.animate.scale(1 / 3).move_to(diem_P()),
                  run_time=T["c1"] - 0.6, rate_func=linear)

        # =================================================================
        # CẢNH 2 (4–10s): phóng tiếp ~50 lần -> đường cong trông như thẳng
        # =================================================================
        self.play(khung.animate.scale(3 / 50).move_to(diem_P()),
                  run_time=3.5, rate_func=smooth)

        # đổi câu chữ trong lúc camera đứng yên
        goc_hook2 = chu("…nó thành đường thẳng?", co=46, mau=VANG, dam=True)
        goc_hook2.move_to(TANG_DUOI + UP * 0.4)
        hook2 = goc_hook2.copy()
        self.dat_len_man_hinh(hook2, goc_hook2)
        self.bo_ghim(hook1)
        self.play(FadeOut(hook1), FadeIn(hook2), run_time=0.8)
        self.ghim(hook2)
        self.wait(T["c2"] - 3.5 - 0.8)

        # =================================================================
        # CẢNH 3 (10–16s): quay ra, lấy điểm thứ hai cách một bước h = 1
        # =================================================================
        self.play(Restore(khung), run_time=2)
        self.bo_ghim(hook2)
        self.play(FadeOut(hook2), run_time=0.4)

        h = ValueTracker(1)

        def diem_Q():
            xq = 1 + h.get_value()
            return truc.c2p(xq, f(xq))

        cham_Q = always_redraw(lambda: Dot(diem_Q(), radius=0.11, color=XANH))

        def cat_tuyen():
            m = 2 + h.get_value()          # độ dốc = ((1+h)^2 - 1)/h = 2 + h
            x0, x1 = 1 - 0.45, 1 + h.get_value() + 0.35
            return Line(truc.c2p(x0, 1 + m * (x0 - 1)), truc.c2p(x1, 1 + m * (x1 - 1)),
                        color=XANH, stroke_width=5 * self.ti_le())

        duong_cat = always_redraw(cat_tuyen)
        nhan_h = chu("bước h = 1", co=40, mau=XANH).move_to(TANG_DUOI + UP * 0.4)

        self.play(GrowFromCenter(cham_Q), run_time=0.8)
        self.play(Create(duong_cat), FadeIn(nhan_h, shift=UP * 0.2), run_time=1.4)
        self.wait(T["c3"] - 2 - 0.4 - 0.8 - 1.4)

        # =================================================================
        # CẢNH 4 (16–22s): đo độ dốc bằng tam giác Δx, Δy
        # =================================================================
        A, B, C = truc.c2p(1, 1), truc.c2p(2, 1), truc.c2p(2, 4)
        canh_ngang = DashedLine(A, B, color=XANH, stroke_width=4)
        canh_dung = DashedLine(B, C, color=XANH, stroke_width=4)
        nhan_dx = MathTex(r"\Delta x = 1", color=XANH, font_size=40).next_to(canh_ngang, DOWN, buff=0.15)
        nhan_dy = MathTex(r"\Delta y = 3", color=XANH, font_size=40).next_to(canh_dung, RIGHT, buff=0.15)

        do_doc_1 = VGroup(
            chu("Độ dốc =", co=44),
            MathTex(r"\frac{\Delta y}{\Delta x} = \frac{3}{1} = 3", font_size=60),
        ).arrange(RIGHT, buff=0.3).move_to(TANG_DUOI + DOWN * 0.9)

        self.play(Create(canh_ngang), Write(nhan_dx), run_time=1.2)
        self.play(Create(canh_dung), Write(nhan_dy), run_time=1.2)
        self.play(Write(do_doc_1), run_time=1.6)
        self.wait(T["c4"] - 4)

        # =================================================================
        # CẢNH 5 (22–34s): thu nhỏ bước h, độ dốc tiến về 2
        # =================================================================
        self.play(FadeOut(VGroup(canh_ngang, canh_dung, nhan_dx, nhan_dy, do_doc_1, nhan_h)),
                  run_time=0.8)

        # Bảng: bước h | độ dốc
        cot_trai, cot_phai = LEFT * 1.7, RIGHT * 1.7
        y0 = TANG_DUOI + UP * 1.6
        tieu_de = VGroup(
            chu("bước h", co=36, mau=XAM).move_to(y0 + cot_trai),
            chu("độ dốc", co=36, mau=XAM).move_to(y0 + cot_phai),
        )
        gach = Line(y0 + LEFT * 3 + DOWN * 0.4, y0 + RIGHT * 3 + DOWN * 0.4, color=XAM, stroke_width=2)

        cac_buoc = [1, 0.5, 0.1, 0.01]
        cac_dong = VGroup()
        for i, hv in enumerate(cac_buoc):
            y = y0 + DOWN * (0.95 + 0.75 * i)
            mau_so = VANG if i == len(cac_buoc) - 1 else TRANG
            cac_dong.add(VGroup(
                chu(so_vn(hv), co=44, mau=XANH).move_to(y + cot_trai),
                chu(so_vn(2 + hv), co=44, mau=mau_so, dam=True).move_to(y + cot_phai),
            ))

        self.play(FadeIn(tieu_de), Create(gach), FadeIn(cac_dong[0], shift=UP * 0.2), run_time=1)

        thoi_gian_con = T["c5"] - 0.8 - 1
        moi_buoc = thoi_gian_con / 3          # 3 bước: 0.5, 0.1, 0.01
        for hv, dong in zip(cac_buoc[1:], cac_dong[1:]):
            self.play(h.animate.set_value(hv), run_time=moi_buoc * 0.5)
            self.play(FadeIn(dong, shift=UP * 0.2), run_time=moi_buoc * 0.2)
            self.wait(moi_buoc * 0.3)

        cau_hoi = chu("tiến về… ?", co=40, mau=VANG).next_to(cac_dong[-1][1], DOWN, buff=0.35)
        self.add(cau_hoi)   # xuất hiện ngay cuối cảnh, không tốn thêm thời gian

        # =================================================================
        # CẢNH 6 (34–44s): đại số -> 2 + h -> h về 0 -> còn đúng 2 (AHA)
        # =================================================================
        self.play(FadeOut(VGroup(tieu_de, gach, cac_dong, cau_hoi)), run_time=0.6)

        cong_thuc = [
            MathTex(r"\frac{\Delta y}{\Delta x}", "=", r"\frac{(1+h)^2-1}{h}", font_size=64),
            MathTex(r"\frac{\Delta y}{\Delta x}", "=", r"\frac{1+2h+h^2-1}{h}", font_size=64),
            MathTex(r"\frac{\Delta y}{\Delta x}", "=", r"\frac{2h+h^2}{h}", font_size=64),
            MathTex(r"\frac{\Delta y}{\Delta x}", "=", "2", "+", "h", font_size=64),
        ]
        for ct in cong_thuc:
            ct.move_to(TANG_DUOI + UP * 0.3)

        self.play(Write(cong_thuc[0]), run_time=1.2)
        for a, b in zip(cong_thuc, cong_thuc[1:]):
            self.play(TransformMatchingShapes(a, b), run_time=1.0)
            self.wait(0.3)
        ket = cong_thuc[-1]

        nhan_h0 = MathTex(r"h \to 0", color=XANH, font_size=48).next_to(ket, DOWN, buff=0.6)
        self.play(FadeIn(nhan_h0, shift=UP * 0.2), run_time=0.5)

        # h về 0: cát tuyến xoay thành tiếp tuyến, chữ "+ h" biến mất, số 2 sáng lên
        self.play(
            h.animate.set_value(0),
            ket[3].animate.set_opacity(0),
            ket[4].animate.set_opacity(0),
            ket[2].animate.set_color(VANG).scale(1.35),
            run_time=2.2,
        )

        tiep_tuyen = Line(truc.c2p(0.35, 1 + 2 * (0.35 - 1)), truc.c2p(2.1, 1 + 2 * (2.1 - 1)),
                          color=VANG, stroke_width=6)
        tiep_tuyen.add_updater(lambda m: m.set_stroke(width=6 * self.ti_le()))
        self.ting()
        self.play(Create(tiep_tuyen), Indicate(ket[2], color=VANG, scale_factor=1.3),
                  FadeOut(duong_cat), FadeOut(cham_Q), run_time=1.2)
        da_dung = 0.6 + 1.2 + 3 * 1.3 + 0.5 + 2.2 + 1.2
        self.wait(max(T["c6"] - da_dung, 0.3))

        # =================================================================
        # CẢNH 7 (44–52s): đặt tên — đó chính là đạo hàm f'(1) = 2
        # =================================================================
        dinh_nghia = VGroup(
            MathTex("f'(1)", "=", "2", font_size=84),
            chu("độ dốc khi nhìn đủ gần", co=38, mau=XAM),
        ).arrange(DOWN, buff=0.35).move_to(TANG_DUOI + UP * 0.2)
        dinh_nghia[0][2].set_color(VANG)

        self.play(FadeOut(VGroup(ket, nhan_h0)), run_time=0.5)
        self.play(Write(dinh_nghia[0]), run_time=1.0)
        self.play(FadeIn(dinh_nghia[1], shift=UP * 0.2), run_time=0.6)
        self.ghim(dinh_nghia)

        # phóng vào lần nữa: đường cong và tiếp tuyến trùng nhau
        self.play(khung.animate.scale(1 / 25).move_to(diem_P()), run_time=2.2)
        self.wait(1.2)
        self.play(Restore(khung), run_time=1.6)
        self.bo_ghim(dinh_nghia)
        self.wait(max(T["c7"] - 0.5 - 1.0 - 0.6 - 2.2 - 1.2 - 1.6, 0.2))

        # =================================================================
        # CẢNH 8 (52–60s): câu hỏi mở + lặp vòng về cảnh 1
        # =================================================================
        chot = chu("Không phải công thức để thuộc.\nNó là độ dốc.", co=40, dam=True)
        chot.move_to(TANG_DUOI + UP * 0.2)
        self.play(FadeOut(dinh_nghia), FadeOut(tiep_tuyen), FadeIn(chot, shift=UP * 0.2), run_time=0.8)
        self.wait(1.6)

        cau_hoi_cuoi = chu("Ở x = 2 thì sao?", co=50, mau=VANG, dam=True).move_to(TANG_DUOI + UP * 0.2)
        dau_hoi = chu("?", co=60, mau=VANG, dam=True)
        self.play(FadeOut(chot), x_p.animate.set_value(2), run_time=1.8)
        dau_hoi.next_to(diem_P(), RIGHT, buff=0.35)
        self.play(FadeIn(cau_hoi_cuoi, shift=UP * 0.2), FadeIn(dau_hoi, scale=1.5), run_time=0.8)
        self.ghim(cau_hoi_cuoi)

        # bắt đầu phóng vào điểm mới, y như mở đầu -> video lặp vòng mượt
        con_lai = T["c8"] - 0.8 - 1.6 - 1.8 - 0.8
        self.play(FadeOut(dau_hoi), khung.animate.scale(1 / 2).move_to(diem_P()),
                  run_time=max(con_lai, 1.0), rate_func=linear)
