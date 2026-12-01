"""Bộ nhận diện chung của kênh HỌC TOÁN CÙNG KEN.

Mọi scene.py đều nạp file này, nhờ vậy màu sắc, phông chữ và bố cục
của tất cả video luôn giống nhau. Sửa ở đây là mọi video đổi theo.
"""

import os

from manim import *

# ---------------------------------------------------------------- màu, chữ
NEN = "#0F1B3D"        # nền xanh đêm
TRANG = "#FFFFFF"      # màu chính: đồ thị, trục, chữ
XANH = "#7FA2FF"       # màu thứ hai: hình phụ trợ đang xét
VANG = "#FFC83D"       # màu nhấn: kết quả, điểm chính
XAM = "#6B7A99"        # chi tiết phụ

FONT = "Be Vietnam Pro"

# ---------------------------------------------------------------- bố cục dọc
TANG_TREN = UP * 3.3          # tâm vùng hình vẽ
TANG_DUOI = DOWN * 2.4        # tâm vùng chữ và công thức
CHIEU_RONG_CHU_TOI_DA = 7.4   # khung rộng 9 -> chừa lề ~0.8 mỗi bên
# Tránh đặt nội dung dưới y = -5: chỗ đó bị chú thích và nút Facebook che.


# Manim mặc định nạp rất nhiều gói LaTeX (dsfont, calligra, physics...) kéo theo
# hai gói texlive nặng. Video toán phổ thông chỉ cần amsmath và amssymb.
MAU_LATEX = TexTemplate(
    preamble=r"\usepackage[english]{babel}" "\n"
             r"\usepackage{amsmath}" "\n"
             r"\usepackage{amssymb}"
)


def dat_khung():
    """Đặt khung dọc 9:16. Trả về True nếu đang dựng bản nháp."""
    nhap = os.environ.get("KEN_QUALITY", "draft") != "final"
    config.pixel_width, config.pixel_height = (540, 960) if nhap else (1080, 1920)
    config.frame_rate = 30
    config.frame_width = 9
    config.frame_height = 16
    config.background_color = NEN
    config.tex_template = MAU_LATEX
    return nhap


def so_vn(x, le=3):
    """Viết số theo kiểu Việt Nam: 0.469 -> '0,469'."""
    s = f"{x:.{le}f}".rstrip("0").rstrip(".")
    return s.replace(".", ",")


def chu(noi_dung, co=44, mau=TRANG, dam=False):
    """Chữ của kênh, tự thu nhỏ nếu rộng quá lề an toàn."""
    t = Text(noi_dung, font=FONT, font_size=co, color=mau,
             weight=BOLD if dam else NORMAL)
    if t.width > CHIEU_RONG_CHU_TOI_DA:
        t.scale_to_fit_width(CHIEU_RONG_CHU_TOI_DA)
    return t


class KenScene(MovingCameraScene):
    """Scene nền của kênh: ghim chữ khi phóng camera, bù nét, âm ting."""

    def ti_le(self):
        """Tỉ lệ khung camera so với khung gốc (1 = chưa phóng)."""
        return self.camera.frame.width / config.frame_width

    def dat_len_man_hinh(self, mob, goc):
        k = self.ti_le()
        return mob.become(goc.copy().scale(k, about_point=ORIGIN)
                          .shift(self.camera.frame.get_center()))

    def ghim(self, mob):
        """Ghim mob cố định trên màn hình, không phóng to theo camera."""
        goc = mob.copy()
        k = self.ti_le()
        goc.shift(-self.camera.frame.get_center()).scale(1 / k, about_point=ORIGIN)
        mob.add_updater(lambda m: self.dat_len_man_hinh(m, goc))
        return mob

    def bo_ghim(self, *mobs):
        for m in mobs:
            m.clear_updaters()

    def ting(self, ten="ting.wav"):
        duong = os.path.join(os.getcwd(), ten)
        if os.path.exists(duong):
            self.add_sound(duong)
