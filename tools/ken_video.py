"""
Lớp nền cho video khớp giọng thu thật của kênh HỌC TOÁN CÙNG KEN.

Một video mới chỉ cần:

    from ken_video import *          # đã gồm manim, màu, chu(), tex(), ...

    class TenVideo(KenVideo):
        def noi_dung(self):
            self.den("s01")              # chờ tới lúc bắt đầu câu 1 của lời thu
            ...

Thời gian: moc.json (do workflow tự tạo từ giọng thu) cho mỗi câu "sNN" mốc
[bắt đầu, kết thúc] tính bằng giây. self.den("s05", 0.5) = chờ tới giữa câu 5.
"""

import json
import sys
from pathlib import Path

from manim import *
from ken_style import *          # NEN, TRANG, XANH, VANG, XAM, FONT, chu(), KenScene, dat_khung()

NHAP = dat_khung()
AM = Path(__file__).resolve().parent / "am"

DO = "#F07070"
LUC = "#6FD39A"
O_TOI = "#1A2A5C"

# Vùng an toàn của khung dọc 1080x1920 (đơn vị Manim): x trong [-4, 4], y trong [-6.5, 6.5]
X_LE = 4.0
Y_TREN = 6.5
Y_DUOI = -6.5


def tex(s, co=60, mau=TRANG):
    """Công thức LaTeX (chỉ ký hiệu toán, KHÔNG viết tiếng Việt trong này).
    MathTex trông nhỏ hơn Text cùng cỡ ~2 lần nên nhân 1,9; tự thu nhỏ nếu quá rộng."""
    t = MathTex(s, font_size=co * 1.9, color=mau)
    if t.width > 7.8:
        t.scale_to_fit_width(7.8)
    return t


def the(noi_dung, mau_nen, mau_chu=NEN, co=44):
    """Nhãn chữ trên nền màu bo góc."""
    t = chu(noi_dung, co=co, mau=mau_chu, dam=True)
    nen = RoundedRectangle(corner_radius=0.15, width=t.width + 0.5, height=t.height + 0.35,
                           fill_color=mau_nen, fill_opacity=1, stroke_width=0)
    return VGroup(nen, t.move_to(nen))


def khoi(dong, co=46, mau=TRANG, dam=False, buff=0.22):
    """Nhiều dòng chữ, mỗi dòng một Text. Dùng thay cho '\\n' (xuống dòng trong Text bị dính)."""
    return VGroup(*[chu(d, co=co, mau=mau, dam=dam) for d in dong]).arrange(DOWN, buff=buff)


def cung(a, b, nhan, mau=VANG, co=34):
    """Mũi tên cong có nhãn nối hai điểm (vd. '×2' giữa hai số)."""
    m = CurvedArrow(a + UP * 0.5, b + UP * 0.5, angle=-PI / 2.2, color=mau,
                    stroke_width=4, tip_length=0.18)
    t = chu(nhan, co=co, mau=mau, dam=True).next_to(m, UP, buff=0.05)
    return VGroup(m, t)


class KenVideo(KenScene):
    """Lớp nền: đọc moc.json cạnh file scene, cung cấp den/am/hien/sang/don."""

    def setup(self):
        super().setup()
        thu_muc = Path(sys.modules[self.__class__.__module__].__file__).resolve().parent
        self.MOC = json.loads((thu_muc / "moc.json").read_text(encoding="utf-8"))

    # ---------- thời gian ----------
    def gio(self, k, phan=0.0):
        """Giây (tuyệt đối) của câu k, phan=0 đầu câu, 1 cuối câu."""
        bd, kt = self.MOC["cau"][k]
        return bd + phan * (kt - bd)

    def den(self, k, phan=0.0):
        """Chờ tới đầu câu k (hoặc một phần câu). Nếu đã trễ thì in cảnh báo [tre nhip]."""
        t = self.gio(k, phan) if isinstance(k, str) else k
        dt = t - self.renderer.time
        if dt > 1 / 30:
            self.wait(dt)
        elif dt < -0.05:
            print(f"[tre nhip] {k} {phan}: mốc {t:.1f}s nhưng đã ở {self.renderer.time:.2f}s")

    # ---------- âm thanh ----------
    def am(self, ten, tre=0.0):
        """Hiệu ứng âm thanh: pop, tick, ding, vut, bup, sot, cao_trao, lach_cach, cach."""
        duong = AM / f"{ten}.wav"
        if duong.exists():
            self.add_sound(str(duong), time_offset=tre)

    # ---------- tiện ích ----------
    def don(self, run_time=0.5):
        """Xoá toàn bộ màn hình."""
        if self.mobjects:
            self.play(*[FadeOut(m) for m in self.mobjects], run_time=run_time)

    def sang(self):
        """Sang phần mới: xoá màn hình kèm tiếng 'vút'."""
        self.am("vut")
        self.don(0.45)

    def hien(self, mob, am="pop", run_time=0.5, **kw):
        """Hiện một đối tượng (trượt nhẹ lên) kèm tiếng 'pop' (am=None để im lặng)."""
        if am:
            self.am(am)
        self.play(FadeIn(mob, shift=UP * 0.2, **kw), run_time=run_time)
        return mob

    # ---------- khung chạy ----------
    def construct(self):
        self.noi_dung()
        self.wait(max(0.1, self.MOC["het"] - self.renderer.time))

    def noi_dung(self):
        raise NotImplementedError("Viết nội dung video trong hàm noi_dung()")
